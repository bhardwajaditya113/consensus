import pandas as pd
import json

# Read the Excel file
df = pd.read_excel('Industries.xlsx', header=None)

# Parse industries and subindustries
industries_data = {}

# Process each column (skip column 0 as it's mostly empty)
for col_idx in range(1, 5):
    col_data = df.iloc[:, col_idx].dropna()
    
    current_industry = None
    for idx, value in col_data.items():
        value_str = str(value).strip()
        
        # Skip empty values
        if not value_str or value_str == 'nan' or value_str == '\n\n':
            continue
        
        # Check if this is an industry (usually shorter, no newlines or has specific pattern)
        # Subindustries usually have newlines separating them
        if '\n' not in value_str or len(value_str.split('\n')) <= 2:
            # This might be an industry name
            if value_str and value_str not in industries_data:
                current_industry = value_str
                industries_data[current_industry] = []
        else:
            # This is likely subindustries
            if current_industry:
                subindustries = [s.strip() for s in value_str.split('\n') if s.strip()]
                industries_data[current_industry].extend(subindustries)
            else:
                # Try to extract industry name from first line
                lines = [s.strip() for s in value_str.split('\n') if s.strip()]
                if lines:
                    current_industry = lines[0]
                    if current_industry not in industries_data:
                        industries_data[current_industry] = []
                    industries_data[current_industry].extend(lines[1:])

# Also check for industries that might be standalone
for col_idx in range(1, 5):
    col_data = df.iloc[:, col_idx].dropna()
    for idx, value in col_data.items():
        value_str = str(value).strip()
        if value_str and value_str != 'nan' and '\n' not in value_str:
            if value_str not in industries_data:
                industries_data[value_str] = []

# Print structured data
print("=" * 80)
print("INDUSTRIES AND SUBINDUSTRIES EXTRACTED:")
print("=" * 80)
for industry, subindustries in industries_data.items():
    print(f"\n{industry}:")
    if subindustries:
        for sub in subindustries:
            print(f"  - {sub}")
    else:
        print("  (No subindustries listed)")

# Save to JSON for reference
with open('industries_extracted.json', 'w') as f:
    json.dump(industries_data, f, indent=2)

print(f"\n\nTotal Industries: {len(industries_data)}")
total_subindustries = sum(len(subs) for subs in industries_data.values())
print(f"Total Subindustries: {total_subindustries}")





