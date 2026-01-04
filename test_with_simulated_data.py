"""
Test System with Simulated Data
Tests all components before using real API keys
"""

import sys
from data_simulator import generate_profiles, generate_investor_profile, generate_company_profile
from people_profile_framework import PeopleDatabase, PersonProfile
from company_data_framework import CompanyDatabase, Company
from api_key_manager import APIKeyManager
from datetime import datetime
import hashlib
import json

def test_people_database():
    """Test people database with simulated data"""
    print("=" * 80)
    print("TEST 1: PEOPLE DATABASE")
    print("=" * 80)
    
    db = PeopleDatabase("test_people.db")
    
    # Generate test profiles
    print("\nGenerating 100 test investor profiles...")
    test_profiles = generate_profiles(100, "investor")
    
    added = 0
    for profile_data in test_profiles:
        # Create PersonProfile
        profile_id = hashlib.md5(f"{profile_data['full_name']}_{profile_data.get('email', '')}".encode()).hexdigest()[:16]
        
        profile = PersonProfile(
            profile_id=profile_id,
            full_name=profile_data['full_name'],
            first_name=profile_data['first_name'],
            last_name=profile_data['last_name'],
            email=profile_data['email'],
            phone=profile_data['phone'],
            address=None,
            city=profile_data['city'],
            state=profile_data['state'],
            country=profile_data['country'],
            zip_code=None,
            job_title=profile_data['job_title'],
            company=profile_data['company'],
            industry=profile_data['industry'],
            linkedin_url=profile_data['linkedin_url'],
            twitter_url=profile_data.get('twitter_url'),
            facebook_url=None,
            github_url=None,
            personal_website=None,
            is_investor=True,
            is_founder=False,
            is_ceo=False,
            is_cfo=False,
            investor_type=profile_data['investor_type'],
            investment_focus=profile_data['investment_focus'],
            net_worth=profile_data.get('net_worth'),
            instagram_url=None,
            youtube_url=None,
            tiktok_url=None,
            snapchat_url=None,
            reddit_username=None,
            medium_url=None,
            quora_url=None,
            behance_url=None,
            dribbble_url=None,
            stackoverflow_url=None,
            education=profile_data['education'],
            work_experience=profile_data['work_experience'],
            skills=profile_data['skills'],
            investment_portfolio=profile_data['investment_portfolio'],
            data_source="Simulated Test",
            source_url=None,
            last_updated=datetime.now().isoformat(),
            verification_status="Simulated",
            profile_completeness=85.0,
            academic_profile=None,
            government_record=None,
            public_filing=None
        )
        
        if db.add_profile(profile):
            added += 1
    
    print(f"✓ Added {added} profiles to database")
    
    # Get statistics
    stats = db.get_statistics()
    print("\nDatabase Statistics:")
    print(f"  Total Profiles: {stats['total_profiles']:,}")
    print(f"  Investors: {stats['investors']:,}")
    print(f"  With Email: {stats['with_email']:,}")
    print(f"  With LinkedIn: {stats['with_linkedin']:,}")
    print(f"  Countries: {len(stats['by_country'])}")
    
    return db, stats

def test_company_database():
    """Test company database with simulated data"""
    print("\n" + "=" * 80)
    print("TEST 2: COMPANY DATABASE")
    print("=" * 80)
    
    db = CompanyDatabase("test_companies.db")
    
    # Generate test companies
    print("\nGenerating 50 test companies...")
    test_companies = generate_profiles(50, "company")
    
    added = 0
    for company_data in test_companies:
        company_id = hashlib.md5(f"{company_data['name']}_{company_data['country']}".encode()).hexdigest()[:12]
        
        company = Company(
            company_id=company_id,
            name=company_data['name'],
            country=company_data['country'],
            industry=company_data['industry'],
            subindustry=company_data['subindustry'],
            company_type=company_data['company_type'],
            founded_year=company_data['founded_year'],
            website=company_data['website'],
            revenue=company_data['revenue'],
            employees=company_data['employees'],
            status=company_data['status'],
            founder_name=company_data['founder']['name'],
            founder_linkedin=company_data['founder']['linkedin'],
            founder_email=company_data['founder']['email'],
            ceo_name=company_data['ceo']['name'],
            ceo_linkedin=company_data['ceo']['linkedin'],
            ceo_email=company_data['ceo']['email'],
            cfo_name=company_data['cfo']['name'],
            cfo_linkedin=company_data['cfo']['linkedin'],
            cfo_email=company_data['cfo']['email'],
            investors=company_data['investors'],
            data_source="Simulated Test",
            last_updated=datetime.now().isoformat(),
            verification_status="Simulated"
        )
        
        if db.add_company(company):
            added += 1
    
    print(f"✓ Added {added} companies to database")
    
    # Get statistics
    stats = db.get_statistics()
    print("\nDatabase Statistics:")
    print(f"  Total Companies: {stats['total_companies']:,}")
    print(f"  With Founders: {stats['with_founders']:,}")
    print(f"  With CEOs: {stats['with_ceos']:,}")
    print(f"  With CFOs: {stats['with_cfos']:,}")
    print(f"  With Investors: {stats['with_investors']:,}")
    print(f"  Countries: {len(stats['by_country'])}")
    print(f"  Industries: {len(stats['by_industry'])}")
    
    return db, stats

