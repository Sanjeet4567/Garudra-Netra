#!/usr/bin/env python3
"""
Quick test script to verify ground telemetry integration
This will send sample telemetry data to your GCS server
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ground_telemetry_client import GroundTelemetryClient
import time

def test_telemetry_integration():
    print("🚁 Testing Ground Telemetry Integration")
    print("=====================================")
    
    # Create telemetry client
    client = GroundTelemetryClient()
    
    print("📡 Sending test telemetry data...")
    
    # Send a few test telemetry packets
    test_data = [
        {
            'timestamp': time.time(),
            'flight_mode': 'GUIDED',
            'system_status': 4,  # MAV_STATE_ACTIVE
            'battery_voltage': 12.4,
            'battery_current': 18.5,
            'battery_pct': 85,
            'lat': 40.7128,
            'lon': -74.0060,
            'alt': 150,
            'gps_fix_type': 3,
            'satellites_visible': 14,
            'roll': 5.2,
            'pitch': -2.1,
            'yaw': 45.7,
            'airspeed': 12.3,
            'groundspeed': 11.8,
            'heading': 47,
            'climb_rate': 2.1,
            'cpu_load': 45,
            'rssi': -65,
            'link_quality': 92
        },
        {
            'timestamp': time.time(),
            'flight_mode': 'AUTO',
            'system_status': 4,
            'battery_voltage': 12.2,
            'battery_current': 22.1,
            'battery_pct': 80,
            'lat': 40.7129,
            'lon': -74.0061,
            'alt': 155,
            'gps_fix_type': 3,
            'satellites_visible': 13,
            'roll': 3.8,
            'pitch': -1.5,
            'yaw': 48.2,
            'airspeed': 14.7,
            'groundspeed': 14.2,
            'heading': 50,
            'climb_rate': 1.8,
            'cpu_load': 52,
            'rssi': -68,
            'link_quality': 88
        }
    ]
    
    for i, data in enumerate(test_data, 1):
        success = client.send_telemetry(data)
        if success:
            print(f"✅ Test packet {i} sent successfully")
        else:
            print(f"❌ Failed to send test packet {i}")
        time.sleep(1)
    
    print("\n🎯 Test complete!")
    print("Check your web interface at http://localhost:5000")
    print("You should see the telemetry data displayed in the enhanced telemetry section.")

if __name__ == "__main__":
    test_telemetry_integration()