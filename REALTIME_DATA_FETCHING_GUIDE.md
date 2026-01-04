# Real-Time Data Fetching Guide - 10 Billion Profiles

## Overview

This guide explains how to fetch **real-time data** for 10 billion (1000 crores) people profiles from multiple sources including visible web, deep web, and public databases.

## System Architecture

### Components

1. **Real-Time Data Fetcher** (`realtime_data_fetcher.py`)
   - Async/await for concurrent API calls
   - Multiple source integration
   - Rate limiting and error handling

2. **Web Scraper** (`web_scraper_realtime.py`)
   - Legal and ethical web scraping
   - Public data sources
   - Rate-limited requests

3. **Scheduler** (`realtime_scheduler.py`)
   - Continuous data collection
   - Scheduled updates
   - Background tasks

4. **Backend API** (`backend/realtime_api.py`)
   - REST endpoints for real-time fetching
   - Streaming support (Server-Sent Events)
   - Status monitoring

---

## Quick Start

### 1. Install Dependencies

```bash
pip install aiohttp beautifulsoup4 schedule
```

### 2. Configure API Keys

Edit `api_keys.json` and add your API keys:

```json
{
  "keys": {
    "linkedin": ["your_linkedin_key_1", "your_linkedin_key_2"],
    "crunchbase": ["your_crunchbase_key"],
    "github": ["your_github_token"],
    "twitter": ["your_twitter_bearer_token"],
    "hunter_io": ["your_hunter_key"],
    "clearbit": ["your_clearbit_key"],
    "opencorporates": ["your_opencorporates_key"]
  }
}
```

### 3. Basic Usage

#### Fetch Investors in Real-Time

```python
import asyncio
from realtime_data_fetcher import RealTimeDataFetcher
from people_profile_framework import PeopleDatabase

async def main():
    db = PeopleDatabase("global_people.db")
    
    async with RealTimeDataFetcher(db) as fetcher:
        # Fetch investors from United States
        investors = await fetcher.fetch_investors_real_time("United States", limit=1000)
        print(f"Fetched {len(investors)} investors")
        
        # Get statistics
        stats = fetcher.get_stats()
        print(f"Profiles/second: {stats['profiles_per_second']:.2f}")

asyncio.run(main())
```

#### Fetch from Multiple Sources Concurrently

```python
async def fetch_multiple_sources():
    async with RealTimeDataFetcher() as fetcher:
        # Fetch from LinkedIn, Crunchbase, GitHub, Twitter simultaneously
        profiles = await fetcher.fetch_from_multiple_sources(
            "CEO",
            sources=['linkedin', 'crunchbase', 'github', 'twitter']
        )
        print(f"Total profiles: {len(profiles)}")

asyncio.run(fetch_multiple_sources())
```

#### Web Scraping (Public Data)

```python
from web_scraper_realtime import RealTimeWebScraper

async def scrape_public_data():
    async with RealTimeWebScraper() as scraper:
        # Scrape Google Scholar
        scholars = await scraper.scrape_google_scholar("machine learning", limit=100)
        print(f"Found {len(scholars)} academic profiles")
        
        # Scrape ResearchGate
        researchers = await scraper.scrape_researchgate("AI researcher", limit=100)
        print(f"Found {len(researchers)} researchers")

asyncio.run(scrape_public_data())
```

---

## Data Sources

### API-Based Sources (Real-Time)

| Source | Coverage | Rate Limit | API Required |
|--------|----------|------------|--------------|
| **LinkedIn** | 900M+ professionals | 10/sec | Yes |
| **Crunchbase** | 1.2M+ executives, 350K+ investors | 5/sec | Yes |
| **GitHub** | 100M+ developers | 10/sec | Optional |
| **Twitter/X** | 450M+ users | 10/sec | Yes |
| **Hunter.io** | Email finder | 10/sec | Yes |
| **Clearbit** | Profile enrichment | 10/sec | Yes |
| **OpenCorporates** | 200M+ companies, officers | 10/sec | Yes |

