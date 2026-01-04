"""
People/Profile Collection Framework
Target: 1000 crores (10 billion) people profiles
Sources: Visible Web, Deep Web, Dark Web (where legal/ethical)
Focus: Investors, Professionals, Founders, CEOs, CFOs, and all people
"""

import json
import sqlite3
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
from pathlib import Path
import hashlib

@dataclass
class PersonProfile:
    """Person profile data structure"""
    profile_id: str
    full_name: str
    first_name: Optional[str]
    last_name: Optional[str]
    
    # Contact Information
    email: Optional[str]
    phone: Optional[str]
    address: Optional[str]
    city: Optional[str]
    state: Optional[str]
    country: Optional[str]
    zip_code: Optional[str]
    
    # Professional Information
    job_title: Optional[str]
    company: Optional[str]
    industry: Optional[str]
    linkedin_url: Optional[str]
    twitter_url: Optional[str]
    facebook_url: Optional[str]
    github_url: Optional[str]
    personal_website: Optional[str]
    
    # Role Information
    is_investor: bool
    is_founder: bool
    is_ceo: bool
    is_cfo: bool
    investor_type: Optional[str]  # VC, Angel, Family Office, etc.
    investment_focus: Optional[str]
    
    # Background
    education: List[Dict]  # [{"institution": "", "degree": "", "year": ""}]
    work_experience: List[Dict]  # [{"company": "", "title": "", "years": ""}]
    skills: List[str]
    
    # Financial/Investment
    investment_portfolio: List[Dict]  # [{"company": "", "amount": "", "date": ""}]
    net_worth: Optional[str]
    
    # Social Media Profiles
    instagram_url: Optional[str]
    youtube_url: Optional[str]
    tiktok_url: Optional[str]
    snapchat_url: Optional[str]
    reddit_username: Optional[str]
    
    # Additional Profiles
    medium_url: Optional[str]
    quora_url: Optional[str]
    behance_url: Optional[str]
    dribbble_url: Optional[str]
    stackoverflow_url: Optional[str]
    
    # Metadata
    data_source: str
    source_url: Optional[str]
    last_updated: str
    verification_status: str  # Verified, Unverified, Pending
    profile_completeness: float  # 0-100%
    
    # Deep Web Sources
    academic_profile: Optional[str]
    government_record: Optional[str]
    public_filing: Optional[str]

