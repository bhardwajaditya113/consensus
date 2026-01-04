"""
Global Company Data Collection Framework
Target: Extract all companies, businesses, organizations from 195 countries
Population Scale: 1000 crores (10 billion)
Data Points: Company name, Founder, CEO, CFO, Investors
"""

import json
import csv
import sqlite3
from datetime import datetime
from typing import Dict, List, Optional
import requests
from dataclasses import dataclass, asdict
from pathlib import Path

@dataclass
class Company:
    """Company data structure"""
    company_id: str
    name: str
    country: str
    industry: str
    subindustry: str
    company_type: str  # Company, Business, Organization, Group, Venture, Gig, etc.
    founded_year: Optional[int]
    website: Optional[str]
    revenue: Optional[str]
    employees: Optional[int]
    status: str  # Active, Inactive, Acquired, etc.
    
    # Leadership
    founder_name: Optional[str]
    founder_linkedin: Optional[str]
    founder_email: Optional[str]
    
    ceo_name: Optional[str]
    ceo_linkedin: Optional[str]
    ceo_email: Optional[str]
    
    cfo_name: Optional[str]
    cfo_linkedin: Optional[str]
    cfo_email: Optional[str]
    
    # Investors
    investors: List[Dict]  # [{"name": "", "type": "", "investment_amount": "", "date": ""}]
    
    # Metadata
    data_source: str
    last_updated: str
    verification_status: str  # Verified, Unverified, Pending

