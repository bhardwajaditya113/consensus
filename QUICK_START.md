# Quick Start Guide - Run All Services

## Why It Was Stuck

The previous approach tried to run both services in the same process and wait for them, which causes blocking. **Services need to run separately.**

---

## ✅ Solution: Run in Separate Terminals

### Method 1: Two Terminal Windows (Easiest)

**Terminal 1 - Backend:**
```bash
cd /home/bhardwajaditya113/Desktop/Consensus/backend
python3 app.py
```

You should see:
```
================================================================================
Starting Consensus API Backend...
================================================================================
Backend URL: http://localhost:8000
API Docs: http://localhost:8000/api/docs
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Terminal 2 - Frontend:**
```bash
cd /home/bhardwajaditya113/Desktop/Consensus/frontend
npm install  # First time only
npm run dev
```

You should see:
```
  VITE v5.0.0  ready in 500 ms
  ➜  Local:   http://localhost:3000/
```

**Then open browser:** http://localhost:3000

---

### Method 2: Background Script

```bash
./start_and_test.sh
```

This will:
- Start backend in background
- Start frontend in background
- Test endpoints
- Show you the URLs

---

### Method 3: Individual Scripts

**Terminal 1:**
```bash
./run_backend.sh
```

**Terminal 2:**
```bash
./run_frontend.sh
```

---

## 🧪 Quick Test

Once both are running, test:

```bash
# Test backend health
curl http://localhost:8000/api/health

# Test with API key
curl -H "X-API-Key: test-api-key-12345" http://localhost:8000/api/statistics
```

---

## 📋 Access Points

- **Frontend UI**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

---

## 🔧 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Kill process on port 3000
lsof -ti:3000 | xargs kill -9
```

### Dependencies Missing
```bash
# Backend
pip install fastapi uvicorn pydantic

# Frontend
cd frontend && npm install
```

### Check Logs
```bash
# Backend logs
tail -f backend.log

# Frontend logs  
tail -f frontend.log
```

---

## ✅ Expected Behavior

1. **Backend starts** → Shows "Uvicorn running"
2. **Frontend starts** → Shows "VITE ready"
3. **Open browser** → See login page
4. **Enter API key** → Access dashboard

---

**The key is: Run backend and frontend in SEPARATE terminals!**




