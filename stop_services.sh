#!/bin/bash

# Stop All Services

echo "Stopping all services..."

# Stop Backend
if [ -f backend.pid ]; then
    BACKEND_PID=$(cat backend.pid)
    if ps -p $BACKEND_PID > /dev/null 2>&1; then
        kill $BACKEND_PID 2>/dev/null
        echo "✅ Stopped backend (PID: $BACKEND_PID)"
    fi
    rm -f backend.pid
fi

# Stop Frontend
if [ -f frontend.pid ]; then
    FRONTEND_PID=$(cat frontend.pid)
    if ps -p $FRONTEND_PID > /dev/null 2>&1; then
        kill $FRONTEND_PID 2>/dev/null
        echo "✅ Stopped frontend (PID: $FRONTEND_PID)"
    fi
    rm -f frontend.pid
fi

# Kill any remaining processes
pkill -f "python.*app.py" 2>/dev/null
pkill -f "vite" 2>/dev/null

echo "✅ All services stopped"




