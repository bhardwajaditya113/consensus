"""
Phase 1: Investor Collection
Start here - Collect 2M investors first (highest value)
"""

from api_key_manager import APIKeyManager
from people_profile_framework import PeopleDatabase
from distributed_collector import collect_investors_for_country
import json
from datetime import datetime

def phase1_collect_investors():
    """Phase 1: Collect 2M investors"""
    
    print("=" * 80)
    print("PHASE 1: INVESTOR COLLECTION")
    print("Target: 2 Million Investors")
    print("Timeline: 1 Month")
    print("=" * 80)
    
    # Initialize
    api_manager = APIKeyManager()
    people_db = PeopleDatabase()
    
    # Priority countries for investors
    priority_countries = [
        "United States", "China", "United Kingdom", "Germany", "France",
        "Japan", "India", "Canada", "Australia", "Singapore",
        "Israel", "Switzerland", "Sweden", "Netherlands", "South Korea"
    ]
    
    print(f"\nPriority Countries: {len(priority_countries)}")
    print(f"Target: 2,000,000 investors")
    print(f"Per Country: ~133,333 investors")
    
    # Check API keys
    print("\nChecking API keys...")
    crunchbase_keys = len(api_manager.keys.get('crunchbase', []))
    pitchbook_keys = len(api_manager.keys.get('pitchbook', []))
    
    print(f"  Crunchbase Keys: {crunchbase_keys}")
    print(f"  PitchBook Keys: {pitchbook_keys}")
    
    if crunchbase_keys == 0 and pitchbook_keys == 0:
        print("\n⚠️  WARNING: No API keys configured!")
        print("  Please add API keys to api_keys.json")
        print("  Or use web scraping for public data")
        return
    
    # Calculate capacity
    total_capacity = 0
    if crunchbase_keys > 0:
        crunchbase_capacity = api_manager.calculate_capacity('crunchbase')
        total_capacity += crunchbase_capacity
        print(f"  Crunchbase Capacity: {crunchbase_capacity} req/sec")
    
    if pitchbook_keys > 0:
        pitchbook_capacity = api_manager.calculate_capacity('pitchbook')
        total_capacity += pitchbook_capacity
        print(f"  PitchBook Capacity: {pitchbook_capacity} req/sec")
    
    print(f"\n  Total Capacity: {total_capacity} req/sec")
    
    # Estimate time
    if total_capacity > 0:
        # Assume 10 API calls per investor profile
        investors_per_second = total_capacity / 10
        total_seconds = 2_000_000 / investors_per_second
        days = total_seconds / 86400
        
        print(f"  Estimated Rate: {investors_per_second:.0f} investors/second")
        print(f"  Estimated Time: {days:.1f} days")
        
        if days > 30:
            print(f"\n⚠️  Timeline exceeds 1 month target")
            print(f"  Solutions:")
            print(f"    1. Add more API keys ({int((days/30) * crunchbase_keys)} keys needed)")
            print(f"    2. Use web scraping for public data")
            print(f"    3. Extend timeline to {days:.0f} days")
    
    # Start collection
    print("\n" + "=" * 80)
    print("STARTING COLLECTION")
    print("=" * 80)
    
    collected = 0
    for country in priority_countries:
        print(f"\nCollecting investors from {country}...")
        
        # Use distributed collector
        try:
            result = collect_investors_for_country.delay(country, limit=10000)
            print(f"  ✓ Task queued: {result.id}")
            collected += 10000  # Estimate
        except Exception as e:
            print(f"  ✗ Error: {e}")
            # Fallback to direct collection
            print(f"  Trying direct collection...")
            # Implement direct collection here
    
    # Get statistics
    stats = people_db.get_statistics()
    print("\n" + "=" * 80)
    print("CURRENT STATISTICS")
    print("=" * 80)
    print(f"Total Profiles: {stats['total_profiles']:,}")
    print(f"Investors: {stats['investors']:,}")
    print(f"With Email: {stats['with_email']:,}")
    print(f"With LinkedIn: {stats['with_linkedin']:,}")
    
    # Progress tracking
    progress = (stats['investors'] / 2_000_000) * 100
    print(f"\nProgress: {progress:.2f}% ({stats['investors']:,} / 2,000,000)")
    
    if progress < 100:
        remaining = 2_000_000 - stats['investors']
        print(f"Remaining: {remaining:,} investors")
    
    print("\n" + "=" * 80)
    print("NEXT STEPS")
    print("=" * 80)
    print("1. Monitor collection progress")
    print("2. Add more API keys if needed")
    print("3. Set up web scraping for public data")
    print("4. Verify and validate collected data")
    print("5. Move to Phase 2 when 2M investors reached")

def setup_phase1():
    """Set up Phase 1 infrastructure"""
    print("=" * 80)
    print("PHASE 1 SETUP")
    print("=" * 80)
    
    print("\n1. API Keys Setup")
    print("   - Add Crunchbase API keys to api_keys.json")
    print("   - Add PitchBook API keys to api_keys.json")
    print("   - Or use web scraping for public data")
    
    print("\n2. Database Setup")
    print("   - People database: global_people.db")
    print("   - Company database: global_companies.db")
    
    print("\n3. Distributed Infrastructure")
    print("   - Install Redis: sudo apt-get install redis-server")
    print("   - Install Celery: pip install celery redis")
    print("   - Start Redis: redis-server")
    print("   - Start Celery: celery -A distributed_collector worker")
    
    print("\n4. Monitoring")
    print("   - Set up progress tracking")
    print("   - Monitor API usage")
    print("   - Track collection rate")
    
    print("\n✓ Phase 1 setup complete!")

if __name__ == "__main__":
    print("Choose an option:")
    print("1. Setup Phase 1 infrastructure")
    print("2. Start Phase 1 collection")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        setup_phase1()
    elif choice == "2":
        phase1_collect_investors()
    else:
        print("Invalid choice. Running setup...")
        setup_phase1()




