# Quick Start: Real-Time Data Fetching

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install aiohttp beautifulsoup4 schedule
```

### Step 2: Configure API Keys

Edit `api_keys.json` (create if doesn't exist):

```json
{
  "keys": {
    "linkedin": ["your_key_here"],
    "crunchbase": ["your_key_here"],
    "github": ["your_token_here"]
  }
}
```

### Step 3: Run Real-Time Fetcher

```python
import asyncio
from realtime_data_fetcher import RealTimeDataFetcher
from people_profile_framework import PeopleDatabase

async def main():
    db = PeopleDatabase("global_people.db")
    
    async with RealTimeDataFetcher(db) as fetcher:
        # Fetch investors
        investors = await fetcher.fetch_investors_real_time("United States", limit=100)
        print(f"✓ Fetched {len(investors)} investors")
        
        # Get stats
        stats = fetcher.get_stats()
        print(f"Profiles/second: {stats['profiles_per_second']:.2f}")

asyncio.run(main())
```

## 📊 Example Output

```
================================================================================
Real-Time Investor Fetch: United States
================================================================================
  Collecting from OpenCorporates: United States...
  Collecting from Crunchbase: investor...
  Collecting from LinkedIn: investor OR venture capital...

✓ Fetched 150 profiles, saved 150

FETCHING STATISTICS
================================================================================
Profiles Fetched: 150
API Calls: 3
Errors: 0
Elapsed Time: 2.45 seconds
Profiles/Second: 61.22

By Source:
  opencorporates: 50
  crunchbase: 50
  linkedin: 50
```

## 🎯 Common Use Cases

### Fetch Investors
```python
investors = await fetcher.fetch_investors_real_time("India", limit=1000)
```

### Fetch from Multiple Sources
```python
profiles = await fetcher.fetch_from_multiple_sources(
    "CEO",
    sources=['linkedin', 'crunchbase', 'github']
)
```

### Web Scraping
```python
from web_scraper_realtime import RealTimeWebScraper

async with RealTimeWebScraper() as scraper:
    scholars = await scraper.scrape_google_scholar("AI researcher", limit=100)
```

## 📚 Full Documentation

See `REALTIME_DATA_FETCHING_GUIDE.md` for complete guide.




