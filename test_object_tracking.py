#!/usr/bin/env python3
"""
Test Object Tracking System for GarudraNetra
Tests the complete pipeline with simulated detections and telemetry
"""

import requests
import time
import random
import json

def test_object_tracking():
    print("🧪 Testing Enhanced Object Tracking System")
    print("=" * 50)
    
    GCS_URL = "http://localhost:5000"
    
    # Test data templates
    object_classes = ["person", "car", "truck", "boat", "airplane", "bicycle", "motorcycle"]
    
    # Simulate drone flight path
    base_lat = 40.7128
    base_lon = -74.0060
    base_alt = 150
    
    print("📡 Sending simulated telemetry and detection data...")
    print("🎯 Watch the web interface at http://localhost:5000")
    print("📊 Check the Object Detection Dashboard")
    print()
    
    for i in range(10):
        # Simulate drone movement
        lat = base_lat + (random.random() - 0.5) * 0.01  # ±0.005 degrees
        lon = base_lon + (random.random() - 0.5) * 0.01
        alt = base_alt + random.randint(-20, 50)
        
        # Simulate telemetry data
        telemetry_data = {
            "telemetry": {
                "lat": lat,
                "lon": lon,
                "alt": alt,
                "heading": random.randint(0, 360),
                "airspeed": 15 + random.randint(-5, 10),
                "groundspeed": 14 + random.randint(-3, 8),
                "roll": random.randint(-10, 10),
                "pitch": random.randint(-5, 5),
                "yaw": random.randint(0, 360),
                "flight_mode": random.choice(["AUTO", "GUIDED", "LOITER"]),
                "battery_voltage": 12.0 + random.random(),
                "battery_pct": random.randint(60, 95),
                "gps_fix_type": 3,
                "satellites_visible": random.randint(10, 16),
                "rssi": random.randint(-80, -50),
                "cpu_load": random.randint(30, 70)
            },
            "timestamp": time.time()
        }
        
        # Send telemetry first
        try:
            response = requests.post(f"{GCS_URL}/api/telemetry", json=telemetry_data, timeout=2)
            if response.status_code == 200:
                print(f"✅ Telemetry {i+1}: GPS {lat:.4f}, {lon:.4f}")
            else:
                print(f"❌ Telemetry {i+1}: Failed ({response.status_code})")
        except Exception as e:
            print(f"❌ Telemetry {i+1}: Error - {e}")
            
        time.sleep(0.5)
        
        # Sometimes detect an object
        if random.random() < 0.7:  # 70% chance of detection
            object_class = random.choice(object_classes)
            confidence = 0.5 + random.random() * 0.4  # 50-90% confidence
            
            detection_data = {
                "class": object_class,
                "conf": confidence,
                "bbox": [
                    random.randint(100, 300),  # x1
                    random.randint(100, 200),  # y1
                    random.randint(400, 600),  # x2
                    random.randint(300, 500)   # y2
                ],
                "t": time.time()
            }
            
            try:
                response = requests.post(f"{GCS_URL}/api/detection", json=detection_data, timeout=2)
                if response.status_code == 200:
                    result = response.json()
                    print(f"🎯 Detection {i+1}: {object_class} ({confidence:.1%}) -> ID: {result.get('trackingId', 'unknown')[:8]}...")
                else:
                    print(f"❌ Detection {i+1}: Failed ({response.status_code})")
            except Exception as e:
                print(f"❌ Detection {i+1}: Error - {e}")
        
        time.sleep(1.5)
    
    print("\n" + "=" * 50)
    print("🧪 Test complete!")
    print("\n📊 API Endpoints to check:")
    print(f"   Recent objects: {GCS_URL}/api/objects")
    print(f"   Statistics: {GCS_URL}/api/objects/stats")
    print(f"   Export CSV: {GCS_URL}/api/objects/export?format=csv")
    print(f"   Export KML: {GCS_URL}/api/objects/export?format=kml")
    
    # Get and display stats
    try:
        response = requests.get(f"{GCS_URL}/api/objects/stats", timeout=2)
        if response.status_code == 200:
            stats = response.json()
            print("\n📈 Detection Statistics:")
            print(f"   Total objects: {stats['total']}")
            print(f"   Today: {stats['today']}")
            print(f"   With GPS: {stats['locations']}")
            print(f"   Classes: {', '.join(stats['classes'].keys())}")
        else:
            print(f"\n❌ Could not get stats: {response.status_code}")
    except Exception as e:
        print(f"\n❌ Could not get stats: {e}")

if __name__ == "__main__":
    test_object_tracking()