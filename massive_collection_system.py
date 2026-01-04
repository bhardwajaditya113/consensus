"""
Massive Scale Collection System
Target: 10,000,000,000 profiles (1000 crores)
Automatically collects and displays profiles
"""

import asyncio
import time
from datetime import datetime
from real_data_collector import RealDataCollector
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase
import signal
import sys
import random

class MassiveCollector:
    """Massive scale automatic collector for 10B profiles"""
    
    def __init__(self):
        self.people_db = PeopleDatabase("global_people.db")
        self.company_db = CompanyDatabase("global_companies.db")
        self.running = True
        self.total_collected = 0
        self.start_time = time.time()
        
        # Extensive query list for diverse collection
        self.queries = [
            # Roles
            "CEO", "CTO", "CFO", "founder", "co-founder", "entrepreneur",
            "director", "manager", "executive", "president", "vice president",
            # Tech
            "developer", "engineer", "programmer", "software engineer",
            "python developer", "javascript developer", "java developer",
            "data scientist", "data analyst", "machine learning engineer",
            "full stack developer", "backend developer", "frontend developer",
            # Business
            "investor", "venture capitalist", "angel investor", "business analyst",
            "product manager", "project manager", "operations manager",
            "marketing director", "sales director", "business development",
            # Design & Creative
            "designer", "UI designer", "UX designer", "graphic designer",
            "creative director", "art director",
            # Other
            "consultant", "advisor", "specialist", "expert", "professional"
        ]
        
        # All 195 countries (sample of major ones for now)
        self.countries = [
            "United States", "India", "China", "United Kingdom", "Germany",
            "France", "Canada", "Australia", "Japan", "Brazil", "Russia",
            "South Korea", "Italy", "Spain", "Mexico", "Indonesia", "Netherlands",
            "Turkey", "Saudi Arabia", "Switzerland", "Sweden", "Norway",
            "Denmark", "Finland", "Poland", "Belgium", "Argentina", "South Africa"
        ]
        
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print("\n🛑 Stopping massive collector...")
        self.running = False
    
    async def collect_batch(self, query: str, country: str = None, limit: int = 100):
        """Collect a batch of profiles"""
        try:
            async with RealDataCollector(self.people_db) as collector:
                profiles_data = await collector.fetch_from_public_apis(
                    query,
                    country,
                    limit
                )
                
                saved = collector.save_profiles(profiles_data, country)
                self.total_collected += saved
                
                return saved
        except Exception as e:
            print(f"❌ Error: {e}")
            return 0
    
    async def run_massive_collection(self):
        """Run massive scale collection"""
        print("=" * 80)
        print("🚀 MASSIVE COLLECTION SYSTEM - 10B PROFILES")
        print("=" * 80)
        
        stats = self.people_db.get_statistics()
        current_total = stats['total_profiles']
        
        print(f"Target: 10,000,000,000 profiles (1000 crores)")
        print(f"Current: {current_total:,} profiles")
        print(f"Remaining: {10000000000 - current_total:,} profiles")
        print("=" * 80)
        print()
        
        batch_count = 0
        query_index = 0
        country_index = 0
        
        while self.running:
            try:
                # Get updated stats
                stats = self.people_db.get_statistics()
                current_total = stats['total_profiles']
                
                # Select query and country (rotate through)
                query = self.queries[query_index % len(self.queries)]
                country = self.countries[country_index % len(self.countries)] if batch_count % 3 == 0 else None
                
                print(f"\n📊 Batch #{batch_count + 1} | {datetime.now().strftime('%H:%M:%S')}")
                print(f"   Query: {query}")
                print(f"   Country: {country or 'Global'}")
                print(f"   Current: {current_total:,} profiles")
                
                # Collect batch
                saved = await self.collect_batch(query, country, limit=100)
                
                if saved > 0:
                    new_total = self.people_db.get_statistics()['total_profiles']
                    print(f"   ✅ Collected: {saved} profiles")
                    print(f"   📈 Total: {new_total:,} profiles")
                    
                    # Progress
                    progress = (new_total / 10000000000) * 100
                    print(f"   🎯 Progress: {progress:.10f}%")
                else:
                    print(f"   ⚠️  No new profiles")
                
                # Update indices
                query_index += 1
                if batch_count % 10 == 0:
                    country_index += 1
                batch_count += 1
                
                # Rate calculation
                elapsed = time.time() - self.start_time
                if elapsed > 0:
                    rate = self.total_collected / elapsed
                    print(f"   ⏱️  Rate: {rate:.2f} profiles/second")
                    
                    # Estimate time to 10B
                    if rate > 0:
                        remaining = 10000000000 - new_total
                        eta_seconds = remaining / rate
                        eta_days = eta_seconds / 86400
                        print(f"   ⏳ ETA: {eta_days:.0f} days at current rate")
                
                # Wait between batches (rate limiting)
                await asyncio.sleep(5)  # 5 seconds between batches
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                import traceback
                traceback.print_exc()
                await asyncio.sleep(30)
        
        print("\n" + "=" * 80)
        print("✅ COLLECTION STOPPED")
        print("=" * 80)
        final_stats = self.people_db.get_statistics()
        print(f"Final Total: {final_stats['total_profiles']:,} profiles")
        print(f"Session Collected: {self.total_collected:,} profiles")
        print("=" * 80)


async def main():
    """Main entry point"""
    collector = MassiveCollector()
    await collector.run_massive_collection()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Stopped by user")




