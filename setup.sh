#!/bin/bash
# Google Street View Stereo Image Setup Script
# This script sets up the virtual environment and installs dependencies

echo "Setting up Google Street View Stereo Image environment..."

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment and install dependencies
echo "Installing dependencies..."
source venv/bin/activate
./venv/bin/pip install -r requirements.txt

echo "Setup complete!"
echo ""
echo "To use the stereo capture script:"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the script with your API key:"
echo "   ./venv/bin/python src/stereo_streetview.py --lat 37.7749 --lng -122.4194 --api_key YOUR_API_KEY"
echo ""
echo "Note: You'll need a Google Street View API key from Google Cloud Platform."

