"""
Quick Start Script - Demonstrates the system with sample data
"""

from company_data_framework import CompanyDatabase, Company
from datetime import datetime
import json

def create_sample_companies():
    """Create sample companies for demonstration"""
    
    print("=" * 80)
    print("QUICK START - SAMPLE COMPANY DATA")
    print("=" * 80)
    
    # Initialize database
    db = CompanyDatabase("global_companies.db")
    
    # Sample companies from different countries and industries
    sample_companies = [
        {
            "name": "Tech Innovations Inc",
            "country": "United States",
            "industry": "Software and Internet",
            "subindustry": "Software",
            "founder": {"name": "John Smith", "linkedin": "linkedin.com/in/johnsmith", "email": "john@techinnovations.com"},
            "ceo": {"name": "Jane Doe", "linkedin": "linkedin.com/in/janedoe", "email": "jane@techinnovations.com"},
            "cfo": {"name": "Bob Johnson", "linkedin": "linkedin.com/in/bobjohnson", "email": "bob@techinnovations.com"},
            "investors": [
                {"name": "Sequoia Capital", "type": "VC", "investment_amount": "$10M", "date": "2022-01-15"},
                {"name": "Accel Partners", "type": "VC", "investment_amount": "$5M", "date": "2021-06-01"}
            ]
        },
        {
            "name": "Green Energy Solutions",
            "country": "Germany",
            "industry": "Renewable Energy",
            "subindustry": "Solar Energy",
            "founder": {"name": "Hans Mueller", "linkedin": "linkedin.com/in/hansmueller", "email": "hans@greenenergy.de"},
            "ceo": {"name": "Anna Schmidt", "linkedin": "linkedin.com/in/annaschmidt", "email": "anna@greenenergy.de"},
            "cfo": {"name": "Klaus Weber", "linkedin": "linkedin.com/in/klausweber", "email": "klaus@greenenergy.de"},
            "investors": [
                {"name": "European Energy Fund", "type": "VC", "investment_amount": "€15M", "date": "2023-03-20"}
            ]
        },
        {
            "name": "Digital Services Ltd",
            "country": "India",
            "industry": "Software and Internet",
            "subindustry": "IT & ITES",
            "founder": {"name": "Rajesh Kumar", "linkedin": "linkedin.com/in/rajeshkumar", "email": "rajesh@digitalservices.in"},
            "ceo": {"name": "Priya Sharma", "linkedin": "linkedin.com/in/priyasharma", "email": "priya@digitalservices.in"},
            "cfo": {"name": "Amit Patel", "linkedin": "linkedin.com/in/amitpatel", "email": "amit@digitalservices.in"},
            "investors": [
                {"name": "Tiger Global", "type": "VC", "investment_amount": "$20M", "date": "2023-05-10"},
                {"name": "SoftBank", "type": "VC", "investment_amount": "$50M", "date": "2023-08-15"}
            ]
        },
        {
            "name": "Biotech Research Corp",
            "country": "United Kingdom",
            "industry": "Biotechnology and Life Sciences",
            "subindustry": "Biotechnology",
            "founder": {"name": "Dr. Sarah Williams", "linkedin": "linkedin.com/in/sarahwilliams", "email": "sarah@biotechresearch.co.uk"},
            "ceo": {"name": "Dr. Michael Brown", "linkedin": "linkedin.com/in/michaelbrown", "email": "michael@biotechresearch.co.uk"},
            "cfo": {"name": "David Taylor", "linkedin": "linkedin.com/in/davidtaylor", "email": "david@biotechresearch.co.uk"},
            "investors": [
                {"name": "Oxford Sciences Innovation", "type": "VC", "investment_amount": "£25M", "date": "2022-11-30"},
                {"name": "Imperial Innovations", "type": "VC", "investment_amount": "£10M", "date": "2021-09-15"}
            ]
        },
        {
            "name": "Manufacturing Excellence Co",
            "country": "China",
            "industry": "Manufacturing",
            "subindustry": "Electronics Manufacturing",
            "founder": {"name": "Li Wei", "linkedin": "linkedin.com/in/liwei", "email": "liwei@manufacturingexcellence.cn"},
            "ceo": {"name": "Zhang Min", "linkedin": "linkedin.com/in/zhangmin", "email": "zhangmin@manufacturingexcellence.cn"},
            "cfo": {"name": "Wang Lei", "linkedin": "linkedin.com/in/wanglei", "email": "wanglei@manufacturingexcellence.cn"},
            "investors": [
                {"name": "China Investment Corp", "type": "Sovereign Fund", "investment_amount": "$100M", "date": "2023-01-20"}
            ]
        }
    ]
    
    # Add sample companies
    added_count = 0
    for i, company_data in enumerate(sample_companies, 1):
        import hashlib
        company_id = hashlib.md5(f"{company_data['name']}_{company_data['country']}".encode()).hexdigest()[:12]
        
        company = Company(
            company_id=company_id,
            name=company_data['name'],
            country=company_data['country'],
            industry=company_data['industry'],
            subindustry=company_data['subindustry'],
            company_type="Company",
            founded_year=2020 + i,
            website=f"https://{company_data['name'].lower().replace(' ', '')}.com",
            revenue=f"${10 + i * 5}M",
            employees=50 + i * 20,
            status="Active",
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
            data_source="Sample Data",
            last_updated=datetime.now().isoformat(),
            verification_status="Sample"
        )
        
        if db.add_company(company):
            added_count += 1
            print(f"✓ Added: {company_data['name']} ({company_data['country']})")
    
    # Get statistics
    stats = db.get_statistics()
    
    print("\n" + "=" * 80)
    print("DATABASE STATISTICS")
    print("=" * 80)
    print(f"Total Companies: {stats['total_companies']}")
    print(f"Companies with Founders: {stats['with_founders']}")
    print(f"Companies with CEOs: {stats['with_ceos']}")
    print(f"Companies with CFOs: {stats['with_cfos']}")
    print(f"Companies with Investors: {stats['with_investors']}")
    
    print("\n" + "=" * 80)
    print("COUNTRIES REPRESENTED")
    print("=" * 80)
    for country, count in sorted(stats['by_country'].items()):
        print(f"  {country}: {count} companies")
    
    print("\n" + "=" * 80)
    print("INDUSTRIES REPRESENTED")
    print("=" * 80)
    for industry, count in sorted(stats['by_industry'].items()):
        print(f"  {industry}: {count} companies")
    
    print("\n✓ Sample data loaded successfully!")
    print("\nNext steps:")
    print("  1. Configure API keys in data_sources_config.json")
    print("  2. Run collect_companies.py to start real data collection")
    print("  3. Export data using collector.export_to_csv()")

if __name__ == "__main__":
    create_sample_companies()





