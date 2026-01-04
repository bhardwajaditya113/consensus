import pandas as pd
import json
from datetime import datetime

# List of 195 UN member countries
COUNTRIES = [
    "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Antigua and Barbuda", "Argentina", "Armenia", 
    "Australia", "Austria", "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Barbados", "Belarus", "Belgium", 
    "Belize", "Benin", "Bhutan", "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei", "Bulgaria", 
    "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Canada", "Central African Republic", "Chad", 
    "Chile", "China", "Colombia", "Comoros", "Congo", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czech Republic", 
    "Democratic Republic of the Congo", "Denmark", "Djibouti", "Dominica", "Dominican Republic", "Ecuador", "Egypt", 
    "El Salvador", "Equatorial Guinea", "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland", "France", 
    "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Grenada", "Guatemala", "Guinea", "Guinea-Bissau", 
    "Guyana", "Haiti", "Honduras", "Hungary", "Iceland", "India", "Indonesia", "Iran", "Iraq", "Ireland", "Israel", 
    "Italy", "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya", "Kiribati", "Kuwait", "Kyrgyzstan", "Laos", 
    "Latvia", "Lebanon", "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania", "Luxembourg", "Madagascar", 
    "Malawi", "Malaysia", "Maldives", "Mali", "Malta", "Marshall Islands", "Mauritania", "Mauritius", "Mexico", 
    "Micronesia", "Moldova", "Monaco", "Mongolia", "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia", 
    "Nauru", "Nepal", "Netherlands", "New Zealand", "Nicaragua", "Niger", "Nigeria", "North Korea", "North Macedonia", 
    "Norway", "Oman", "Pakistan", "Palau", "Palestine", "Panama", "Papua New Guinea", "Paraguay", "Peru", "Philippines", 
    "Poland", "Portugal", "Qatar", "Romania", "Russia", "Rwanda", "Saint Kitts and Nevis", "Saint Lucia", 
    "Saint Vincent and the Grenadines", "Samoa", "San Marino", "Sao Tome and Principe", "Saudi Arabia", "Senegal", 
    "Serbia", "Seychelles", "Sierra Leone", "Singapore", "Slovakia", "Slovenia", "Solomon Islands", "Somalia", 
    "South Africa", "South Korea", "South Sudan", "Spain", "Sri Lanka", "Sudan", "Suriname", "Sweden", "Switzerland", 
    "Syria", "Tajikistan", "Tanzania", "Thailand", "Timor-Leste", "Togo", "Tonga", "Trinidad and Tobago", "Tunisia", 
    "Turkey", "Turkmenistan", "Tuvalu", "Uganda", "Ukraine", "United Arab Emirates", "United Kingdom", "United States", 
    "Uruguay", "Uzbekistan", "Vanuatu", "Venezuela", "Vietnam", "Yemen", "Zambia", "Zimbabwe"
]

