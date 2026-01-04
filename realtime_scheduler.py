"""
Real-Time Data Collection Scheduler
Continuously fetches and updates profiles in real-time
"""

import asyncio
import schedule
import time
from datetime import datetime
from typing import List, Dict
from realtime_data_fetcher import RealTimeDataFetcher
from web_scraper_realtime import RealTimeWebScraper
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase

class RealTimeScheduler:
    """Scheduler for continuous real-time data collection"""
    
    def __init__(self):
        self.people_db = PeopleDatabase("global_people.db")
        self.company_db = CompanyDatabase("global_companies.db")
        self.running = False
        self.stats = {
            'total_runs': 0,
            'profiles_collected': 0,
            'companies_collected': 0,
            'last_run': None,
            'errors': 0
        }
    
    async def fetch_investors_continuously(self, countries: List[str] = None):
        """Continuously fetch investors from multiple countries"""
        if countries is None:
            countries = [
                "United States", "China", "United Kingdom", "Germany", "France",
                "Japan", "India", "Canada", "Australia", "Singapore"
            ]
        
        async with RealTimeDataFetcher(self.people_db, self.company_db) as fetcher:
            for country in countries:
                print(f"\n[{datetime.now()}] Fetching investors from {country}...")
                try:
                    profiles = await fetcher.fetch_investors_real_time(country, limit=1000)
                    self.stats['profiles_collected'] += len(profiles)
                    self.stats['total_runs'] += 1
                    print(f"✓ Collected {len(profiles)} profiles from {country}")
                except Exception as e:
                    print(f"✗ Error fetching from {country}: {e}")
                    self.stats['errors'] += 1
                
                # Wait between countries
                await asyncio.sleep(10)
        
        self.stats['last_run'] = datetime.now().isoformat()
    
    async def fetch_from_all_sources(self, query: str):
        """Fetch from all available sources"""
        async with RealTimeDataFetcher(self.people_db, self.company_db) as fetcher:
            print(f"\n[{datetime.now()}] Fetching '{query}' from all sources...")
            
            # API sources
            api_profiles = await fetcher.fetch_from_multiple_sources(
                query,
                sources=['linkedin', 'crunchbase', 'github', 'twitter']
            )
            
            # Web scraping sources
            async with RealTimeWebScraper() as scraper:
                scholar_profiles = await scraper.scrape_google_scholar(query, limit=100)
                researchgate_profiles = await scraper.scrape_researchgate(query, limit=100)
            
            all_profiles = api_profiles + scholar_profiles + researchgate_profiles
            
            # Save to database
            saved = 0
            for profile_data in all_profiles:
                profile = fetcher._create_profile_from_data(profile_data)
                if profile and self.people_db.add_profile(profile):
                    saved += 1
            
            self.stats['profiles_collected'] += saved
            print(f"✓ Collected {len(all_profiles)} profiles, saved {saved}")
    
    def schedule_daily_updates(self):
        """Schedule daily updates for all countries"""
        # Schedule investor collection every 6 hours
        schedule.every(6).hours.do(
            lambda: asyncio.run(self.fetch_investors_continuously())
        )
        
        # Schedule company updates daily
        schedule.every().day.at("02:00").do(
            lambda: asyncio.run(self.update_companies())
        )
        
        # Schedule profile enrichment weekly
        schedule.every().sunday.at("03:00").do(
            lambda: asyncio.run(self.enrich_existing_profiles())
        )
    
    async def update_companies(self):
        """Update company data"""
        print(f"\n[{datetime.now()}] Updating companies...")
        # Implementation for company updates
        pass
    
    async def enrich_existing_profiles(self):
        """Enrich existing profiles with additional data"""
        print(f"\n[{datetime.now()}] Enriching existing profiles...")
        
        async with RealTimeDataFetcher(self.people_db, self.company_db) as fetcher:
            # Get profiles without email
            profiles = self.people_db.get_profiles_without_email(limit=1000)
            
            for profile in profiles:
                if profile.email:
                    # Enrich with Clearbit
                    enriched = await fetcher.fetch_from_clearbit(email=profile.email)
                    if enriched:
                        # Update profile with enriched data
                        pass
    
    def run_continuously(self, interval: int = 1):
        """Run scheduler continuously"""
        self.running = True
        print(f"\n[{datetime.now()}] Starting real-time scheduler...")
        print("Press Ctrl+C to stop")
        
        while self.running:
            schedule.run_pending()
            time.sleep(interval)
    
    def stop(self):
        """Stop the scheduler"""
        self.running = False
        print(f"\n[{datetime.now()}] Stopping scheduler...")


async def main():
    """Example: Run real-time collection"""
    print("=" * 80)
    print("REAL-TIME DATA COLLECTION SCHEDULER")
    print("=" * 80)
    
    scheduler = RealTimeScheduler()
    
    # Example 1: One-time fetch
    print("\n1. One-time investor fetch...")
    await scheduler.fetch_investors_continuously(["United States", "India"])
    
    # Example 2: Fetch from all sources
    print("\n2. Fetching from all sources...")
    await scheduler.fetch_from_all_sources("CEO")
    
    # Example 3: Start continuous scheduler
    print("\n3. Starting continuous scheduler...")
    print("   (This would run continuously in production)")
    scheduler.schedule_daily_updates()
    
    print("\n" + "=" * 80)
    print("SCHEDULER STATISTICS")
    print("=" * 80)
    print(f"Total Runs: {scheduler.stats['total_runs']}")
    print(f"Profiles Collected: {scheduler.stats['profiles_collected']:,}")
    print(f"Errors: {scheduler.stats['errors']}")
    print(f"Last Run: {scheduler.stats['last_run']}")


if __name__ == "__main__":
    asyncio.run(main())




