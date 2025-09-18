# Ground Telemetry Module Integration Guide

## Overview

The GarudraNetra system now supports comprehensive ground telemetry module integration, allowing you to fetch and display telemetry data from various sources including:

- **MAVLink compatible systems** (ArduPilot, PX4)
- **TCP/UDP telemetry streams**
- **Serial telemetry devices**
- **Custom telemetry modules**

## Quick Start

### 1. Install Dependencies

```bash
# Install core telemetry dependencies
source .venv/bin/activate
pip install -r telemetry_requirements.txt

# Optional: Install MAVLink support
pip install pymavlink>=2.4.35
```

### 2. Test the Integration

Start your GCS server:
```bash
node server.js
```

In another terminal, test with simulated telemetry:
```bash
source .venv/bin/activate
python ground_telemetry_client.py --mode simulate
```

### 3. View Telemetry

Open your web interface at `http://localhost:5000` to see:
- **Enhanced telemetry display** with organized sections
- **Real-time updates** with color-coded status indicators
- **Collapsible sections** for better organization

## Telemetry Data Structure

The system displays telemetry in organized sections:

### Flight Data
- Flight Mode, System Status
- Airspeed, Ground Speed, Heading
- Climb Rate, Throttle

### Position & GPS
- Latitude, Longitude, Altitude
- GPS Fix Type, Satellites Visible, HDOP

### Attitude
- Roll, Pitch, Yaw

### Power & Battery
- Battery Voltage, Current, Percentage
- VCC, Servo Voltage

### System
- CPU Load, Temperature
- RSSI, Link Quality

## Connection Modes

### 1. Simulated Telemetry (Testing)
```bash
python ground_telemetry_client.py --mode simulate --interval 1.0
```

### 2. MAVLink Serial Connection
```bash
python ground_telemetry_client.py --mode mavlink --port /dev/ttyUSB0 --baudrate 57600
```

### 3. TCP Telemetry Stream
```bash
python ground_telemetry_client.py --mode tcp --tcp-host 192.168.1.100 --tcp-port 14550
```

### 4. UDP Telemetry Listener
```bash
python ground_telemetry_client.py --mode udp --udp-port 14551
```

## Status Indicators

The telemetry display includes color-coded status indicators:

- 🟢 **Green**: Normal operation
- 🟡 **Yellow**: Warning condition
- 🔴 **Red**: Critical condition (with pulsing animation)
- ⚫ **Gray**: Unknown/no data

### Critical Thresholds
- **Battery Voltage**: <10.5V critical, <11.0V warning
- **Battery %**: <20% critical, <30% warning
- **CPU Load**: >85% critical, >70% warning
- **GPS Satellites**: <4 critical, <6 warning
- **RSSI**: <-90dBm critical, <-70dBm warning

## API Integration

Your existing GCS server already supports telemetry through:

```javascript
// POST /api/telemetry
{
  "telemetry": {
    "battery_voltage": 12.4,
    "lat": 40.7128,
    "lon": -74.0060,
    // ... other telemetry fields
  },
  "timestamp": 1704067200,
  "source": "ground_module"
}
```

## Custom Telemetry Sources

To integrate your own telemetry source:

1. **Create a telemetry sender**:
```python
import requests
import json

telemetry_data = {
    "battery_voltage": 12.4,
    "lat": 40.7128,
    "lon": -74.0060
    # Add your custom fields
}

response = requests.post(
    "http://localhost:5000/api/telemetry",
    json={
        "telemetry": telemetry_data,
        "timestamp": time.time(),
        "source": "custom_module"
    }
)
```

2. **Use the GroundTelemetryClient class**:
```python
from ground_telemetry_client import GroundTelemetryClient

client = GroundTelemetryClient()
client.send_telemetry(telemetry_data)
```

## Hardware Integration Examples

### ArduPilot/PX4 via Serial
```bash
# Connect to flight controller
python ground_telemetry_client.py --mode mavlink --port /dev/ttyACM0 --baudrate 115200
```

### Mission Planner TCP
```bash
# Connect to Mission Planner TCP stream
python ground_telemetry_client.py --mode tcp --tcp-host 127.0.0.1 --tcp-port 14550
```

### QGroundControl UDP
```bash
# Listen for QGroundControl UDP broadcasts
python ground_telemetry_client.py --mode udp --udp-port 14551
```

### Radio Telemetry Modules
```bash
# Connect to 3DR Radio or similar
python ground_telemetry_client.py --mode mavlink --port /dev/ttyUSB0 --baudrate 57600
```

## Troubleshooting

### Common Issues

1. **Permission denied on serial port**:
   ```bash
   sudo usermod -a -G dialout $USER
   # Then logout and login again
   ```

2. **MAVLink not found**:
   ```bash
   pip install pymavlink
   ```

3. **No telemetry data appearing**:
   - Check GCS server is running on port 5000
   - Verify telemetry source is sending data
   - Check browser console for errors

### Debug Mode

Enable debug logging:
```bash
python ground_telemetry_client.py --mode simulate --interval 0.5
# Check terminal output for detailed logs
```

## Advanced Configuration

### Multiple Telemetry Sources

You can run multiple telemetry clients simultaneously:

```bash
# Terminal 1: Main telemetry
python ground_telemetry_client.py --mode mavlink --port /dev/ttyUSB0

# Terminal 2: Backup telemetry
python ground_telemetry_client.py --mode udp --udp-port 14551
```

### Custom GCS Server URL

```bash
python ground_telemetry_client.py --gcs-url http://192.168.1.100:5000 --mode simulate
```

## Files Overview

- `ground_telemetry_client.py` - Main telemetry client with multiple protocol support
- `telemetry_requirements.txt` - Python dependencies for telemetry
- `setup_telemetry.sh` - Automated setup script
- `test_telemetry.py` - Quick test script
- `public/telemetry.js` - Enhanced web interface for telemetry display
- `telemetry.log` - Telemetry data log file (auto-created)

The telemetry system integrates seamlessly with your existing GarudraNetra setup and provides a comprehensive solution for real-time telemetry monitoring and display.