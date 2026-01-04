# 🚀 Platform Test Guide - End-to-End Testing

**Status**: ✅ **PLATFORM IS RUNNING**

---

## 🌐 Access URLs

### Frontend (Main Application)
**URL**: http://localhost:3000

**Features to Test**:
- ✅ Dashboard with real-time statistics
- ✅ Profile browser (229 profiles available)
- ✅ Company browser (6 companies available)
- ✅ Advanced search
- ✅ Admin panel for API usage

### Backend API
**URL**: http://localhost:8004

**API Documentation**: http://localhost:8004/api/docs

**Test API Key**: `demo-api-key-12345`

---

## 📊 Current Data Status

### Database Statistics
- **Total Profiles**: 229
- **Total Companies**: 6
- **Investors**: 19
- **Founders**: 28
- **CEOs**: 11
- **Countries**: United States (218 profiles)
- **Industries**: Biotechnology, Manufacturing, Renewable Energy, Software

---

## 🧪 Testing Checklist

### 1. Frontend Testing

#### ✅ Login Page
- Navigate to: http://localhost:3000
- **Test API Key**: `demo-api-key-12345`
- Should see login page with API key input

#### ✅ Dashboard
- After login, should see:
  - Real-time statistics
  - Charts showing data breakdown
  - Country/industry distributions
  - API usage metrics

#### ✅ Profiles Browser
- Navigate to Profiles section
- Should see 229 profiles
- Test search functionality
- Test filters (country, investor type)
- Click on a profile to view details

#### ✅ Companies Browser
- Navigate to Companies section
- Should see 6 companies
- Test search functionality
- Test filters (country, industry)
- Click on a company to view details

#### ✅ Advanced Search
- Navigate to Search section
- Test multi-field search
- Test filters
- Verify results display correctly

#### ✅ Admin Panel
- Navigate to Admin section
- Should see API usage statistics
- Check request limits
- View usage tracking

---

### 2. Backend API Testing

#### ✅ Health Check
```bash
curl http://localhost:8004/api/health
```

#### ✅ Statistics
```bash
curl -H "X-API-Key: demo-api-key-12345" \
  http://localhost:8004/api/statistics
```

#### ✅ Search Profiles
```bash
curl -X POST \
  -H "X-API-Key: demo-api-key-12345" \
  -H "Content-Type: application/json" \
  -d '{"query": "founder", "limit": 10}' \
  http://localhost:8004/api/profiles/search
```

#### ✅ Search Companies
```bash
curl -X POST \
  -H "X-API-Key: demo-api-key-12345" \
  -H "Content-Type: application/json" \
  -d '{"query": "software", "limit": 10}' \
  http://localhost:8004/api/companies/search
```

#### ✅ Get Profile
```bash
curl -H "X-API-Key: demo-api-key-12345" \
  http://localhost:8004/api/profiles/1
```

#### ✅ Get Company
```bash
curl -H "X-API-Key: demo-api-key-12345" \
  http://localhost:8004/api/companies/1
```

#### ✅ API Usage
```bash
curl -H "X-API-Key: demo-api-key-12345" \
  http://localhost:8004/api/usage
```

---

### 3. API Documentation

#### ✅ Swagger UI
- Navigate to: http://localhost:8004/api/docs
- Should see interactive API documentation
- Test endpoints directly from the UI
- View request/response schemas

#### ✅ ReDoc
- Navigate to: http://localhost:8004/api/redoc
- Alternative API documentation format

---

## 🔑 Available API Keys

1. **demo-api-key-12345**
   - Name: Demo API Key
   - Monthly Limit: 100,000 requests
   - Usage: 1,218 requests (Dec 24)

2. **test-api-key-12345**
   - Name: Test API Key
   - Monthly Limit: 100,000 requests
   - Usage: 213 requests (Dec 24)

3. **free-tier-key-2024**
   - Name: Free Tier Key
   - Monthly Limit: 10,000 requests
   - Usage: 0 requests

---

## 🐛 Troubleshooting

### Frontend Not Loading
1. Check if frontend is running: `ps aux | grep vite`
2. Check port 3000: `netstat -tlnp | grep 3000`
3. Restart frontend: `cd frontend && npm run dev`

### Backend Not Responding
1. Check if backend is running: `ps aux | grep "python.*app.py"`
2. Check port 8004: `netstat -tlnp | grep 8004`
3. Check backend logs: `tail -f backend/backend.log`
4. Restart backend: `cd backend && python3 app.py`

### API Errors
1. Verify API key is correct
2. Check API key in `backend/api_keys_saas.json`
3. Verify database files exist: `ls -lh backend/*.db`
4. Check CORS settings in `backend/app.py`

### Database Issues
1. Verify databases exist:
   ```bash
   ls -lh backend/global_people.db
   ls -lh backend/global_companies.db
   ```
2. Check database content:
   ```bash
   sqlite3 backend/global_people.db "SELECT COUNT(*) FROM profiles;"
   sqlite3 backend/global_companies.db "SELECT COUNT(*) FROM companies;"
   ```

---

## 📝 Test Scenarios

### Scenario 1: Complete User Journey
1. ✅ Open http://localhost:3000
2. ✅ Login with API key: `demo-api-key-12345`
3. ✅ View dashboard statistics
4. ✅ Browse profiles (229 available)
5. ✅ Search for "founder" or "investor"
6. ✅ View a profile detail page
7. ✅ Browse companies (6 available)
8. ✅ View a company detail page
9. ✅ Use advanced search
10. ✅ Check admin panel for API usage

### Scenario 2: API Testing
1. ✅ Test health endpoint
2. ✅ Get statistics
3. ✅ Search profiles
4. ✅ Search companies
5. ✅ Get individual profile
6. ✅ Get individual company
7. ✅ Check API usage
8. ✅ Test API documentation UI

### Scenario 3: Error Handling
1. ✅ Test with invalid API key
2. ✅ Test with missing API key
3. ✅ Test with invalid search query
4. ✅ Test with non-existent profile ID
5. ✅ Verify error messages are user-friendly

---

## ✅ Expected Results

### Frontend
- ✅ Fast page loads (< 2 seconds)
- ✅ Responsive design (mobile, tablet, desktop)
- ✅ Real-time data updates
- ✅ Smooth navigation
- ✅ Beautiful UI/UX

### Backend
- ✅ Fast API responses (< 100ms)
- ✅ Proper error handling
- ✅ API key authentication working
- ✅ CORS configured correctly
- ✅ Database queries optimized

---

## 🎯 Next Steps

1. **Add More Test Data**
   - Run data collection scripts
   - Add more profiles and companies
   - Test with larger datasets

2. **Performance Testing**
   - Test with 1,000+ profiles
   - Test with 100+ companies
   - Measure query performance

3. **Feature Testing**
   - Test all intelligence modules
   - Test link analysis
   - Test predictive analytics

4. **Integration Testing**
   - Test API integrations
   - Test frontend-backend communication
   - Test error scenarios

---

## 📊 Platform Status

**Backend**: ✅ Running on http://localhost:8004  
**Frontend**: ✅ Running on http://localhost:3000  
**API Docs**: ✅ Available at http://localhost:8004/api/docs  
**Database**: ✅ 229 profiles, 6 companies  
**Status**: ✅ **READY FOR TESTING**

---

**Happy Testing! 🚀**

