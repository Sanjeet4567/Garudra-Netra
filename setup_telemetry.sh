#!/bin/bash

# Ground Telemetry Module Setup Script for GarudraNetra
# This script sets up the environment for various telemetry integrations

echo "🚁 Setting up Ground Telemetry Module Integration for GarudraNetra"
echo "================================================================"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Please run from the gcs_server directory."
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

echo "📦 Installing core telemetry dependencies..."
pip install -r telemetry_requirements.txt

echo ""
echo "🔧 Optional Telemetry Modules:"
echo "1. MAVLink Support (for ArduPilot/PX4 drones)"
echo "2. DroneKit Support (Python DroneKit API)"
echo "3. MAVProxy Support (MAVLink proxy/GCS)"

read -p "Install MAVLink support? (y/n): " install_mavlink
if [ "$install_mavlink" = "y" ] || [ "$install_mavlink" = "Y" ]; then
    echo "📡 Installing MAVLink support..."
    pip install pymavlink>=2.4.35
fi

read -p "Install DroneKit support? (y/n): " install_dronekit
if [ "$install_dronekit" = "y" ] || [ "$install_dronekit" = "Y" ]; then
    echo "🚁 Installing DroneKit support..."
    pip install dronekit>=2.9.2
fi

echo ""
echo "✅ Telemetry setup complete!"
echo ""
echo "📋 Usage Examples:"
echo "==================="
echo ""
echo "1. Test with simulated telemetry:"
echo "   python ground_telemetry_client.py --mode simulate"
echo ""
echo "2. Connect to MAVLink serial (requires hardware):"
echo "   python ground_telemetry_client.py --mode mavlink --port /dev/ttyUSB0 --baudrate 57600"
echo ""
echo "3. Connect to TCP telemetry stream:"
echo "   python ground_telemetry_client.py --mode tcp --tcp-host 192.168.1.100 --tcp-port 14550"
echo ""
echo "4. Listen for UDP telemetry broadcasts:"
echo "   python ground_telemetry_client.py --mode udp --udp-port 14551"
echo ""
echo "🌐 The telemetry data will be automatically sent to your GCS server at:"
echo "   http://localhost:5000/api/telemetry"
echo ""
echo "🎯 View telemetry in your web interface at:"
echo "   http://localhost:5000"

echo ""
echo "🔍 Testing Connection:"
echo "====================="
echo "First, make sure your GCS server is running:"
echo "   node server.js"
echo ""
echo "Then start the telemetry client in simulate mode to test:"
echo "   python ground_telemetry_client.py --mode simulate"
echo ""
echo "You should see telemetry data appearing in your web interface!"