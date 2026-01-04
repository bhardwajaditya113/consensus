"""
Distributed Collection System - Distribute work across multiple nodes
"""

import redis
from celery import Celery
from typing import List, Dict
import json
from datetime import datetime
from api_key_manager import APIKeyManager
from people_profile_framework import PeopleDatabase, PersonProfile
from company_data_framework import CompanyDatabase, Company

# Redis connection
redis_client = redis.Redis(host='localhost', port=6379, db=0)

# Celery app
app = Celery('collector')
app.config_from_object('celeryconfig')

# Initialize managers
api_manager = APIKeyManager()
people_db = PeopleDatabase()
company_db = CompanyDatabase()

@app.task
def collect_investors_for_country(country: str, limit: int = 1000):
    """Collect investors for a specific country"""
    print(f"Collecting investors for {country}...")
    
    # Get API keys
    crunchbase_key = api_manager.get_key("crunchbase")
    pitchbook_key = api_manager.get_key("pitchbook")
    
    # Collect from Crunchbase
    if crunchbase_key:
        investors = collect_from_crunchbase(country, crunchbase_key, limit)
        for investor_data in investors:
            profile = create_investor_profile(investor_data, country)
            if profile:
                people_db.add_profile(profile)
    
    # Collect from PitchBook
    if pitchbook_key:
        investors = collect_from_pitchbook(country, pitchbook_key, limit)
        for investor_data in investors:
            profile = create_investor_profile(investor_data, country)
            if profile:
                people_db.add_profile(profile)
    
    return f"Collected investors for {country}"

@app.task
def collect_companies_for_country(country: str, industry: str, limit: int = 1000):
    """Collect companies for a specific country and industry"""
    print(f"Collecting companies for {country}, {industry}...")
    
    # Get API keys
    opencorp_key = api_manager.get_key("opencorporates")
    linkedin_key = api_manager.get_key("linkedin")
    
    # Collect from OpenCorporates
    if opencorp_key:
        companies = collect_from_opencorporates(country, opencorp_key, limit)
        for company_data in companies:
            company = create_company_from_data(company_data, country, industry)
            if company:
                company_db.add_company(company)
    
    return f"Collected companies for {country}, {industry}"

@app.task
def collect_profiles_from_linkedin(query: str, limit: int = 100):
    """Collect profiles from LinkedIn"""
    print(f"Collecting LinkedIn profiles: {query}...")
    
    linkedin_key = api_manager.get_key("linkedin")
    if not linkedin_key:
        return "No LinkedIn API key available"
    
    # Collect from LinkedIn API
    profiles = collect_from_linkedin_api(query, linkedin_key, limit)
    
    for profile_data in profiles:
        profile = create_profile_from_linkedin(profile_data)
        if profile:
            people_db.add_profile(profile)
    
    return f"Collected {len(profiles)} LinkedIn profiles"

def collect_from_crunchbase(country: str, api_key: str, limit: int) -> List[Dict]:
    """Collect investors from Crunchbase API"""
    # Implementation for Crunchbase API
    # This is a template - implement actual API calls
    print(f"  Collecting from Crunchbase: {country}")
    return []

def collect_from_pitchbook(country: str, api_key: str, limit: int) -> List[Dict]:
    """Collect investors from PitchBook API"""
    # Implementation for PitchBook API
    print(f"  Collecting from PitchBook: {country}")
    return []

def collect_from_opencorporates(country: str, api_key: str, limit: int) -> List[Dict]:
    """Collect companies from OpenCorporates API"""
    # Implementation for OpenCorporates API
    print(f"  Collecting from OpenCorporates: {country}")
    return []

def collect_from_linkedin_api(query: str, api_key: str, limit: int) -> List[Dict]:
    """Collect profiles from LinkedIn API"""
    # Implementation for LinkedIn API
    print(f"  Collecting from LinkedIn: {query}")
    return []

