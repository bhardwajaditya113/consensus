"""
Data Simulator - Generate realistic simulated data for testing
"""

import random
import string
from datetime import datetime, timedelta
from typing import List, Dict
import hashlib

# Sample data pools
FIRST_NAMES = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley",
    "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle",
    "Kenneth", "Dorothy", "Kevin", "Carol", "Brian", "Amanda", "George", "Melissa",
    "Timothy", "Deborah", "Ronald", "Stephanie", "Jason", "Rebecca", "Edward", "Sharon",
    "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Angela", "Eric", "Shirley", "Jonathan", "Anna", "Stephen", "Brenda",
    "Larry", "Pamela", "Justin", "Emma", "Scott", "Nicole", "Brandon", "Helen",
    "Benjamin", "Samantha", "Samuel", "Katherine", "Frank", "Christine", "Gregory", "Debra",
    "Raymond", "Rachel", "Alexander", "Carolyn", "Patrick", "Janet", "Jack", "Virginia",
    "Dennis", "Maria", "Jerry", "Heather", "Tyler", "Diane", "Aaron", "Julie",
    "Jose", "Joyce", "Henry", "Victoria", "Adam", "Kelly", "Douglas", "Christina",
    "Nathan", "Joan", "Zachary", "Evelyn", "Kyle", "Judith", "Noah", "Megan",
    "Ethan", "Cheryl", "Jeremy", "Andrea", "Walter", "Hannah", "Christian", "Jacqueline",
    "Keith", "Martha", "Roger", "Gloria", "Terry", "Teresa", "Gerald", "Sara",
    "Harold", "Janice", "Sean", "Marie", "Austin", "Julia", "Carl", "Grace",
    "Arthur", "Judy", "Lawrence", "Theresa", "Dylan", "Madison", "Jesse", "Beverly",
    "Jordan", "Denise", "Bryan", "Marilyn", "Billy", "Amber", "Joe", "Danielle",
    "Bruce", "Rose", "Gabriel", "Brittany", "Logan", "Diana", "Alan", "Abigail",
    "Juan", "Jane", "Wayne", "Lori", "Roy", "Alexis", "Ralph", "Marie",
    "Randy", "Olivia", "Eugene", "Catherine", "Vincent", "Frances", "Russell", "Christina",
    "Louis", "Samantha", "Philip", "Deborah", "Johnny", "Rachel", "Bobby", "Carolyn"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson", "Thomas", "Taylor",
    "Moore", "Jackson", "Martin", "Lee", "Thompson", "White", "Harris", "Sanchez",
    "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young", "Allen", "King",
    "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores", "Green", "Adams",
    "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts",
    "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker", "Cruz", "Edwards",
    "Collins", "Reyes", "Stewart", "Morris", "Morales", "Murphy", "Cook", "Rogers",
    "Gutierrez", "Ortiz", "Morgan", "Cooper", "Peterson", "Bailey", "Reed", "Kelly",
    "Howard", "Ramos", "Kim", "Cox", "Ward", "Richardson", "Watson", "Brooks",
    "Chavez", "Wood", "James", "Bennett", "Gray", "Mendoza", "Ruiz", "Hughes",
    "Price", "Alvarez", "Castillo", "Sanders", "Patel", "Myers", "Long", "Ross",
    "Foster", "Jimenez", "Powell", "Jenkins", "Perry", "Russell", "Sullivan", "Bell",
    "Coleman", "Butler", "Henderson", "Barnes", "Gonzales", "Fisher", "Vasquez", "Simmons",
    "Romero", "Jordan", "Patterson", "Alexander", "Hamilton", "Graham", "Reynolds", "Griffin",
    "Wallace", "Moreno", "West", "Hayes", "Bryant", "Herrera", "Gibson", "Ellis",
    "Tran", "Medina", "Aguilar", "Stevens", "Murray", "Ford", "Castro", "Marshall"
]

COMPANIES = [
    "TechCorp", "InnovateLabs", "DataSystems", "CloudSolutions", "DigitalVentures",
    "NextGen", "FutureTech", "SmartSolutions", "GlobalTech", "EnterpriseSoft",
    "QuantumLabs", "AISystems", "BlockchainInc", "CyberSecure", "WebServices",
    "MobileApps", "SoftwarePro", "ITConsulting", "DevOps", "CloudFirst",
    "StartupHub", "VentureCapital", "InvestmentFund", "PrivateEquity", "AngelNetwork",
    "BusinessAdvisory", "ManagementConsulting", "StrategyGroup", "AnalyticsPro", "DataInsights"
]

INDUSTRIES = [
    "Software and Internet", "Financial Services", "Manufacturing", "Healthcare",
    "Energy and Utilities", "Real Estate", "Retail", "Telecommunications",
    "Media and Entertainment", "Education", "Transportation", "Agriculture"
]

