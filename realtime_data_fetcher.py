"""
Real-Time Data Fetcher for 10 Billion Profiles
Fetches live data from multiple sources with concurrent processing
"""

import asyncio
import aiohttp
import json
import time
from datetime import datetime
from typing import List, Dict, Optional, Callable
from collections import defaultdict
import hashlib
from api_key_manager import APIKeyManager
from people_profile_framework import PeopleDatabase, PersonProfile
from company_data_framework import CompanyDatabase, Company

class RealTimeDataFetcher:
    """Real-time data fetcher with async/await for concurrent collection"""
    
    def __init__(self, people_db: PeopleDatabase = None, company_db: CompanyDatabase = None):
        self.people_db = people_db or PeopleDatabase("global_people.db")
        self.company_db = company_db or CompanyDatabase("global_companies.db")
        self.api_manager = APIKeyManager("api_keys.json")
        self.session = None
        self.stats = {
            'profiles_fetched': 0,
            'companies_fetched': 0,
            'api_calls': 0,
            'errors': 0,
            'start_time': None,
            'sources': defaultdict(int)
        }
        self.rate_limiter = RateLimiter()
        
    async def __aenter__(self):
        """Async context manager entry"""
        self.session = aiohttp.ClientSession()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session:
            await self.session.close()
    
    async def fetch_from_linkedin(self, query: str, limit: int = 100) -> List[Dict]:
        """Fetch profiles from LinkedIn API (real-time)"""
        await self.rate_limiter.wait('linkedin')
        
        api_key = self.api_manager.get_key('linkedin')
        if not api_key:
            return []
        
        url = "https://api.linkedin.com/v2/people-search"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        params = {
            "keywords": query,
            "count": min(limit, 100)
        }
        
        try:
            async with self.session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    profiles = self._parse_linkedin_profiles(data)
                    self.stats['profiles_fetched'] += len(profiles)
                    self.stats['sources']['linkedin'] += len(profiles)
                    self.stats['api_calls'] += 1
                    return profiles
                elif response.status == 429:
                    self.api_manager.block_key('linkedin', api_key, "Rate limited")
                    await asyncio.sleep(60)  # Wait 1 minute
                    return []
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error fetching from LinkedIn: {e}")
            self.stats['errors'] += 1
            return []
    
    async def fetch_from_crunchbase(self, query: str, limit: int = 100) -> List[Dict]:
        """Fetch investor/executive profiles from Crunchbase (real-time)"""
        await self.rate_limiter.wait('crunchbase')
        
        api_key = self.api_manager.get_key('crunchbase')
        if not api_key:
            return []
        
        url = "https://api.crunchbase.com/v4/searches/organizations"
        headers = {
            "X-cb-user-key": api_key,
            "Content-Type": "application/json"
        }
        data = {
            "query": [
                {
                    "type": "people",
                    "query": {
                        "field": "name",
                        "operator": "contains",
                        "value": query
                    }
                }
            ],
            "limit": min(limit, 100)
        }
        
        try:
            async with self.session.post(url, headers=headers, json=data) as response:
                if response.status == 200:
                    result = await response.json()
                    profiles = self._parse_crunchbase_profiles(result)
                    self.stats['profiles_fetched'] += len(profiles)
                    self.stats['sources']['crunchbase'] += len(profiles)
                    self.stats['api_calls'] += 1
                    return profiles
                elif response.status == 429:
                    self.api_manager.block_key('crunchbase', api_key, "Rate limited")
                    await asyncio.sleep(60)
                    return []
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error fetching from Crunchbase: {e}")
            self.stats['errors'] += 1
            return []
    
    async def fetch_from_opencorporates(self, country: str, limit: int = 1000) -> List[Dict]:
        """Fetch company officers from OpenCorporates (real-time)"""
        await self.rate_limiter.wait('opencorporates')
        
        api_key = self.api_manager.get_key('opencorporates')
        if not api_key:
            return []
        
        jurisdiction = self._get_jurisdiction_code(country)
        url = f"https://api.opencorporates.com/v0.4/officers/search"
        params = {
            "jurisdiction_code": jurisdiction,
            "per_page": min(limit, 100),
            "api_token": api_key
        }
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    profiles = self._parse_opencorporates_officers(data)
                    self.stats['profiles_fetched'] += len(profiles)
                    self.stats['sources']['opencorporates'] += len(profiles)
                    self.stats['api_calls'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error fetching from OpenCorporates: {e}")
            self.stats['errors'] += 1
            return []
    
    async def fetch_from_github(self, query: str, limit: int = 100) -> List[Dict]:
        """Fetch developer profiles from GitHub (real-time)"""
        await self.rate_limiter.wait('github')
        
        api_key = self.api_manager.get_key('github')
        headers = {
            "Accept": "application/vnd.github.v3+json"
        }
        if api_key:
            headers["Authorization"] = f"token {api_key}"
        
        url = "https://api.github.com/search/users"
        params = {
            "q": query,
            "per_page": min(limit, 100)
        }
        
        try:
            async with self.session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    profiles = await self._fetch_github_user_details(data.get('items', []))
                    self.stats['profiles_fetched'] += len(profiles)
                    self.stats['sources']['github'] += len(profiles)
                    self.stats['api_calls'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error fetching from GitHub: {e}")
            self.stats['errors'] += 1
            return []
    
    async def fetch_from_twitter(self, query: str, limit: int = 100) -> List[Dict]:
        """Fetch profiles from Twitter/X API (real-time)"""
        await self.rate_limiter.wait('twitter')
        
        api_key = self.api_manager.get_key('twitter')
        if not api_key:
            return []
        
        # Twitter API v2 structure
        url = "https://api.twitter.com/2/users/search"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        params = {
            "query": query,
            "max_results": min(limit, 100)
        }
        
        try:
            async with self.session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    profiles = self._parse_twitter_profiles(data)
                    self.stats['profiles_fetched'] += len(profiles)
                    self.stats['sources']['twitter'] += len(profiles)
                    self.stats['api_calls'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error fetching from Twitter: {e}")
            self.stats['errors'] += 1
            return []
    
    async def fetch_from_hunter_io(self, domain: str, limit: int = 100) -> List[Dict]:
        """Fetch email profiles from Hunter.io (real-time)"""
        await self.rate_limiter.wait('hunter_io')
        
        api_key = self.api_manager.get_key('hunter_io')
        if not api_key:
            return []
        
        url = "https://api.hunter.io/v2/domain-search"
        params = {
            "domain": domain,
            "api_key": api_key,
            "limit": min(limit, 100)
        }
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    profiles = self._parse_hunter_profiles(data)
                    self.stats['profiles_fetched'] += len(profiles)
                    self.stats['sources']['hunter_io'] += len(profiles)
                    self.stats['api_calls'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error fetching from Hunter.io: {e}")
            self.stats['errors'] += 1
            return []
    
    async def fetch_from_clearbit(self, email: str = None, domain: str = None) -> Optional[Dict]:
        """Fetch enriched profile from Clearbit (real-time)"""
        await self.rate_limiter.wait('clearbit')
        
        api_key = self.api_manager.get_key('clearbit')
        if not api_key:
            return None
        
        if email:
            url = f"https://person.clearbit.com/v2/combined/find"
            params = {"email": email}
        elif domain:
            url = f"https://company.clearbit.com/v2/companies/find"
            params = {"domain": domain}
        else:
            return None
        
        headers = {
            "Authorization": f"Bearer {api_key}"
        }
        
        try:
            async with self.session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    self.stats['api_calls'] += 1
                    return data
                else:
                    self.stats['errors'] += 1
                    return None
        except Exception as e:
            print(f"Error fetching from Clearbit: {e}")
            self.stats['errors'] += 1
            return None
    
    async def fetch_from_multiple_sources(self, query: str, sources: List[str] = None) -> List[Dict]:
        """Fetch from multiple sources concurrently"""
        if sources is None:
            sources = ['linkedin', 'crunchbase', 'github', 'twitter']
        
        tasks = []
        
        if 'linkedin' in sources:
            tasks.append(self.fetch_from_linkedin(query, limit=100))
        if 'crunchbase' in sources:
            tasks.append(self.fetch_from_crunchbase(query, limit=100))
        if 'github' in sources:
            tasks.append(self.fetch_from_github(query, limit=100))
        if 'twitter' in sources:
            tasks.append(self.fetch_from_twitter(query, limit=100))
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        all_profiles = []
        for result in results:
            if isinstance(result, list):
                all_profiles.extend(result)
            elif isinstance(result, Exception):
                print(f"Error in concurrent fetch: {result}")
        
        return all_profiles
    
    async def fetch_investors_real_time(self, country: str = None, limit: int = 1000) -> List[Dict]:
        """Fetch investor profiles in real-time from multiple sources"""
        print(f"\n{'='*80}")
        print(f"Real-Time Investor Fetch: {country or 'Global'}")
        print(f"{'='*80}")
        
        all_profiles = []
        
        # Fetch from multiple sources concurrently
        tasks = []
        
        if country:
            tasks.append(self.fetch_from_opencorporates(country, limit=500))
        
        tasks.append(self.fetch_from_crunchbase("investor", limit=500))
        tasks.append(self.fetch_from_linkedin("investor OR venture capital", limit=500))
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for result in results:
            if isinstance(result, list):
                all_profiles.extend(result)
        
        # Deduplicate
        unique_profiles = self._deduplicate_profiles(all_profiles)
        
        # Save to database
        saved_count = 0
        for profile_data in unique_profiles:
            profile = self._create_profile_from_data(profile_data, country)
            if profile and self.people_db.add_profile(profile):
                saved_count += 1
        
        print(f"\n✓ Fetched {len(unique_profiles)} profiles, saved {saved_count}")
        return unique_profiles
    
    def _parse_linkedin_profiles(self, data: Dict) -> List[Dict]:
        """Parse LinkedIn API response"""
        profiles = []
        elements = data.get('elements', [])
        for element in elements:
            profile = {
                'name': element.get('firstName', '') + ' ' + element.get('lastName', ''),
                'first_name': element.get('firstName'),
                'last_name': element.get('lastName'),
                'linkedin': element.get('profileUrl'),
                'job_title': element.get('headline'),
                'company': element.get('companyName'),
                'location': element.get('location'),
                'source': 'linkedin',
                'source_url': element.get('profileUrl')
            }
            profiles.append(profile)
        return profiles
    
    def _parse_crunchbase_profiles(self, data: Dict) -> List[Dict]:
        """Parse Crunchbase API response"""
        profiles = []
        entities = data.get('entities', [])
        for entity in entities:
            properties = entity.get('properties', {})
            profile = {
                'name': properties.get('name'),
                'job_title': properties.get('title'),
                'company': properties.get('organization_name'),
                'linkedin': properties.get('linkedin'),
                'twitter': properties.get('twitter'),
                'email': properties.get('email'),
                'is_investor': 'investor' in str(properties.get('roles', [])).lower(),
                'source': 'crunchbase',
                'source_url': properties.get('web_path')
            }
            profiles.append(profile)
        return profiles
    
    def _parse_opencorporates_officers(self, data: Dict) -> List[Dict]:
        """Parse OpenCorporates officers response"""
        profiles = []
        results = data.get('results', {}).get('officers', [])
        for officer in results:
            profile = {
                'name': officer.get('officer', {}).get('name'),
                'job_title': officer.get('officer', {}).get('position'),
                'company': officer.get('officer', {}).get('company', {}).get('name'),
                'country': officer.get('officer', {}).get('jurisdiction_code'),
                'source': 'opencorporates',
                'source_url': officer.get('officer', {}).get('opencorporates_url')
            }
            profiles.append(profile)
        return profiles
    
    async def _fetch_github_user_details(self, users: List[Dict]) -> List[Dict]:
        """Fetch detailed GitHub user profiles"""
        profiles = []
        tasks = []
        
        for user in users[:50]:  # Limit concurrent requests
            login = user.get('login')
            if login:
                tasks.append(self._fetch_single_github_user(login))
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for result in results:
            if isinstance(result, dict):
                profiles.append(result)
        
        return profiles
    
    async def _fetch_single_github_user(self, username: str) -> Dict:
        """Fetch single GitHub user profile"""
        api_key = self.api_manager.get_key('github')
        headers = {"Accept": "application/vnd.github.v3+json"}
        if api_key:
            headers["Authorization"] = f"token {api_key}"
        
        url = f"https://api.github.com/users/{username}"
        
        try:
            async with self.session.get(url, headers=headers) as response:
                if response.status == 200:
                    data = await response.json()
                    return {
                        'name': data.get('name'),
                        'email': data.get('email'),
                        'github': data.get('html_url'),
                        'location': data.get('location'),
                        'company': data.get('company'),
                        'blog': data.get('blog'),
                        'bio': data.get('bio'),
                        'source': 'github',
                        'source_url': data.get('html_url')
                    }
        except:
            pass
        return {}
    
    def _parse_twitter_profiles(self, data: Dict) -> List[Dict]:
        """Parse Twitter API response"""
        profiles = []
        users = data.get('data', [])
        for user in users:
            profile = {
                'name': user.get('name'),
                'twitter': f"https://twitter.com/{user.get('username')}",
                'location': user.get('location'),
                'bio': user.get('description'),
                'source': 'twitter',
                'source_url': f"https://twitter.com/{user.get('username')}"
            }
            profiles.append(profile)
        return profiles
    
    def _parse_hunter_profiles(self, data: Dict) -> List[Dict]:
        """Parse Hunter.io API response"""
        profiles = []
        emails = data.get('data', {}).get('emails', [])
        for email_data in emails:
            profile = {
                'name': email_data.get('first_name', '') + ' ' + email_data.get('last_name', ''),
                'first_name': email_data.get('first_name'),
                'last_name': email_data.get('last_name'),
                'email': email_data.get('value'),
                'job_title': email_data.get('position'),
                'company': email_data.get('company'),
                'linkedin': email_data.get('linkedin'),
                'twitter': email_data.get('twitter'),
                'source': 'hunter_io',
                'source_url': email_data.get('sources', [{}])[0].get('uri') if email_data.get('sources') else None
            }
            profiles.append(profile)
        return profiles
    
    def _deduplicate_profiles(self, profiles: List[Dict]) -> List[Dict]:
        """Deduplicate profiles based on email, name, or LinkedIn"""
        seen = set()
        unique = []
        
        for profile in profiles:
            # Create unique key
            key = None
            if profile.get('email'):
                key = profile['email'].lower()
            elif profile.get('linkedin'):
                key = profile['linkedin']
            elif profile.get('name'):
                key = profile['name'].lower()
            
            if key and key not in seen:
                seen.add(key)
                unique.append(profile)
        
        return unique
    
    def _create_profile_from_data(self, data: Dict, country: str = None) -> Optional[PersonProfile]:
        """Create PersonProfile from fetched data"""
        try:
            profile_id = self.people_db.generate_profile_id(
                data.get('name', 'Unknown'),
                data.get('email'),
                data.get('linkedin')
            )
            
            return PersonProfile(
                profile_id=profile_id,
                full_name=data.get('name', 'Unknown'),
                first_name=data.get('first_name'),
                last_name=data.get('last_name'),
                email=data.get('email'),
                phone=data.get('phone'),
                address=data.get('address'),
                city=data.get('city'),
                state=data.get('state'),
                country=country or data.get('country'),
                zip_code=data.get('zip_code'),
                job_title=data.get('job_title'),
                company=data.get('company'),
                industry=data.get('industry'),
                linkedin_url=data.get('linkedin'),
                twitter_url=data.get('twitter'),
                github_url=data.get('github'),
                personal_website=data.get('blog') or data.get('website'),
                is_investor=data.get('is_investor', False),
                is_founder=data.get('is_founder', False),
                is_ceo=data.get('is_ceo', False),
                is_cfo=data.get('is_cfo', False),
                investor_type=data.get('investor_type'),
                investment_focus=data.get('investment_focus'),
                data_source=data.get('source', 'Unknown'),
                source_url=data.get('source_url'),
                last_updated=datetime.now().isoformat(),
                verification_status='Unverified',
                profile_completeness=50.0
            )
        except Exception as e:
            print(f"Error creating profile: {e}")
            return None
    
    def _get_jurisdiction_code(self, country: str) -> str:
        """Get OpenCorporates jurisdiction code"""
        codes = {
            "United States": "us",
            "United Kingdom": "gb",
            "India": "in",
            "Germany": "de",
            "France": "fr",
            "Canada": "ca",
            "Australia": "au"
        }
        return codes.get(country, country.lower()[:2])
    
    def get_stats(self) -> Dict:
        """Get fetching statistics"""
        elapsed = time.time() - self.stats['start_time'] if self.stats['start_time'] else 0
        return {
            **self.stats,
            'elapsed_seconds': elapsed,
            'profiles_per_second': self.stats['profiles_fetched'] / elapsed if elapsed > 0 else 0,
            'api_calls_per_second': self.stats['api_calls'] / elapsed if elapsed > 0 else 0
        }


class RateLimiter:
    """Rate limiter for API calls"""
    
    def __init__(self):
        self.last_call = {}
        self.min_interval = {
            'linkedin': 0.1,  # 10 calls/second max
            'crunchbase': 0.2,  # 5 calls/second max
            'github': 0.1,  # 10 calls/second (5000/hour)
            'twitter': 0.1,  # 10 calls/second
            'hunter_io': 0.1,  # 10 calls/second
            'clearbit': 0.1,  # 10 calls/second
            'opencorporates': 0.1  # 10 calls/second
        }
    
    async def wait(self, service: str):
        """Wait if needed to respect rate limits"""
        if service in self.last_call:
            elapsed = time.time() - self.last_call[service]
            min_interval = self.min_interval.get(service, 0.1)
            if elapsed < min_interval:
                await asyncio.sleep(min_interval - elapsed)
        
        self.last_call[service] = time.time()


async def main():
    """Example usage"""
    print("=" * 80)
    print("REAL-TIME DATA FETCHER - 10 BILLION PROFILES")
    print("=" * 80)
    
    async with RealTimeDataFetcher() as fetcher:
        fetcher.stats['start_time'] = time.time()
        
        # Example 1: Fetch investors
        print("\n1. Fetching investors...")
        investors = await fetcher.fetch_investors_real_time("United States", limit=100)
        
        # Example 2: Fetch from multiple sources
        print("\n2. Fetching from multiple sources...")
        profiles = await fetcher.fetch_from_multiple_sources("CEO", sources=['linkedin', 'crunchbase'])
        
        # Example 3: Fetch GitHub developers
        print("\n3. Fetching GitHub developers...")
        developers = await fetcher.fetch_from_github("location:india", limit=50)
        
        # Print statistics
        stats = fetcher.get_stats()
        print("\n" + "=" * 80)
        print("FETCHING STATISTICS")
        print("=" * 80)
        print(f"Profiles Fetched: {stats['profiles_fetched']:,}")
        print(f"API Calls: {stats['api_calls']:,}")
        print(f"Errors: {stats['errors']:,}")
        print(f"Elapsed Time: {stats['elapsed_seconds']:.2f} seconds")
        print(f"Profiles/Second: {stats['profiles_per_second']:.2f}")
        print(f"\nBy Source:")
        for source, count in stats['sources'].items():
            print(f"  {source}: {count:,}")


if __name__ == "__main__":
    asyncio.run(main())




