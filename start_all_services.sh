#!/bin/bash

# Start All Services - Backend + Frontend
# Complete setup for Consensus Platform

echo "========================================"
echo "CONSENSUS PLATFORM - STARTING SERVICES"
echo "========================================"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if backend is already running
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null ; then
    echo -e "${YELLOW}⚠️  Backend already running on port 8000${NC}"
    echo "   Stopping existing backend..."
    pkill -f "python.*app.py" 2>/dev/null
    sleep 2
fi

# Check if frontend is already running
if lsof -Pi :3000 -sTCP:LISTEN -t >/dev/null ; then
    echo -e "${YELLOW}⚠️  Frontend already running on port 3000${NC}"
    echo "   Stopping existing frontend..."
    pkill -f "vite" 2>/dev/null
    sleep 2
fi

# Start Backend
echo ""
echo -e "${GREEN}🚀 Starting Backend...${NC}"
cd "$(dirname "$0")/backend"
python3 app.py > ../backend.log 2>&1 &
BACKEND_PID=$!
echo "   Backend PID: $BACKEND_PID"
echo "   Logs: backend.log"

# Wait for backend to start
echo "   Waiting for backend to start..."
sleep 5

# Check if backend started
if curl -s http://localhost:8000/api/health > /dev/null 2>&1; then
    echo -e "   ${GREEN}✅ Backend is running${NC}"
    echo "   URL: http://localhost:8000"
    echo "   API Docs: http://localhost:8000/api/docs"
else
    echo -e "   ${RED}❌ Backend failed to start${NC}"
    echo "   Check backend.log for errors"
    exit 1
fi

# Start Frontend
echo ""
echo -e "${GREEN}🚀 Starting Frontend...${NC}"
cd "$(dirname "$0")"
cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "   Installing dependencies..."
    npm install > ../frontend_install.log 2>&1
fi

npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!
echo "   Frontend PID: $FRONTEND_PID"
echo "   Logs: frontend.log"

# Wait for frontend to start
echo "   Waiting for frontend to start..."
sleep 8

# Check if frontend started
if curl -s http://localhost:3000 > /dev/null 2>&1; then
    echo -e "   ${GREEN}✅ Frontend is running${NC}"
    echo "   URL: http://localhost:3000"
else
    echo -e "   ${YELLOW}⚠️  Frontend may still be starting...${NC}"
    echo "   Check frontend.log for status"
fi

# Summary
echo ""
echo "========================================"
echo "✅ SERVICES STARTED"
echo "========================================"
echo ""
echo "Backend:"
echo "  • URL: http://localhost:8000"
echo "  • API Docs: http://localhost:8000/api/docs"
echo "  • PID: $BACKEND_PID"
echo ""
echo "Frontend:"
echo "  • URL: http://localhost:3000"
echo "  • PID: $FRONTEND_PID"
echo ""
echo "API Key:"
echo "  • Use: demo-api-key-12345"
echo ""
echo "Collection Control:"
echo "  • http://localhost:3000/collection"
echo ""
echo "To stop services:"
echo "  pkill -f 'python.*app.py'"
echo "  pkill -f 'vite'"
echo ""
echo "========================================"
echo ""
echo "🎉 All services are running!"
echo "   Open http://localhost:3000 to start collecting data"
echo ""

