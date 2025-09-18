#!/usr/bin/env python3
"""
Debug script to test telemetry and detection correlation
"""

import requests
import time
import json

def test_correlation():
    print("🔍 Debugging Telemetry and Detection Correlation")
    print("=" * 50)
    
    base_url = "http://localhost:5000"
    
    # Step 1: Clear any existing data and send fresh telemetry
    print("1. Sending fresh telemetry data...")
    telemetry_data = {
        "telemetry": {
            "lat": 40.7589,
            "lon": -73.9851,
            "alt": 180,
            "heading": 90,
            "airspeed": 18.5,
            "flight_mode": "GUIDED",
            "battery_pct": 95,
            "cpu_temp": 42,
            "gps_fix_type": 3,
            "satellites_visible": 14,
            "rssi": -65
        },
        "timestamp": time.time()
    }
    
    response = requests.post(f"{base_url}/api/telemetry", json=telemetry_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   Response: {response.json()}")
    else:
        print(f"   Error: {response.text}")
        return False
    
    # Step 2: Wait a moment then send detection
    print("\n2. Waiting 1 second...")
    time.sleep(1)
    
    print("3. Sending detection data...")
    detection_data = {
        "class": "debug_vehicle",
        "conf": 0.91,
        "bbox": [150, 100, 350, 300]
    }
    
    response = requests.post(f"{base_url}/api/detection", json=detection_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Tracking ID: {result.get('trackingId', 'None')}")
    else:
        print(f"   Error: {response.text}")
        return False
    
    # Step 3: Check the stored object
    print("\n4. Checking stored detection...")
    response = requests.get(f"{base_url}/api/objects?limit=1")
    if response.status_code == 200:
        data = response.json()
        if data['detections']:
            obj = data['detections'][0]
            print(f"   Object class: {obj['object']['class']}")
            print(f"   Confidence: {obj['object']['confidence']}")
            print(f"   Latitude: {obj['location']['latitude']}")
            print(f"   Longitude: {obj['location']['longitude']}")
            print(f"   Altitude: {obj['location']['altitude']}")
            print(f"   Flight mode: {obj['flight']['flight_mode']}")
            print(f"   Battery: {obj['system']['battery_pct']}%")
            print(f"   Telemetry age: {obj['system']['telemetry_age']}ms")
            
            if obj['location']['latitude'] and obj['location']['longitude']:
                print("   ✅ GPS correlation working!")
                return True
            else:
                print("   ❌ No GPS data in detection")
                return False
        else:
            print("   ❌ No detections found")
            return False
    else:
        print(f"   ❌ Error getting objects: {response.status_code}")
        return False

def test_api_endpoints():
    print("\n📊 Testing API Endpoints")
    print("=" * 30)
    
    base_url = "http://localhost:5000"
    
    endpoints = [
        "/api/health",
        "/api/objects/stats",
        "/api/objects?limit=5"
    ]
    
    for endpoint in endpoints:
        try:
            response = requests.get(f"{base_url}{endpoint}")
            print(f"{endpoint}: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                if 'total' in data:
                    print(f"   Total objects: {data['total']}")
                elif 'status' in data:
                    print(f"   Server status: {data['status']}")
        except Exception as e:
            print(f"{endpoint}: Error - {e}")

if __name__ == "__main__":
    print("🧪 GarudraNetra Debug Test")
    print("Make sure your server is running: node server.js")
    print()
    
    # Test API endpoints first
    test_api_endpoints()
    
    print()
    
    # Test correlation
    success = test_correlation()
    
    print("\n" + "=" * 50)
    if success:
        print("✅ System working correctly!")
        print("🌐 Check your web interface at http://localhost:5000")
        print("📊 Object Detection Dashboard should show GPS coordinates")
    else:
        print("❌ System has issues that need fixing")
        print("🔧 Check server logs for errors")
    
    print("\n💡 Troubleshooting tips:")
    print("   - Restart the server: Ctrl+C and run 'node server.js'")
    print("   - Check browser console for JavaScript errors")
    print("   - Verify telemetry is sent before detections")