# Enhanced industry classification based on GICS, ISIC, and comprehensive research
# This includes all major industries and emerging sectors
ENHANCED_INDUSTRIES = {
    "Energy and Utilities": {
        "subindustries": [
            "Alternative Energy Sources", "Solar Energy", "Wind Energy", "Hydroelectric Power", "Nuclear Energy",
            "Geothermal Energy", "Biomass Energy", "Gas and Electric Utilities", "Gasoline and Oil Refineries",
            "Sewage Treatment Facilities", "Waste Management and Recycling", "Water Treatment and Utilities",
            "Energy and Utilities Other", "Petroleum industry", "Electrical power industry", "Energy industry", "Power",
            "Oil and Gas Exploration", "Natural Gas Distribution", "Coal Mining", "Renewable Energy Services"
        ],
        "countries": "All 195 countries"
    },
    "Software and Internet": {
        "subindustries": [
            "Data Analytics, Management, and Internet", "E-Commerce and Internet Business", "Games and Gaming",
            "Software", "Software and Internet Other", "IT & ITES", "Information industry", "Cloud Computing",
            "Artificial Intelligence", "Machine Learning Services", "Cybersecurity", "Blockchain Technology",
            "Internet of Things (IoT)", "Mobile Applications", "Web Development", "SaaS (Software as a Service)",
            "Digital Marketing", "Social Media Platforms", "Search Engines", "Online Payment Systems"
        ],
        "countries": "All 195 countries"
    },
    "Manufacturing": {
        "subindustries": [
            "Aerospace and Defense", "Aviation", "Alcoholic Beverages", "Automobiles, Boats and Motor Vehicles",
            "Chemicals and Petrochemicals", "Concrete, Glass and Building Materials",
            "Farming and Mining Machinery and Equipment", "Food and Dairy Product Manufacturing and Packaging",
            "Furniture Manufacturing", "Metals Manufacturing", "Nonalcoholic Beverages", "Paper and Paper Products",
            "Plastics and Rubber Manufacturing", "Textiles, Apparel and Accessories",
            "Tools, Hardware and Light Machinery", "Manufacturing Other", "Water industry", "Shipbuilding industry",
            "Steel industry", "Pulp and paper industry", "Automotive industry", "Arms industry", "Defense industry",
            "Science and Technology", "Fruit production", "Fishing industry", "Timber industry", "Tobacco industry",
            "Electronics Manufacturing", "Pharmaceutical Manufacturing", "Medical Device Manufacturing",
            "Renewable Energy Equipment", "Battery Manufacturing", "Semiconductor Manufacturing"
        ],
        "countries": "All 195 countries"
    },
    "Financial Services": {
        "subindustries": [
            "Banks", "Credit Cards and Related Services", "Credit Unions", "Insurance and Risk Management",
            "Investment Banking and Venture Capital", "Lending and Mortgage",
            "Personal Financial Planning and Private Banking", "Securities Agents and Brokers",
            "Trust, Fiduciary, and Custody Activities", "Financial Services Other", "Fintech",
            "Cryptocurrency Exchanges", "Digital Banking", "Microfinance", "Asset Management",
            "Hedge Funds", "Private Equity", "Real Estate Investment Trusts (REITs)", "Pension Funds"
        ],
        "countries": "All 195 countries"
    },
    "Health, Pharmaceuticals and Biotechnology": {
        "subindustries": [
            "Biotechnology", "Diagnostic Laboratories", "Doctors and Health Care Practitioners", "Hospitals",
            "Medical Devices", "Medical Supplies and Equipment", "Outpatient Care Centers",
            "Personal Health Care Products", "Pharmaceuticals", "Residential and Long-term Care Facilities",
            "Veterinary Clinics and Services", "Health, Pharmaceuticals, and Biotech Other",
            "Telemedicine", "Medical Research", "Clinical Trials", "Gene Therapy", "Stem Cell Research",
            "Personalized Medicine", "Digital Health", "Medical Imaging", "Surgical Equipment"
        ],
        "countries": "All 195 countries"
    },
    "Transport and Storage": {
        "subindustries": [
            "Air Couriers and Cargo Services", "Airport, Harbor, and Terminal Operations",
            "Freight Hauling (Rail and Truck)", "Marine and Inland Shipping", "Moving Companies and Services",
            "Postal, Express Delivery and Couriers", "Warehousing and Storage",
            "Transportation and Storage Other", "Roads", "Railway Transportation", "Airline Services",
            "Logistics and Supply Chain", "Cold Chain Storage", "Port Operations", "Freight Forwarding"
        ],
        "countries": "All 195 countries"
    },
    "Real Estate and Construction": {
        "subindustries": [
            "Architecture, Engineering and Design", "Construction Equipment and Supplies", "Construction and Remodeling",
            "Property Leasing and Management", "Real Estate Agents and Appraisers",
            "Real Estate Investment and Development", "Real Estate and Construction Other", "Cement", "Infrastructure",
            "Residential Construction", "Commercial Construction", "Industrial Construction", "Smart Buildings",
            "Green Building", "Property Development", "Real Estate Technology (PropTech)"
        ],
        "countries": "All 195 countries"
    },
    "Retail": {
        "subindustries": [
            "Automobile Dealers", "Automobile Parts and Supplies", "Beer, Wine and Liquor Stores",
            "Clothing and Shoe Stores", "Department Stores", "Florist", "Furniture Stores", "Gasoline Stations",
            "Grocery and Specialty Stores", "Hardware and Building Material Dealers",
            "Jewelry, Gems, Luggage, and Leather Goods", "Office Supplies Stores", "Restaurants and Bars",
            "Sporting Goods, Hobby, Books and Music Stores", "Retail Others", "E-commerce Retail",
            "Online Marketplaces", "Convenience Stores", "Discount Stores", "Supermarkets", "Hypermarkets"
        ],
        "countries": "All 195 countries"
    },
    "Telecommunication": {
        "subindustries": [
            "Cable and Television Providers", "Telecommunications Equipment and Accessories",
            "Telephone Service Providers and Carriers", "Video and Teleconferencing", "Wireless and Mobile",
            "Telecommunications Other", "5G Networks", "Fiber Optic Services", "Satellite Communications",
            "Internet Service Providers", "Data Centers", "Network Infrastructure"
        ],
        "countries": "All 195 countries"
    },
    "Media and Entertainment": {
        "subindustries": [
            "Adult Entertainment", "Motion Picture Exhibitors", "Motion Picture and Recording Producers",
            "Newspapers, Books, and Periodicals", "Performing Arts", "Radio, Television Broadcasting",
            "Media and Entertainment Other", "Film industry", "Music industry", "News media", "Publishing",
            "Streaming Services", "Video Games", "Sports Entertainment", "Live Events", "Podcasting",
            "Digital Media", "Social Media Content", "Virtual Reality Entertainment", "Esports"
        ],
        "countries": "All 195 countries"
    },
    "Education": {
        "subindustries": [
            "Colleges and Universities", "Elementary and Secondary Schools", "Libraries, Archives and Museums",
            "Sports, Arts, and Recreation Instruction", "Technical and Trade Schools", "Test Preparation",
            "Education Other", "Online Education", "E-Learning Platforms", "Vocational Training",
            "Corporate Training", "Language Schools", "Tutoring Services", "Educational Technology (EdTech)"
        ],
        "countries": "All 195 countries"
    },
    "Agriculture and Mining": {
        "subindustries": [
            "Farming and Ranching", "Fishing, Hunting and Forestry and Logging", "Mining and Quarrying",
            "Agriculture & Mining Other", "Crop Production", "Livestock Production", "Aquaculture",
            "Organic Farming", "Precision Agriculture", "Coal Mining", "Metal Ore Mining", "Oil and Gas Extraction",
            "Diamond Mining", "Gold Mining", "Copper Mining", "Iron Ore Mining", "Precious Metals Mining"
        ],
        "countries": "All 195 countries"
    },
    "Travel Recreation and Leisure": {
        "subindustries": [
            "Amusement Parks and Attractions", "Cruise Ship Operations", "Gambling and Gaming Lodging",
            "Participatory Sports and Recreation", "Passenger Airlines", "Rental Cars", "Resorts and Casinos",
            "Spectator Sports and Teams", "Taxi, Buses and Transit Systems", "Travel Agents and Services",
            "Travel, Recreations and Leisure Other", "Tourism and Hospitality", "Hotels and Accommodation",
            "Adventure Tourism", "Eco-Tourism", "Cultural Tourism", "Medical Tourism", "Event Management"
        ],
        "countries": "All 195 countries"
    },
    "Business Services": {
        "subindustries": [
            "Accounting and Tax Preparation", "Advertising, Marketing and PR", "Data and Records Management",
            "Facilities Management and Maintenance", "HR and Recruiting Services", "Legal Services",
            "Management Consulting", "Payroll Services", "Sales Services", "Security Services",
            "Business Services Other", "Outsourcing Services", "Call Centers", "Market Research",
            "Public Relations", "Brand Management", "Business Process Outsourcing (BPO)"
        ],
        "countries": "All 195 countries"
    },
    "Government": {
        "subindustries": [
            "International Bodies and Organizations", "Local Government", "National Government",
            "State/Provincial Government", "Government Other", "Public Administration", "Defense and Military",
            "Public Safety", "Regulatory Agencies", "Diplomatic Services"
        ],
        "countries": "All 195 countries"
    },
    "Consumer Services": {
        "subindustries": [
            "Automotive Repair and Maintenance", "Funeral Homes and Services", "Laundry and Dry Cleaning",
            "Parking Lots and Garage Management", "Personal Care", "Photofinishing Services",
            "Consumer Services Other", "Beauty Salons", "Spa Services", "Fitness Centers", "Dry Cleaning",
            "Home Cleaning Services", "Pet Care Services"
        ],
        "countries": "All 195 countries"
    },
    "Wholesale Distribution": {
        "subindustries": [
            "Apparel Wholesalers", "Automobile Parts Wholesalers", "Beer, Wine and Liquor Wholesalers",
            "Chemicals and Plastics Wholesalers", "Grocery and Food Wholesalers",
            "Lumber and Construction Materials Wholesalers", "Metal and Mineral Wholesalers",
            "Office Equipment and Suppliers Wholesalers", "Petroleum Products Wholesalers",
            "Wholesale and Distribution Other", "Electronics Wholesalers", "Medical Equipment Wholesalers"
        ],
        "countries": "All 195 countries"
    },
    "Computer and Electronics": {
        "subindustries": [
            "Audio, Video and Photography", "Computers, Parts and Repair", "Consumer Electronics, Parts and Repair",
            "IT and Network Services and Support", "Instruments and Controls", "Network Security Products",
            "Networking equipment and Systems", "Office Machinery and Equipment", "Peripherals Manufacturing",
            "Semiconductor and Microchip Manufacturing", "Computer and Electronics Other",
            "Robotics", "3D Printing", "Drones", "Smart Devices", "Wearable Technology"
        ],
        "countries": "All 195 countries"
    },
    "Non Profit": {
        "subindustries": [
            "Advocacy Organizations", "Charitable Organizations and Foundations", "Professional Associations",
            "Religious Organizations", "Social and Membership Organizations", "Trade Groups and Labor Unions",
            "Non-profit Other", "Environmental Organizations", "Human Rights Organizations",
            "International Development Organizations"
        ],
        "countries": "All 195 countries"
    },
    # Additional emerging industries
    "Space and Aerospace": {
        "subindustries": [
            "Satellite Manufacturing", "Space Launch Services", "Space Tourism", "Aerospace Engineering",
            "Space Exploration", "Satellite Communications", "Space Technology", "Rocket Manufacturing"
        ],
        "countries": "USA, Russia, China, India, European Union countries, Japan, UAE, Israel, South Korea"
    },
    "Renewable Energy": {
        "subindustries": [
            "Solar Panel Manufacturing", "Wind Turbine Manufacturing", "Hydroelectric Power Plants",
            "Geothermal Energy", "Biomass Energy", "Energy Storage Systems", "Smart Grid Technology",
            "Electric Vehicle Charging Infrastructure"
        ],
        "countries": "All 195 countries (varying levels)"
    },
    "Electric Vehicles and Mobility": {
        "subindustries": [
            "Electric Vehicle Manufacturing", "Battery Technology", "Charging Infrastructure",
            "Autonomous Vehicles", "Ride-Sharing Services", "Electric Scooters and Bikes",
            "Mobility as a Service (MaaS)"
        ],
        "countries": "USA, China, European Union countries, Japan, South Korea, India, and others"
    },
    "Biotechnology and Life Sciences": {
        "subindustries": [
            "Genetic Engineering", "CRISPR Technology", "Synthetic Biology", "Biopharmaceuticals",
            "Agricultural Biotechnology", "Industrial Biotechnology", "Bioinformatics", "Regenerative Medicine"
        ],
        "countries": "USA, European Union countries, China, Japan, South Korea, India, Israel, Singapore"
    },
    "Quantum Computing": {
        "subindustries": [
            "Quantum Hardware", "Quantum Software", "Quantum Cryptography", "Quantum Sensors",
            "Quantum Communication"
        ],
        "countries": "USA, China, European Union countries, Canada, Australia, Japan, South Korea"
    },
    "Cybersecurity": {
        "subindustries": [
            "Network Security", "Endpoint Security", "Cloud Security", "Identity and Access Management",
            "Security Consulting", "Threat Intelligence", "Incident Response", "Security Software"
        ],
        "countries": "All 195 countries"
    },
    "Food Technology": {
        "subindustries": [
            "Plant-Based Foods", "Cultured Meat", "Food Processing Technology", "Food Safety",
            "Agricultural Technology", "Precision Fermentation", "Food Packaging Innovation"
        ],
        "countries": "All 195 countries"
    },
    "Water Management": {
        "subindustries": [
            "Water Treatment", "Desalination", "Water Distribution", "Wastewater Management",
            "Water Quality Monitoring", "Irrigation Systems", "Water Conservation Technology"
        ],
        "countries": "All 195 countries"
    }
}

print("=" * 80)
print("ENHANCED INDUSTRY CLASSIFICATION")
print("=" * 80)
print(f"Total Industries: {len(ENHANCED_INDUSTRIES)}")
total_subs = sum(len(v["subindustries"]) for v in ENHANCED_INDUSTRIES.values())
print(f"Total Subindustries: {total_subs}")
print(f"Countries Covered: 195 UN Member States")
print("\nIndustries include:")
for industry in ENHANCED_INDUSTRIES.keys():
    print(f"  - {industry}")

# Save to JSON
with open('enhanced_industries.json', 'w') as f:
    json.dump(ENHANCED_INDUSTRIES, f, indent=2)

print("\n\nData saved to enhanced_industries.json")





