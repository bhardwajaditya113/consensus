"""
Export and Reporting Script
Exports company data in multiple formats and generates reports
"""

import sqlite3
import pandas as pd
import json
from datetime import datetime
from pathlib import Path
from company_data_framework import CompanyDatabase

def export_to_excel(db_path: str = "global_companies.db", output_file: str = "companies_export.xlsx"):
    """Export all data to Excel with multiple sheets"""
    print(f"Exporting to Excel: {output_file}...")
    
    conn = sqlite3.connect(db_path)
    
    # Create Excel writer
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        # Companies sheet
        companies_df = pd.read_sql_query('''
            SELECT * FROM companies ORDER BY country, name
        ''', conn)
        companies_df.to_excel(writer, sheet_name='Companies', index=False)
        
        # Leadership sheet
        leadership_df = pd.read_sql_query('''
            SELECT 
                c.name as company_name,
                c.country,
                l.role,
                l.name,
                l.linkedin,
                l.email
            FROM leadership l
            JOIN companies c ON l.company_id = c.company_id
            ORDER BY c.country, c.name, l.role
        ''', conn)
        leadership_df.to_excel(writer, sheet_name='Leadership', index=False)
        
        # Investors sheet
        investors_df = pd.read_sql_query('''
            SELECT 
                c.name as company_name,
                c.country,
                i.investor_name,
                i.investor_type,
                i.investment_amount,
                i.investment_date
            FROM investors i
            JOIN companies c ON i.company_id = c.company_id
            ORDER BY c.country, c.name
        ''', conn)
        investors_df.to_excel(writer, sheet_name='Investors', index=False)
        
        # Summary sheet
        summary_data = {
            'Metric': [
                'Total Companies',
                'Companies with Founders',
                'Companies with CEOs',
                'Companies with CFOs',
                'Companies with Investors',
                'Total Leadership Records',
                'Total Investor Records',
                'Export Date'
            ],
            'Value': [
                pd.read_sql_query('SELECT COUNT(*) FROM companies', conn).iloc[0, 0],
                pd.read_sql_query('SELECT COUNT(DISTINCT company_id) FROM leadership WHERE role="Founder"', conn).iloc[0, 0],
                pd.read_sql_query('SELECT COUNT(DISTINCT company_id) FROM leadership WHERE role="CEO"', conn).iloc[0, 0],
                pd.read_sql_query('SELECT COUNT(DISTINCT company_id) FROM leadership WHERE role="CFO"', conn).iloc[0, 0],
                pd.read_sql_query('SELECT COUNT(DISTINCT company_id) FROM investors', conn).iloc[0, 0],
                pd.read_sql_query('SELECT COUNT(*) FROM leadership', conn).iloc[0, 0],
                pd.read_sql_query('SELECT COUNT(*) FROM investors', conn).iloc[0, 0],
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ]
        }
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # By Country sheet
        country_df = pd.read_sql_query('''
            SELECT 
                country,
                COUNT(*) as company_count,
                COUNT(DISTINCT CASE WHEN EXISTS (SELECT 1 FROM leadership WHERE leadership.company_id = companies.company_id AND role='Founder') THEN company_id END) as with_founders,
                COUNT(DISTINCT CASE WHEN EXISTS (SELECT 1 FROM leadership WHERE leadership.company_id = companies.company_id AND role='CEO') THEN company_id END) as with_ceos,
                COUNT(DISTINCT CASE WHEN EXISTS (SELECT 1 FROM investors WHERE investors.company_id = companies.company_id) THEN company_id END) as with_investors
            FROM companies
            GROUP BY country
            ORDER BY company_count DESC
        ''', conn)
        country_df.to_excel(writer, sheet_name='By Country', index=False)
        
        # By Industry sheet
        industry_df = pd.read_sql_query('''
            SELECT 
                industry,
                COUNT(*) as company_count,
                COUNT(DISTINCT country) as countries
            FROM companies
            GROUP BY industry
            ORDER BY company_count DESC
        ''', conn)
        industry_df.to_excel(writer, sheet_name='By Industry', index=False)
    
    conn.close()
    print(f"  ✓ Exported to {output_file}")

