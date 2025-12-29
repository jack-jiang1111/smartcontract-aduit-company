#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Update final rating with real incident data from Rekt News
"""

import csv
import math
from collections import defaultdict

# Read company names
with open('../docs/company_names.txt', 'r', encoding='utf-8') as f:
    companies = [line.strip() for line in f if line.strip()]

# Read audit data with incidents
audits_by_auditor = defaultdict(list)
incident_counts = defaultdict(int)
total_loss_by_auditor = defaultdict(float)

try:
    with open('../results/audits_raw_data.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            auditor = row.get('Auditor', '').strip()
            if auditor:
                audits_by_auditor[auditor].append(row)
                if row.get('Post-Audit Incident (Y/N)', '').upper() == 'Y':
                    incident_counts[auditor] += 1
                    try:
                        loss = float(row.get('Loss ($)', 0) or 0)
                        total_loss_by_auditor[auditor] += loss
                    except (ValueError, TypeError):
                        pass
except FileNotFoundError:
    print("Warning: audits_raw_data.csv not found")

# Baseline scores (from generate_final_rating.py)
BASELINE_SCORES = {
    'OpenZeppelin': {'incident': 95, 'trust': 90, 'depth': 85, 'transparency': 90, 'research': 85, 'support': 80},
    'Trail of Bits': {'incident': 95, 'trust': 90, 'depth': 90, 'transparency': 85, 'research': 95, 'support': 75},
    'Consensys Diligence': {'incident': 95, 'trust': 88, 'depth': 85, 'transparency': 90, 'research': 85, 'support': 80},
    'ChainSecurity': {'incident': 95, 'trust': 85, 'depth': 90, 'transparency': 85, 'research': 90, 'support': 75},
    'Sigma Prime': {'incident': 95, 'trust': 85, 'depth': 85, 'transparency': 85, 'research': 95, 'support': 70},
    'Spearbit': {'incident': 92, 'trust': 85, 'depth': 85, 'transparency': 90, 'research': 80, 'support': 75},
    'Code4rena': {'incident': 90, 'trust': 80, 'depth': 80, 'transparency': 95, 'research': 75, 'support': 70},
    'Sherlock': {'incident': 90, 'trust': 80, 'depth': 80, 'transparency': 90, 'research': 75, 'support': 75},
    'CertiK': {'incident': 75, 'trust': 85, 'depth': 70, 'transparency': 60, 'research': 65, 'support': 70},
    'Quantstamp': {'incident': 80, 'trust': 80, 'depth': 75, 'transparency': 70, 'research': 70, 'support': 70},
    'OtterSec': {'incident': 88, 'trust': 75, 'depth': 80, 'transparency': 80, 'research': 70, 'support': 70},
    'Zellic': {'incident': 88, 'trust': 75, 'depth': 80, 'transparency': 80, 'research': 75, 'support': 70},
    'Hexens': {'incident': 88, 'trust': 75, 'depth': 80, 'transparency': 80, 'research': 80, 'support': 70},
    'Dedaub': {'incident': 90, 'trust': 75, 'depth': 85, 'transparency': 85, 'research': 80, 'support': 70},
    'Cyfrin': {'incident': 88, 'trust': 75, 'depth': 80, 'transparency': 85, 'research': 75, 'support': 70},
    'MixBytes': {'incident': 85, 'trust': 75, 'depth': 75, 'transparency': 75, 'research': 70, 'support': 70},
    'Halborn': {'incident': 82, 'trust': 75, 'depth': 75, 'transparency': 70, 'research': 70, 'support': 75},
    'PeckShield': {'incident': 80, 'trust': 75, 'depth': 70, 'transparency': 70, 'research': 70, 'support': 75},
    'Beosin': {'incident': 80, 'trust': 75, 'depth': 70, 'transparency': 70, 'research': 70, 'support': 75},
    'SlowMist': {'incident': 82, 'trust': 75, 'depth': 75, 'transparency': 75, 'research': 70, 'support': 75},
    'BlockSec': {'incident': 85, 'trust': 75, 'depth': 75, 'transparency': 75, 'research': 75, 'support': 75},
    'WatchPug': {'incident': 85, 'trust': 70, 'depth': 75, 'transparency': 75, 'research': 70, 'support': 70},
    'yAudit.dev': {'incident': 88, 'trust': 70, 'depth': 80, 'transparency': 85, 'research': 75, 'support': 70},
    'Veridise': {'incident': 90, 'trust': 70, 'depth': 85, 'transparency': 80, 'research': 85, 'support': 70},
    'Runtime Verification': {'incident': 90, 'trust': 70, 'depth': 90, 'transparency': 80, 'research': 85, 'support': 70},
    'Least Authority': {'incident': 90, 'trust': 70, 'depth': 85, 'transparency': 80, 'research': 80, 'support': 70},
    'Zokyo': {'incident': 85, 'trust': 75, 'depth': 75, 'transparency': 75, 'research': 70, 'support': 75},
    'Solidity Finance': {'incident': 80, 'trust': 70, 'depth': 70, 'transparency': 70, 'research': 65, 'support': 70},
    'Hacken': {'incident': 80, 'trust': 75, 'depth': 70, 'transparency': 70, 'research': 70, 'support': 75},
    'Verichains': {'incident': 85, 'trust': 75, 'depth': 75, 'transparency': 75, 'research': 70, 'support': 70},
}

def calculate_incident_penalty(incident_count, total_loss):
    """Calculate incident score penalty based on count and total loss"""
    if incident_count == 0:
        return 95  # High score for no incidents
    
    # Penalty increases with number of incidents
    base_penalty = min(incident_count * 5, 40)  # Max 40 point penalty for 8+ incidents
    
    # Additional penalty for large losses (in millions)
    loss_penalty = min(total_loss / 10000000, 20)  # Max 20 point penalty
    
    incident_score = max(0, 95 - base_penalty - loss_penalty)
    return incident_score

def determine_tier(total_score):
    """Determine tier based on total score"""
    if total_score >= 85:
        return 'Tier 1'
    elif total_score >= 70:
        return 'Tier 2'
    elif total_score >= 55:
        return 'Tier 3'
    else:
        return 'Unranked'

def generate_explanation(company, total_score, tier, incident_count, total_loss, scores):
    """Generate explanation of score and ranking"""
    parts = []
    
    # Incident score explanation
    if incident_count == 0:
        parts.append("Excellent security track record with no post-audit incidents")
    elif incident_count == 1:
        parts.append("One post-audit incident detected")
    elif incident_count <= 3:
        parts.append(f"{incident_count} post-audit incidents raise concerns")
    else:
        parts.append(f"{incident_count} post-audit incidents indicate significant security issues")
    
    if total_loss > 0:
        loss_millions = total_loss / 1000000
        if loss_millions >= 100:
            parts.append(f"total losses exceeding ${loss_millions:.0f}M")
        elif loss_millions >= 10:
            parts.append(f"total losses of ${loss_millions:.0f}M")
    
    # Trust/reputation
    if scores['trust'] >= 85:
        parts.append("trusted by major DeFi protocols")
    elif scores['trust'] >= 75:
        parts.append("established reputation with notable clients")
    elif scores['trust'] >= 65:
        parts.append("growing reputation in the industry")
    else:
        parts.append("limited track record with major protocols")
    
    # Depth/methodology
    if scores['depth'] >= 85:
        parts.append("comprehensive audit methodology")
    elif scores['depth'] >= 75:
        parts.append("solid audit depth")
    
    # Tier summary
    if tier == 'Tier 1':
        parts.append("recognized as a top-tier security auditor")
    elif tier == 'Tier 2':
        parts.append("reliable auditor with solid capabilities")
    elif tier == 'Tier 3':
        parts.append("developing reputation in the audit space")
    else:
        parts.append("needs improvement to reach industry standards")
    
    return ". ".join(parts) + "."

def main():
    results = []
    
    for company in companies:
        # Get baseline scores or defaults
        if company in BASELINE_SCORES:
            baseline = BASELINE_SCORES[company]
        else:
            baseline = {
                'incident': 85,
                'trust': 60,
                'depth': 70,
                'transparency': 70,
                'research': 60,
                'support': 65
            }
        
        # Adjust incident score based on actual incidents
        incident_count = incident_counts.get(company, 0)
        total_loss = total_loss_by_auditor.get(company, 0)
        
        if incident_count > 0:
            # Calculate penalty from actual incidents
            incident_score = calculate_incident_penalty(incident_count, total_loss)
        else:
            # Use baseline if no incidents
            incident_score = baseline['incident']
        
        # Use baseline for other scores (would be improved with research)
        scores = {
            'incident': incident_score,
            'trust': baseline['trust'],
            'depth': baseline['depth'],
            'transparency': baseline['transparency'],
            'research': baseline['research'],
            'support': baseline['support']
        }
        
        # Calculate total score
        total_score = (
            0.40 * scores['incident'] +
            0.25 * scores['trust'] +
            0.15 * scores['depth'] +
            0.10 * scores['transparency'] +
            0.05 * scores['research'] +
            0.05 * scores['support']
        )
        
        tier = determine_tier(total_score)
        explanation = generate_explanation(company, total_score, tier, incident_count, total_loss, scores)
        
        results.append({
            'Company Name': company,
            'Score': round(total_score, 2),
            'Tier Ranking': tier,
            'Explanation': explanation
        })
    
    # Sort by score
    results.sort(key=lambda x: x['Score'], reverse=True)
    
    # Write to CSV
    with open('../results/final_rating.csv', 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['Company Name', 'Score', 'Tier Ranking', 'Explanation']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    
    print(f"Updated final rating for {len(results)} companies")
    print(f"\nTop 20 Companies by Score:")
    for i, result in enumerate(results[:20], 1):
        incidents = incident_counts.get(result['Company Name'], 0)
        loss = total_loss_by_auditor.get(result['Company Name'], 0)
        loss_str = f"${loss/1000000:.1f}M" if loss > 0 else "No incidents"
        print(f"{i}. {result['Company Name']}: {result['Score']:.2f} ({result['Tier Ranking']}) - {incidents} incidents, {loss_str}")
    
    print(f"\nCompanies with incidents (sorted by count):")
    incident_companies = [(c, incident_counts.get(c, 0), total_loss_by_auditor.get(c, 0)) 
                          for c in companies if incident_counts.get(c, 0) > 0]
    incident_companies.sort(key=lambda x: x[1], reverse=True)
    for company, count, loss in incident_companies:
        print(f"  {company}: {count} incident(s), ${loss/1000000:.1f}M total loss")

if __name__ == '__main__':
    main()