JOB_TITLES = [
    "CEO", "CFO", "CTO", "COO", "Founder", "Co-Founder", "President", "Vice President",
    "Director", "Manager", "Senior Manager", "Principal", "Partner", "Senior Partner",
    "Investor", "Venture Partner", "Managing Director", "Senior Director", "Head of",
    "Lead", "Senior", "Staff", "Principal Engineer", "Senior Engineer", "Engineer"
]

INVESTOR_TYPES = ["VC", "Angel", "Family Office", "Corporate", "PE", "Hedge Fund"]
INVESTMENT_FOCUSES = [
    "Technology", "SaaS", "Healthcare", "Fintech", "AI/ML", "Blockchain",
    "E-commerce", "Enterprise Software", "Consumer", "B2B", "B2C"
]

COUNTRIES = [
    "United States", "China", "United Kingdom", "Germany", "France",
    "Japan", "India", "Canada", "Australia", "Singapore"
]

EMAIL_DOMAINS = [
    "gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "company.com",
    "techcorp.com", "business.com", "enterprise.com"
]

def generate_email(name: str, company: str = None) -> str:
    """Generate realistic email address"""
    first, last = name.split()[:2] if ' ' in name else (name, "")
    if company:
        domain = company.lower().replace(" ", "").replace(".", "") + ".com"
    else:
        domain = random.choice(EMAIL_DOMAINS)
    
    formats = [
        f"{first.lower()}.{last.lower()}@{domain}",
        f"{first.lower()}{last.lower()}@{domain}",
        f"{first[0].lower()}{last.lower()}@{domain}",
        f"{first.lower()}.{last[0].lower()}@{domain}",
    ]
    return random.choice(formats)

def generate_linkedin_url(name: str) -> str:
    """Generate LinkedIn URL"""
    first, last = name.split()[:2] if ' ' in name else (name, "")
    username = f"{first.lower()}-{last.lower()}-{random.randint(100, 999)}"
    return f"linkedin.com/in/{username}"

def generate_phone(country: str) -> str:
    """Generate phone number"""
    if country == "United States":
        return f"+1-{random.randint(200, 999)}-{random.randint(200, 999)}-{random.randint(1000, 9999)}"
    elif country == "United Kingdom":
        return f"+44-{random.randint(20, 79)}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"
    else:
        return f"+{random.randint(1, 99)}-{random.randint(100, 999)}-{random.randint(100000, 999999)}"

def generate_investor_profile() -> Dict:
    """Generate a simulated investor profile"""
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    full_name = f"{first_name} {last_name}"
    
    company = random.choice(COMPANIES)
    industry = random.choice(INDUSTRIES)
    investor_type = random.choice(INVESTOR_TYPES)
    investment_focus = random.choice(INVESTMENT_FOCUSES)
    
    country = random.choice(COUNTRIES)
    
    # Generate investment portfolio
    num_investments = random.randint(3, 15)
    investments = []
    for _ in range(num_investments):
        investments.append({
            "company": random.choice(COMPANIES),
            "amount": f"${random.randint(100, 10000)}K",
            "date": (datetime.now() - timedelta(days=random.randint(30, 3650))).strftime("%Y-%m-%d"),
            "type": random.choice(["Seed", "Series A", "Series B", "Series C", "Growth"])
        })
    
    # Generate work experience
    num_jobs = random.randint(2, 5)
    work_experience = []
    for i in range(num_jobs):
        start_year = 2020 - (num_jobs - i) * 3
        end_year = start_year + random.randint(2, 5) if i < num_jobs - 1 else None
        work_experience.append({
            "company": random.choice(COMPANIES),
            "title": random.choice(JOB_TITLES),
            "start_year": start_year,
            "end_year": end_year
        })
    
    # Generate education
    universities = ["Stanford", "MIT", "Harvard", "Berkeley", "Yale", "Princeton", "Columbia", "NYU"]
    education = []
    for _ in range(random.randint(1, 3)):
        education.append({
            "institution": random.choice(universities),
            "degree": random.choice(["BS", "MS", "MBA", "PhD"]),
            "field_of_study": random.choice(["Computer Science", "Business", "Engineering", "Economics"]),
            "year": random.randint(1990, 2020)
        })
    
    return {
        "full_name": full_name,
        "first_name": first_name,
        "last_name": last_name,
        "email": generate_email(full_name, company),
        "phone": generate_phone(country),
        "city": random.choice(["San Francisco", "New York", "London", "Berlin", "Tokyo", "Mumbai"]),
        "state": random.choice(["California", "New York", "Texas", "Florida", "Illinois"]),
        "country": country,
        "job_title": f"{investor_type} {random.choice(['Partner', 'Principal', 'Investor'])}",
        "company": company,
        "industry": industry,
        "linkedin_url": generate_linkedin_url(full_name),
        "twitter_url": f"twitter.com/{first_name.lower()}{last_name.lower()}",
        "is_investor": True,
        "investor_type": investor_type,
        "investment_focus": investment_focus,
        "net_worth": f"${random.randint(1, 100)}M",
        "education": education,
        "work_experience": work_experience,
        "skills": random.sample(["Venture Capital", "Investment", "Technology", "SaaS", "Startups", "Strategy"], k=random.randint(3, 6)),
        "investment_portfolio": investments,
        "data_source": "Simulated",
        "verification_status": "Simulated"
    }

