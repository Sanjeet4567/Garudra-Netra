#!/usr/bin/env python3
"""
YOLO Video Streamer for GarudraNetra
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
import io
import base64

class YOLOVideoStreamer:
    def __init__(self, model_path="yolov8n.pt", gcs_url="http://localhost:5000", jetson_ip="10.2.61.2"):
        """
        Initialize YOLO detector with video streaming capability
        
        Args:
            model_path: Path to YOLO model file
            gcs_url: URL of the GCS server to send detection data
            jetson_ip: IP of Jetson for video stream
        """
        self.model = YOLO(model_path)
        self.gcs_url = gcs_url
        self.jetson_ip = jetson_ip
        self.detection_endpoint = f"{gcs_url}/api/telemetry"
        
        # Detection parameters
        self.conf_threshold = 0.25
        self.iou_threshold = 0.45
        
        # Video capture
        self.cap = None
        self.frame_queue = Queue(maxsize=5)
        self.processed_frame_queue = Queue(maxsize=5)
        
        # Control flags
        self.running = False
        
        # Flask app for video streaming
        self.app = Flask(__name__)
        self.setup_routes()
        
        print(f"YOLO Video Streamer initialized with model: {model_path}")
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

    def capture_frames(self):
        """Capture frames from video source"""
        while self.running:
            try:
                ret, frame = self.cap.read()
                if not ret:
                    print("Failed to read frame")
                    time.sleep(0.1)
                    continue
                
                # Add frame to queue (non-blocking)
                try:
                    self.frame_queue.put_nowait(frame)
                except:
                    # Queue is full, skip this frame
                    pass
                    
            except Exception as e:
                print(f"Error in capture_frames: {e}")
                time.sleep(0.1)

    def process_detections(self):
        """Process frames with YOLO detection and create overlays"""
        while self.running:
            try:
                # Get frame from queue
                frame = self.frame_queue.get(timeout=1.0)
                
                # Run YOLO detection
                results = self.model(frame, conf=self.conf_threshold, iou=self.iou_threshold, verbose=False)
                
                # Create annotated frame
                annotated_frame = frame.copy()
                detections = []
                
                # Process results
                for result in results:
                    boxes = result.boxes
                    if boxes is not None:
                        for box in boxes:
                            # Extract detection data
                            xyxy = box.xyxy[0].cpu().numpy()
                            conf = box.conf[0].cpu().numpy()
                            cls = box.cls[0].cpu().numpy()
                            
                            # Get class name
                            class_name = self.model.names[int(cls)]
                            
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
                            
                            # Draw label background
                            label = f"{class_name}: {conf:.2f}"
                            label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
                            cv2.rectangle(annotated_frame, (x1, y1 - label_size[1] - 10), 
                                        (x1 + label_size[0], y1), color, -1)
                            
                            # Draw label text
                            cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                            
                            # Store detection data
                            detection = {
                                "class": class_name,
                                "conf": float(conf),
                                "bbox": [x1, y1, x2, y2],
                                "t": time.time()
                            }
                            detections.append(detection)
                
                # Add timestamp overlay
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                cv2.putText(annotated_frame, f"Live Detection: {timestamp}", 
                          (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                
                # Add detection count overlay
                detection_count = len(detections)
                cv2.putText(annotated_frame, f"Objects: {detection_count}", 
                          (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                
                # Add frame to processed queue
                try:
                    self.processed_frame_queue.put_nowait(annotated_frame)
                except:
                    # Queue is full, skip this frame
                    pass
                
                # Send detection data to GCS server
                if detections:
                    self.send_detections(detections)
                
            except Exception as e:
                if "timeout" not in str(e).lower():
                    print(f"Error in process_detections: {e}")
                continue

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
                if not self.processed_frame_queue.empty():
                    frame = self.processed_frame_queue.get_nowait()
                    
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
        
        # Start capture and processing threads
        capture_thread = threading.Thread(target=self.capture_frames, daemon=True)
        detection_thread = threading.Thread(target=self.process_detections, daemon=True)
        
        capture_thread.start()
        detection_thread.start()
        
        print("Starting video streaming server on http://localhost:8081")
        print("Video feed available at: http://localhost:8081/video_feed")
        print("Press Ctrl+C to stop...")
        
        try:
            # Start Flask app in a separate thread
            streaming_thread = threading.Thread(
                target=lambda: self.app.run(host='0.0.0.0', port=8081, debug=False, threaded=True),
                daemon=True
            )
            streaming_thread.start()
            
            # Keep main thread alive
            while self.running:
                time.sleep(1)
                print(f"Streaming active - Queue sizes: Frames={self.frame_queue.qsize()}, Processed={self.processed_frame_queue.qsize()}")
                
        except KeyboardInterrupt:
            print("\nShutting down...")
            
        finally:
            self.running = False
            if self.cap:
                self.cap.release()
            
        return True


def main():
    parser = argparse.ArgumentParser(description='YOLO Video Streamer for GarudraNetra')
    parser.add_argument('--model', default='yolov8n.pt', help='YOLO model path')
    parser.add_argument('--source', default='0', help='Video source (camera index, file, or URL)')
    parser.add_argument('--gcs-url', default='http://localhost:5000', help='GCS server URL')
    parser.add_argument('--jetson-ip', default='10.2.61.2', help='Jetson IP address')
    parser.add_argument('--conf', type=float, default=0.25, help='Confidence threshold')
    parser.add_argument('--iou', type=float, default=0.45, help='IoU threshold')
    
    args = parser.parse_args()
    
    # Convert source to integer if it's a digit
    video_source = int(args.source) if args.source.isdigit() else args.source
    
    # Create streamer
    streamer = YOLOVideoStreamer(
        model_path=args.model,
        gcs_url=args.gcs_url,
        jetson_ip=args.jetson_ip
    )
    
    # Set thresholds
    streamer.conf_threshold = args.conf
    streamer.iou_threshold = args.iou
    
    # Start detection and streaming
    streamer.start_detection_and_streaming(video_source=video_source)


if __name__ == "__main__":
    main()