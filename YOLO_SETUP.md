# GarudraNetra YOLO Detection Setup

This guide explains how to set up YOLO object detection for the GarudraNetra Ground Control Station (GCS).

## Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Jetson Nano   │    │   GCS Server    │    │   Web Browser   │
│                 │    │                 │    │                 │
│  Camera Feed    │    │  Node.js + WS   │    │  React/HTML UI  │
│  YOLO Detection │───▶│  Data Relay     │───▶│  Visualization  │
│  HTTP Client    │    │  Logging        │    │  Real-time Data │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## Quick Start

### 1. GCS Server Setup

The GCS server is already configured to receive detection data. Just start it:

```bash
# Install Node.js dependencies
npm install

# Start the GCS server
npm start
# or
node server.js
```

The server will run on `http://localhost:5000` by default.

### 2. YOLO Detection Setup

#### Option A: Full YOLO Pipeline (Recommended for development)

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run YOLO detection with webcam
python yolo_detector.py --source 0 --gcs-url http://YOUR_GCS_IP:5000 --display

# Run with video file
python yolo_detector.py --source /path/to/video.mp4 --gcs-url http://YOUR_GCS_IP:5000

# Run with IP camera (if using ROS web_video_server)
python yolo_detector.py --source http://10.2.61.2:8080/stream?topic=/camera/image_raw --gcs-url http://YOUR_GCS_IP:5000
```

#### Option B: Jetson Nano Optimized (Recommended for production)

```bash
# On Jetson Nano, use the lightweight version
python jetson_detector.py --camera 0 --gcs-url http://YOUR_GCS_IP:5000 --conf 0.5

# For maximum performance on Jetson
python jetson_detector.py --camera 0 --gcs-url http://YOUR_GCS_IP:5000 --conf 0.6 --interval 1.0
```

### 3. Access the Web Interface

Open your browser and navigate to:
```
http://YOUR_GCS_IP:5000
```

You should see:
- Live video streams (if ROS web_video_server is running)
- Real-time detection data with bounding boxes
- Telemetry information
- Live status indicators

## Configuration

### Environment Variables

Create a `.env` file in the GCS server directory:

```bash
# .env
PORT=5000
JETSON_IP=10.2.61.2
GCS_IP=0.0.0.0
```

### YOLO Model Configuration

The system supports different YOLO models:

```bash
# YOLOv8 Nano (fastest, lowest accuracy)
python jetson_detector.py --model yolov8n.pt

# YOLOv8 Small (good balance)
python jetson_detector.py --model yolov8s.pt

# YOLOv8 Medium (higher accuracy, slower)
python jetson_detector.py --model yolov8m.pt
```

### Detection Parameters

```bash
# Adjust confidence threshold (0.1 to 1.0)
python jetson_detector.py --conf 0.5

# Adjust detection interval for performance
python jetson_detector.py --interval 0.5  # Process every 500ms
```

## Jetson Nano Specific Setup

### 1. Install JetPack SDK

```bash
# This should be done during Jetson Nano setup
sudo apt update
sudo apt install nvidia-jetpack
```

### 2. Install Python Dependencies

```bash
# Install system dependencies
sudo apt install python3-pip python3-opencv

# Install YOLO dependencies
pip3 install ultralytics requests numpy

# For better performance, install PyTorch with CUDA support
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### 3. Optimize for Performance

```bash
# Increase swap space for model loading
sudo systemctl disable nvzramconfig
sudo fallocate -l 4G /mnt/4GB.swap
sudo chmod 600 /mnt/4GB.swap
sudo mkswap /mnt/4GB.swap
sudo swapon /mnt/4GB.swap

# Set maximum performance mode
sudo nvpmodel -m 0
sudo jetson_clocks
```

### 4. Run Detection Service

```bash
# Create a systemd service for automatic startup
sudo nano /etc/systemd/system/garudranetra-detection.service
```