def create_investor_profile(data: Dict, country: str) -> PersonProfile:
    """Create PersonProfile from investor data"""
    from people_profile_framework import PersonProfile
    import hashlib
    
    profile_id = hashlib.md5(f"{data.get('name', '')}_{country}".encode()).hexdigest()[:16]
    
    return PersonProfile(
        profile_id=profile_id,
        full_name=data.get('name', 'Unknown'),
        first_name=data.get('first_name'),
        last_name=data.get('last_name'),
        email=data.get('email'),
        phone=data.get('phone'),
        address=None,
        city=data.get('city'),
        state=data.get('state'),
        country=country,
        zip_code=None,
        job_title=data.get('title'),
        company=data.get('company'),
        industry=data.get('industry'),
        linkedin_url=data.get('linkedin'),
        twitter_url=data.get('twitter'),
        facebook_url=None,
        github_url=None,
        personal_website=data.get('website'),
        is_investor=True,
        is_founder=data.get('is_founder', False),
        is_ceo=False,
        is_cfo=False,
        investor_type=data.get('investor_type'),
        investment_focus=data.get('investment_focus'),
        net_worth=data.get('net_worth'),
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
        education=data.get('education', []),
        work_experience=data.get('work_experience', []),
        skills=data.get('skills', []),
        investment_portfolio=data.get('investment_portfolio', []),
        data_source="Crunchbase/PitchBook",
        source_url=None,
        last_updated=datetime.now().isoformat(),
        verification_status='Unverified',
        profile_completeness=calculate_completeness(data),
        academic_profile=None,
        government_record=None,
        public_filing=None
    )

def create_profile_from_linkedin(data: Dict) -> PersonProfile:
    """Create PersonProfile from LinkedIn data"""
    # Similar to create_investor_profile but for LinkedIn
    pass

def create_company_from_data(data: Dict, country: str, industry: str):
    """Create Company from data"""
    from company_data_framework import Company
    import hashlib
    
    company_id = hashlib.md5(f"{data.get('name', '')}_{country}".encode()).hexdigest()[:12]
    
    return Company(
        company_id=company_id,
        name=data.get('name', 'Unknown'),
        country=country,
        industry=industry,
        subindustry=data.get('subindustry', ''),
        company_type=data.get('type', 'Company'),
        founded_year=data.get('founded_year'),
        website=data.get('website'),
        revenue=data.get('revenue'),
        employees=data.get('employees'),
        status=data.get('status', 'Active'),
        founder_name=data.get('founder', {}).get('name'),
        founder_linkedin=data.get('founder', {}).get('linkedin'),
        founder_email=data.get('founder', {}).get('email'),
        ceo_name=data.get('ceo', {}).get('name'),
        ceo_linkedin=data.get('ceo', {}).get('linkedin'),
        ceo_email=data.get('ceo', {}).get('email'),
        cfo_name=data.get('cfo', {}).get('name'),
        cfo_linkedin=data.get('cfo', {}).get('linkedin'),
        cfo_email=data.get('cfo', {}).get('email'),
        investors=data.get('investors', []),
        data_source=data.get('source', 'Unknown'),
        last_updated=datetime.now().isoformat(),
        verification_status='Unverified'
    )

def calculate_completeness(data: Dict) -> float:
    """Calculate profile completeness"""
    fields = ['name', 'email', 'phone', 'linkedin', 'company', 'title']
    filled = sum(1 for field in fields if data.get(field))
    return (filled / len(fields)) * 100

def distribute_work():
    """Distribute collection work across nodes"""
    countries = [
        "United States", "China", "United Kingdom", "Germany", "France",
        "Japan", "India", "Canada", "Australia", "Singapore"
    ]
    
    industries = [
        "Software and Internet", "Financial Services", "Manufacturing",
        "Healthcare", "Energy and Utilities"
    ]
    
    # Distribute investor collection
    for country in countries:
        collect_investors_for_country.delay(country, limit=1000)
    
    # Distribute company collection
    for country in countries:
        for industry in industries:
            collect_companies_for_country.delay(country, industry, limit=1000)
    
    print(f"✓ Distributed {len(countries)} countries × {len(industries)} industries = {len(countries) * len(industries)} tasks")

if __name__ == "__main__":
    print("=" * 80)
    print("DISTRIBUTED COLLECTION SYSTEM")
    print("=" * 80)
    
    print("\nSetting up distributed collection...")
    print("  - Redis for task queue")
    print("  - Celery for distributed tasks")
    print("  - Multiple workers for parallel processing")
    
    print("\n✓ Distributed collection system ready!")
    print("\nNext steps:")
    print("  1. Install Redis: sudo apt-get install redis-server")
    print("  2. Install Celery: pip install celery redis")
    print("  3. Start Redis: redis-server")
    print("  4. Start Celery worker: celery -A distributed_collector worker --loglevel=info")
    print("  5. Run distribute_work() to start collection")