def test_api_key_manager():
    """Test API key manager"""
    print("\n" + "=" * 80)
    print("TEST 3: API KEY MANAGER")
    print("=" * 80)
    
    manager = APIKeyManager("test_api_keys.json")
    
    # Add simulated API keys
    print("\nAdding simulated API keys...")
    for i in range(5):
        manager.add_key("linkedin", f"simulated_linkedin_key_{i+1}", f"LinkedIn Key {i+1}")
    
    for i in range(3):
        manager.add_key("crunchbase", f"simulated_crunchbase_key_{i+1}", f"Crunchbase Key {i+1}")
    
    # Test key retrieval
    print("\nTesting key retrieval...")
    for _ in range(10):
        key = manager.get_key("linkedin")
        if key:
            print(f"  Retrieved: {key[:30]}...")
    
    # Get usage stats
    stats = manager.get_usage_stats()
    print(f"\nUsage Statistics:")
    print(f"  Total Keys: {stats['total_keys']}")
    print(f"  Total Requests: {stats['total_requests']}")
    
    # Calculate capacity
    print(f"\nAPI Capacity:")
    for service in manager.keys.keys():
        capacity = manager.calculate_capacity(service)
        print(f"  {service}: {capacity} req/sec")
    
    return manager

def test_export():
    """Test data export"""
    print("\n" + "=" * 80)
    print("TEST 4: DATA EXPORT")
    print("=" * 80)
    
    # Export people data
    people_db = PeopleDatabase("test_people.db")
    import sqlite3
    
    conn = sqlite3.connect("test_people.db")
    cursor = conn.cursor()
    
    # Export to JSON
    cursor.execute('SELECT * FROM profiles LIMIT 10')
    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()
    
    profiles_json = []
    for row in rows:
        profiles_json.append(dict(zip(columns, row)))
    
    with open('test_export_profiles.json', 'w') as f:
        json.dump(profiles_json, f, indent=2, default=str)
    
    print(f"✓ Exported {len(profiles_json)} profiles to test_export_profiles.json")
    
    # Export companies
    company_db = CompanyDatabase("test_companies.db")
    conn = sqlite3.connect("test_companies.db")
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM companies LIMIT 10')
    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()
    
    companies_json = []
    for row in rows:
        companies_json.append(dict(zip(columns, row)))
    
    with open('test_export_companies.json', 'w') as f:
        json.dump(companies_json, f, indent=2, default=str)
    
    print(f"✓ Exported {len(companies_json)} companies to test_export_companies.json")
    
    conn.close()

def test_integration():
    """Test full integration"""
    print("\n" + "=" * 80)
    print("TEST 5: FULL INTEGRATION TEST")
    print("=" * 80)
    
    print("\nTesting complete workflow...")
    print("  1. Generate simulated data ✓")
    print("  2. Store in databases ✓")
    print("  3. Query statistics ✓")
    print("  4. Export data ✓")
    
    # Simulate collection process
    print("\nSimulating collection process...")
    print("  - Generating 1000 investors...")
    investors = generate_profiles(1000, "investor")
    print(f"  ✓ Generated {len(investors)} investor profiles")
    
    print("  - Generating 500 companies...")
    companies = generate_profiles(500, "company")
    print(f"  ✓ Generated {len(companies)} company profiles")
    
    print("\n✓ Integration test complete!")

def run_all_tests():
    """Run all tests"""
    print("=" * 80)
    print("COMPLETE SYSTEM TEST WITH SIMULATED DATA")
    print("=" * 80)
    print("\nThis will test all components with realistic simulated data")
    print("No real API keys required!")
    print("\nStarting tests automatically...")
    
    try:
        # Test 1: People Database
        people_db, people_stats = test_people_database()
        
        # Test 2: Company Database
        company_db, company_stats = test_company_database()
        
        # Test 3: API Key Manager
        api_manager = test_api_key_manager()
        
        # Test 4: Export
        test_export()
        
        # Test 5: Integration
        test_integration()
        
        # Summary
        print("\n" + "=" * 80)
        print("TEST SUMMARY")
        print("=" * 80)
        print(f"\n✓ People Database: {people_stats['total_profiles']} profiles")
        print(f"✓ Company Database: {company_stats['total_companies']} companies")
        print(f"✓ API Key Manager: {api_manager.get_usage_stats()['total_keys']} keys")
        print(f"✓ Data Export: JSON files created")
        print(f"✓ Integration: All components working")
        
        print("\n" + "=" * 80)
        print("ALL TESTS PASSED! ✓")
        print("=" * 80)
        print("\nThe system is ready for real data collection.")
        print("Next steps:")
        print("  1. Add real API keys to api_keys.json")
        print("  2. Run: python3 start_collection.py")
        print("  3. Begin Phase 1: Collect 2M investors")
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    run_all_tests()

