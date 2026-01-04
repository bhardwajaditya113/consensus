import pandas as pd
import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Load enhanced industries
with open('enhanced_industries.json', 'r') as f:
    ENHANCED_INDUSTRIES = json.load(f)

# Create a new workbook
wb = Workbook()
ws = wb.active
ws.title = "Industries and Subindustries"

# Define styles
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
industry_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
industry_font = Font(bold=True, size=11)
subindustry_font = Font(size=10)
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Set column headers
headers = ["Industry", "Subindustries", "Countries Coverage", "Notes"]
for col_num, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col_num, value=header)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    cell.border = border

# Set column widths
ws.column_dimensions['A'].width = 30
ws.column_dimensions['B'].width = 60
ws.column_dimensions['C'].width = 40
ws.column_dimensions['D'].width = 30

# Add data
row_num = 2
for industry, data in ENHANCED_INDUSTRIES.items():
    subindustries = data.get("subindustries", [])
    countries = data.get("countries", "All 195 countries")
    
    # Industry name cell
    industry_cell = ws.cell(row=row_num, column=1, value=industry)
    industry_cell.fill = industry_fill
    industry_cell.font = industry_font
    industry_cell.alignment = Alignment(vertical='top', wrap_text=True)
    industry_cell.border = border
    
    # Subindustries cell
    subindustries_text = "\n".join([f"• {sub}" for sub in subindustries])
    sub_cell = ws.cell(row=row_num, column=2, value=subindustries_text)
    sub_cell.font = subindustry_font
    sub_cell.alignment = Alignment(vertical='top', wrap_text=True)
    sub_cell.border = border
    
    # Countries cell
    countries_cell = ws.cell(row=row_num, column=3, value=countries)
    countries_cell.alignment = Alignment(vertical='top', wrap_text=True)
    countries_cell.border = border
    
    # Notes cell
    notes = f"Total Subindustries: {len(subindustries)}"
    notes_cell = ws.cell(row=row_num, column=4, value=notes)
    notes_cell.alignment = Alignment(vertical='top', wrap_text=True)
    notes_cell.border = border
    
    # Set row height for better visibility
    ws.row_dimensions[row_num].height = max(30, len(subindustries) * 15)
    
    row_num += 1

# Freeze header row
ws.freeze_panes = 'A2'

# Add summary sheet
ws_summary = wb.create_sheet("Summary")
ws_summary.append(["Industry Analysis Summary"])
ws_summary.append([])
ws_summary.append(["Total Industries", len(ENHANCED_INDUSTRIES)])
total_subs = sum(len(v.get("subindustries", [])) for v in ENHANCED_INDUSTRIES.values())
ws_summary.append(["Total Subindustries", total_subs])
ws_summary.append(["Countries Covered", "195 UN Member States"])
ws_summary.append([])
ws_summary.append(["Last Updated", pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")])
ws_summary.append([])
ws_summary.append(["Data Sources", "GICS, ISIC, CIA World Factbook, Industry Reports"])
ws_summary.append(["Research Coverage", "Visible Web, Academic Databases, Industry Publications"])

# Style summary sheet
for row in ws_summary.iter_rows(min_row=1, max_row=1):
    for cell in row:
        cell.font = Font(bold=True, size=14)

# Save the workbook
output_file = "Industries_Updated.xlsx"
wb.save(output_file)
print(f"\nExcel file updated and saved as: {output_file}")
print(f"Total Industries: {len(ENHANCED_INDUSTRIES)}")
print(f"Total Subindustries: {total_subs}")
print(f"Countries: 195 UN Member States")





