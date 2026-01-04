"""
Master script for collecting company data from multiple sources
Target: Extract companies from 195 countries with founder/CEO/CFO/investor data
"""

import json
import time
import requests
from company_data_framework import CompanyDatabase, Company, DataCollector
from datetime import datetime
import csv
from pathlib import Path

class MultiSourceCollector(DataCollector):
    """Collector that aggregates data from multiple sources"""
    
    def __init__(self, db: CompanyDatabase):
        super().__init__(db)
        self.sources_config = self.load_sources_config()
        self.collected_count = 0
        self.errors = []
    
    def load_sources_config(self):
        """Load data sources configuration"""
        try:
            with open('data_sources_config.json', 'r') as f:
                return json.load(f)
        except:
            return {}
    
    def collect_from_government_registry(self, country: str, limit: int = 1000):
        """Collect from government business registries"""
        print(f"  Collecting from government registries for {country}...")
        
        # Country-specific registry URLs
        registries = {
            "United States": "https://www.sec.gov/edgar/searchedgar/companysearch.html",
            "United Kingdom": "https://beta.companieshouse.gov.uk/",
            "India": "https://www.mca.gov.in/",
            "Germany": "https://www.handelsregister.de/",
            "France": "https://www.infogreffe.fr/",
            "Australia": "https://asic.gov.au/",
            "Canada": "https://www.ic.gc.ca/app/scr/cc/CorporationsCanada/",
        }
        
        if country not in registries:
            print(f"    ⚠ No registry URL configured for {country}")
            return []
        
        # Note: Actual implementation would require web scraping or API access
        # This is a framework for the structure
        companies = []
        print(f"    ✓ Registry found for {country}")
        return companies
    
    def collect_from_opencorporates(self, country: str, limit: int = 1000):
        """Collect from OpenCorporates API"""
        print(f"  Collecting from OpenCorporates for {country}...")
        
        # OpenCorporates API endpoint
        # Note: Requires API key - this is a framework
        api_key = ""  # Would be loaded from config
        if not api_key:
            print(f"    ⚠ OpenCorporates API key not configured")
            return []
        
        try:
            # Example API call structure
            url = f"https://api.opencorporates.com/v0.4/companies/search"
            params = {
                "q": "",
                "jurisdiction_code": self.get_jurisdiction_code(country),
                "per_page": min(limit, 100),
                "api_token": api_key
            }
            
            # response = requests.get(url, params=params, timeout=30)
            # data = response.json()
            
            print(f"    ✓ OpenCorporates API structure ready")
            return []
        except Exception as e:
            print(f"    ✗ Error: {e}")
            return []
    
    def collect_from_crunchbase(self, country: str, limit: int = 1000):
        """Collect from Crunchbase (requires API key)"""
        print(f"  Collecting from Crunchbase for {country}...")
        
        api_key = ""  # Would be loaded from config
        if not api_key:
            print(f"    ⚠ Crunchbase API key not configured")
            return []
        
        # Crunchbase API structure
        print(f"    ✓ Crunchbase API structure ready")
        return []
    
    def collect_from_google_places(self, country: str, industry: str, limit: int = 1000):
        """Collect businesses from Google Places API"""
        print(f"  Collecting from Google Places for {country}, {industry}...")
        
        api_key = ""  # Would be loaded from config
        if not api_key:
            print(f"    ⚠ Google Places API key not configured")
            return []
        
        # Google Places API structure
        print(f"    ✓ Google Places API structure ready")
        return []
    
    def get_jurisdiction_code(self, country: str) -> str:
        """Get jurisdiction code for OpenCorporates"""
        codes = {
            "United States": "us",
            "United Kingdom": "gb",
            "India": "in",
            "Germany": "de",
            "France": "fr",
            "Australia": "au",
            "Canada": "ca",
            "China": "cn",
            "Japan": "jp",
            "Brazil": "br",
        }
        return codes.get(country, country.lower()[:2])
    
    def collect_for_country(self, country: str, industries: list = None):
        """Collect all companies for a specific country"""
        print(f"\n{'='*80}")
        print(f"Collecting data for: {country}")
        print(f"{'='*80}")
        
        if industries is None:
            industries = list(self.industries.keys())
        
        total_collected = 0
        
        for industry in industries:
            print(f"\n  Industry: {industry}")
            subindustries = self.industries.get(industry, {}).get('subindustries', [])
            
            for subindustry in subindustries[:5]:  # Limit for demo
                print(f"    Subindustry: {subindustry}")
                
                # Try multiple sources
                companies = []
                
                # 1. Government registries
                companies.extend(self.collect_from_government_registry(country, limit=100))
                
                # 2. OpenCorporates
                companies.extend(self.collect_from_opencorporates(country, limit=100))
                
                # 3. Google Places (for local businesses)
                companies.extend(self.collect_from_google_places(country, subindustry, limit=100))
                
                # Process and add companies
                for company_data in companies:
                    company = self.create_company_from_data(company_data, country, industry, subindustry)
                    if company:
                        if self.db.add_company(company):
                            total_collected += 1
                            self.collected_count += 1
                
                time.sleep(0.5)  # Rate limiting
        
        print(f"\n  ✓ Collected {total_collected} companies for {country}")
        return total_collected
    
    def create_company_from_data(self, data: dict, country: str, industry: str, subindustry: str) -> Company:
        """Create Company object from collected data"""
        try:
            company_id = self.generate_company_id(
                data.get('name', 'Unknown'),
                country
            )
            
            return Company(
                company_id=company_id,
                name=data.get('name', 'Unknown Company'),
                country=country,
                industry=industry,
                subindustry=subindustry,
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
        except Exception as e:
            print(f"    ✗ Error creating company: {e}")
            return None
    
    def export_to_csv(self, filename: str = "companies_export.csv"):
        """Export all companies to CSV"""
        print(f"\nExporting to CSV: {filename}...")
        
        conn = self.db.db_path
        import sqlite3
        conn_db = sqlite3.connect(conn)
        cursor = conn_db.cursor()
        
        # Get all companies with leadership
        query = '''
            SELECT 
                c.company_id, c.name, c.country, c.industry, c.subindustry,
                c.company_type, c.website, c.status,
                GROUP_CONCAT(DISTINCT l1.name) as founders,
                GROUP_CONCAT(DISTINCT l2.name) as ceos,
                GROUP_CONCAT(DISTINCT l3.name) as cfos,
                COUNT(DISTINCT i.id) as investor_count
            FROM companies c
            LEFT JOIN leadership l1 ON c.company_id = l1.company_id AND l1.role = 'Founder'
            LEFT JOIN leadership l2 ON c.company_id = l2.company_id AND l2.role = 'CEO'
            LEFT JOIN leadership l3 ON c.company_id = l3.company_id AND l3.role = 'CFO'
            LEFT JOIN investors i ON c.company_id = i.company_id
            GROUP BY c.company_id
        '''
        
        cursor.execute(query)
        rows = cursor.fetchall()
        
        # Write to CSV
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                'Company ID', 'Name', 'Country', 'Industry', 'Subindustry',
                'Type', 'Website', 'Status', 'Founders', 'CEOs', 'CFOs', 'Investor Count'
            ])
            writer.writerows(rows)
        
        conn_db.close()
        print(f"  ✓ Exported {len(rows)} companies to {filename}")