class CompanyDatabase:
    """Database manager for company data"""
    
    def __init__(self, db_path: str = "global_companies.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Companies table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS companies (
                company_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                country TEXT,
                industry TEXT,
                subindustry TEXT,
                company_type TEXT,
                founded_year INTEGER,
                website TEXT,
                revenue TEXT,
                employees INTEGER,
                status TEXT,
                data_source TEXT,
                last_updated TEXT,
                verification_status TEXT
            )
        ''')
        
        # Leadership table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS leadership (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_id TEXT,
                role TEXT,  -- Founder, CEO, CFO
                name TEXT,
                linkedin TEXT,
                email TEXT,
                FOREIGN KEY (company_id) REFERENCES companies(company_id)
            )
        ''')
        
        # Investors table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS investors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_id TEXT,
                investor_name TEXT,
                investor_type TEXT,  -- VC, Angel, Corporate, etc.
                investment_amount TEXT,
                investment_date TEXT,
                FOREIGN KEY (company_id) REFERENCES companies(company_id)
            )
        ''')
        
        # Indexes for performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_country ON companies(country)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_industry ON companies(industry)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_company_type ON companies(company_type)')
        
        conn.commit()
        conn.close()
        print(f"✓ Database initialized: {self.db_path}")
    
    def add_company(self, company: Company):
        """Add company to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Insert company
            cursor.execute('''
                INSERT OR REPLACE INTO companies VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                company.company_id, company.name, company.country, company.industry,
                company.subindustry, company.company_type, company.founded_year,
                company.website, company.revenue, company.employees, company.status,
                company.data_source, company.last_updated, company.verification_status
            ))
            
            # Insert leadership
            for role, name, linkedin, email in [
                ('Founder', company.founder_name, company.founder_linkedin, company.founder_email),
                ('CEO', company.ceo_name, company.ceo_linkedin, company.ceo_email),
                ('CFO', company.cfo_name, company.cfo_linkedin, company.cfo_email)
            ]:
                if name:
                    cursor.execute('''
                        INSERT OR REPLACE INTO leadership (company_id, role, name, linkedin, email)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (company.company_id, role, name, linkedin, email))
            
            # Insert investors
            for investor in company.investors:
                cursor.execute('''
                    INSERT INTO investors (company_id, investor_name, investor_type, investment_amount, investment_date)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    company.company_id,
                    investor.get('name', ''),
                    investor.get('type', ''),
                    investor.get('investment_amount', ''),
                    investor.get('date', '')
                ))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding company {company.company_id}: {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
    
    def get_statistics(self):
        """Get database statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        stats = {
            'total_companies': cursor.execute('SELECT COUNT(*) FROM companies').fetchone()[0],
            'by_country': dict(cursor.execute('SELECT country, COUNT(*) FROM companies GROUP BY country').fetchall()),
            'by_industry': dict(cursor.execute('SELECT industry, COUNT(*) FROM companies GROUP BY industry').fetchall()),
            'by_type': dict(cursor.execute('SELECT company_type, COUNT(*) FROM companies GROUP BY company_type').fetchall()),
            'with_founders': cursor.execute('SELECT COUNT(DISTINCT company_id) FROM leadership WHERE role="Founder"').fetchone()[0],
            'with_ceos': cursor.execute('SELECT COUNT(DISTINCT company_id) FROM leadership WHERE role="CEO"').fetchone()[0],
            'with_cfos': cursor.execute('SELECT COUNT(DISTINCT company_id) FROM leadership WHERE role="CFO"').fetchone()[0],
            'with_investors': cursor.execute('SELECT COUNT(DISTINCT company_id) FROM investors').fetchone()[0],
        }
        
        conn.close()
        return stats

class DataCollector:
    """Base class for data collection from various sources"""
    
    def __init__(self, db: CompanyDatabase):
        self.db = db
        self.countries = self.load_countries()
        self.industries = self.load_industries()
    
    def load_countries(self) -> List[str]:
        """Load list of 195 countries"""
        # Using UN member states
        return [
            "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Antigua and Barbuda",
            "Argentina", "Armenia", "Australia", "Austria", "Azerbaijan", "Bahamas", "Bahrain",
            "Bangladesh", "Barbados", "Belarus", "Belgium", "Belize", "Benin", "Bhutan",
            "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei", "Bulgaria",
            "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Canada",
            "Central African Republic", "Chad", "Chile", "China", "Colombia", "Comoros",
            "Congo", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czech Republic",
            "Democratic Republic of the Congo", "Denmark", "Djibouti", "Dominica",
            "Dominican Republic", "Ecuador", "Egypt", "El Salvador", "Equatorial Guinea",
            "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland", "France",
            "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Grenada",
            "Guatemala", "Guinea", "Guinea-Bissau", "Guyana", "Haiti", "Honduras",
            "Hungary", "Iceland", "India", "Indonesia", "Iran", "Iraq", "Ireland",
            "Israel", "Italy", "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya",
            "Kiribati", "Kuwait", "Kyrgyzstan", "Laos", "Latvia", "Lebanon", "Lesotho",
            "Liberia", "Libya", "Liechtenstein", "Lithuania", "Luxembourg", "Madagascar",
            "Malawi", "Malaysia", "Maldives", "Mali", "Malta", "Marshall Islands",
            "Mauritania", "Mauritius", "Mexico", "Micronesia", "Moldova", "Monaco",
            "Mongolia", "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia",
            "Nauru", "Nepal", "Netherlands", "New Zealand", "Nicaragua", "Niger",
            "Nigeria", "North Korea", "North Macedonia", "Norway", "Oman", "Pakistan",
            "Palau", "Palestine", "Panama", "Papua New Guinea", "Paraguay", "Peru",
            "Philippines", "Poland", "Portugal", "Qatar", "Romania", "Russia", "Rwanda",
            "Saint Kitts and Nevis", "Saint Lucia", "Saint Vincent and the Grenadines",
            "Samoa", "San Marino", "Sao Tome and Principe", "Saudi Arabia", "Senegal",
            "Serbia", "Seychelles", "Sierra Leone", "Singapore", "Slovakia", "Slovenia",
            "Solomon Islands", "Somalia", "South Africa", "South Korea", "South Sudan",
            "Spain", "Sri Lanka", "Sudan", "Suriname", "Sweden", "Switzerland", "Syria",
            "Tajikistan", "Tanzania", "Thailand", "Timor-Leste", "Togo", "Tonga",
            "Trinidad and Tobago", "Tunisia", "Turkey", "Turkmenistan", "Tuvalu",
            "Uganda", "Ukraine", "United Arab Emirates", "United Kingdom", "United States",
            "Uruguay", "Uzbekistan", "Vanuatu", "Venezuela", "Vietnam", "Yemen",
            "Zambia", "Zimbabwe"
        ]
    
    def load_industries(self) -> Dict:
        """Load industries from enhanced_industries.json"""
        try:
            with open('enhanced_industries.json', 'r') as f:
                return json.load(f)
        except:
            return {}
    
    def generate_company_id(self, name: str, country: str) -> str:
        """Generate unique company ID"""
        import hashlib
        base = f"{name}_{country}".lower().replace(" ", "_")
        return hashlib.md5(base.encode()).hexdigest()[:12]
    
    def collect_from_source(self, source: str, country: str, limit: int = 1000):
        """Collect data from a specific source - to be implemented by subclasses"""
        raise NotImplementedError("Subclasses must implement collect_from_source")

# Example implementation
if __name__ == "__main__":
    print("=" * 80)
    print("GLOBAL COMPANY DATA COLLECTION FRAMEWORK")
    print("=" * 80)
    print(f"Target: All companies/organizations from 195 countries")
    print(f"Scale: 1000 crores population coverage")
    print(f"Data Points: Company, Founder, CEO, CFO, Investors")
    print()
    
    # Initialize database
    db = CompanyDatabase("global_companies.db")
    
    # Example: Add a sample company
    sample_company = Company(
        company_id="sample_001",
        name="Example Tech Corp",
        country="United States",
        industry="Software and Internet",
        subindustry="Software",
        company_type="Company",
        founded_year=2020,
        website="https://example.com",
        revenue="$10M",
        employees=50,
        status="Active",
        founder_name="John Doe",
        founder_linkedin="linkedin.com/in/johndoe",
        founder_email="john@example.com",
        ceo_name="Jane Smith",
        ceo_linkedin="linkedin.com/in/janesmith",
        ceo_email="jane@example.com",
        cfo_name="Bob Johnson",
        cfo_linkedin="linkedin.com/in/bobjohnson",
        cfo_email="bob@example.com",
        investors=[
            {"name": "VC Fund A", "type": "VC", "investment_amount": "$5M", "date": "2021-01-01"},
            {"name": "Angel Investor B", "type": "Angel", "investment_amount": "$1M", "date": "2020-06-01"}
        ],
        data_source="Manual Entry",
        last_updated=datetime.now().isoformat(),
        verification_status="Verified"
    )
    
    db.add_company(sample_company)
    print("✓ Sample company added")
    
    # Get statistics
    stats = db.get_statistics()
    print("\nDatabase Statistics:")
    print(f"  Total Companies: {stats['total_companies']}")
    print(f"  Companies with Founders: {stats['with_founders']}")
    print(f"  Companies with CEOs: {stats['with_ceos']}")
    print(f"  Companies with CFOs: {stats['with_cfos']}")
    print(f"  Companies with Investors: {stats['with_investors']}")





