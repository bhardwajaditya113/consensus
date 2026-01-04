"""
Hybrid Scheduler - Continuous Collection
Combines real-time performance with comprehensive coverage
Automated scheduling for 10B profiles
"""

import asyncio
import schedule
import time
from datetime import datetime
from typing import List, Dict
from hybrid_collector import HybridDataCollector
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase

class HybridScheduler:
    """Scheduler for continuous hybrid collection"""
    
    def __init__(self):
        self.people_db = PeopleDatabase("global_people.db")
        self.company_db = CompanyDatabase("global_companies.db")
        self.running = False
        self.stats = {
            'total_runs': 0,
            'profiles_collected': 0,
            'companies_collected': 0,
            'last_run': None,
            'errors': 0,
            'countries_processed': 0
        }
    
    async def collect_priority_countries(self, focus: str = "investors", limit: int = 5000):
        """Collect from priority countries (fast initial collection)"""
        async with HybridDataCollector(self.people_db, self.company_db) as collector:
            print(f"\n[{datetime.now()}] Collecting {focus} from priority countries...")
            count = await collector.collect_priority_countries(focus, limit)
            self.stats['profiles_collected'] += count
            self.stats['total_runs'] += 1
            self.stats['countries_processed'] += 15  # Priority countries
            return count
    
    async def collect_all_countries(self, focus: str = "investors", limit: int = 1000):
        """Collect from all 195 countries (comprehensive)"""
        async with HybridDataCollector(self.people_db, self.company_db) as collector:
            print(f"\n[{datetime.now()}] Collecting {focus} from all 195 countries...")
            count = await collector.collect_for_all_countries(focus, limit)
            self.stats['profiles_collected'] += count
            self.stats['total_runs'] += 1
            self.stats['countries_processed'] += 195
            return count
    
    async def collect_comprehensive_for_country(self, country: str, query: str, limit: int = 1000):
        """Collect comprehensive profiles for a specific country"""
        async with HybridDataCollector(self.people_db, self.company_db) as collector:
            print(f"\n[{datetime.now()}] Comprehensive collection: {query} in {country}...")
            profiles = await collector.fetch_from_all_comprehensive_sources(query, country, limit)
            self.stats['profiles_collected'] += len(profiles)
            self.stats['total_runs'] += 1
            return len(profiles)
    
    def schedule_daily_updates(self):
        """Schedule daily collection updates"""
        # Priority countries every 6 hours
        schedule.every(6).hours.do(
            lambda: asyncio.run(self.collect_priority_countries("investors", limit=5000))
        )
        
        # All countries daily at 2 AM
        schedule.every().day.at("02:00").do(
            lambda: asyncio.run(self.collect_all_countries("investors", limit=1000))
        )
        
        # Comprehensive collection weekly
        schedule.every().sunday.at("03:00").do(
            lambda: asyncio.run(self.collect_all_countries("all", limit=2000))
        )
    
    def schedule_incremental_updates(self):
        """Schedule incremental updates (faster, smaller batches)"""
        # Every 2 hours: Priority countries
        schedule.every(2).hours.do(
            lambda: asyncio.run(self.collect_priority_countries("investors", limit=2000))
        )
        
        # Every 12 hours: All countries (smaller limit)
        schedule.every(12).hours.do(
            lambda: asyncio.run(self.collect_all_countries("investors", limit=500))
        )
    
    def run_continuously(self, interval: int = 1):
        """Run scheduler continuously"""
        self.running = True
        print(f"\n[{datetime.now()}] Starting Hybrid Scheduler...")
        print("Press Ctrl+C to stop")
        
        while self.running:
            schedule.run_pending()
            time.sleep(interval)
    
    def stop(self):
        """Stop the scheduler"""
        self.running = False
        print(f"\n[{datetime.now()}] Stopping scheduler...")
    
    def get_stats(self) -> Dict:
        """Get scheduler statistics"""
        return {
            **self.stats,
            'last_run': self.stats['last_run'],
            'profiles_per_run': self.stats['profiles_collected'] / max(self.stats['total_runs'], 1)
        }


async def main():
    """Example: Hybrid scheduler"""
    print("=" * 80)
    print("HYBRID SCHEDULER")
    print("=" * 80)
    print("Continuous collection with hybrid system")
    print()
    
    scheduler = HybridScheduler()
    
    # Example 1: One-time priority collection
    print("Example 1: Priority countries collection...")
    await scheduler.collect_priority_countries("investors", limit=100)
    
    # Example 2: Comprehensive collection for one country
    print("\nExample 2: Comprehensive collection for United States...")
    await scheduler.collect_comprehensive_for_country("United States", "CEO", limit=100)
    
    # Example 3: Schedule continuous updates
    print("\nExample 3: Setting up continuous scheduling...")
    scheduler.schedule_daily_updates()
    print("✓ Scheduled:")
    print("  - Priority countries: Every 6 hours")
    print("  - All countries: Daily at 2 AM")
    print("  - Comprehensive: Weekly on Sunday at 3 AM")
    
    print("\n" + "=" * 80)
    print("SCHEDULER STATISTICS")
    print("=" * 80)
    stats = scheduler.get_stats()
    print(f"Total Runs: {stats['total_runs']}")
    print(f"Profiles Collected: {stats['profiles_collected']:,}")
    print(f"Countries Processed: {stats['countries_processed']}")
    print(f"Errors: {stats['errors']}")
    
    print("\nTo run continuously:")
    print("  scheduler.run_continuously()")


if __name__ == "__main__":
    asyncio.run(main())




