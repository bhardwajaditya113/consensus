# How to Run All Services - Fixed!

## ✅ Why It Was Stuck

The script was trying to run both services in the same process and wait for them, which causes blocking. **Both services need to run continuously**, so they must be in separate terminals or background processes.

---

## 🚀 Solution: Run in Separate Terminals

### Step 1: Start Backend (Terminal 1)

```bash
cd /home/bhardwajaditya113/Desktop/Consensus/backend
python3 app.py
```

**Expected Output:**
```
================================================================================
Starting Consensus API Backend...
================================================================================
Backend URL: http://localhost:8000
API Docs: http://localhost:8000/api/docs
Press Ctrl+C to stop
================================================================================
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**✅ Backend is running!** Keep this terminal open.

---

### Step 2: Start Frontend (Terminal 2 - NEW TERMINAL)

Open a **NEW terminal window** and run:

```bash
cd /home/bhardwajaditya113/Desktop/Consensus/frontend

# First time only - install dependencies
npm install

# Start frontend
npm run dev
```

**Expected Output:**
```
  VITE v5.0.0  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

**✅ Frontend is running!** Keep this terminal open.

---

### Step 3: Access the Platform

1. **Open Browser**: http://localhost:3000
2. **You'll see**: Beautiful login page
3. **Enter API Key**: Use `test-api-key-12345` (or any key for testing)
4. **Click**: "Access Platform"
5. **You're in!** 🎉

---

## 🧪 Test the Services

### Test Backend API

```bash
# Health check (no API key needed)
curl http://localhost:8000/api/health

# Root endpoint
curl http://localhost:8000/

# Statistics (needs API key)
curl -H "X-API-Key: test-api-key-12345" http://localhost:8000/api/statistics
```

### Test Frontend

1. Open: http://localhost:3000
2. Should see login page
3. Enter any API key
4. Should see dashboard

---

## 📋 All URLs

Once both services are running:

- **Frontend UI**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

---

## 🔧 Alternative: Background Script

If you want to run both in background:

```bash
./start_and_test.sh
```

This will:
- Start backend in background
- Start frontend in background  
- Test endpoints
- Show you status

**Then check logs:**
```bash
tail -f backend.log
tail -f frontend.log
```

---

## ✅ Verification Checklist

- [ ] Backend terminal shows "Uvicorn running"
- [ ] Frontend terminal shows "VITE ready"
- [ ] http://localhost:8000/api/health works
- [ ] http://localhost:3000 shows login page
- [ ] Can login with API key
- [ ] Dashboard loads with statistics

---

## 🎯 Quick Commands

**Start Backend:**
```bash
cd backend && python3 app.py
```

**Start Frontend:**
```bash
cd frontend && npm run dev
```

**Stop Services:**
- Press `Ctrl+C` in each terminal
- Or: `pkill -f "python3 app.py"` and `pkill -f "vite"`

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find and kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Find and kill process on port 3000
lsof -ti:3000 | xargs kill -9
```

### Backend Errors
- Check: `python3 -m pip list | grep fastapi`
- Install: `pip install fastapi uvicorn pydantic`

### Frontend Errors
- Check: `cd frontend && ls node_modules`
- Install: `cd frontend && npm install`

---

## 📊 Service Status

**Backend Status:**
- ✅ FastAPI installed
- ✅ App file exists
- ✅ Ready to run

**Frontend Status:**
- ✅ Files exist
- ✅ Need to run `npm install` (first time)
- ✅ Ready to run

---

## 🎉 Success!

Once both are running:
1. ✅ Backend serving API on port 8000
2. ✅ Frontend serving UI on port 3000
3. ✅ Can access platform in browser
4. ✅ API documentation available
5. ✅ All endpoints working

**The platform is ready to use!**

---

**Remember**: Services must run in **separate terminals** or as **background processes**. They can't both run in the same script easily because they both need to run continuously.




