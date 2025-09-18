#!/usr/bin/env python3
"""
Simple YOLO Video Streamer for GarudraNetra (CPU version)
Processes video stream with detection overlays and streams to web interface
"""

import cv2
import numpy as np
import requests
import time
import json
import argparse
from ultralytics import YOLO
import threading
from queue import Queue
from flask import Flask, Response, jsonify
import torch

class SimpleYOLOStreamer:
    def __init__(self, model_path="yolov8n.pt", gcs_url="http://localhost:5000"):
        """Initialize YOLO detector with video streaming capability"""
        # Force CPU usage to avoid CUDA issues
        self.device = 'cpu'
        self.model = YOLO(model_path)
        self.model.to(self.device)
        
        self.gcs_url = gcs_url
        self.detection_endpoint = f"{gcs_url}/api/telemetry"
        
        # Detection parameters
        self.conf_threshold = 0.25
        
        # Video capture
        self.cap = None
        self.latest_frame = None
        self.frame_lock = threading.Lock()
        
        # Control flags
        self.running = False
        
        # Flask app for video streaming
        self.app = Flask(__name__)
        self.setup_routes()
        
        print(f"Simple YOLO Streamer initialized (CPU mode)")
        print(f"Model: {model_path}")
        print(f"GCS Server: {gcs_url}")
        print(f"Video streaming will be available at: http://localhost:8081/video_feed")

    def setup_routes(self):
        """Setup Flask routes for video streaming"""
        @self.app.route('/video_feed')
        def video_feed():
            return Response(self.generate_frames(),
                          mimetype='multipart/x-mixed-replace; boundary=frame')
        
        @self.app.route('/health')
        def health():
            return jsonify({"status": "running", "streaming": self.running})

    def setup_video_source(self, source=0):
        """Setup video source"""
        try:
            if isinstance(source, str) and source.startswith('http'):
                print(f"Connecting to IP camera stream: {source}")
                self.cap = cv2.VideoCapture(source)
                # Set buffer size to reduce latency
                self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            elif isinstance(source, str) and source.isdigit():
                print(f"Opening camera device: {source}")
                self.cap = cv2.VideoCapture(int(source))
            else:
                print(f"Opening video file: {source}")
                self.cap = cv2.VideoCapture(source)
            
            if not self.cap.isOpened():
                raise Exception(f"Failed to open video source: {source}")
                
            # Get video properties
            fps = self.cap.get(cv2.CAP_PROP_FPS)
            width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            print(f"Video source opened successfully:")
            print(f"  Resolution: {width}x{height}")
            print(f"  FPS: {fps}")
            
            return True
            
        except Exception as e:
            print(f"Error setting up video source: {e}")
            return False

    def process_video(self):
        """Process video frames with YOLO detection"""
        frame_count = 0
        
        while self.running:
            try:
                ret, frame = self.cap.read()
                if not ret:
                    print("Failed to read frame")
                    time.sleep(0.1)
                    continue
                
                frame_count += 1
                
                # Process every 3rd frame to reduce CPU load
                if frame_count % 3 == 0:
                    # Run YOLO detection
                    results = self.model(frame, conf=self.conf_threshold, verbose=False, device=self.device)
                    
                    # Create annotated frame
                    annotated_frame = frame.copy()
                    detections = []
                    
                    # Process results
                    for result in results:
                        if result.boxes is not None:
                            for box in result.boxes:
                                try:
                                    # Extract detection data
                                    xyxy = box.xyxy[0].cpu().numpy()
                                    conf = float(box.conf[0].cpu().numpy())
                                    cls = int(box.cls[0].cpu().numpy())
                                    
                                    # Get class name
                                    class_name = self.model.names[cls]
                                    
                                    # Draw bounding box on frame
                                    x1, y1, x2, y2 = map(int, xyxy)
                                    
                                    # Color based on confidence
                                    if conf > 0.7:
                                        color = (0, 255, 0)  # Green
                                    elif conf > 0.4:
                                        color = (0, 165, 255)  # Orange
                                    else:
                                        color = (0, 0, 255)  # Red
                                    
                                    # Draw rectangle
                                    cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 3)
                                    
                                    # Draw label
                                    label = f"{class_name}: {conf:.2f}"
                                    label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
                                    cv2.rectangle(annotated_frame, (x1, y1 - label_size[1] - 10), 
                                                (x1 + label_size[0], y1), color, -1)
                                    cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                                              cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                                    
                                    # Store detection data
                                    detection = {
                                        "class": class_name,
                                        "conf": conf,
                                        "bbox": [x1, y1, x2, y2],
                                        "t": time.time()
                                    }
                                    detections.append(detection)
                                    
                                except Exception as e:
                                    print(f"Error processing detection: {e}")
                                    continue
                    
                    # Add timestamp overlay
                    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                    cv2.putText(annotated_frame, f"Live Detection: {timestamp}", 
                              (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                    
                    # Add detection count overlay
                    detection_count = len(detections)
                    cv2.putText(annotated_frame, f"Objects: {detection_count}", 
                              (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                    
                    # Update latest frame
                    with self.frame_lock:
                        self.latest_frame = annotated_frame.copy()
                    
                    # Send detection data to GCS server
                    if detections:
                        self.send_detections(detections)
                        
                else:
                    # For non-processed frames, just update with original frame
                    with self.frame_lock:
                        if self.latest_frame is None:
                            self.latest_frame = frame.copy()
                
                # Small delay to prevent overwhelming CPU
                time.sleep(0.033)  # ~30 FPS
                
            except Exception as e:
                print(f"Error in process_video: {e}")
                time.sleep(0.1)

    def send_detections(self, detections):
        """Send detection data to GCS server"""
        try:
            for detection in detections:
                telemetry_data = {
                    "detection": detection,
                    "timestamp": time.time()
                }
                
                response = requests.post(
                    self.detection_endpoint,
                    json=telemetry_data,
                    timeout=0.5
                )
                
                if response.status_code == 200:
                    print(f"Sent detection: {detection['class']} ({detection['conf']:.2f})")
                    
        except Exception as e:
            # Silently fail to avoid flooding console
            pass

    def generate_frames(self):
        """Generate video frames for streaming"""
        while True:
            try:
                with self.frame_lock:
                    if self.latest_frame is not None:
                        frame = self.latest_frame.copy()
                    else:
                        # Create a black frame if no frame available
                        frame = np.zeros((480, 640, 3), dtype=np.uint8)
                        cv2.putText(frame, "No video signal", (200, 240), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
                
                # Encode frame to JPEG
                ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
                if not ret:
                    continue
                
                frame_bytes = buffer.tobytes()
                
                # Yield frame in multipart format
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
                
                time.sleep(0.033)  # ~30 FPS
                
            except Exception as e:
                print(f"Error in generate_frames: {e}")
                time.sleep(0.1)

    def start_detection_and_streaming(self, video_source=0):
        """Start detection pipeline and video streaming server"""
        if not self.setup_video_source(video_source):
            return False
        
        self.running = True
        
        # Start video processing thread
        video_thread = threading.Thread(target=self.process_video, daemon=True)
        video_thread.start()
        
        print("Starting video streaming server on http://localhost:8081")
        print("Video feed available at: http://localhost:8081/video_feed")
        print("Press Ctrl+C to stop...")
        
        try:
            # Start Flask app
            self.app.run(host='0.0.0.0', port=8081, debug=False, threaded=True)
                
        except KeyboardInterrupt:
            print("\nShutting down...")
            
        finally:
            self.running = False
            if self.cap:
                self.cap.release()
            
        return True


def main():
    parser = argparse.ArgumentParser(description='Simple YOLO Video Streamer for GarudraNetra')
    parser.add_argument('--model', default='yolov8n.pt', help='YOLO model path')
    parser.add_argument('--source', default='0', help='Video source (camera index, file, or URL)')
    parser.add_argument('--gcs-url', default='http://localhost:5000', help='GCS server URL')
    parser.add_argument('--conf', type=float, default=0.25, help='Confidence threshold')
    
    args = parser.parse_args()
    
    # Convert source to integer if it's a digit
    video_source = int(args.source) if args.source.isdigit() else args.source
    
    # Create streamer
    streamer = SimpleYOLOStreamer(
        model_path=args.model,
        gcs_url=args.gcs_url
    )
    
    # Set thresholds
    streamer.conf_threshold = args.conf
    
    # Start detection and streaming
    streamer.start_detection_and_streaming(video_source=video_source)


if __name__ == "__main__":
    main()