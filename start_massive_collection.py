"""
Massive Data Collection Script
Collects real data from public sources to match/exceed competitors
"""

import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from real_data_collector import RealDataCollector
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase
import time

async def collect_massive_data():
    """Collect massive amounts of real data from public sources"""
    print("🚀 Starting Massive Data Collection...")
    print("=" * 60)
    
    # Initialize databases
    people_db = PeopleDatabase("global_people.db")
    company_db = CompanyDatabase("global_companies.db")
    
    # Initialize collector
    collector = RealDataCollector("global_people.db")
    
    # Priority countries (like competitors focus on)
    priority_countries = [
        "United States", "China", "United Kingdom", "Germany", "France",
        "Japan", "India", "Canada", "Australia", "Brazil", "Russia",
        "South Korea", "Italy", "Spain", "Mexico", "Indonesia", "Netherlands",
        "Saudi Arabia", "Turkey", "Switzerland"
    ]
    
    total_collected = 0
    
    # Collection queries (like what competitors have)
    queries = [
        "investor", "CEO", "founder", "executive", "director",
        "manager", "professional", "developer", "researcher", "professor"
    ]
    
    print(f"\n📊 Collection Plan:")
    print(f"  • Countries: {len(priority_countries)}")
    print(f"  • Queries: {len(queries)}")
    print(f"  • Target: 10,000+ profiles\n")
    
    # Collect from each country
    for country in priority_countries:
        print(f"\n🌍 Collecting from {country}...")
        country_total = 0
        
        for query in queries:
            try:
                print(f"  🔍 Query: '{query}'...", end=" ", flush=True)
                
                # Collect profiles
                profiles = await collector.fetch_from_public_apis(
                    query=query,
                    country=country,
                    limit=100  # Collect 100 per query
                )
                
                if profiles:
                    saved = collector.save_profiles(profiles, country)
                    country_total += saved
                    total_collected += saved
                    print(f"✅ {saved} profiles saved")
                else:
                    print("⚠️ No profiles found")
                
                # Rate limiting
                await asyncio.sleep(2)
                
            except Exception as e:
                print(f"❌ Error: {e}")
                continue
        
        print(f"  ✅ {country}: {country_total} profiles collected")
    
    print("\n" + "=" * 60)
    print(f"🎉 Collection Complete!")
    print(f"  • Total Profiles Collected: {total_collected:,}")
    print(f"  • Countries Covered: {len(priority_countries)}")
    print("=" * 60)
    
    # Show final stats
    stats = people_db.get_statistics()
    print(f"\n📊 Database Statistics:")
    print(f"  • Total Profiles: {stats.get('total_profiles', 0):,}")
    print(f"  • Investors: {stats.get('investors', 0):,}")
    print(f"  • Countries: {len(stats.get('by_country', {}))}")
    
    return total_collected

if __name__ == "__main__":
    asyncio.run(collect_massive_data())