class PeopleDatabase:
    """Database manager for people profiles"""
    
    def __init__(self, db_path: str = "global_people.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database for people profiles"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Main profiles table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS profiles (
                profile_id TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                first_name TEXT,
                last_name TEXT,
                email TEXT,
                phone TEXT,
                address TEXT,
                city TEXT,
                state TEXT,
                country TEXT,
                zip_code TEXT,
                job_title TEXT,
                company TEXT,
                industry TEXT,
                linkedin_url TEXT,
                twitter_url TEXT,
                facebook_url TEXT,
                github_url TEXT,
                personal_website TEXT,
                is_investor INTEGER DEFAULT 0,
                is_founder INTEGER DEFAULT 0,
                is_ceo INTEGER DEFAULT 0,
                is_cfo INTEGER DEFAULT 0,
                investor_type TEXT,
                investment_focus TEXT,
                net_worth TEXT,
                instagram_url TEXT,
                youtube_url TEXT,
                tiktok_url TEXT,
                snapchat_url TEXT,
                reddit_username TEXT,
                medium_url TEXT,
                quora_url TEXT,
                behance_url TEXT,
                dribbble_url TEXT,
                stackoverflow_url TEXT,
                academic_profile TEXT,
                government_record TEXT,
                public_filing TEXT,
                data_source TEXT,
                source_url TEXT,
                last_updated TEXT,
                verification_status TEXT,
                profile_completeness REAL
            )
        ''')
        
        # Education table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS education (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id TEXT,
                institution TEXT,
                degree TEXT,
                field_of_study TEXT,
                year INTEGER,
                FOREIGN KEY (profile_id) REFERENCES profiles(profile_id)
            )
        ''')
        
        # Work experience table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS work_experience (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id TEXT,
                company TEXT,
                title TEXT,
                start_year INTEGER,
                end_year INTEGER,
                description TEXT,
                FOREIGN KEY (profile_id) REFERENCES profiles(profile_id)
            )
        ''')
        
        # Skills table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id TEXT,
                skill TEXT,
                proficiency_level TEXT,
                FOREIGN KEY (profile_id) REFERENCES profiles(profile_id)
            )
        ''')
        
        # Investment portfolio table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS investment_portfolio (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id TEXT,
                company_name TEXT,
                investment_amount TEXT,
                investment_date TEXT,
                investment_type TEXT,
                FOREIGN KEY (profile_id) REFERENCES profiles(profile_id)
            )
        ''')
        
        # Profile sources table (tracking where profile was found)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS profile_sources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id TEXT,
                source_name TEXT,
                source_url TEXT,
                source_type TEXT,  -- visible_web, deep_web, dark_web
                found_date TEXT,
                FOREIGN KEY (profile_id) REFERENCES profiles(profile_id)
            )
        ''')
        
        # Indexes for performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_country ON profiles(country)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_investor ON profiles(is_investor)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_founder ON profiles(is_founder)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_email ON profiles(email)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_linkedin ON profiles(linkedin_url)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_company ON profiles(company)')
        
        conn.commit()
        conn.close()
        print(f"✓ People database initialized: {self.db_path}")
    
    def add_profile(self, profile: PersonProfile):
        """Add person profile to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Insert main profile
            cursor.execute('''
                INSERT OR REPLACE INTO profiles VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                profile.profile_id, profile.full_name, profile.first_name, profile.last_name,
                profile.email, profile.phone, profile.address, profile.city, profile.state,
                profile.country, profile.zip_code, profile.job_title, profile.company,
                profile.industry, profile.linkedin_url, profile.twitter_url, profile.facebook_url,
                profile.github_url, profile.personal_website, profile.is_investor, profile.is_founder,
                profile.is_ceo, profile.is_cfo, profile.investor_type, profile.investment_focus,
                profile.net_worth, profile.instagram_url, profile.youtube_url, profile.tiktok_url,
                profile.snapchat_url, profile.reddit_username, profile.medium_url, profile.quora_url,
                profile.behance_url, profile.dribbble_url, profile.stackoverflow_url,
                profile.academic_profile, profile.government_record, profile.public_filing,
                profile.data_source, profile.source_url, profile.last_updated,
                profile.verification_status, profile.profile_completeness
            ))
            
            # Insert education
            for edu in profile.education:
                cursor.execute('''
                    INSERT INTO education (profile_id, institution, degree, field_of_study, year)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    profile.profile_id,
                    edu.get('institution', ''),
                    edu.get('degree', ''),
                    edu.get('field_of_study', ''),
                    edu.get('year')
                ))
            
            # Insert work experience
            for work in profile.work_experience:
                cursor.execute('''
                    INSERT INTO work_experience (profile_id, company, title, start_year, end_year, description)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    profile.profile_id,
                    work.get('company', ''),
                    work.get('title', ''),
                    work.get('start_year'),
                    work.get('end_year'),
                    work.get('description', '')
                ))
            
            # Insert skills
            for skill in profile.skills:
                cursor.execute('''
                    INSERT INTO skills (profile_id, skill)
                    VALUES (?, ?)
                ''', (profile.profile_id, skill))
            
            # Insert investment portfolio
            for investment in profile.investment_portfolio:
                cursor.execute('''
                    INSERT INTO investment_portfolio (profile_id, company_name, investment_amount, investment_date, investment_type)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    profile.profile_id,
                    investment.get('company', ''),
                    investment.get('amount', ''),
                    investment.get('date', ''),
                    investment.get('type', '')
                ))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding profile {profile.profile_id}: {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
    
    def get_statistics(self):
        """Get database statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        stats = {
            'total_profiles': cursor.execute('SELECT COUNT(*) FROM profiles').fetchone()[0],
            'by_country': dict(cursor.execute('SELECT country, COUNT(*) FROM profiles WHERE country IS NOT NULL GROUP BY country').fetchall()),
            'investors': cursor.execute('SELECT COUNT(*) FROM profiles WHERE is_investor = 1').fetchone()[0],
            'founders': cursor.execute('SELECT COUNT(*) FROM profiles WHERE is_founder = 1').fetchone()[0],
            'ceos': cursor.execute('SELECT COUNT(*) FROM profiles WHERE is_ceo = 1').fetchone()[0],
            'cfos': cursor.execute('SELECT COUNT(*) FROM profiles WHERE is_cfo = 1').fetchone()[0],
            'with_email': cursor.execute('SELECT COUNT(*) FROM profiles WHERE email IS NOT NULL').fetchone()[0],
            'with_linkedin': cursor.execute('SELECT COUNT(*) FROM profiles WHERE linkedin_url IS NOT NULL').fetchone()[0],
            'with_investments': cursor.execute('SELECT COUNT(DISTINCT profile_id) FROM investment_portfolio').fetchone()[0],
        }
        
        conn.close()
        return stats
    
    def generate_profile_id(self, name: str, email: str = None, linkedin: str = None) -> str:
        """Generate unique profile ID"""
        base = f"{name}_{email or ''}_{linkedin or ''}".lower()
        return hashlib.md5(base.encode()).hexdigest()[:16]

