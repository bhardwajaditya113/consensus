"""
Hybrid Distributed Collector - Celery Integration
Distributes hybrid collection across multiple nodes for 10B profiles
"""

try:
    from celery import Celery
    from celery.result import AsyncResult
    import redis
    CELERY_AVAILABLE = True
except ImportError:
    CELERY_AVAILABLE = False
    print("⚠ Celery not installed. Install with: pip install celery redis")

import asyncio
from typing import List, Dict
from hybrid_collector import HybridDataCollector
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase

# Celery app configuration
if CELERY_AVAILABLE:
    app = Celery('hybrid_collector')
    app.config_from_object('celeryconfig')
    
    # Redis connection
    redis_client = redis.Redis(host='localhost', port=6379, db=0)
else:
    app = None

# Initialize databases
people_db = PeopleDatabase("global_people.db")
company_db = CompanyDatabase("global_companies.db")


def run_async_collection(coroutine):
    """Helper to run async functions in Celery tasks"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        return loop.run_until_complete(coroutine)
    finally:
        loop.close()


if CELERY_AVAILABLE:
    @app.task
    def collect_investors_for_country(country: str, limit: int = 1000):
        """Collect investors for a specific country (distributed task)"""
        print(f"[Celery Task] Collecting investors for {country}...")
        
        async def collect():
            async with HybridDataCollector(people_db, company_db) as collector:
                profiles = await collector.fetch_investors_real_time(country, limit)
                return len(profiles)
        
        count = run_async_collection(collect())
        return {
            "country": country,
            "profiles_collected": count,
            "status": "completed"
        }
    
    @app.task
    def collect_comprehensive_for_country(country: str, query: str, limit: int = 1000):
        """Collect comprehensive profiles for a country (distributed task)"""
        print(f"[Celery Task] Collecting {query} for {country}...")
        
        async def collect():
            async with HybridDataCollector(people_db, company_db) as collector:
                profiles = await collector.fetch_from_all_comprehensive_sources(
                    query, country, limit
                )
                return len(profiles)
        
        count = run_async_collection(collect())
        return {
            "country": country,
            "query": query,
            "profiles_collected": count,
            "status": "completed"
        }
    
    @app.task
    def collect_priority_countries_batch(focus: str = "investors", limit: int = 5000):
        """Collect from priority countries (batch task)"""
        print(f"[Celery Task] Collecting {focus} from priority countries...")
        
        priority_countries = [
            "United States", "China", "United Kingdom", "Germany", "France",
            "Japan", "India", "Canada", "Australia", "Singapore"
        ]
        
        # Distribute across workers
        tasks = []
        for country in priority_countries:
            if focus == "investors":
                tasks.append(collect_investors_for_country.delay(country, limit))
            else:
                tasks.append(collect_comprehensive_for_country.delay(country, focus, limit))
        
        return {
            "tasks_created": len(tasks),
            "countries": priority_countries,
            "focus": focus,
            "status": "distributed"
        }
    
    @app.task
    def collect_all_countries_batch(focus: str = "investors", limit: int = 1000):
        """Collect from all 195 countries (massive batch)"""
        print(f"[Celery Task] Distributing collection for all 195 countries...")
        
        # Load all countries
        from collect_people_profiles import PeopleCollector
        collector = PeopleCollector(people_db)
        all_countries = collector.countries  # 195 countries
        
        # Distribute across workers
        tasks = []
        for country in all_countries:
            if focus == "investors":
                tasks.append(collect_investors_for_country.delay(country, limit))
            else:
                tasks.append(collect_comprehensive_for_country.delay(country, focus, limit))
        
        return {
            "tasks_created": len(tasks),
            "countries": len(all_countries),
            "focus": focus,
            "status": "distributed"
        }


def distribute_collection_work(focus: str = "investors", countries: List[str] = None, limit: int = 1000):
    """
    Distribute collection work across Celery workers
    
    Args:
        focus: "investors", "all", or specific query
        countries: List of countries (None = all 195)
        limit: Profiles per country
    """
    if not CELERY_AVAILABLE:
        print("❌ Celery not available. Install with: pip install celery redis")
        return
    
    if countries is None:
        # All 195 countries
        print(f"Distributing collection for all 195 countries...")
        result = collect_all_countries_batch.delay(focus, limit)
        print(f"✓ Created {len(countries) if countries else 195} tasks")
        print(f"Task ID: {result.id}")
        return result
    else:
        # Specific countries
        print(f"Distributing collection for {len(countries)} countries...")
        tasks = []
        for country in countries:
            if focus == "investors":
                tasks.append(collect_investors_for_country.delay(country, limit))
            else:
                tasks.append(collect_comprehensive_for_country.delay(country, focus, limit))
        
        print(f"✓ Created {len(tasks)} tasks")
        return tasks


def check_task_status(task_id: str):
    """Check status of a Celery task"""
    if not CELERY_AVAILABLE:
        return {"error": "Celery not available"}
    
    result = AsyncResult(task_id, app=app)
    return {
        "task_id": task_id,
        "status": result.status,
        "result": result.result if result.ready() else None,
        "ready": result.ready()
    }


if __name__ == "__main__":
    print("=" * 80)
    print("HYBRID DISTRIBUTED COLLECTOR")
    print("=" * 80)
    
    if not CELERY_AVAILABLE:
        print("\n❌ Celery not installed")
        print("Install with: pip install celery redis")
        print("\nThen:")
        print("  1. Start Redis: redis-server")
        print("  2. Start Celery worker: celery -A hybrid_distributed_collector worker --loglevel=info")
        print("  3. Run this script to distribute work")
    else:
        print("\n✓ Celery available")
        print("\nTo use distributed collection:")
        print("  1. Start Redis: redis-server")
        print("  2. Start Celery worker: celery -A hybrid_distributed_collector worker --loglevel=info")
        print("  3. Run distribute_collection_work() to distribute tasks")
        print("\nExample:")
        print("  from hybrid_distributed_collector import distribute_collection_work")
        print("  result = distribute_collection_work('investors', ['United States', 'India'], limit=1000)")




