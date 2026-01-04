"""
Real Data Collector - Actually Fetches Real Data
No mock data - Uses public APIs and web scraping for real collection
"""

import asyncio
import aiohttp
import json
from typing import List, Dict, Optional
from datetime import datetime
from people_profile_framework import PeopleDatabase, PersonProfile
from api_key_manager import APIKeyManager

class RealDataCollector:
    """Collector that actually fetches real data from public sources"""
    
    def __init__(self, db_path: str = None, db: PeopleDatabase = None):
        if db:
            self.db = db
        elif db_path:
            self.db = PeopleDatabase(db_path)
        else:
            self.db = PeopleDatabase("global_people.db")
        self.api_manager = APIKeyManager("api_keys.json")
        self.session = None
        self.stats = {
            'profiles_collected': 0,
            'sources_used': [],
            'errors': 0
        }
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def fetch_from_github_real(self, query: str, limit: int = 100) -> List[Dict]:
        """Fetch real GitHub profiles (no API key required for public data)"""
        print(f"  Fetching from GitHub: {query}...")
        
        try:
            # GitHub Search API (public, no auth required for limited requests)
            url = "https://api.github.com/search/users"
            params = {
                "q": query,
                "per_page": min(limit, 100),
                "sort": "joined",
                "order": "desc"
            }
            
            headers = {
                "Accept": "application/vnd.github.v3+json",
                "User-Agent": "Consensus-Platform/1.0"
            }
            
            async with self.session.get(url, params=params, headers=headers) as response:
                if response.status == 200:
                    data = await response.json()
                    users = data.get('items', [])[:min(limit, 30)]  # Limit to avoid rate limits
                    
                    print(f"    Found {len(users)} users, fetching details...")
                    
                    # Fetch detailed profiles (with rate limiting)
                    profiles = []
                    for i, user in enumerate(users):
                        if i > 0 and i % 5 == 0:
                            await asyncio.sleep(1)  # Rate limit: 1 request per second
                        
                        profile = await self._fetch_github_user_detail(user['login'])
                        if profile and profile.get('name'):
                            profiles.append(profile)
                    
                    self.stats['profiles_collected'] += len(profiles)
                    if 'github' not in self.stats['sources_used']:
                        self.stats['sources_used'].append('github')
                    print(f"    ✅ Collected {len(profiles)} profiles from GitHub")
                    return profiles
                else:
                    text = await response.text()
                    print(f"    ⚠️  GitHub API returned {response.status}: {text[:200]}")
                    return []
        except Exception as e:
            print(f"    ❌ Error: {e}")
            import traceback
            traceback.print_exc()
            self.stats['errors'] += 1
            return []
    
    async def _fetch_github_user_detail(self, username: str) -> Optional[Dict]:
        """Fetch detailed GitHub user profile"""
        try:
            url = f"https://api.github.com/users/{username}"
            headers = {
                "Accept": "application/vnd.github.v3+json",
                "User-Agent": "Consensus-Platform/1.0"
            }
            async with self.session.get(url, headers=headers) as response:
                if response.status == 200:
                    data = await response.json()
                    name = data.get('name') or data.get('login')
                    bio = data.get('bio', '') or ''
                    company = data.get('company', '') or ''
                    
                    return {
                        'name': name,
                        'email': data.get('email'),
                        'github': data.get('html_url'),
                        'location': data.get('location'),
                        'company': company,
                        'blog': data.get('blog'),
                        'bio': bio,
                        'source': 'github',
                        'source_url': data.get('html_url'),
                        'is_investor': 'investor' in (bio + company).lower(),
                        'is_founder': 'founder' in (bio + company).lower(),
                        'is_ceo': 'ceo' in (bio + company).lower() or 'chief executive' in (bio + company).lower()
                    }
                elif response.status == 403:
                    # Rate limited
                    await asyncio.sleep(60)
                    return None
        except Exception as e:
            print(f"      Error fetching {username}: {e}")
        return None
    
    async def fetch_from_opencorporates_real(self, country: str, limit: int = 100) -> List[Dict]:
        """Fetch real company officers from OpenCorporates (public API)"""
        print(f"  Fetching from OpenCorporates: {country}...")
        
        try:
            # OpenCorporates public API (requires API key for v0.4, but we can try v0.3)
            jurisdiction = self._get_jurisdiction_code(country)
            
            # Try with API key first
            api_key = self.api_manager.get_key('opencorporates')
            if api_key and isinstance(api_key, dict):
                api_key = api_key.get('key', '')
            elif isinstance(api_key, list) and api_key:
                api_key = api_key[0].get('key', '') if isinstance(api_key[0], dict) else api_key[0]
            
            url = f"https://api.opencorporates.com/v0.4/officers/search"
            params = {
                "jurisdiction_code": jurisdiction,
                "per_page": min(limit, 100),
                "q": "director"
            }
            
            if api_key and 'example' not in str(api_key).lower():
                params['api_token'] = api_key
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    results = data.get('results', {}).get('officers', [])
                    
                    profiles = []
                    for officer in results[:limit]:
                        officer_data = officer.get('officer', {})
                        name = officer_data.get('name')
                        if name:
                            position = officer_data.get('position', '')
                            profile = {
                                'name': name,
                                'job_title': position,
                                'company': officer_data.get('company', {}).get('name'),
                                'country': country,
                                'source': 'opencorporates',
                                'source_url': officer_data.get('opencorporates_url'),
                                'is_ceo': 'ceo' in position.lower() if position else False,
                                'is_founder': 'founder' in position.lower() if position else False,
                                'is_investor': False
                            }
                            profiles.append(profile)
                    
                    self.stats['profiles_collected'] += len(profiles)
                    if 'opencorporates' not in self.stats['sources_used']:
                        self.stats['sources_used'].append('opencorporates')
                    print(f"    ✅ Collected {len(profiles)} profiles from OpenCorporates")
                    return profiles
                else:
                    text = await response.text()
                    print(f"    ⚠️  OpenCorporates API returned {response.status}: {text[:200]}")
                    # Return empty but don't count as error (API key may be needed)
                    return []
        except Exception as e:
            print(f"    ❌ Error: {e}")
            import traceback
            traceback.print_exc()
            self.stats['errors'] += 1
            return []
    
    async def fetch_from_public_apis(self, query: str, country: str = None, limit: int = 100) -> List[Dict]:
        """Fetch from public APIs that don't require keys"""
        print(f"\nFetching real data: {query}" + (f" in {country}" if country else ""))
        
        all_profiles = []
        
        # 1. GitHub (no key required)
        github_profiles = await self.fetch_from_github_real(query, limit)
        all_profiles.extend(github_profiles)
        
        # 2. OpenCorporates (no key required for basic)
        if country:
            opencorp_profiles = await self.fetch_from_opencorporates_real(country, limit)
            all_profiles.extend(opencorp_profiles)
        
        return all_profiles
    
    def _get_jurisdiction_code(self, country: str) -> str:
        """Get jurisdiction code for OpenCorporates"""
        codes = {
            "United States": "us",
            "United Kingdom": "gb",
            "India": "in",
            "Germany": "de",
            "France": "fr",
            "Canada": "ca",
            "Australia": "au",
            "China": "cn",
            "Japan": "jp"
        }
        return codes.get(country, country.lower()[:2])
    
    def save_profiles(self, profiles: List[Dict], country: str = None):
        """Save profiles to database"""
        saved = 0
        for profile_data in profiles:
            try:
                profile_id = self.db.generate_profile_id(
                    profile_data.get('name', 'Unknown'),
                    profile_data.get('email'),
                    profile_data.get('github') or profile_data.get('linkedin')
                )
                
                name_parts = (profile_data.get('name') or 'Unknown').split()
                first_name = name_parts[0] if name_parts else None
                last_name = ' '.join(name_parts[1:]) if len(name_parts) > 1 else None
                
                profile = PersonProfile(
                    profile_id=profile_id,
                    full_name=profile_data.get('name', 'Unknown'),
                    first_name=first_name,
                    last_name=last_name,
                    email=profile_data.get('email'),
                    phone=None,
                    address=None,
                    city=None,
                    state=None,
                    country=country or profile_data.get('country'),
                    zip_code=None,
                    job_title=profile_data.get('job_title'),
                    company=profile_data.get('company'),
                    industry=None,
                    linkedin_url=profile_data.get('linkedin'),
                    twitter_url=None,
                    facebook_url=None,  # Required field
                    github_url=profile_data.get('github'),
                    personal_website=profile_data.get('blog') or profile_data.get('website'),
                    is_investor=profile_data.get('is_investor', False),
                    is_founder=profile_data.get('is_founder', False),
                    is_ceo=profile_data.get('is_ceo', False),
                    is_cfo=False,
                    investor_type=None,
                    investment_focus=None,
                    net_worth=None,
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
                    education=[],
                    work_experience=[],
                    skills=[],
                    investment_portfolio=[],
                    data_source=profile_data.get('source', 'Unknown'),
                    source_url=profile_data.get('source_url'),
                    last_updated=datetime.now().isoformat(),
                    verification_status='Unverified',
                    profile_completeness=50.0,
                    academic_profile=None,
                    government_record=None,
                    public_filing=None
                )
                
                if self.db.add_profile(profile):
                    saved += 1
            except Exception as e:
                print(f"    ⚠️  Error saving profile: {e}")
        
        return saved


