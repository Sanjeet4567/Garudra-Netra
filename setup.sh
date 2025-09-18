#!/bin/bash

# Quick Start Script for GarudraNetra YOLO Detection
# This script helps you get up and running quickly

set -e

echo "🚁 GarudraNetra YOLO Detection Setup"
echo "=================================="

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js first."
    exit 1
fi

# Check if Python3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python3 first."
    exit 1
fi

echo "✅ Node.js and Python3 are available"

# Install Node.js dependencies
echo "📦 Installing Node.js dependencies..."
npm install

# Install Python dependencies
echo "🐍 Installing Python dependencies..."
pip3 install -r requirements.txt

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Start the GCS server:"
echo "   npm start"
echo ""
echo "2. In another terminal, start YOLO detection:"
echo "   # For webcam:"
echo "   python3 jetson_detector.py --camera 0 --gcs-url http://localhost:5000"
echo ""
echo "   # For testing with mock data:"
echo "   python3 test_detection.py"
echo ""
echo "3. Open your browser to:"
echo "   http://localhost:5000"
echo ""
echo "📖 For detailed setup instructions, see: YOLO_SETUP.md"