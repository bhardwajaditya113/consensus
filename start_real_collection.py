"""
Start Real Data Collection - Production Ready
Enables real data collection with API keys
"""

import asyncio
import json
import os
from datetime import datetime
from hybrid_collector import HybridDataCollector
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase

def check_api_keys():
    """Check if API keys are configured"""
    if not os.path.exists("api_keys.json"):
        print("❌ api_keys.json not found!")
        return False
    
    with open("api_keys.json", "r") as f:
        config = json.load(f)
        keys = config.get("keys", {})
        
        # Check for real keys (not example keys)
        real_keys = {}
        for service, key_list in keys.items():
            if isinstance(key_list, list):
                real_key_list = [
                    k for k in key_list 
                    if isinstance(k, dict) and "example" not in k.get("key", "").lower()
                ]
                if real_key_list:
                    real_keys[service] = len(real_key_list)
        
        if not real_keys:
            print("⚠️  No real API keys found in api_keys.json")
            print("   Current keys appear to be examples")
            print("\n   To enable real collection:")
            print("   1. Edit api_keys.json")
            print("   2. Replace example keys with real API keys")
            print("   3. Run this script again")
            return False
        
        print("✅ API Keys Found:")
        for service, count in real_keys.items():
            print(f"   • {service}: {count} key(s)")
        
        return True

async def start_collection():
    """Start real data collection"""
    print("=" * 80)
    print("REAL DATA COLLECTION - HYBRID SYSTEM")
    print("=" * 80)
    print()
    
    # Check API keys
    if not check_api_keys():
        print("\n⚠️  Collection will use available sources only")
        print("   Some sources may not work without API keys")
        print()
    
    # Initialize
    db = PeopleDatabase("global_people.db")
    company_db = CompanyDatabase("global_companies.db")
    
    print("Initializing Hybrid Collector...")
    async with HybridDataCollector(db, company_db) as collector:
        # Show coverage
        coverage = collector.get_source_coverage()
        print(f"\n✅ System Ready:")
        print(f"   • Total Sources: {coverage['total_sources']}")
        print(f"   • Countries: {coverage['countries']}")
        print(f"   • Visible Web: {coverage['visible_web']['social_media'] + coverage['visible_web']['professional_networks']} sources")
        print(f"   • Deep Web: {coverage['deep_web']['academic'] + coverage['deep_web']['government']} sources")
        
        # Show current stats
        db_stats = db.get_statistics()
        print(f"\n📊 Current Database:")
        print(f"   • Total Profiles: {db_stats['total_profiles']:,}")
        print(f"   • Investors: {db_stats['investors']:,}")
        print(f"   • With Email: {db_stats['with_email']:,}")
        
        # Start collection
        print("\n" + "=" * 80)
        print("STARTING COLLECTION")
        print("=" * 80)
        print()
        
        # Option 1: Priority countries (recommended for start)
        print("Strategy: Priority Countries Collection")
        print("This will collect from 15 major economies...")
        print()
        
        try:
            total = await collector.collect_priority_countries(
                focus="investors",
                limit_per_country=1000
            )
            
            print("\n" + "=" * 80)
            print("COLLECTION COMPLETE")
            print("=" * 80)
            print(f"✅ Total Profiles Collected: {total:,}")
            
            # Final stats
            final_stats = collector.get_stats()
            print(f"\n📊 Collection Statistics:")
            print(f"   • Profiles Fetched: {final_stats['profiles_fetched']:,}")
            print(f"   • API Calls: {final_stats['api_calls']:,}")
            print(f"   • Errors: {final_stats['errors']:,}")
            if final_stats.get('elapsed_seconds', 0) > 0:
                print(f"   • Profiles/Second: {final_stats['profiles_per_second']:.2f}")
            
            print(f"\n📊 By Source:")
            for source, count in final_stats.get('sources', {}).items():
                print(f"   • {source}: {count:,}")
            
            # Updated database stats
            updated_stats = db.get_statistics()
            print(f"\n📊 Updated Database:")
            print(f"   • Total Profiles: {updated_stats['total_profiles']:,}")
            print(f"   • New Profiles: {updated_stats['total_profiles'] - db_stats['total_profiles']:,}")
            
        except Exception as e:
            print(f"\n❌ Error during collection: {e}")
            import traceback
            traceback.print_exc()
        
        print("\n" + "=" * 80)
        print("NEXT STEPS")
        print("=" * 80)
        print("1. View results in database: global_people.db")
        print("2. Access via UI: http://localhost:3000")
        print("3. Use API: http://localhost:8000/api/hybrid/stats")
        print("4. Continue collection: Run this script again")
        print("=" * 80)


if __name__ == "__main__":
    print("\n🚀 Starting Real Data Collection...")
    print("   Make sure backend is running: cd backend && python app.py")
    print("   Make sure frontend is running: cd frontend && npm run dev")
    print()
    
    asyncio.run(start_collection())




