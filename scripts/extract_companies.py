#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract company names from rated_company_list.md"""

import re
import csv

# Read the file
with open('rated_company_list.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract company names (lines with em dash or hyphen)
companies = []
for line in content.split('\n'):
    line = line.strip()
    # Match lines with em dash (—) or regular dash (-)
    if '—' in line or (line and not line.startswith('#') and not line.startswith('🛡')):
        # Extract company name (before the dash)
        if '—' in line:
            company = line.split('—')[0].strip()
        elif ' - ' in line:
            company = line.split(' - ')[0].strip()
        else:
            continue
        
        if company and company not in companies:
            companies.append(company)

# Remove empty strings and filter
companies = [c for c in companies if c and len(c) > 1]

print(f"Found {len(companies)} companies:")
for i, company in enumerate(companies, 1):
    print(f"{i}. {company}")

# Save to a text file for reference
with open('company_names.txt', 'w', encoding='utf-8') as f:
    for company in companies:
        f.write(f"{company}\n")

print(f"\nCompany names saved to company_names.txt")