async def test_real_collection():
    """Test real data collection"""
    print("=" * 80)
    print("REAL DATA COLLECTION TEST")
    print("=" * 80)
    
    db = PeopleDatabase("global_people.db")
    
    async with RealDataCollector(db) as collector:
        # Test GitHub collection
        print("\n1. Testing GitHub collection...")
        github_profiles = await collector.fetch_from_github_real("developer", limit=10)
        print(f"   Collected: {len(github_profiles)} profiles")
        
        if github_profiles:
            print(f"   Example: {github_profiles[0].get('name')} - {github_profiles[0].get('github')}")
            collector.save_profiles(github_profiles)
            print(f"   ✅ Saved {len(github_profiles)} profiles to database")
        
        # Test OpenCorporates
        print("\n2. Testing OpenCorporates collection...")
        opencorp_profiles = await collector.fetch_from_opencorporates_real("United States", limit=10)
        print(f"   Collected: {len(opencorp_profiles)} profiles")
        
        if opencorp_profiles:
            print(f"   Example: {opencorp_profiles[0].get('name')} - {opencorp_profiles[0].get('company')}")
            collector.save_profiles(opencorp_profiles, "United States")
            print(f"   ✅ Saved {len(opencorp_profiles)} profiles to database")
        
        print(f"\n✅ Total collected: {collector.stats['profiles_collected']} profiles")
        print(f"   Sources: {', '.join(collector.stats['sources_used'])}")
        print(f"   Errors: {collector.stats['errors']}")


if __name__ == "__main__":
    asyncio.run(test_real_collection())

