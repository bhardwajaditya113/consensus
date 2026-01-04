"""
Automatic Profile Collector - Continuous Background Collection
Collects profiles automatically and saves to database
Target: 1000 crores (10 billion) profiles
"""

import asyncio
import time
from datetime import datetime
from real_data_collector import RealDataCollector
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase
import signal
import sys

class AutoCollector:
    """Automatic continuous profile collector"""
    
    def __init__(self):
        self.people_db = PeopleDatabase("global_people.db")
        self.company_db = CompanyDatabase("global_companies.db")
        self.running = True
        self.total_collected = 0
        self.start_time = time.time()
        
        # Collection queries for different types
        self.queries = [
            "developer", "CEO", "founder", "investor", "entrepreneur",
            "director", "manager", "engineer", "designer", "analyst",
            "consultant", "executive", "president", "vice president",
            "python developer", "javascript developer", "data scientist",
            "software engineer", "product manager", "marketing director"
        ]
        
        # Countries to collect from
        self.countries = [
            "United States", "India", "China", "United Kingdom", "Germany",
            "France", "Canada", "Australia", "Japan", "Brazil"
        ]
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print("\n🛑 Stopping auto collector...")
        self.running = False
    
    async def collect_batch(self, query: str, country: str = None, limit: int = 50):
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
            print(f"❌ Error collecting {query}: {e}")
            return 0
    
    async def run_continuous_collection(self):
        """Run continuous collection loop"""
        print("=" * 80)
        print("🚀 AUTO COLLECTOR STARTED")
        print("=" * 80)
        print(f"Target: 10,000,000,000 profiles (1000 crores)")
        print(f"Current: {self.people_db.get_statistics()['total_profiles']} profiles")
        print("=" * 80)
        print()
        
        query_index = 0
        country_index = 0
        batch_count = 0
        
        while self.running:
            try:
                # Get current stats
                stats = self.people_db.get_statistics()
                current_total = stats['total_profiles']
                
                # Select query and country
                query = self.queries[query_index % len(self.queries)]
                country = self.countries[country_index % len(self.countries)] if country_index % 2 == 0 else None
                
                print(f"\n📊 Batch #{batch_count + 1}")
                print(f"   Query: {query}")
                print(f"   Country: {country or 'Global'}")
                print(f"   Current Total: {current_total:,} profiles")
                
                # Collect batch
                saved = await self.collect_batch(query, country, limit=50)
                
                if saved > 0:
                    print(f"   ✅ Collected: {saved} new profiles")
                    print(f"   📈 New Total: {current_total + saved:,} profiles")
                else:
                    print(f"   ⚠️  No new profiles collected")
                
                # Update indices
                query_index += 1
                if query_index % 5 == 0:
                    country_index += 1
                batch_count += 1
                
                # Progress update
                elapsed = time.time() - self.start_time
                rate = self.total_collected / elapsed if elapsed > 0 else 0
                print(f"   ⏱️  Rate: {rate:.2f} profiles/second")
                print(f"   🎯 Progress: {current_total:,} / 10,000,000,000 ({current_total/10000000000*100:.8f}%)")
                
                # Wait before next batch (avoid rate limits)
                await asyncio.sleep(10)  # 10 seconds between batches
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error in collection loop: {e}")
                await asyncio.sleep(30)  # Wait longer on error
        
        print("\n" + "=" * 80)
        print("✅ AUTO COLLECTOR STOPPED")
        print("=" * 80)
        stats = self.people_db.get_statistics()
        print(f"Final Total: {stats['total_profiles']:,} profiles")
        print(f"Total Collected This Session: {self.total_collected:,} profiles")
        print("=" * 80)


async def main():
    """Main entry point"""
    collector = AutoCollector()
    await collector.run_continuous_collection()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Collector stopped by user")




