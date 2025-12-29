#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create audit rating framework CSV files and scoring system
Based on spread_sheet_format.md and critia files
"""

import csv
import math
from typing import List, Dict

# Read company names
with open('company_names.txt', 'r', encoding='utf-8') as f:
    companies = [line.strip() for line in f if line.strip()]

print(f"Processing {len(companies)} companies...")

# Create Tab 1: Auditors (initial structure)
auditors_data = []
for company in companies:
    auditors_data.append({
        'Auditor': company,
        'Total Score': '',
        'Tier': ''
    })

with open('auditors.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['Auditor', 'Total Score', 'Tier'])
    writer.writeheader()
    writer.writerows(auditors_data)

print("Created auditors.csv (Tab 1)")

# Create Tab 2: Audits (Raw Data) - Template structure
# This would need to be populated with actual audit data
audits_header = [
    'Auditor',
    'Protocol',
    'Audit Date',
    'Scope Covered (Y/N)',
    'TVL at Audit ($)',
    'Critical Infra (Y/N)',
    'Post-Audit Incident (Y/N)',
    'Loss ($)',
    'Code Changed After Audit (Y/N)',
    'Time to Incident (days)'
]

with open('audits_raw_data.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(audits_header)
    # Add a few example rows as template
    writer.writerow(['OpenZeppelin', 'Example Protocol', '2024-01-01', 'Y', '1000000000', 'Y', 'N', '0', 'N', ''])

print("Created audits_raw_data.csv (Tab 2) - Template structure")

# Create Tab 3: Incidents (Derived) - Will be auto-calculated
incidents_header = [
    'Auditor',
    'Protocol',
    'Incident Severity',
    'Time Penalty Multiplier',
    'Total Penalty'
]

with open('incidents.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(incidents_header)

print("Created incidents.csv (Tab 3)")

# Create Tab 4: Scores - Structure
scores_header = [
    'Auditor',
    'Incident Score (40%)',
    'Trust Score (25%)',
    'Depth Score (15%)',
    'Transparency Score (10%)',
    'Research Score (5%)',
    'Support Score (5%)',
    'Total Score',
    'Tier'
]

scores_data = []
for company in companies:
    scores_data.append({
        'Auditor': company,
        'Incident Score (40%)': '',
        'Trust Score (25%)': '',
        'Depth Score (15%)': '',
        'Transparency Score (10%)': '',
        'Research Score (5%)': '',
        'Support Score (5%)': '',
        'Total Score': '',
        'Tier': ''
    })

with open('scores.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=scores_header)
    writer.writeheader()
    writer.writerows(scores_data)

print("Created scores.csv (Tab 4)")

print("\nFramework CSV files created successfully!")
print("Next steps:")
print("1. Populate audits_raw_data.csv with actual audit data")
print("2. Run calculate_scores.py to compute ratings")

