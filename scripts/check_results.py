#!/usr/bin/env python3
import csv
from collections import Counter

with open('final_rating.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(f'Total companies: {len(rows)}')
print(f'\nTier distribution:')
tiers = Counter([r['Tier Ranking'] for r in rows])
for tier, count in sorted(tiers.items()):
    print(f'  {tier}: {count}')

print(f'\nCompanies with lowest scores (bottom 10):')
for r in sorted(rows, key=lambda x: float(x['Score']))[:10]:
    print(f"  {r['Company Name']}: {r['Score']} ({r['Tier Ranking']})")

print(f'\nCompanies with highest incident counts:')
# Read incident data
incidents = {}
with open('audits_raw_data.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        auditor = row.get('Auditor', '').strip()
        if row.get('Post-Audit Incident (Y/N)', '').upper() == 'Y':
            incidents[auditor] = incidents.get(auditor, 0) + 1

for company, count in sorted(incidents.items(), key=lambda x: x[1], reverse=True)[:10]:
    score_row = next((r for r in rows if r['Company Name'] == company), None)
    score = score_row['Score'] if score_row else 'N/A'
    print(f"  {company}: {count} incidents, Score: {score}")


