# Testing and Running Services - Step by Step Guide

## Why It Was Stuck

The previous script was trying to run services in the background and wait for them, which can cause issues. Here's a simpler approach.

---

## ✅ Quick Test (Already Done)

```bash
python3 quick_test.py
```

**Result**: ✓ All checks passed!

---

## 🚀 Starting Services

### Option 1: Separate Terminals (Recommended)

**Terminal 1 - Backend:**
```bash
cd /home/bhardwajaditya113/Desktop/Consensus/backend
python3 app.py
```

**Terminal 2 - Frontend:**
```bash
cd /home/bhardwajaditya113/Desktop/Consensus/frontend
npm install  # First time only
npm run dev
```

### Option 2: Using Scripts

**Terminal 1:**
```bash
./run_backend.sh
```

**Terminal 2:**
```bash
./run_frontend.sh
```

### Option 3: Background Processes

**Start Backend:**
```bash
cd backend && python3 app.py > backend.log 2>&1 &
```

**Start Frontend:**
```bash
cd frontend && npm run dev > frontend.log 2>&1 &
```

---

## 🧪 Testing Services

### Test Backend

```bash
# Health check
curl http://localhost:8000/api/health

# Root endpoint
curl http://localhost:8000/

# Statistics (needs API key)
curl -H "X-API-Key: test-key" http://localhost:8000/api/statistics
```

### Test Frontend

1. Open browser: `http://localhost:3000`
2. Should see login page
3. Enter any API key to test

---

## 📋 Service URLs

Once running:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

---

## 🔍 Troubleshooting

### Backend Won't Start
1. Check if port 8000 is free: `lsof -i :8000`
2. Install dependencies: `pip install fastapi uvicorn`
3. Check for errors in terminal

### Frontend Won't Start
1. Install Node modules: `cd frontend && npm install`
2. Check if port 3000 is free: `lsof -i :3000`
3. Check for errors in terminal

### Services Stuck
- Kill existing processes: `pkill -f "python3 app.py"` or `pkill -f "vite"`
- Check logs for errors
- Restart services

---

## ✅ Expected Output

### Backend:
```
================================================================================
Starting Consensus API Backend...
================================================================================
Backend URL: http://localhost:8000
API Docs: http://localhost:8000/api/docs
Press Ctrl+C to stop
================================================================================
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Frontend:
```
  VITE v5.0.0  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

---

## 🎯 Next Steps

1. **Start Backend** in one terminal
2. **Start Frontend** in another terminal
3. **Open Browser** to http://localhost:3000
4. **Test the platform!**

---

**The services need to run in separate terminals or as background processes. They can't both run in the same script easily.**




