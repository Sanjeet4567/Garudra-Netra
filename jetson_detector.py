#!/usr/bin/env python3
"""
Lightweight YOLO Detection Service for Jetson Nano
Optimized for real-time performance on edge devices
"""

import cv2
import numpy as np
import requests
import time
import json
import threading
from queue import Queue
import os
import sys

class JetsonYOLODetector:
    def __init__(self, gcs_url="http://localhost:5000"):
        """Initialize lightweight YOLO detector for Jetson"""
        self.gcs_url = gcs_url
        self.detection_endpoint = f"{gcs_url}/api/telemetry"
        
        # Try to import ultralytics, fallback to OpenCV DNN if not available
        self.use_ultralytics = True
        try:
            from ultralytics import YOLO
            self.YOLO = YOLO
            print("Using Ultralytics YOLO")
        except ImportError:
            self.use_ultralytics = False
            print("Ultralytics not available, using OpenCV DNN")
        
        self.model = None
        self.net = None
        self.output_layers = None
        self.classes = []
        
        # Performance settings for Jetson
        self.conf_threshold = 0.5  # Higher threshold for better performance
        self.iou_threshold = 0.4
        self.input_size = (416, 416)  # Smaller input size for speed
        
        # Control
        self.running = False
        self.last_detection_time = 0
        self.detection_interval = 0.5  # Process every 500ms for performance
        
    def load_model(self, model_path="yolov8n.pt"):
        """Load YOLO model"""
        try:
            if self.use_ultralytics:
                # Use Ultralytics YOLO
                self.model = self.YOLO(model_path)
                print(f"Loaded Ultralytics model: {model_path}")
                return True
            else:
                # Use OpenCV DNN with YOLO weights (requires .weights and .cfg files)
                weights_path = model_path.replace('.pt', '.weights')
                config_path = model_path.replace('.pt', '.cfg')
                
                if not os.path.exists(weights_path) or not os.path.exists(config_path):
                    print("OpenCV DNN requires .weights and .cfg files")
                    return False
                    
                self.net = cv2.dnn.readNet(weights_path, config_path)
                layer_names = self.net.getLayerNames()
                self.output_layers = [layer_names[i[0] - 1] for i in self.net.getUnconnectedOutLayers()]
                
                # Load class names
                with open('coco.names', 'r') as f:
                    self.classes = [line.strip() for line in f.readlines()]
                    
                print(f"Loaded OpenCV DNN model: {weights_path}")
                return True
                
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def detect_ultralytics(self, frame):
        """Run detection using Ultralytics YOLO"""
        results = self.model(frame, conf=self.conf_threshold, iou=self.iou_threshold, verbose=False)
        
        detections = []
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    xyxy = box.xyxy[0].cpu().numpy()
                    conf = box.conf[0].cpu().numpy()
                    cls = box.cls[0].cpu().numpy()
                    
                    class_name = self.model.names[int(cls)]
                    
                    detection = {
                        "class": class_name,
                        "conf": float(conf),
                        "bbox": [int(xyxy[0]), int(xyxy[1]), int(xyxy[2]), int(xyxy[3])],
                        "t": time.time()
                    }
                    detections.append(detection)
        
        return detections
    
    def detect_opencv(self, frame):
        """Run detection using OpenCV DNN"""
        height, width = frame.shape[:2]
        
        # Create blob from image
        blob = cv2.dnn.blobFromImage(frame, 0.00392, self.input_size, (0, 0, 0), True, crop=False)
        self.net.setInput(blob)
        outs = self.net.forward(self.output_layers)
        
        # Process detections
        class_ids = []
        confidences = []
        boxes = []
        
        for out in outs:
            for detection in out:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]
                
                if confidence > self.conf_threshold:
                    # Object detected
                    center_x = int(detection[0] * width)
                    center_y = int(detection[1] * height)
                    w = int(detection[2] * width)
                    h = int(detection[3] * height)
                    
                    # Rectangle coordinates
                    x = int(center_x - w / 2)
                    y = int(center_y - h / 2)
                    
                    boxes.append([x, y, w, h])
                    confidences.append(float(confidence))
                    class_ids.append(class_id)
        
        # Apply Non-Maximum Suppression
        indexes = cv2.dnn.NMSBoxes(boxes, confidences, self.conf_threshold, self.iou_threshold)
        
        detections = []
        if len(indexes) > 0:
            for i in indexes.flatten():
                x, y, w, h = boxes[i]
                class_name = self.classes[class_ids[i]] if class_ids[i] < len(self.classes) else f"class_{class_ids[i]}"
                
                detection = {
                    "class": class_name,
                    "conf": confidences[i],
                    "bbox": [x, y, x + w, y + h],
                    "t": time.time()
                }
                detections.append(detection)
        
        return detections
    
    def process_frame(self, frame):
        """Process a single frame for detections"""
        current_time = time.time()
        
        # Skip processing if too soon (performance optimization)
        if current_time - self.last_detection_time < self.detection_interval:
            return []
        
        self.last_detection_time = current_time
        
        try:
            if self.use_ultralytics and self.model:
                return self.detect_ultralytics(frame)
            elif self.net:
                return self.detect_opencv(frame)
        except Exception as e:
            print(f"Detection error: {e}")
        
        return []
    
    def send_detection(self, detection):
        """Send detection to GCS server"""
        try:
            payload = {"detection": detection}
            response = requests.post(self.detection_endpoint, json=payload, timeout=1.0)
            
            if response.status_code == 200:
                print(f"✓ Sent: {detection['class']} ({detection['conf']:.2f})")
            else:
                print(f"✗ Send failed: {response.status_code}")
                
        except requests.RequestException as e:
            print(f"✗ Network error: {e}")
        except Exception as e:
            print(f"✗ Send error: {e}")
    
    def run_camera_detection(self, camera_index=0):
        """Run detection on camera feed"""
        cap = cv2.VideoCapture(camera_index)
        if not cap.isOpened():
            print(f"Failed to open camera {camera_index}")
            return False
        
        # Optimize camera settings
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        print(f"Starting detection on camera {camera_index}")
        print(f"GCS endpoint: {self.detection_endpoint}")
        print("Press Ctrl+C to stop")
        
        self.running = True
        frame_count = 0
        
        try:
            while self.running:
                ret, frame = cap.read()
                if not ret:
                    print("Failed to read frame")
                    break
                
                frame_count += 1
                
                # Process detections
                detections = self.process_frame(frame)
                
                # Send best detection
                if detections:
                    best_detection = max(detections, key=lambda x: x['conf'])
                    self.send_detection(best_detection)
                
                # Print status every 100 frames
                if frame_count % 100 == 0:
                    print(f"Processed {frame_count} frames, {len(detections)} detections")
                
                time.sleep(0.01)  # Small delay to prevent CPU overload
                
        except KeyboardInterrupt:
            print("\nStopping detection...")
        finally:
            self.running = False
            cap.release()
            
        return True


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Jetson YOLO Detection Service')
    parser.add_argument('--camera', type=int, default=0, help='Camera index')
    parser.add_argument('--model', default='yolov8n.pt', help='Model path')
    parser.add_argument('--gcs-url', default='http://localhost:5000', help='GCS server URL')
    parser.add_argument('--conf', type=float, default=0.5, help='Confidence threshold')
    parser.add_argument('--interval', type=float, default=0.5, help='Detection interval (seconds)')
    
    args = parser.parse_args()
    
    # Create detector
    detector = JetsonYOLODetector(gcs_url=args.gcs_url)
    detector.conf_threshold = args.conf
    detector.detection_interval = args.interval
    
    # Load model
    if not detector.load_model(args.model):
        print("Failed to load model")
        sys.exit(1)
    
    # Start detection
    if not detector.run_camera_detection(args.camera):
        print("Failed to start camera detection")
        sys.exit(1)


if __name__ == "__main__":
    main()