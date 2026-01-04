# 📊 DATA COLLECTION MONITORING DASHBOARD

**Last Updated**: Auto-updating  
**Status**: 🚀 **ACTIVE COLLECTION**

---

## 📈 REAL-TIME STATISTICS

### Database Counts:
- **Total Profiles**: Check with `sqlite3 global_people.db "SELECT COUNT(*) FROM profiles;"`
- **Countries**: Check with `sqlite3 global_people.db "SELECT COUNT(DISTINCT country) FROM profiles;"`
- **Investors**: Check with `sqlite3 global_people.db "SELECT COUNT(*) FROM profiles WHERE is_investor = 1;"`
- **CEOs**: Check with `sqlite3 global_people.db "SELECT COUNT(*) FROM profiles WHERE is_ceo = 1;"`
- **Founders**: Check with `sqlite3 global_people.db "SELECT COUNT(*) FROM profiles WHERE is_founder = 1;"`

### By Country:
```bash
sqlite3 global_people.db "SELECT country, COUNT(*) as count FROM profiles WHERE country IS NOT NULL GROUP BY country ORDER BY count DESC LIMIT 10;"
```

### By Source:
```bash
sqlite3 global_people.db "SELECT data_source, COUNT(*) as count FROM profiles WHERE data_source IS NOT NULL GROUP BY data_source ORDER BY count DESC;"
```

---

## 🔄 COLLECTION PROCESS MONITORING

### Check if Collection is Running:
```bash
ps aux | grep -E "(continuous_collection|start_massive)" | grep -v grep
```

### View Collection Log:
```bash
tail -f collection.log
```

### Recent Activity:
```bash
tail -20 collection.log | grep -E "(Collected|profiles|✅|Cycle)"
```

---

## 🌐 API MONITORING

### Health Check:
```bash
curl http://localhost:8000/api/health -H "X-API-Key: demo-api-key-12345"
```

### Hybrid Stats:
```bash
curl http://localhost:8000/api/hybrid/stats -H "X-API-Key: demo-api-key-12345"
```

### Collection Status:
```bash
curl http://localhost:8000/api/collection/massive/status -H "X-API-Key: demo-api-key-12345"
```

---

## 📊 QUICK MONITORING COMMANDS

### Full Status:
```bash
./monitor_collection.sh
```

### Watch Continuously:
```bash
watch -n 5 ./monitor_collection.sh
```

### Database Count:
```bash
sqlite3 global_people.db "SELECT COUNT(*) FROM profiles;"
```

### Recent Profiles:
```bash
sqlite3 global_people.db "SELECT full_name, country, job_title, datetime(last_updated) FROM profiles ORDER BY last_updated DESC LIMIT 10;"
```

---

## 📈 GROWTH TRACKING

### Daily Growth:
```bash
sqlite3 global_people.db "SELECT date(last_updated) as date, COUNT(*) as count FROM profiles WHERE last_updated IS NOT NULL GROUP BY date ORDER BY date DESC;"
```

### Hourly Growth:
```bash
sqlite3 global_people.db "SELECT strftime('%Y-%m-%d %H:00', last_updated) as hour, COUNT(*) as count FROM profiles WHERE last_updated IS NOT NULL GROUP BY hour ORDER BY hour DESC LIMIT 10;"
```

---

## 🎯 TARGETS vs CURRENT

### Targets:
- **10 Billion Profiles** (1000 crores)
- **359 Million Companies**
- **195 Countries**

### Current Progress:
- Check with monitoring script: `./monitor_collection.sh`

---

## ✅ STATUS INDICATORS

- ✅ **Collection Running**: Process active
- ✅ **API Online**: Backend responding
- ✅ **Data Growing**: Database count increasing
- ✅ **Sources Active**: GitHub, OpenCorporates collecting

---

**Monitor Command**: `./monitor_collection.sh`  
**Watch Mode**: `watch -n 5 ./monitor_collection.sh`