def export_to_json(db_path: str = "global_companies.db", output_file: str = "companies_export.json"):
    """Export all data to JSON"""
    print(f"Exporting to JSON: {output_file}...")
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    
    # Get all companies with their leadership and investors
    companies = []
    
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM companies')
    
    for row in cursor.fetchall():
        company = dict(row)
        company_id = company['company_id']
        
        # Get leadership
        cursor.execute('SELECT * FROM leadership WHERE company_id = ?', (company_id,))
        company['leadership'] = [dict(l) for l in cursor.fetchall()]
        
        # Get investors
        cursor.execute('SELECT * FROM investors WHERE company_id = ?', (company_id,))
        company['investors'] = [dict(i) for i in cursor.fetchall()]
        
        companies.append(company)
    
    # Write to JSON
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'export_date': datetime.now().isoformat(),
            'total_companies': len(companies),
            'companies': companies
        }, f, indent=2, default=str)
    
    conn.close()
    print(f"  ✓ Exported {len(companies)} companies to {output_file}")

def generate_report(db_path: str = "global_companies.db", output_file: str = "collection_report.md"):
    """Generate a comprehensive markdown report"""
    print(f"Generating report: {output_file}...")
    
    db = CompanyDatabase(db_path)
    stats = db.get_statistics()
    
    conn = sqlite3.connect(db_path)
    
    # Get detailed statistics
    total_companies = stats['total_companies']
    countries_count = len(stats['by_country'])
    industries_count = len(stats['by_industry'])
    
    # Top countries
    cursor = conn.cursor()
    cursor.execute('''
        SELECT country, COUNT(*) as count 
        FROM companies 
        GROUP BY country 
        ORDER BY count DESC 
        LIMIT 10
    ''')
    top_countries = cursor.fetchall()
    
    # Top industries
    cursor.execute('''
        SELECT industry, COUNT(*) as count 
        FROM companies 
        GROUP BY industry 
        ORDER BY count DESC 
        LIMIT 10
    ''')
    top_industries = cursor.fetchall()
    
    # Data completeness
    completeness = {
        'founders': (stats['with_founders'] / total_companies * 100) if total_companies > 0 else 0,
        'ceos': (stats['with_ceos'] / total_companies * 100) if total_companies > 0 else 0,
        'cfos': (stats['with_cfos'] / total_companies * 100) if total_companies > 0 else 0,
        'investors': (stats['with_investors'] / total_companies * 100) if total_companies > 0 else 0
    }
    
    # Generate report
    report = f"""# Global Company Data Collection Report

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Executive Summary

- **Total Companies**: {total_companies:,}
- **Countries Covered**: {countries_count}
- **Industries Represented**: {industries_count}

## Data Completeness

| Data Point | Companies | Percentage |
|------------|-----------|------------|
| Founders | {stats['with_founders']:,} | {completeness['founders']:.1f}% |
| CEOs | {stats['with_ceos']:,} | {completeness['ceos']:.1f}% |
| CFOs | {stats['with_cfos']:,} | {completeness['cfos']:.1f}% |
| Investors | {stats['with_investors']:,} | {completeness['investors']:.1f}% |

## Top Countries

| Country | Companies |
|---------|-----------|
"""
    
    for country, count in top_countries:
        report += f"| {country} | {count:,} |\n"
    
    report += "\n## Top Industries\n\n| Industry | Companies |\n|----------|-----------|\n"
    
    for industry, count in top_industries:
        report += f"| {industry} | {count:,} |\n"
    
    report += f"""
## Company Types

"""
    for company_type, count in sorted(stats['by_type'].items()):
        report += f"- **{company_type}**: {count:,} companies\n"
    
    report += f"""
## Next Steps

1. Continue data collection for remaining countries
2. Improve data completeness (founder/CEO/CFO coverage)
3. Add more data sources
4. Implement automated updates
5. Scale to full 359 million companies globally

## Notes

- This is an ongoing collection effort
- Data quality improves with multiple sources
- Regular updates recommended
- Target: 195 countries, 1000 crores population coverage
"""
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    conn.close()
    print(f"  ✓ Report generated: {output_file}")

def main():
    """Main export function"""
    print("=" * 80)
    print("EXPORT AND REPORTING")
    print("=" * 80)
    
    db_path = "global_companies.db"
    
    # Check if database exists
    if not Path(db_path).exists():
        print(f"⚠ Database not found: {db_path}")
        print("  Run quick_start.py first to create sample data")
        return
    
    # Export to multiple formats
    print("\n1. Exporting to Excel...")
    export_to_excel(db_path, "companies_export.xlsx")
    
    print("\n2. Exporting to JSON...")
    export_to_json(db_path, "companies_export.json")
    
    print("\n3. Generating report...")
    generate_report(db_path, "collection_report.md")
    
    print("\n" + "=" * 80)
    print("EXPORT COMPLETE")
    print("=" * 80)
    print("Files created:")
    print("  - companies_export.xlsx (Excel with multiple sheets)")
    print("  - companies_export.json (JSON format)")
    print("  - collection_report.md (Markdown report)")

if __name__ == "__main__":
    main()





