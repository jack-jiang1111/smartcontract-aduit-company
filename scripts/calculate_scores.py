#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculate audit company scores based on the framework
Based on formulas from spread_sheet_format.md
"""

import csv
import math
from typing import Dict, List
from collections import defaultdict

def calculate_trust_score(audits: List[Dict]) -> float:
    """
    Calculate TVL-Weighted Trust Score (25%)
    TrustPoints = LN(1 + TVL_at_Audit)
    Critical infra bonus: * 1.25
    """
    total_trust_points = 0.0
    
    for audit in audits:
        try:
            tvl = float(audit.get('TVL at Audit ($)', 0) or 0)
            if tvl > 0:
                trust_points = math.log(1 + tvl)
                
                # Critical infra bonus
                if audit.get('Critical Infra (Y/N)', '').upper() == 'Y':
                    trust_points *= 1.25
                
                total_trust_points += trust_points
        except (ValueError, TypeError):
            continue
    
    return total_trust_points

def calculate_incident_score(audits: List[Dict]) -> float:
    """
    Calculate Post-Audit Incident Score (40%)
    This is a penalty system - higher incidents = lower score
    """
    total_penalty = 0.0
    
    for audit in audits:
        incident = audit.get('Post-Audit Incident (Y/N)', '').upper() == 'Y'
        scope_covered = audit.get('Scope Covered (Y/N)', '').upper() == 'Y'
        code_changed = audit.get('Code Changed After Audit (Y/N)', '').upper() == 'Y'
        
        if not (incident and scope_covered and not code_changed):
            continue
        
        try:
            loss = float(audit.get('Loss ($)', 0) or 0)
            tvl = float(audit.get('TVL at Audit ($)', 0) or 0)
            
            if tvl > 0:
                # Incident severity
                severity = math.log(1 + (loss / tvl))
                
                # Time penalty multiplier
                time_to_incident = audit.get('Time to Incident (days)', '')
                try:
                    days = float(time_to_incident) if time_to_incident else 999
                except (ValueError, TypeError):
                    days = 999
                
                if days < 30:
                    time_multiplier = 1.5
                elif days < 180:
                    time_multiplier = 1.2
                else:
                    time_multiplier = 1.0
                
                total_penalty += severity * time_multiplier
        except (ValueError, TypeError):
            continue
    
    # Convert penalty to score (inverted, max 100)
    incident_score = max(0, 100 - (total_penalty * 50))
    return incident_score

def normalize_score(raw_score: float, max_score: float) -> float:
    """Normalize score to 0-100 range"""
    if max_score == 0:
        return 0
    return 100 * (raw_score / max_score)

def determine_tier(total_score: float) -> str:
    """Determine tier based on total score"""
    if total_score >= 85:
        return 'Tier 1'
    elif total_score >= 70:
        return 'Tier 2'
    elif total_score >= 55:
        return 'Tier 3'
    else:
        return 'Unranked'

def calculate_scores():
    """Main function to calculate all scores"""
    
    # Read audits data
    audits_by_auditor = defaultdict(list)
    
    try:
        with open('../results/audits_raw_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                auditor = row.get('Auditor', '').strip()
                if auditor:
                    audits_by_auditor[auditor].append(row)
    except FileNotFoundError:
        print("Warning: audits_raw_data.csv not found. Using empty data.")
    
    # Read company names
    with open('../docs/company_names.txt', 'r', encoding='utf-8') as f:
        companies = [line.strip() for line in f if line.strip()]
    
    # Calculate scores for each auditor
    results = []
    trust_scores_raw = {}
    
    for company in companies:
        audits = audits_by_auditor.get(company, [])
        
        # Calculate component scores
        trust_raw = calculate_trust_score(audits)
        trust_scores_raw[company] = trust_raw
        incident_score = calculate_incident_score(audits)
        
        # For now, set other scores to placeholder values
        # These would need manual input or additional data sources
        depth_score = 0  # Would need audit methodology data
        transparency_score = 0  # Would need transparency data
        research_score = 0  # Would need research contribution data
        support_score = 0  # Would need post-audit support data
        
        results.append({
            'company': company,
            'trust_raw': trust_raw,
            'incident_score': incident_score,
            'depth_score': depth_score,
            'transparency_score': transparency_score,
            'research_score': research_score,
            'support_score': support_score
        })
    
    # Normalize trust scores
    max_trust = max([r['trust_raw'] for r in results]) if results else 1
    for result in results:
        result['trust_score'] = normalize_score(result['trust_raw'], max_trust)
    
    # Calculate total scores
    final_results = []
    for result in results:
        total_score = (
            0.40 * result['incident_score'] +
            0.25 * result['trust_score'] +
            0.15 * result['depth_score'] +
            0.10 * result['transparency_score'] +
            0.05 * result['research_score'] +
            0.05 * result['support_score']
        )
        
        tier = determine_tier(total_score)
        
        final_results.append({
            'Company Name': result['company'],
            'Score': round(total_score, 2),
            'Tier Ranking': tier,
            'Explanation': generate_explanation(result, total_score, tier)
        })
    
    # Write final results
    with open('../results/final_rating.csv', 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['Company Name', 'Score', 'Tier Ranking', 'Explanation']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(final_results)
    
    print(f"Calculated scores for {len(final_results)} companies")
    print("Results saved to final_rating.csv")
    
    return final_results

def generate_explanation(result: Dict, total_score: float, tier: str) -> str:
    """Generate a short explanation of the score and ranking"""
    parts = []
    
    if result['incident_score'] < 50:
        parts.append("High post-audit incident rate")
    elif result['incident_score'] > 90:
        parts.append("Excellent track record with minimal incidents")
    
    if result['trust_score'] > 80:
        parts.append("trusted by major protocols")
    elif result['trust_score'] < 30:
        parts.append("limited high-value audit history")
    
    if total_score >= 85:
        parts.append("top-tier security firm")
    elif total_score >= 70:
        parts.append("reliable auditor")
    elif total_score >= 55:
        parts.append("developing reputation")
    else:
        parts.append("needs improvement")
    
    return ". ".join(parts) + "."

if __name__ == '__main__':
    calculate_scores()