Add this content:
```ini
[Unit]
Description=GarudraNetra YOLO Detection Service
After=network.target

[Service]
Type=simple
User=nvidia
WorkingDirectory=/home/nvidia/garudranetra
ExecStart=/usr/bin/python3 jetson_detector.py --camera 0 --gcs-url http://YOUR_GCS_IP:5000 --conf 0.5
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start the service:
```bash
sudo systemctl enable garudranetra-detection.service
sudo systemctl start garudranetra-detection.service
```

## API Endpoints

### Detection Data

Send detection data to the GCS server:

```bash
# POST /api/detection
curl -X POST http://localhost:5000/api/detection \
  -H "Content-Type: application/json" \
  -d '{
    "class": "person",
    "conf": 0.85,
    "bbox": [100, 150, 300, 400],
    "t": 1640995200
  }'
```

### Telemetry Data

Send combined telemetry and detection data:

```bash
# POST /api/telemetry
curl -X POST http://localhost:5000/api/telemetry \
  -H "Content-Type: application/json" \
  -d '{
    "detection": {
      "class": "vehicle",
      "conf": 0.75,
      "bbox": [200, 100, 500, 300]
    },
    "telemetry": {
      "battery_pct": 85,
      "cpu_temp": 45.5,
      "lat": 28.6139,
      "lon": 77.2090,
      "alt": 216.5
    }
  }'
```

### Health Check

```bash
# GET /api/health
curl http://localhost:5000/api/health
```

## Troubleshooting

### Common Issues

1. **Model Download Fails**
   ```bash
   # Manually download YOLO model
   wget https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
   ```

2. **Camera Not Found**
   ```bash
   # List available cameras
   v4l2-ctl --list-devices
   
   # Try different camera indices
   python jetson_detector.py --camera 1
   ```

3. **Network Connection Issues**
   ```bash
   # Test GCS server connectivity
   curl http://YOUR_GCS_IP:5000/api/health
   
   # Check firewall settings
   sudo ufw allow 5000
   ```

4. **Performance Issues on Jetson**
   ```bash
   # Reduce detection frequency
   python jetson_detector.py --interval 1.0
   
   # Lower confidence threshold
   python jetson_detector.py --conf 0.6
   
   # Use smaller model
   python jetson_detector.py --model yolov8n.pt
   ```

### Logs and Debugging

```bash
# Check GCS server logs
tail -f telemetry.log

# Monitor detection service
sudo journalctl -u garudranetra-detection.service -f

# Test detection script with verbose output
python jetson_detector.py --camera 0 --gcs-url http://localhost:5000 -v
```

## Performance Optimization

### For Jetson Nano

1. **Use TensorRT** (Advanced)
   ```bash
   # Export YOLO model to TensorRT format
   yolo export model=yolov8n.pt format=engine device=0
   ```

2. **Optimize OpenCV**
   ```bash
   # Build OpenCV with CUDA support
   # This requires compiling from source
   ```

3. **Memory Management**
   ```bash
   # Monitor memory usage
   watch -n 1 free -h
   
   # Increase swap if needed
   sudo fallocate -l 8G /swapfile
   sudo chmod 600 /swapfile
   sudo mkswap /swapfile
   sudo swapon /swapfile
   ```

### For Development Machine

```bash
# Use GPU acceleration if available
python yolo_detector.py --source 0 --device 0  # Use GPU 0

# Process higher resolution for better accuracy
python yolo_detector.py --source 0 --imgsz 640  # 640x640 input size
```

## Integration with ROS (Optional)

If you're using ROS for other components:

```bash
# Install ROS dependencies
sudo apt install ros-melodic-cv-bridge ros-melodic-image-transport

# Create ROS node wrapper (example)
python ros_yolo_detector.py
```

## Next Steps

1. **Custom Training**: Train YOLO on your specific objects
2. **Multi-Camera Support**: Extend to multiple camera feeds
3. **Edge Deployment**: Optimize for real-time edge computing
4. **Advanced Tracking**: Add object tracking between frames
5. **Alert System**: Implement detection-based alerts

## Support

For issues and questions:
- Check the troubleshooting section above
- Review GCS server logs: `tail -f telemetry.log`
- Test individual components separately
- Ensure network connectivity between Jetson and GCS server