def generate_company_profile() -> Dict:
    """Generate a simulated company profile"""
    company_name = random.choice(COMPANIES) + " " + random.choice(["Inc", "LLC", "Corp", "Ltd", ""])
    industry = random.choice(INDUSTRIES)
    country = random.choice(COUNTRIES)
    
    # Generate founder
    founder_first = random.choice(FIRST_NAMES)
    founder_last = random.choice(LAST_NAMES)
    founder_name = f"{founder_first} {founder_last}"
    
    # Generate CEO (might be same as founder)
    if random.random() < 0.3:  # 30% chance CEO is founder
        ceo_name = founder_name
    else:
        ceo_first = random.choice(FIRST_NAMES)
        ceo_last = random.choice(LAST_NAMES)
        ceo_name = f"{ceo_first} {ceo_last}"
    
    # Generate CFO
    cfo_first = random.choice(FIRST_NAMES)
    cfo_last = random.choice(LAST_NAMES)
    cfo_name = f"{cfo_first} {cfo_last}"
    
    # Generate investors
    num_investors = random.randint(2, 8)
    investors = []
    for _ in range(num_investors):
        investors.append({
            "name": random.choice(["Sequoia Capital", "Andreessen Horowitz", "Accel Partners", 
                                 "Kleiner Perkins", "Benchmark", "First Round Capital"]),
            "type": random.choice(["VC", "PE", "Corporate"]),
            "investment_amount": f"${random.randint(1, 50)}M",
            "date": (datetime.now() - timedelta(days=random.randint(30, 1825))).strftime("%Y-%m-%d")
        })
    
    return {
        "name": company_name,
        "country": country,
        "industry": industry,
        "subindustry": random.choice(["Software", "SaaS", "E-commerce", "AI/ML", "Fintech"]),
        "company_type": "Company",
        "founded_year": random.randint(2010, 2023),
        "website": f"https://{company_name.lower().replace(' ', '').replace('.', '')}.com",
        "revenue": f"${random.randint(1, 500)}M",
        "employees": random.randint(10, 10000),
        "status": random.choice(["Active", "Active", "Active", "Acquired"]),  # Mostly active
        "founder": {
            "name": founder_name,
            "linkedin": generate_linkedin_url(founder_name),
            "email": generate_email(founder_name, company_name)
        },
        "ceo": {
            "name": ceo_name,
            "linkedin": generate_linkedin_url(ceo_name),
            "email": generate_email(ceo_name, company_name)
        },
        "cfo": {
            "name": cfo_name,
            "linkedin": generate_linkedin_url(cfo_name),
            "email": generate_email(cfo_name, company_name)
        },
        "investors": investors,
        "data_source": "Simulated"
    }

def generate_profiles(count: int, profile_type: str = "investor") -> List[Dict]:
    """Generate multiple profiles"""
    profiles = []
    for _ in range(count):
        if profile_type == "investor":
            profiles.append(generate_investor_profile())
        elif profile_type == "company":
            profiles.append(generate_company_profile())
        else:
            profiles.append(generate_investor_profile())  # Default to investor
    return profiles

if __name__ == "__main__":
    print("=" * 80)
    print("DATA SIMULATOR")
    print("=" * 80)
    
    print("\nGenerating sample data...")
    
    # Generate sample investor
    investor = generate_investor_profile()
    print("\nSample Investor Profile:")
    print(f"  Name: {investor['full_name']}")
    print(f"  Email: {investor['email']}")
    print(f"  Company: {investor['company']}")
    print(f"  Investor Type: {investor['investor_type']}")
    print(f"  Investments: {len(investor['investment_portfolio'])}")
    
    # Generate sample company
    company = generate_company_profile()
    print("\nSample Company Profile:")
    print(f"  Name: {company['name']}")
    print(f"  Country: {company['country']}")
    print(f"  Industry: {company['industry']}")
    print(f"  Founder: {company['founder']['name']}")
    print(f"  CEO: {company['ceo']['name']}")
    print(f"  Investors: {len(company['investors'])}")
    
    print("\n✓ Data simulator ready!")
    print("\nUse generate_profiles(count, type) to generate multiple profiles")




