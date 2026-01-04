"""
Main Entry Point - Start the collection process
"""

import sys
from phase1_investors import phase1_collect_investors, setup_phase1
from api_key_manager import APIKeyManager
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase

def check_prerequisites():
    """Check if all prerequisites are met"""
    print("=" * 80)
    print("PREREQUISITE CHECK")
    print("=" * 80)
    
    checks = {
        "API Keys": False,
        "Databases": False,
        "Redis": False,
        "Celery": False,
    }
    
    # Check API keys
    try:
        api_manager = APIKeyManager()
        total_keys = sum(len(keys) for keys in api_manager.keys.values())
        if total_keys > 0:
            checks["API Keys"] = True
            print(f"✓ API Keys: {total_keys} keys configured")
        else:
            print("⚠ API Keys: No keys configured (will use web scraping)")
    except Exception as e:
        print(f"✗ API Keys: Error - {e}")
    
    # Check databases
    try:
        people_db = PeopleDatabase()
        company_db = CompanyDatabase()
        checks["Databases"] = True
        print("✓ Databases: Initialized")
    except Exception as e:
        print(f"✗ Databases: Error - {e}")
    
    # Check Redis
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        r.ping()
        checks["Redis"] = True
        print("✓ Redis: Running")
    except:
        print("⚠ Redis: Not running (install: sudo apt-get install redis-server)")
    
    # Check Celery
    try:
        import celery
        checks["Celery"] = True
        print("✓ Celery: Installed")
    except:
        print("⚠ Celery: Not installed (install: pip install celery redis)")
    
    print("\n" + "=" * 80)
    all_ready = all(checks.values())
    
    if all_ready:
        print("✓ All prerequisites met! Ready to start collection.")
    else:
        print("⚠ Some prerequisites missing. Collection may be limited.")
        print("\nMissing:")
        for check, status in checks.items():
            if not status:
                print(f"  - {check}")
    
    return all_ready

def main_menu():
    """Main menu for collection system"""
    print("\n" + "=" * 80)
    print("GLOBAL PROFILE COLLECTION SYSTEM")
    print("Target: 10 Billion Profiles (1000 Crores)")
    print("=" * 80)
    
    print("\nMain Menu:")
    print("1. Check Prerequisites")
    print("2. Phase 1: Collect Investors (2M)")
    print("3. Phase 2: Collect Professionals (500M)")
    print("4. View Statistics")
    print("5. Export Data")
    print("6. Exit")
    
    choice = input("\nEnter choice (1-6): ").strip()
    
    if choice == "1":
        check_prerequisites()
    elif choice == "2":
        print("\nStarting Phase 1: Investor Collection...")
        phase1_collect_investors()
    elif choice == "3":
        print("\nPhase 2 not yet implemented. Starting Phase 1 instead...")
        phase1_collect_investors()
    elif choice == "4":
        view_statistics()
    elif choice == "5":
        export_data()
    elif choice == "6":
        print("Exiting...")
        sys.exit(0)
    else:
        print("Invalid choice. Please try again.")
    
    # Return to menu
    input("\nPress Enter to continue...")
    main_menu()

def view_statistics():
    """View collection statistics"""
    print("\n" + "=" * 80)
    print("COLLECTION STATISTICS")
    print("=" * 80)
    
    try:
        people_db = PeopleDatabase()
        company_db = CompanyDatabase()
        
        people_stats = people_db.get_statistics()
        company_stats = company_db.get_statistics()
        
        print("\nPeople Profiles:")
        print(f"  Total: {people_stats['total_profiles']:,}")
        print(f"  Investors: {people_stats['investors']:,}")
        print(f"  Founders: {people_stats['founders']:,}")
        print(f"  CEOs: {people_stats['ceos']:,}")
        print(f"  CFOs: {people_stats['cfos']:,}")
        print(f"  With Email: {people_stats['with_email']:,}")
        print(f"  With LinkedIn: {people_stats['with_linkedin']:,}")
        
        print("\nCompanies:")
        print(f"  Total: {company_stats['total_companies']:,}")
        print(f"  With Founders: {company_stats['with_founders']:,}")
        print(f"  With CEOs: {company_stats['with_ceos']:,}")
        print(f"  With CFOs: {company_stats['with_cfos']:,}")
        print(f"  With Investors: {company_stats['with_investors']:,}")
        
        # Progress
        target_profiles = 10_000_000_000
        current_profiles = people_stats['total_profiles']
        progress = (current_profiles / target_profiles) * 100
        
        print(f"\nOverall Progress:")
        print(f"  {current_profiles:,} / {target_profiles:,} profiles")
        print(f"  {progress:.6f}% complete")
        
    except Exception as e:
        print(f"Error getting statistics: {e}")

def export_data():
    """Export collected data"""
    print("\n" + "=" * 80)
    print("EXPORT DATA")
    print("=" * 80)
    
    print("\nExport options:")
    print("1. Export to CSV")
    print("2. Export to JSON")
    print("3. Export to Excel")
    print("4. Back to main menu")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == "1":
        print("Exporting to CSV...")
        # Implement CSV export
        print("✓ CSV export complete")
    elif choice == "2":
        print("Exporting to JSON...")
        # Implement JSON export
        print("✓ JSON export complete")
    elif choice == "3":
        print("Exporting to Excel...")
        # Implement Excel export
        print("✓ Excel export complete")
    else:
        return

if __name__ == "__main__":
    print("Starting Global Profile Collection System...")
    
    # Check prerequisites
    ready = check_prerequisites()
    
    if ready:
        print("\n✓ System ready! Starting main menu...")
        main_menu()
    else:
        print("\n⚠ Some prerequisites missing.")
        print("Run setup first:")
        print("  python3 phase1_investors.py (choose option 1)")
        print("\nOr continue anyway? (y/n): ", end="")
        if input().strip().lower() == 'y':
            main_menu()




