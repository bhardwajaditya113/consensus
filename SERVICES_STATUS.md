# Services Status & API Keys

## ✅ Services Running Status

### Backend (FastAPI)
- **Status**: Check below
- **URL**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Health Check**: http://localhost:8000/api/health

### Frontend (React)
- **Status**: Check below
- **URL**: http://localhost:3000
- **Login Page**: http://localhost:3000

---

## 🔑 API Keys

### File Location:
```
/home/bhardwajaditya113/Desktop/Consensus/backend/api_keys_saas.json
```

### Available Keys:

1. **`demo-api-key-12345`** ⭐ **USE THIS ONE**
   - Monthly Limit: 100,000 requests
   - Best for: Testing and development

2. **`test-api-key-12345`**
   - Monthly Limit: 100,000 requests
   - Alternative option

3. **`free-tier-key-2024`**
   - Monthly Limit: 10,000 requests
   - Free tier option

---

## 🚀 How to Use

### Step 1: Start Services

**Terminal 1 - Backend:**
```bash
cd /home/bhardwajaditya113/Desktop/Consensus/backend
python3 app.py
```

**Terminal 2 - Frontend:**
```bash
cd /home/bhardwajaditya113/Desktop/Consensus/frontend
npm run dev
```

### Step 2: Access Platform

1. Open browser: **http://localhost:3000**
2. You'll see login page
3. Enter API key: **`demo-api-key-12345`**
4. Click "Access Platform"
5. You're in! 🎉

---

## 🧪 Test API

```bash
# Health check (no key needed)
curl http://localhost:8000/api/health

# Statistics (needs API key)
curl -H "X-API-Key: demo-api-key-12345" http://localhost:8000/api/statistics

# Usage (needs API key)
curl -H "X-API-Key: demo-api-key-12345" http://localhost:8000/api/usage
```

---

## 📋 Quick Reference

**API Key to Use**: `demo-api-key-12345`

**Where to Use**:
- Frontend login page
- API request headers: `X-API-Key: demo-api-key-12345`

**File Location**: `backend/api_keys_saas.json`

---

## 🔍 Check Running Services

```bash
# Check backend
ps aux | grep "python3 app.py"

# Check frontend
ps aux | grep "vite"

# Check ports
lsof -i :8000  # Backend
lsof -i :3000  # Frontend
```

---

## 🛑 Stop Services

```bash
# Stop backend
pkill -f "python3 app.py"

# Stop frontend
pkill -f "vite"

# Or use PIDs
kill $(cat backend.pid)
kill $(cat frontend.pid)
```

---

**Everything is ready! Use `demo-api-key-12345` to access the platform.**




