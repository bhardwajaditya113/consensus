# Global Company Data Collection System

## Overview

This system is designed to collect comprehensive company data from **195 countries** covering **1000 crores (10 billion) population**, extracting:

- **Companies, Businesses, Organizations, Groups, Ventures, Gigs**
- **Founder details** (Name, LinkedIn, Email)
- **CEO details** (Name, LinkedIn, Email)
- **CFO details** (Name, LinkedIn, Email)
- **Investor information** (Name, Type, Investment Amount, Date)

## System Architecture

### Components

1. **Database Framework** (`company_data_framework.py`)
   - SQLite database for storage
   - Company, Leadership, Investor tables
   - Data validation and deduplication

2. **Data Collection** (`collect_companies.py`)
   - Multi-source data collection
   - Country-by-country processing
   - Industry-specific collection

3. **Data Sources Configuration** (`data_sources_config.json`)
   - API endpoints and configurations
   - Source priorities and strategies

## Setup Instructions

### 1. Install Dependencies

```bash
pip install requests pandas openpyxl sqlite3
```

### 2. Configure API Keys

Edit `data_sources_config.json` or create a `config.json`:

```json
{
  "api_keys": {
    "opencorporates": "YOUR_API_KEY",
    "crunchbase": "YOUR_API_KEY",
    "google_places": "YOUR_API_KEY",
    "linkedin": "YOUR_API_KEY"
  }
}
```

### 3. Initialize Database

```bash
python3 company_data_framework.py
```

This creates `global_companies.db` with proper schema.

### 4. Start Collection

```bash
python3 collect_companies.py
```

## Data Sources

### Primary Sources

1. **OpenCorporates** (200M+ companies)
   - Free tier available
   - API access required
   - Coverage: 130+ jurisdictions

2. **Government Business Registries**
   - Official company data
   - Varies by country
   - Often free/public access

3. **Crunchbase** (3.1M organizations)
   - Startup and tech companies
   - Executive data available
   - Requires subscription

4. **Google Places API**
   - Local businesses
   - Pay per use
   - Global coverage

### Secondary Sources

5. **LinkedIn** - Company pages, employee data
6. **PitchBook** - Private market data
7. **CB Insights** - Market intelligence
8. **Industry-specific databases**

## Collection Strategy

### Phase 1: Foundation
- Top 20 economies
- Major industries
- Companies with public data

### Phase 2: Expansion
- All 195 countries
- All industries
- Small businesses and gigs

### Phase 3: Enhancement
- Continuous updates
- Data quality improvement
- Additional data points

## Database Schema

### Companies Table
- company_id (PRIMARY KEY)
- name, country, industry, subindustry
- company_type, founded_year, website
- revenue, employees, status
- data_source, last_updated, verification_status

### Leadership Table
- id (PRIMARY KEY)
- company_id (FOREIGN KEY)
- role (Founder, CEO, CFO)
- name, linkedin, email

### Investors Table
- id (PRIMARY KEY)
- company_id (FOREIGN KEY)
- investor_name, investor_type
- investment_amount, investment_date

## Usage Examples

### Collect for Specific Country

```python
from collect_companies import MultiSourceCollector
from company_data_framework import CompanyDatabase

db = CompanyDatabase("global_companies.db")
collector = MultiSourceCollector(db)
collector.collect_for_country("United States")
```

### Export to CSV

```python
collector.export_to_csv("companies_export.csv")
```

### Get Statistics

```python
stats = db.get_statistics()
print(f"Total Companies: {stats['total_companies']}")
print(f"With Founders: {stats['with_founders']}")
print(f"With CEOs: {stats['with_ceos']}")
print(f"With CFOs: {stats['with_cfos']}")
print(f"With Investors: {stats['with_investors']}")
```

## Scale Considerations

### Estimated Numbers
- **Global Companies**: ~359 million
- **Target Coverage**: 1000 crores population
- **Countries**: 195 UN Member States

### Storage Requirements
- 1 million companies: ~50GB
- 100 million companies: ~5TB
- Full 359 million: ~50TB

### Processing Time
- Per country: Hours to days (depending on size)
- Full collection: Months to years
- Updates: Continuous

## Legal and Ethical

1. **Respect API Terms of Service**
2. **Rate Limiting**: Don't overload servers
3. **Public Data Only**: Use publicly available information
4. **GDPR/Privacy**: Comply with data protection laws
5. **Attribution**: Credit data sources

## Progress Tracking

The system tracks:
- Companies collected per country
- Data completeness (founder/CEO/CFO coverage)
- Source diversity
- Collection errors
- Update frequency

## Next Steps

1. **Acquire API Keys** for commercial sources
2. **Set up Web Scraping** for government registries
3. **Implement Country-Specific Collectors**
4. **Set up Automated Scheduling**
5. **Scale to All 195 Countries**

## Support

For issues or questions:
- Check `scale_analysis.md` for detailed analysis
- Review `data_sources_config.json` for source configuration
- Check database statistics for progress

## Files Created

- `global_companies.db` - SQLite database
- `companies_export.csv` - CSV export
- `companies_sample.csv` - Sample data

## Notes

- This is a **framework** - actual collection requires API keys and access
- Some sources require paid subscriptions
- Web scraping must comply with terms of service
- Data collection is an ongoing process
- Quality over quantity - verify data when possible





