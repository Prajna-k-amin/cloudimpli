#!/bin/bash
# FBME Simulation Workflow System - Linux/Mac Startup Script

echo "========================================"
echo "FBME Simulation Workflow System"
echo "========================================"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Check if dependencies are installed
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install dependencies"
        exit 1
    fi
fi

# Start the system
echo "Starting FBME Web UI..."
echo ""
echo "Server will be available at: http://127.0.0.1:5000"
echo "Press Ctrl+C to stop the server"
echo ""
python3 run.py

