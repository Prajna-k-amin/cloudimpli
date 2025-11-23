#!/bin/bash
# Simple shell script to start the FBME UI on Linux/Mac

echo "============================================================"
echo "FBME Web UI Launcher"
echo "============================================================"
echo ""

cd "$(dirname "$0")"
python ui/app.py


