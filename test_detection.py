#!/usr/bin/env python3
"""
Test script for YOLO detection pipeline
Sends mock detection data to test the GCS interface
"""

import requests
import time
import random
import json

def test_detection_api(gcs_url="http://localhost:5000"):
    """Test the detection API with mock data"""
    
    # Sample object classes that YOLO can detect
    classes = [
        "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train", 
        "truck", "boat", "traffic light", "stop sign", "bird", "cat", "dog", 
        "horse", "sheep", "cow", "elephant", "bear", "zebra", "giraffe"
    ]
    
    detection_endpoint = f"{gcs_url}/api/detection"
    telemetry_endpoint = f"{gcs_url}/api/telemetry"
    
    print(f"Testing GCS detection API at: {gcs_url}")
    print("Press Ctrl+C to stop")
    
    try:
        # Test health endpoint first
        health_response = requests.get(f"{gcs_url}/api/health", timeout=5)
        if health_response.status_code == 200:
            print("✓ GCS server is healthy")
        else:
            print("✗ GCS server health check failed")
            return
            
    except requests.RequestException as e:
        print(f"✗ Cannot connect to GCS server: {e}")
        return
    
    detection_count = 0
    
    try:
        while True:
            # Generate mock detection data
            class_name = random.choice(classes)
            confidence = random.uniform(0.3, 0.95)
            
            # Random bounding box (assuming 640x480 image)
            x1 = random.randint(0, 400)
            y1 = random.randint(0, 300)
            x2 = x1 + random.randint(50, 200)
            y2 = y1 + random.randint(50, 150)
            
            detection_data = {
                "class": class_name,
                "conf": confidence,
                "bbox": [x1, y1, x2, y2],
                "t": time.time()
            }
            
            # Send detection
            try:
                response = requests.post(detection_endpoint, json=detection_data, timeout=2)
                if response.status_code == 200:
                    detection_count += 1
                    print(f"✓ Sent detection #{detection_count}: {class_name} ({confidence:.2f})")
                else:
                    print(f"✗ Failed to send detection: {response.status_code}")
                    
            except requests.RequestException as e:
                print(f"✗ Network error: {e}")
            
            # Also send some mock telemetry occasionally
            if random.random() < 0.3:  # 30% chance
                telemetry_data = {
                    "telemetry": {
                        "battery_pct": random.uniform(20, 100),
                        "cpu_temp": random.uniform(35, 70),
                        "lat": 28.6139 + random.uniform(-0.01, 0.01),
                        "lon": 77.2090 + random.uniform(-0.01, 0.01),
                        "alt": 216.5 + random.uniform(-10, 10),
                        "t": time.time()
                    }
                }
                
                try:
                    requests.post(telemetry_endpoint, json=telemetry_data, timeout=2)
                    print("  ↳ Sent telemetry data")
                except:
                    pass
            
            # Wait before next detection
            time.sleep(random.uniform(1, 3))
            
    except KeyboardInterrupt:
        print(f"\nTest completed. Sent {detection_count} detections.")


def test_combined_data(gcs_url="http://localhost:5000"):
    """Test sending combined detection and telemetry data"""
    
    endpoint = f"{gcs_url}/api/telemetry"
    
    combined_data = {
        "detection": {
            "class": "person",
            "conf": 0.87,
            "bbox": [150, 200, 350, 450],
            "t": time.time()
        },
        "telemetry": {
            "battery_pct": 75.5,
            "cpu_temp": 42.3,
            "lat": 28.6139,
            "lon": 77.2090,
            "alt": 216.5,
            "t": time.time()
        }
    }
    
    try:
        response = requests.post(endpoint, json=combined_data, timeout=5)
        if response.status_code == 200:
            print("✓ Successfully sent combined data")
            print(f"  Response: {response.json()}")
        else:
            print(f"✗ Failed to send combined data: {response.status_code}")
            
    except requests.RequestException as e:
        print(f"✗ Error sending combined data: {e}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Test YOLO detection pipeline')
    parser.add_argument('--gcs-url', default='http://localhost:5000', help='GCS server URL')
    parser.add_argument('--mode', choices=['detection', 'combined', 'continuous'], 
                       default='continuous', help='Test mode')
    
    args = parser.parse_args()
    
    if args.mode == 'detection':
        # Single detection test
        detection_data = {
            "class": "car",
            "conf": 0.92,
            "bbox": [100, 150, 300, 250],
            "t": time.time()
        }
        response = requests.post(f"{args.gcs_url}/api/detection", json=detection_data)
        print(f"Detection test result: {response.status_code}")
        
    elif args.mode == 'combined':
        test_combined_data(args.gcs_url)
        
    else:  # continuous
        test_detection_api(args.gcs_url)