#!/usr/bin/env python3
"""
YOLO Detection Pipeline for GarudraNetra
Processes video stream and sends detection results to GCS server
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

class YOLODetector:
    def __init__(self, model_path="yolov8n.pt", gcs_url="http://localhost:5000", jetson_ip="10.2.61.2"):
        """
        Initialize YOLO detector
        
        Args:
            model_path: Path to YOLO model file (will download if not exists)
            gcs_url: URL of the GCS server to send detection data
            jetson_ip: IP of Jetson for video stream (if using IP camera)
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
        self.detection_queue = Queue(maxsize=10)
        
        # Control flags
        self.running = False
        
        print(f"YOLO Detector initialized with model: {model_path}")
        print(f"GCS Server: {gcs_url}")
        print(f"Detection endpoint: {self.detection_endpoint}")

    def setup_video_source(self, source=0):
        """
        Setup video source - can be camera index, video file, or IP camera stream
        
        Args:
            source: Video source (0 for webcam, path for file, URL for IP camera)
        """
        try:
            if isinstance(source, int) or source.isdigit():
                # Local camera
                self.cap = cv2.VideoCapture(int(source))
            elif source.startswith('http'):
                # IP camera stream
                self.cap = cv2.VideoCapture(source)
            else:
                # Video file
                self.cap = cv2.VideoCapture(source)
                
            if not self.cap.isOpened():
                raise Exception(f"Failed to open video source: {source}")
                
            # Set buffer size to reduce latency
            self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            
            # Get video properties
            fps = self.cap.get(cv2.CAP_PROP_FPS)
            width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            print(f"Video source setup: {width}x{height} @ {fps} FPS")
            return True
            
        except Exception as e:
            print(f"Error setting up video source: {e}")
            return False

    def capture_frames(self):
        """Thread function to capture frames from video source"""
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to read frame")
                break
                
            # Add frame to queue (remove oldest if full)
            if not self.frame_queue.empty() and self.frame_queue.qsize() >= self.frame_queue.maxsize:
                try:
                    self.frame_queue.get_nowait()
                except:
                    pass
            
            try:
                self.frame_queue.put_nowait(frame)
            except:
                pass  # Queue full, skip frame
                
            time.sleep(0.01)  # Small delay to prevent CPU overload

    def process_detections(self):
        """Thread function to process YOLO detections"""
        while self.running:
            try:
                # Get frame from queue
                frame = self.frame_queue.get(timeout=1.0)
                
                # Run YOLO detection
                results = self.model(frame, conf=self.conf_threshold, iou=self.iou_threshold)
                
                # Process results
                detections = []
                for result in results:
                    boxes = result.boxes
                    if boxes is not None:
                        for box in boxes:
                            # Extract detection data
                            xyxy = box.xyxy[0].cpu().numpy()  # Bounding box coordinates
                            conf = box.conf[0].cpu().numpy()   # Confidence score
                            cls = box.cls[0].cpu().numpy()     # Class index
                            
                            # Get class name
                            class_name = self.model.names[int(cls)]
                            
                            # Format detection data
                            detection = {
                                "class": class_name,
                                "conf": float(conf),
                                "bbox": [int(xyxy[0]), int(xyxy[1]), int(xyxy[2]), int(xyxy[3])],
                                "t": time.time()
                            }
                            detections.append(detection)
                
                # Send all detections to GCS for web interface display
                if detections:
                    # Send the best detection first (for backward compatibility)
                    best_detection = max(detections, key=lambda x: x['conf'])
                    self.send_detection(best_detection)
                    
                    # Then send all detections for comprehensive display
                    self.send_all_detections(detections)
                
                # Also store all detections for potential use
                try:
                    self.detection_queue.put_nowait({
                        "frame": frame,
                        "detections": detections,
                        "timestamp": time.time()
                    })
                except:
                    pass  # Queue full
                    
            except Exception as e:
                if self.running:  # Only log errors if we're supposed to be running
                    print(f"Detection processing error: {e}")
                continue

    def send_detection(self, detection):
        """Send detection data to GCS server"""
        try:
            # Format data for telemetry endpoint
            telemetry_data = {
                "detection": detection,
                "timestamp": time.time()
            }
            
            response = requests.post(
                self.detection_endpoint,
                json=telemetry_data,
                timeout=1.0
            )
            
            if response.status_code == 200:
                print(f"Sent detection: {detection['class']} ({detection['conf']:.2f})")
            else:
                print(f"Failed to send detection: {response.status_code}")
                
        except Exception as e:
            print(f"Error sending detection: {e}")
            pass

    def send_all_detections(self, detections):
        """Send all detections to GCS server for web interface display"""
        try:
            for detection in detections:
                # Format data for telemetry endpoint
                telemetry_data = {
                    "detection": detection,
                    "timestamp": time.time()
                }
                
                response = requests.post(
                    self.detection_endpoint,
                    json=telemetry_data,
                    timeout=1.0
                )
                
                if response.status_code == 200:
                    print(f"Sent detection: {detection['class']} ({detection['conf']:.2f})")
                    
        except Exception as e:
            print(f"Error sending all detections: {e}")
            pass

    def start_detection(self, video_source=0, display=False):
        """
        Start the detection pipeline
        
        Args:
            video_source: Video source (camera index, file path, or URL)
            display: Whether to display video with detections
        """
        if not self.setup_video_source(video_source):
            return False
            
        self.running = True
        
        # Start threads
        capture_thread = threading.Thread(target=self.capture_frames)
        detection_thread = threading.Thread(target=self.process_detections)
        
        capture_thread.start()
        detection_thread.start()
        
        print("Detection pipeline started. Press Ctrl+C to quit.")
        
        try:
            if display:
                print("Display mode enabled - showing detection window")
                self.display_loop()
            else:
                print("Web interface mode - sending detections to GCS server")
                # Run without display, just send data to web interface
                while self.running:
                    time.sleep(1)
                    print(f"Detection pipeline running... (sending to {self.detection_endpoint})")
                    
        except KeyboardInterrupt:
            print("\nShutting down...")
            
        finally:
            self.running = False
            capture_thread.join()
            detection_thread.join()
            
            if self.cap:
                self.cap.release()
            cv2.destroyAllWindows()
            
        return True

    def display_loop(self):
        """Display video with detection overlays"""
        while self.running:
            try:
                # Get latest detection data
                detection_data = self.detection_queue.get(timeout=0.1)
                frame = detection_data["frame"]
                detections = detection_data["detections"]
                
                # Draw detection overlays
                for detection in detections:
                    bbox = detection["bbox"]
                    class_name = detection["class"]
                    conf = detection["conf"]
                    
                    # Draw bounding box
                    cv2.rectangle(frame, (bbox[0], bbox[1]), (bbox[2], bbox[3]), (0, 255, 0), 2)
                    
                    # Draw label
                    label = f"{class_name}: {conf:.2f}"
                    label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
                    cv2.rectangle(frame, (bbox[0], bbox[1] - label_size[1] - 10), 
                                (bbox[0] + label_size[0], bbox[1]), (0, 255, 0), -1)
                    cv2.putText(frame, label, (bbox[0], bbox[1] - 5), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
                
                # Display frame
                cv2.imshow('YOLO Detection', frame)
                
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    self.running = False
                    break
                    
            except Exception as e:
                # Just get a frame to display if no detection data
                if not self.frame_queue.empty():
                    try:
                        frame = self.frame_queue.get_nowait()
                        cv2.imshow('YOLO Detection', frame)
                        if cv2.waitKey(1) & 0xFF == ord('q'):
                            self.running = False
                            break
                    except:
                        pass
                continue


def main():
    parser = argparse.ArgumentParser(description='YOLO Detection Pipeline for GarudraNetra')
    parser.add_argument('--model', default='yolov8n.pt', help='YOLO model path')
    parser.add_argument('--source', default='0', help='Video source (camera index, file, or URL)')
    parser.add_argument('--gcs-url', default='http://localhost:5000', help='GCS server URL')
    parser.add_argument('--jetson-ip', default='10.2.61.2', help='Jetson IP address')
    parser.add_argument('--display', action='store_true', help='Display video with detections')
    parser.add_argument('--conf', type=float, default=0.25, help='Confidence threshold')
    parser.add_argument('--iou', type=float, default=0.45, help='IoU threshold')
    
    args = parser.parse_args()
    
    # Convert source to integer if it's a digit
    video_source = int(args.source) if args.source.isdigit() else args.source
    
    # Create detector
    detector = YOLODetector(
        model_path=args.model,
        gcs_url=args.gcs_url,
        jetson_ip=args.jetson_ip
    )
    
    # Set thresholds
    detector.conf_threshold = args.conf
    detector.iou_threshold = args.iou
    
    # Start detection
    detector.start_detection(video_source=video_source, display=args.display)


if __name__ == "__main__":
    main()