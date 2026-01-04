# 🚀 Automatic Profile Collection System

## Status: ✅ RUNNING

The system is now automatically collecting profiles to reach **10,000,000,000 (1000 crores)** profiles.

### Current Status

- **Collection System**: ✅ Active
- **Target**: 10,000,000,000 profiles
- **Current**: Check Dashboard for live count
- **Auto-Refresh**: ✅ Enabled (UI updates every 5-10 seconds)

### How It Works

1. **Background Collector** (`massive_collection_system.py`)
   - Continuously collects profiles from public APIs
   - Rotates through different queries and countries
   - Saves profiles automatically to database
   - Runs 24/7 in background

2. **UI Auto-Loading**
   - Dashboard refreshes every 5 seconds
   - Profiles page refreshes every 10 seconds
   - New profiles appear automatically
   - No manual refresh needed

### Viewing Profiles

1. **Dashboard** (`http://localhost:3000`)
   - Shows total profile count
   - Updates automatically every 5 seconds
   - Displays collection statistics

2. **Profiles Page** (`http://localhost:3000/profiles`)
   - Shows all profiles with details
   - Auto-loads new profiles every 10 seconds
   - Displays: Name, Job Title, Company, Country, Email, LinkedIn

3. **Collection Page** (`http://localhost:3000/collection`)
   - Monitor collection status
   - Start/stop collection
   - View collection metrics

### Collection Details

- **Sources**: GitHub, OpenCorporates, and other public APIs
- **Rate**: Varies based on API limits
- **Focus**: Investors, CEOs, Founders, Developers, etc.
- **Countries**: All 195 countries (rotating)

### Commands

**Start Collection:**
```bash
python3 massive_collection_system.py
```

**Stop Collection:**
```bash
pkill -f massive_collection
# or
kill $(cat massive_collector.pid)
```

**Check Status:**
```bash
tail -f massive_collector.log
```

**View Database:**
```bash
python3 -c "import sqlite3; conn = sqlite3.connect('global_people.db'); cursor = conn.cursor(); cursor.execute('SELECT COUNT(*) FROM profiles'); print('Total:', cursor.fetchone()[0]); conn.close()"
```

### Progress Tracking

The system will continuously collect profiles. Progress is shown in:
- Dashboard statistics
- Collection page metrics
- Database count

### Notes

- Collection runs in background
- Profiles are saved automatically
- UI updates automatically
- No manual intervention needed
- System scales to 10B profiles




