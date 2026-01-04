"""
Quick Start Script for Hybrid System
Demonstrates basic usage without requiring API keys
"""

import asyncio
from hybrid_collector import HybridDataCollector
from people_profile_framework import PeopleDatabase
from datetime import datetime

async def quick_demo():
    """Quick demonstration of hybrid system"""
    print("=" * 80)
    print("HYBRID SYSTEM - QUICK START DEMO")
    print("=" * 80)
    print()
    
    # Initialize
    db = PeopleDatabase("global_people.db")
    
    print("1. Initializing Hybrid Collector...")
    async with HybridDataCollector(db) as collector:
        print("   ✅ Hybrid Collector initialized")
        print()
        
        # Show source coverage
        print("2. Source Coverage:")
        coverage = collector.get_source_coverage()
        print(f"   • Total Sources: {coverage['total_sources']}")
        print(f"   • Countries: {coverage['countries']}")
        print(f"   • Visible Web: {coverage['visible_web']['social_media'] + coverage['visible_web']['professional_networks']} sources")
        print(f"   • Deep Web: {coverage['deep_web']['academic'] + coverage['deep_web']['government']} sources")
        print()
        
        # Show database stats
        print("3. Database Statistics:")
        stats = db.get_statistics()
        print(f"   • Total Profiles: {stats['total_profiles']:,}")
        print(f"   • Investors: {stats['investors']:,}")
        print(f"   • With Email: {stats['with_email']:,}")
        print(f"   • With LinkedIn: {stats['with_linkedin']:,}")
        print()
        
        print("4. System Ready!")
        print("   ✅ Hybrid Collector: Ready")
        print("   ✅ Source Coverage: Complete")
        print("   ✅ Database: Connected")
        print()
        
        print("=" * 80)
        print("NEXT STEPS:")
        print("=" * 80)
        print("1. Configure API keys in api_keys.json")
        print("2. Run collection:")
        print("   python hybrid_collector.py")
        print()
        print("3. Or use backend API:")
        print("   cd backend && python app.py")
        print("   Then: curl http://localhost:8000/api/hybrid/coverage")
        print()
        print("4. For distributed collection:")
        print("   redis-server")
        print("   celery -A hybrid_distributed_collector worker")
        print("=" * 80)


if __name__ == "__main__":
    asyncio.run(quick_demo())




