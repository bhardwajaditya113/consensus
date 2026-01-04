"""
Continuous Data Collection
Runs 24/7 to collect data and match/exceed competitors
"""

import asyncio
import sys
import os
import time
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from real_data_collector import RealDataCollector
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase

class ContinuousCollector:
    """Continuous data collection system"""
    
    def __init__(self):
        self.people_db = PeopleDatabase("global_people.db")
        self.company_db = CompanyDatabase("global_companies.db")
        self.running = False
        self.total_collected = 0
        
        # Priority countries (like competitors focus on)
        self.priority_countries = [
            "United States", "China", "United Kingdom", "Germany", "France",
            "Japan", "India", "Canada", "Australia", "Brazil", "Russia",
            "South Korea", "Italy", "Spain", "Mexico", "Indonesia", "Netherlands",
            "Saudi Arabia", "Turkey", "Switzerland", "Sweden", "Norway", "Denmark",
            "Poland", "Belgium", "Argentina", "Chile", "Singapore", "Malaysia",
            "Thailand", "Philippines", "Vietnam", "Egypt", "South Africa", "Nigeria"
        ]
        
        # Collection queries
        self.queries = [
            "investor", "CEO", "founder", "executive", "director",
            "manager", "professional", "developer", "researcher", "professor",
            "engineer", "analyst", "consultant", "entrepreneur", "business"
        ]
    
    async def collect_batch(self, country: str, query: str, limit: int = 50):
        """Collect a batch of profiles"""
        try:
            async with RealDataCollector(self.people_db) as collector:
                profiles = await collector.fetch_from_public_apis(
                    query=query,
                    country=country,
                    limit=limit
                )
                if profiles:
                    saved = collector.save_profiles(profiles, country)
                    self.total_collected += saved
                    return saved
        except Exception as e:
            print(f"Error collecting {query} in {country}: {e}")
            return 0
        return 0
    
    async def run_continuous(self):
        """Run continuous collection"""
        self.running = True
        print("🚀 Starting Continuous Data Collection...")
        print(f"  • Countries: {len(self.priority_countries)}")
        print(f"  • Queries: {len(self.queries)}")
        print(f"  • Target: Match/Exceed Competitors\n")
        
        cycle = 0
        while self.running:
            cycle += 1
            print(f"\n{'='*60}")
            print(f"📊 Collection Cycle #{cycle} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{'='*60}")
            
            cycle_total = 0
            
            for country in self.priority_countries:
                if not self.running:
                    break
                
                print(f"\n🌍 {country}...")
                country_total = 0
                
                for query in self.queries:
                    if not self.running:
                        break
                    
                    print(f"  🔍 {query}...", end=" ", flush=True)
                    saved = await self.collect_batch(country, query, limit=30)
                    country_total += saved
                    cycle_total += saved
                    
                    if saved > 0:
                        print(f"✅ {saved} profiles")
                    else:
                        print("⚠️ 0 profiles")
                    
                    # Rate limiting
                    await asyncio.sleep(2)
                
                if country_total > 0:
                    print(f"  ✅ {country}: {country_total} profiles this cycle")
            
            # Show stats
            stats = self.people_db.get_statistics()
            print(f"\n📊 Cycle Summary:")
            print(f"  • Collected this cycle: {cycle_total:,}")
            print(f"  • Total collected: {self.total_collected:,}")
            print(f"  • Database total: {stats.get('total_profiles', 0):,}")
            print(f"  • Countries: {len(stats.get('by_country', {}))}")
            
            # Wait before next cycle (1 hour)
            if self.running:
                print(f"\n⏳ Waiting 1 hour before next cycle...")
                await asyncio.sleep(3600)  # 1 hour
    
    def stop(self):
        """Stop continuous collection"""
        self.running = False
        print("\n🛑 Stopping continuous collection...")

if __name__ == "__main__":
    collector = ContinuousCollector()
    try:
        asyncio.run(collector.run_continuous())
    except KeyboardInterrupt:
        collector.stop()
        print("\n✅ Collection stopped")