### Web Scraping Sources (Public Data)

| Source | Coverage | Method | Rate Limit |
|--------|----------|--------|------------|
| **Google Scholar** | 400M+ academics | Scraping | 2 sec/request |
| **ResearchGate** | 20M+ researchers | Scraping | 2 sec/request |
| **AngelList** | Investors, startups | Scraping | 2 sec/request |
| **Government Registries** | Public records | Scraping | 2 sec/request |

---

## Advanced Usage

### 1. Continuous Real-Time Collection

```python
from realtime_scheduler import RealTimeScheduler

async def continuous_collection():
    scheduler = RealTimeScheduler()
    
    # Fetch investors continuously from multiple countries
    countries = ["United States", "India", "China", "United Kingdom"]
    await scheduler.fetch_investors_continuously(countries)
    
    # Schedule automatic updates
    scheduler.schedule_daily_updates()
    scheduler.run_continuously()  # Runs forever

asyncio.run(continuous_collection())
```

### 2. Using Backend API

#### Start Backend with Real-Time Endpoints

```bash
cd backend
python app.py
```

#### Fetch via API

```bash
# Fetch real-time data
curl -X POST "http://localhost:8000/api/realtime/fetch" \
  -H "X-API-Key: demo-api-key-12345" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "investor",
    "sources": ["linkedin", "crunchbase"],
    "limit": 1000,
    "country": "United States"
  }'
```

#### Stream Real-Time Data (Server-Sent Events)

```bash
# Stream data as it's collected
curl "http://localhost:8000/api/realtime/stream?query=CEO&sources=linkedin,crunchbase"
```

### 3. Scale to 10 Billion Profiles

#### Strategy for 10B Profiles

1. **Distributed Collection**
   ```python
   # Run multiple collectors in parallel
   countries = ["United States", "India", "China", ...]  # 195 countries
   
   async def collect_all_countries():
       tasks = []
       for country in countries:
           tasks.append(fetcher.fetch_investors_real_time(country, limit=10000))
       
       results = await asyncio.gather(*tasks)
       return sum(len(r) for r in results)
   ```

2. **Multiple API Keys**
   - Use `APIKeyManager` to rotate keys
   - Each key increases capacity
   - Example: 10 LinkedIn keys = 10x capacity

3. **Parallel Processing**
   - Use async/await for concurrent requests
   - Process multiple countries simultaneously
   - Use multiple machines/nodes

4. **Incremental Collection**
   - Start with high-value targets (investors, CEOs)
   - Expand to all professionals
   - Finally collect general population

---

## Performance Optimization

### 1. Concurrent Requests

```python
# Fetch from 10 sources simultaneously
sources = ['linkedin', 'crunchbase', 'github', 'twitter', 
           'hunter_io', 'clearbit', 'opencorporates', ...]

tasks = [fetcher.fetch_from_linkedin(query),
         fetcher.fetch_from_crunchbase(query),
         fetcher.fetch_from_github(query),
         ...]

results = await asyncio.gather(*tasks)  # All run concurrently
```

### 2. Rate Limiting

The system automatically handles rate limiting:
- **API Sources**: Respects API rate limits
- **Web Scraping**: 2 seconds between requests
- **Auto-retry**: On rate limit errors

### 3. Caching

```python
# Cache API responses to avoid duplicate calls
# (Implementation depends on your needs)
```

---

## Data Collection Strategy

### Phase 1: High-Value Targets (1-2M profiles)
- Investors (VCs, angels, family offices)
- Founders and CEOs
- C-suite executives
- **Time**: 1-2 weeks
- **Sources**: Crunchbase, LinkedIn, PitchBook, OpenCorporates

### Phase 2: Professionals (100M-1B profiles)
- All professionals on LinkedIn
- GitHub developers
- Academic researchers
- **Time**: 1-3 months
- **Sources**: LinkedIn, GitHub, Google Scholar, ResearchGate

