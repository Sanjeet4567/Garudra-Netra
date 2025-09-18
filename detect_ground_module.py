#!/usr/bin/env python3
"""
Ground Module Detection Script
Automatically detects and tests connection to ground telemetry modules
"""

import serial
import time
import sys
import os
from serial.tools import list_ports

def detect_ground_module():
    print("🔍 Detecting Ground Telemetry Module")
    print("===================================")
    
    # List all available serial ports
    ports = list_ports.comports()
    print(f"Found {len(ports)} serial devices:")
    
    for port in ports:
        print(f"  📍 {port.device}")
        print(f"     Description: {port.description}")
        print(f"     Hardware ID: {port.hwid}")
        print()
    
    # Check if /dev/ttyUSB0 exists (detected from previous scan)
    target_port = "/dev/ttyUSB0"
    if not os.path.exists(target_port):
        print(f"❌ {target_port} not found!")
        return None
    
    print(f"🎯 Testing {target_port}")
    print("=" * 40)
    
    # Common baud rates for telemetry modules
    baud_rates = [9600, 19200, 38400, 57600, 115200, 230400, 460800, 921600]
    
    for baud_rate in baud_rates:
        print(f"Testing {baud_rate} baud... ", end="", flush=True)
        
        try:
            # Try to open the serial port
            ser = serial.Serial(
                port=target_port,
                baudrate=baud_rate,
                bytesize=serial.EIGHTBITS,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                timeout=2.0
            )
            
            # Clear any existing data
            ser.reset_input_buffer()
            ser.reset_output_buffer()
            
            # Wait a moment and try to read data
            time.sleep(1)
            
            if ser.in_waiting > 0:
                data = ser.read(ser.in_waiting)
                print(f"✅ DATA FOUND! ({len(data)} bytes)")
                
                # Analyze the data
                analyze_data(data, baud_rate)
                ser.close()
                return target_port, baud_rate
            else:
                print("⚪ No data")
            
            ser.close()
            
        except Exception as e:
            print(f"❌ Error: {str(e)[:30]}...")
    
    print("\n🤔 No data detected on any baud rate.")
    print("This could mean:")
    print("1. The module is not sending data automatically")
    print("2. The module requires initialization commands")
    print("3. Different connection parameters needed")
    
    return target_port, 57600  # Default MAVLink baud rate

def analyze_data(data, baud_rate):
    """Analyze received data to determine protocol type"""
    print(f"\n📊 Data Analysis at {baud_rate} baud:")
    print(f"   Length: {len(data)} bytes")
    
    # Check for MAVLink signature
    if b'\xfe' in data or b'\xfd' in data:
        print("   🚁 Detected: MAVLink protocol")
        print("   💡 Recommended mode: mavlink")
        return "mavlink"
    
    # Check for ASCII/JSON data
    try:
        text_data = data.decode('utf-8', errors='ignore')
        if any(char in text_data for char in ['{', '}', '"', ':']):
            print("   📝 Detected: JSON/Text data")
            print("   💡 Recommended mode: Custom parsing needed")
            return "json"
        elif text_data.isprintable():
            print("   📝 Detected: ASCII text data")
            print("   💡 Recommended mode: Custom parsing needed")
            return "ascii"
    except:
        pass
    
    # Check for binary data patterns
    print("   🔢 Detected: Binary data")
    print("   💡 May require custom protocol parsing")
    
    # Show first few bytes
    hex_data = ' '.join([f'{b:02x}' for b in data[:20]])
    print(f"   Raw data: {hex_data}{'...' if len(data) > 20 else ''}")
    
    return "binary"

def test_permissions():
    """Test if user has permission to access serial ports"""
    import os
    import grp
    
    try:
        # Check if user is in dialout group
        groups = [g.gr_name for g in grp.getgrall() if os.getenv('USER') in g.gr_mem]
        user_groups = os.getgroups()
        dialout_gid = grp.getgrnam('dialout').gr_gid
        
        if dialout_gid in user_groups or 'dialout' in groups:
            print("✅ User has dialout group permissions")
            return True
        else:
            print("❌ User missing dialout group permissions")
            print("💡 Run: sudo usermod -a -G dialout $USER")
            print("   Then logout and login again")
            return False
    except Exception as e:
        print(f"⚠️  Could not check permissions: {e}")
        return True

def main():
    # Test permissions first
    test_permissions()
    print()
    
    # Detect the module
    result = detect_ground_module()
    
    if result:
        port, baud_rate = result
        print(f"\n🎯 RECOMMENDED CONNECTION:")
        print(f"Port: {port}")
        print(f"Baud Rate: {baud_rate}")
        print()
        print("🚀 Try these commands:")
        print(f"# For MAVLink telemetry:")
        print(f"python ground_telemetry_client.py --mode mavlink --port {port} --baudrate {baud_rate}")
        print()
        print(f"# For testing/simulation:")
        print("python ground_telemetry_client.py --mode simulate")
        print()
        print("📝 Start your GCS server first:")
        print("node server.js")
        
    print("\n" + "="*50)
    print("Detection complete!")

if __name__ == "__main__":
    main()