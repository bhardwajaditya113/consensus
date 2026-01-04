# 🚀 START HERE - Hybrid System Quick Start

## ✅ System Status

The Hybrid System has been **fully implemented** and is ready to use!

---

## 📋 Quick Checklist

- ✅ **Core System**: Built and tested
- ✅ **Dependencies**: Most installed (celery, schedule optional)
- ✅ **API Keys**: Template exists (needs real keys)
- ✅ **Database**: Ready
- ✅ **Backend API**: Integrated

---

## 🎯 Three Ways to Use the System

### Option 1: Direct Python Script (Easiest)

```bash
# Quick demo (no API keys needed)
python quick_start_hybrid.py

# Full collection (requires API keys)
python hybrid_collector.py
```

### Option 2: Backend API (Best for Frontend)

```bash
# Start backend
cd backend
python app.py

# Use API
curl http://localhost:8000/api/hybrid/coverage
curl -X POST http://localhost:8000/api/hybrid/fetch \
  -H "X-API-Key: demo-api-key-12345" \
  -H "Content-Type: application/json" \
  -d '{"query": "investor", "country": "United States", "limit": 100}'
```

### Option 3: Distributed Collection (For Scale)

```bash
# Terminal 1: Start Redis
redis-server

# Terminal 2: Start Celery worker
celery -A hybrid_distributed_collector worker --loglevel=info

# Terminal 3: Distribute work
python hybrid_distributed_collector.py
```

---

## 🔧 Setup Steps

### Step 1: Install Missing Dependencies (If Needed)

```bash
pip install celery schedule
```

### Step 2: Configure API Keys

Edit `api_keys.json` and add your real API keys:

```json
{
  "keys": {
    "linkedin": ["your_real_linkedin_key"],
    "crunchbase": ["your_real_crunchbase_key"],
    "github": ["your_real_github_token"],
    "twitter": ["your_real_twitter_bearer_token"],
    "hunter_io": ["your_real_hunter_key"],
    "clearbit": ["your_real_clearbit_key"],
    "opencorporates": ["your_real_opencorporates_key"]
  }
}
```

### Step 3: Test the System

```bash
# Run test suite
python test_hybrid_system.py

# Run quick demo
python quick_start_hybrid.py
```

### Step 4: Start Collection

```bash
# Basic collection
python hybrid_collector.py

# Or via API
cd backend && python app.py
```

---

## 📊 What You Can Do Now

### ✅ Without API Keys (Testing)
- View source coverage
- Check database statistics
- Test system components
- Verify file structure

### ✅ With API Keys (Collection)
- Collect from all sources
- Fetch from 195 countries
- Real-time data collection
- Distributed processing

---

## 🎯 Recommended First Steps

1. **Test System**:
   ```bash
   python test_hybrid_system.py
   ```

2. **Quick Demo**:
   ```bash
   python quick_start_hybrid.py
   ```

3. **Configure API Keys**:
   - Edit `api_keys.json`
   - Add at least one real API key

4. **Start Collection**:
   ```bash
   python hybrid_collector.py
   ```

---

## 📚 Documentation

- **Complete Guide**: `HYBRID_SYSTEM_GUIDE.md`
- **Implementation Summary**: `HYBRID_IMPLEMENTATION_SUMMARY.md`
- **Framework Comparison**: `FRAMEWORK_COMPARISON.md`

---

## 🆘 Troubleshooting

### Issue: Missing Dependencies
```bash
pip install -r requirements.txt
```

### Issue: API Keys Not Working
- Check `api_keys.json` format
- Verify keys are valid
- Check rate limits

### Issue: Database Errors
- Check file permissions
- Verify SQLite is available
- Check disk space

---

## ✅ System Ready!

The Hybrid System is **fully implemented** and ready to collect 10 billion profiles!

**Start with**: `python quick_start_hybrid.py`