### Phase 3: General Population (10B profiles)
- Social media users
- Public records
- Government databases
- **Time**: 6-12 months (with distributed infrastructure)
- **Sources**: All available sources

---

## Example: Complete Real-Time Collection

```python
import asyncio
from realtime_data_fetcher import RealTimeDataFetcher
from web_scraper_realtime import RealTimeWebScraper
from people_profile_framework import PeopleDatabase

async def collect_all_sources():
    """Collect from all sources for maximum coverage"""
    db = PeopleDatabase("global_people.db")
    
    # API-based collection
    async with RealTimeDataFetcher(db) as fetcher:
        # Investors
        investors = await fetcher.fetch_investors_real_time("United States", limit=5000)
        
        # CEOs
        ceos = await fetcher.fetch_from_multiple_sources("CEO", 
            sources=['linkedin', 'crunchbase', 'opencorporates'])
        
        # Developers
        developers = await fetcher.fetch_from_github("location:india", limit=1000)
    
    # Web scraping
    async with RealTimeWebScraper() as scraper:
        # Academics
        scholars = await scraper.scrape_google_scholar("researcher", limit=1000)
        
        # Researchers
        researchers = await scraper.scrape_researchgate("scientist", limit=1000)
    
    print(f"Total collected: {len(investors) + len(ceos) + len(developers) + len(scholars) + len(researchers)}")

asyncio.run(collect_all_sources())
```

---

## Monitoring & Statistics

### Get Collection Statistics

```python
stats = fetcher.get_stats()
print(f"Profiles Fetched: {stats['profiles_fetched']:,}")
print(f"API Calls: {stats['api_calls']:,}")
print(f"Errors: {stats['errors']:,}")
print(f"Profiles/Second: {stats['profiles_per_second']:.2f}")
print(f"By Source: {stats['sources']}")
```

### Database Statistics

```python
from people_profile_framework import PeopleDatabase

db = PeopleDatabase("global_people.db")
stats = db.get_statistics()
print(f"Total Profiles: {stats['total_profiles']:,}")
print(f"Investors: {stats['investors']:,}")
print(f"With Email: {stats['with_email']:,}")
```

---

## Legal & Ethical Considerations

### ✅ Allowed
- Public API access (with proper API keys)
- Public database scraping (respecting robots.txt)
- Government public records
- Social media public profiles
- Academic databases (public data)

### ❌ Not Allowed
- Private account access without authorization
- Violating terms of service
- Scraping private data
- Bypassing security measures
- Collecting data from illegal sources

### Best Practices
1. **Respect Rate Limits**: Don't overload servers
2. **Follow robots.txt**: Check before scraping
3. **Use API Keys**: Prefer APIs over scraping
4. **Rate Limiting**: Wait between requests
5. **User-Agent**: Identify your scraper
6. **GDPR Compliance**: Respect privacy laws

---

## Troubleshooting

### Issue: Rate Limit Errors

**Solution**: 
- Add more API keys
- Increase wait time between requests
- Use API key rotation

### Issue: No Data Returned

**Solution**:
- Check API keys are valid
- Verify query format
- Check source availability

### Issue: Slow Collection

**Solution**:
- Use concurrent requests (async/await)
- Add more API keys
- Use distributed infrastructure
- Optimize database writes

---

## Next Steps

1. **Configure API Keys**: Add keys to `api_keys.json`
2. **Start Collection**: Run `realtime_data_fetcher.py`
3. **Monitor Progress**: Check statistics regularly
4. **Scale Up**: Add more keys, machines, sources
5. **Integrate**: Use backend API for frontend access

---

## Support

For questions or issues:
- Check `REALTIME_DATA_FETCHING_GUIDE.md` (this file)
- Review source code comments
- Check API documentation at `/api/docs`

---

**Ready to collect 10 billion profiles in real-time!** 🚀