def main():
    """Main collection function"""
    print("=" * 80)
    print("GLOBAL COMPANY DATA COLLECTION SYSTEM")
    print("=" * 80)
    print("Target: 1000 crores population coverage")
    print("Scope: 195 countries, all industries")
    print("Data: Company, Founder, CEO, CFO, Investors")
    print()
    
    # Initialize
    db = CompanyDatabase("global_companies.db")
    collector = MultiSourceCollector(db)
    
    # Collection strategy
    print("\nCollection Strategy:")
    print("  1. Start with major economies")
    print("  2. Use multiple data sources per country")
    print("  3. Prioritize companies with leadership data")
    print("  4. Validate and deduplicate")
    print()
    
    # Priority countries for initial collection
    priority_countries = [
        "United States", "China", "India", "Japan", "Germany",
        "United Kingdom", "France", "Brazil", "Italy", "Canada"
    ]
    
    print(f"Starting collection for {len(priority_countries)} priority countries...")
    print("Note: This is a framework. Actual collection requires API keys and access.")
    print()
    
    # For demonstration, show the structure
    for country in priority_countries[:3]:  # Demo with 3 countries
        collector.collect_for_country(country)
    
    # Get statistics
    stats = db.get_statistics()
    print("\n" + "=" * 80)
    print("COLLECTION STATISTICS")
    print("=" * 80)
    print(f"Total Companies: {stats['total_companies']}")
    print(f"Companies with Founders: {stats['with_founders']}")
    print(f"Companies with CEOs: {stats['with_ceos']}")
    print(f"Companies with CFOs: {stats['with_cfos']}")
    print(f"Companies with Investors: {stats['with_investors']}")
    
    # Export
    collector.export_to_csv("companies_sample.csv")
    
    print("\n" + "=" * 80)
    print("NEXT STEPS:")
    print("=" * 80)
    print("1. Configure API keys in data_sources_config.json")
    print("2. Set up web scraping for government registries")
    print("3. Implement country-specific collectors")
    print("4. Set up automated collection schedule")
    print("5. Scale to all 195 countries")

if __name__ == "__main__":
    main()





