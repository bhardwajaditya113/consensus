"""
Real-Time Web Scraper for Public Data Sources
Legal and ethical scraping with rate limiting
"""

import asyncio
import aiohttp
from bs4 import BeautifulSoup
import time
from typing import List, Dict, Optional
from urllib.parse import urljoin, urlparse
import re
from datetime import datetime

class RealTimeWebScraper:
    """Real-time web scraper for public data sources"""
    
    def __init__(self):
        self.session = None
        self.rate_limiter = {}
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        ]
        self.stats = {
            'pages_scraped': 0,
            'profiles_extracted': 0,
            'errors': 0
        }
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            headers={'User-Agent': self.user_agents[0]}
        )
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def scrape_google_scholar(self, query: str, limit: int = 100) -> List[Dict]:
        """Scrape Google Scholar profiles (respectful, rate-limited)"""
        await self._rate_limit('google_scholar')
        
        url = "https://scholar.google.com/citations"
        params = {
            "view_op": "search_authors",
            "mauthors": query,
            "hl": "en"
        }
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    html = await response.text()
                    profiles = self._parse_google_scholar(html)
                    self.stats['profiles_extracted'] += len(profiles)
                    self.stats['pages_scraped'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error scraping Google Scholar: {e}")
            self.stats['errors'] += 1
            return []
    
    async def scrape_angellist(self, query: str, limit: int = 100) -> List[Dict]:
        """Scrape AngelList profiles (investors, startups)"""
        await self._rate_limit('angellist')
        
        url = f"https://angel.co/search"
        params = {
            "q": query,
            "type": "Users"
        }
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    html = await response.text()
                    profiles = self._parse_angellist(html)
                    self.stats['profiles_extracted'] += len(profiles)
                    self.stats['pages_scraped'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error scraping AngelList: {e}")
            self.stats['errors'] += 1
            return []
    
    async def scrape_government_registry(self, country: str, query: str = None) -> List[Dict]:
        """Scrape government business registries (public data only)"""
        await self._rate_limit('government')
        
        # Country-specific registry URLs
        registries = {
            "United States": "https://www.sec.gov/cgi-bin/browse-edgar",
            "United Kingdom": "https://beta.companieshouse.gov.uk/search",
            "India": "https://www.mca.gov.in/mcafoportal/",
            "Germany": "https://www.handelsregister.de/",
            "France": "https://www.infogreffe.fr/"
        }
        
        if country not in registries:
            return []
        
        url = registries[country]
        params = {"q": query} if query else {}
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    html = await response.text()
                    profiles = self._parse_government_registry(html, country)
                    self.stats['profiles_extracted'] += len(profiles)
                    self.stats['pages_scraped'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error scraping government registry: {e}")
            self.stats['errors'] += 1
            return []
    
    async def scrape_researchgate(self, query: str, limit: int = 100) -> List[Dict]:
        """Scrape ResearchGate profiles"""
        await self._rate_limit('researchgate')
        
        url = "https://www.researchgate.net/search"
        params = {
            "q": query,
            "type": "researcher"
        }
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    html = await response.text()
                    profiles = self._parse_researchgate(html)
                    self.stats['profiles_extracted'] += len(profiles)
                    self.stats['pages_scraped'] += 1
                    return profiles
                else:
                    self.stats['errors'] += 1
                    return []
        except Exception as e:
            print(f"Error scraping ResearchGate: {e}")
            self.stats['errors'] += 1
            return []
    
    def _parse_google_scholar(self, html: str) -> List[Dict]:
        """Parse Google Scholar HTML"""
        profiles = []
        soup = BeautifulSoup(html, 'html.parser')
        
        # Find author profiles
        author_divs = soup.find_all('div', class_='gs_ai')
        for div in author_divs:
            name_elem = div.find('h3', class_='gs_ai_name')
            if name_elem:
                name = name_elem.get_text(strip=True)
                link = name_elem.find('a')
                profile_url = link['href'] if link else None
                
                affiliation_elem = div.find('div', class_='gs_ai_aff')
                affiliation = affiliation_elem.get_text(strip=True) if affiliation_elem else None
                
                email_elem = div.find('div', class_='gs_ai_eml')
                email = email_elem.get_text(strip=True) if email_elem else None
                
                profiles.append({
                    'name': name,
                    'email': email,
                    'company': affiliation,
                    'academic_profile': True,
                    'source': 'google_scholar',
                    'source_url': profile_url
                })
        
        return profiles
    
    def _parse_angellist(self, html: str) -> List[Dict]:
        """Parse AngelList HTML"""
        profiles = []
        soup = BeautifulSoup(html, 'html.parser')
        
        # Find user profiles (structure may vary)
        user_cards = soup.find_all('div', class_=re.compile('user|profile'))
        for card in user_cards:
            name_elem = card.find('a', class_=re.compile('name|title'))
            if name_elem:
                name = name_elem.get_text(strip=True)
                link = name_elem.get('href')
                
                title_elem = card.find('div', class_=re.compile('title|role'))
                title = title_elem.get_text(strip=True) if title_elem else None
                
                profiles.append({
                    'name': name,
                    'job_title': title,
                    'is_investor': 'investor' in str(card).lower(),
                    'source': 'angellist',
                    'source_url': link
                })
        
        return profiles
    
    def _parse_government_registry(self, html: str, country: str) -> List[Dict]:
        """Parse government registry HTML"""
        profiles = []
        soup = BeautifulSoup(html, 'html.parser')
        
        # Country-specific parsing (structure varies)
        if country == "United States":
            # SEC EDGAR structure
            filings = soup.find_all('tr', class_=re.compile('filing|company'))
            for filing in filings:
                name_elem = filing.find('a')
                if name_elem:
                    name = name_elem.get_text(strip=True)
                    profiles.append({
                        'name': name,
                        'country': country,
                        'source': 'sec_edgar',
                        'source_url': name_elem.get('href')
                    })
        
        return profiles
    
    def _parse_researchgate(self, html: str) -> List[Dict]:
        """Parse ResearchGate HTML"""
        profiles = []
        soup = BeautifulSoup(html, 'html.parser')
        
        # Find researcher profiles
        researcher_divs = soup.find_all('div', class_=re.compile('researcher|profile'))
        for div in researcher_divs:
            name_elem = div.find('a', class_=re.compile('name|title'))
            if name_elem:
                name = name_elem.get_text(strip=True)
                link = name_elem.get('href')
                
                affiliation_elem = div.find('div', class_=re.compile('affiliation|institution'))
                affiliation = affiliation_elem.get_text(strip=True) if affiliation_elem else None
                
                profiles.append({
                    'name': name,
                    'company': affiliation,
                    'academic_profile': True,
                    'source': 'researchgate',
                    'source_url': link
                })
        
        return profiles
    
    async def _rate_limit(self, source: str):
        """Rate limit for scraping"""
        if source not in self.rate_limiter:
            self.rate_limiter[source] = time.time()
        else:
            elapsed = time.time() - self.rate_limiter[source]
            min_interval = 2.0  # 2 seconds between requests
            if elapsed < min_interval:
                await asyncio.sleep(min_interval - elapsed)
            self.rate_limiter[source] = time.time()


async def main():
    """Example usage"""
    print("=" * 80)
    print("REAL-TIME WEB SCRAPER")
    print("=" * 80)
    
    async with RealTimeWebScraper() as scraper:
        # Scrape Google Scholar
        print("\n1. Scraping Google Scholar...")
        scholars = await scraper.scrape_google_scholar("machine learning", limit=50)
        print(f"   Found {len(scholars)} profiles")
        
        # Scrape ResearchGate
        print("\n2. Scraping ResearchGate...")
        researchers = await scraper.scrape_researchgate("AI researcher", limit=50)
        print(f"   Found {len(researchers)} profiles")
        
        print(f"\n✓ Scraped {scraper.stats['pages_scraped']} pages")
        print(f"✓ Extracted {scraper.stats['profiles_extracted']} profiles")


if __name__ == "__main__":
    asyncio.run(main())




