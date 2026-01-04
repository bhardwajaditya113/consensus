#!/bin/bash
# Real-time Data Collection Monitoring Script

echo "========================================"
echo "📊 DATA COLLECTION MONITORING"
echo "========================================"
echo ""

# Database Statistics
echo "📈 DATABASE STATISTICS:"
TOTAL=$(sqlite3 global_people.db "SELECT COUNT(*) FROM profiles;" 2>/dev/null || echo "0")
COUNTRIES=$(sqlite3 global_people.db "SELECT COUNT(DISTINCT country) FROM profiles WHERE country IS NOT NULL;" 2>/dev/null || echo "0")
INVESTORS=$(sqlite3 global_people.db "SELECT COUNT(*) FROM profiles WHERE is_investor = 1;" 2>/dev/null || echo "0")
CEOS=$(sqlite3 global_people.db "SELECT COUNT(*) FROM profiles WHERE is_ceo = 1;" 2>/dev/null || echo "0")
FOUNDERS=$(sqlite3 global_people.db "SELECT COUNT(*) FROM profiles WHERE is_founder = 1;" 2>/dev/null || echo "0")

echo "  • Total Profiles: $TOTAL"
echo "  • Countries: $COUNTRIES"
echo "  • Investors: $INVESTORS"
echo "  • CEOs: $CEOS"
echo "  • Founders: $FOUNDERS"
echo ""

# By Country
echo "🌍 TOP COUNTRIES:"
sqlite3 global_people.db "SELECT country, COUNT(*) as count FROM profiles WHERE country IS NOT NULL GROUP BY country ORDER BY count DESC LIMIT 10;" 2>/dev/null | while IFS='|' read -r country count; do
    echo "  • $country: $count"
done
echo ""

# Collection Process
echo "🔄 COLLECTION PROCESS:"
if pgrep -f "continuous_collection.py" > /dev/null; then
    echo "  ✅ Continuous collection: RUNNING"
    PID=$(pgrep -f "continuous_collection.py" | head -1)
    echo "  • PID: $PID"
else
    echo "  ⚠️  Continuous collection: NOT RUNNING"
fi

if pgrep -f "start_massive_collection.py" > /dev/null; then
    echo "  ✅ Massive collection: RUNNING"
else
    echo "  ⚠️  Massive collection: NOT RUNNING"
fi
echo ""

# Recent Log Activity
echo "📝 RECENT COLLECTION ACTIVITY:"
if [ -f collection.log ]; then
    tail -10 collection.log | grep -E "(Collected|profiles|✅|Cycle|country)" | tail -5
else
    echo "  ⚠️  No collection log found"
fi
echo ""

# API Status
echo "🌐 API STATUS:"
if curl -s http://localhost:8000/api/health -H "X-API-Key: demo-api-key-12345" > /dev/null 2>&1; then
    echo "  ✅ Backend API: ONLINE"
    STATS=$(curl -s http://localhost:8000/api/hybrid/stats -H "X-API-Key: demo-api-key-12345" 2>/dev/null)
    if [ ! -z "$STATS" ]; then
        echo "  ✅ Hybrid API: RESPONDING"
    fi
else
    echo "  ⚠️  Backend API: OFFLINE"
fi
echo ""

# Recent Profiles
echo "📅 RECENTLY ADDED PROFILES:"
sqlite3 global_people.db "SELECT full_name, country, job_title FROM profiles ORDER BY last_updated DESC LIMIT 3;" 2>/dev/null | while IFS='|' read -r name country job; do
    echo "  • $name ($country) - $job"
done
echo ""

echo "========================================"
echo "💡 To watch continuously: watch -n 5 ./monitor_collection.sh"
echo "========================================"

