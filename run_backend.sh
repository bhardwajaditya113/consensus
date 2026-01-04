#!/bin/bash
# Start Backend Server

cd "$(dirname "$0")/backend"
echo "Starting Backend API Server..."
echo "URL: http://localhost:8000"
echo "API Docs: http://localhost:8000/api/docs"
echo ""
python3 app.py