# Example usage
if __name__ == "__main__":
    print("=" * 80)
    print("PEOPLE/PROFILE COLLECTION FRAMEWORK")
    print("=" * 80)
    print("Target: 1000 crores (10 billion) people")
    print("Sources: Visible Web, Deep Web, Dark Web")
    print("Focus: Investors, Professionals, All People")
    print()
    
    db = PeopleDatabase("global_people.db")
    
    # Sample profile
    sample_profile = PersonProfile(
        profile_id="sample_001",
        full_name="John Investor",
        first_name="John",
        last_name="Investor",
        email="john@example.com",
        phone="+1-555-0123",
        address="123 Main St",
        city="San Francisco",
        state="California",
        country="United States",
        zip_code="94102",
        job_title="Venture Capitalist",
        company="Tech Ventures Fund",
        industry="Financial Services",
        linkedin_url="linkedin.com/in/johninvestor",
        twitter_url="twitter.com/johninvestor",
        facebook_url=None,
        github_url=None,
        personal_website="johninvestor.com",
        is_investor=True,
        is_founder=False,
        is_ceo=False,
        is_cfo=False,
        investor_type="VC",
        investment_focus="Technology, SaaS",
        net_worth="$50M",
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
        education=[
            {"institution": "Stanford University", "degree": "MBA", "year": 2010},
            {"institution": "MIT", "degree": "BS Computer Science", "year": 2008}
        ],
        work_experience=[
            {"company": "Tech Ventures Fund", "title": "Partner", "start_year": 2015},
            {"company": "Google", "title": "Product Manager", "start_year": 2010, "end_year": 2015}
        ],
        skills=["Venture Capital", "Technology", "SaaS", "Product Management"],
        investment_portfolio=[
            {"company": "Startup A", "amount": "$5M", "date": "2023-01-01"},
            {"company": "Startup B", "amount": "$10M", "date": "2023-06-01"}
        ],
        data_source="Sample",
        source_url=None,
        last_updated=datetime.now().isoformat(),
        verification_status="Sample",
        profile_completeness=85.0,
        academic_profile=None,
        government_record=None,
        public_filing=None
    )
    
    db.add_profile(sample_profile)
    print("✓ Sample profile added")
    
    stats = db.get_statistics()
    print(f"\nDatabase Statistics:")
    print(f"  Total Profiles: {stats['total_profiles']}")
    print(f"  Investors: {stats['investors']}")
    print(f"  Founders: {stats['founders']}")
    print(f"  CEOs: {stats['ceos']}")
    print(f"  CFOs: {stats['cfos']}")
    print(f"  With Email: {stats['with_email']}")
    print(f"  With LinkedIn: {stats['with_linkedin']}")

