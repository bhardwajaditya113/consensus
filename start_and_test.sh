#!/bin/bash

# Start and Test All Services
# This script starts backend and frontend, then tests them

echo "=========================================="
echo "Consensus Platform - Start & Test"
echo "=========================================="
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check dependencies
echo "Checking dependencies..."
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python 3 not found${NC}"
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo -e "${RED}✗ Node.js not found${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Dependencies OK${NC}"
echo ""

# Create test API key
echo "Creating test API key..."
mkdir -p backend
cat > backend/api_keys_saas.json << EOF
{
  "test-api-key-12345": {
    "name": "Test API Key",
    "created": "2024-01-01",
    "limit_month": 100000,
    "usage": {}
  }
}
EOF
echo -e "${GREEN}✓ Test API key created${NC}"
echo ""

# Start Backend
echo "Starting Backend..."
cd backend
python3 app.py > ../backend.log 2>&1 &
BACKEND_PID=$!
cd ..
sleep 3

# Check if backend started
if curl -s http://localhost:8000/api/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Backend running on http://localhost:8000${NC}"
else
    echo -e "${YELLOW}⚠ Backend may still be starting...${NC}"
fi
echo ""

# Install frontend dependencies if needed
if [ ! -d "frontend/node_modules" ]; then
    echo "Installing frontend dependencies..."
    cd frontend
    npm install --silent
    cd ..
    echo -e "${GREEN}✓ Frontend dependencies installed${NC}"
fi
echo ""

# Start Frontend
echo "Starting Frontend..."
cd frontend
npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..
sleep 5

echo ""
echo "=========================================="
echo -e "${GREEN}✅ SERVICES STARTED!${NC}"
echo "=========================================="
echo ""
echo "Backend:  http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo "API Docs: http://localhost:8000/api/docs"
echo ""
echo "Test API Key: test-api-key-12345"
echo ""
echo "Logs:"
echo "  Backend:  tail -f backend.log"
echo "  Frontend: tail -f frontend.log"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Test endpoints
echo "Testing API endpoints..."
sleep 2

echo -n "Health check: "
if curl -s http://localhost:8000/api/health > /dev/null; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
fi

echo -n "Root endpoint: "
if curl -s http://localhost:8000/ > /dev/null; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
fi

echo -n "Statistics (with API key): "
if curl -s -H "X-API-Key: test-api-key-12345" http://localhost:8000/api/statistics > /dev/null; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${YELLOW}⚠ (May need API key setup)${NC}"
fi

echo ""
echo "=========================================="
echo "Services are running in the background"
echo "=========================================="
echo ""
echo "To stop services:"
echo "  kill $BACKEND_PID $FRONTEND_PID"
echo ""
echo "Or check logs:"
echo "  tail -f backend.log"
echo "  tail -f frontend.log"
echo ""

# Wait for interrupt
trap "echo ''; echo 'Stopping services...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT
wait




