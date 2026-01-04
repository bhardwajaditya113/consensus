# API Keys Guide - Where to Find and Use Them

## 🔑 API Keys Location

### File Location:
```
/home/bhardwajaditya113/Desktop/Consensus/backend/api_keys_saas.json
```

### Current API Keys Available:

1. **demo-api-key-12345** (Recommended for testing)
   - Name: Demo API Key
   - Monthly Limit: 100,000 requests
   - Status: ✅ Active

2. **test-api-key-12345** (Alternative)
   - Name: Test API Key
   - Monthly Limit: 100,000 requests
   - Status: ✅ Active

3. **free-tier-key-2024** (Free tier)
   - Name: Free Tier Key
   - Monthly Limit: 10,000 requests
   - Status: ✅ Active

---

## 🚀 Which API Key to Use

### For Testing/Development:
**Use: `demo-api-key-12345`**

This is the recommended key for testing. It has:
- ✅ 100,000 requests/month
- ✅ Full access to all endpoints
- ✅ No restrictions

### For Frontend Login:
When you open http://localhost:3000, use:
```
demo-api-key-12345
```

---

## 📋 How to Use API Keys

### 1. In Frontend (Browser)
1. Open: http://localhost:3000
2. You'll see login page
3. Enter: `demo-api-key-12345`
4. Click "Access Platform"

### 2. In API Requests (curl/Postman)
```bash
curl -H "X-API-Key: demo-api-key-12345" http://localhost:8000/api/statistics
```

### 3. In Code
```python
import requests

headers = {
    "X-API-Key": "demo-api-key-12345"
}

response = requests.get("http://localhost:8000/api/statistics", headers=headers)
```

---

## 🔍 View All API Keys

```bash
cat /home/bhardwajaditya113/Desktop/Consensus/backend/api_keys_saas.json
```

Or in Python:
```python
import json
with open('backend/api_keys_saas.json') as f:
    keys = json.load(f)
    for key, info in keys.items():
        print(f"Key: {key}")
        print(f"  Name: {info['name']}")
        print(f"  Limit: {info['limit_month']:,} requests/month")
```

---

## ➕ Add New API Keys

Edit `backend/api_keys_saas.json`:

```json
{
  "your-new-key-here": {
    "name": "Your Key Name",
    "created": "2024-12-13",
    "limit_month": 100000,
    "usage": {}
  }
}
```

---

## 📊 Check API Key Usage

### Via API:
```bash
curl -H "X-API-Key: demo-api-key-12345" http://localhost:8000/api/usage
```

### Via Frontend:
1. Login with API key
2. Go to Admin panel
3. See usage statistics

---

## ✅ Quick Reference

**Recommended Key for Testing:**
```
demo-api-key-12345
```

**Where to Use:**
- Frontend login page
- API request headers: `X-API-Key: demo-api-key-12345`
- curl commands: `-H "X-API-Key: demo-api-key-12345"`

**File Location:**
```
backend/api_keys_saas.json
```

---

## 🎯 Summary

1. **API Keys File**: `backend/api_keys_saas.json`
2. **Use This Key**: `demo-api-key-12345`
3. **Where**: Frontend login or API headers
4. **Limit**: 100,000 requests/month

**That's it! Use `demo-api-key-12345` everywhere.**




