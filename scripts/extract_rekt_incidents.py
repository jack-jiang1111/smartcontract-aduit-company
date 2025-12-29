#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract and process incident data from Rekt News
Based on visible data from the leaderboard
"""

import csv
import re
from datetime import datetime

# Comprehensive list of incidents with auditors from Rekt News
# Format: (Protocol, Auditor(s), Amount Lost, Date, Notes)
INCIDENTS = [
    # Major incidents with known auditors
    ("Wormhole", ["Neodyme"], 326000000, "2022-02-02", ""),
    ("Euler Finance", ["Sherlock"], 197000000, "2023-03-13", ""),
    ("Gala Games", ["Anchain", "CertiK"], 216000000, "2024-05-20", ""),
    ("KyberSwap", ["ChainSecurity", "Sherlock"], 48000000, "2023-11-22", ""),
    ("Hedgey Finance", ["Consensys Diligence"], 44700000, "2024-04-19", ""),
    ("Woofi", ["CertiK"], 85000000, "2024-03-05", ""),
    ("ZKasino", ["CertiK"], 33000000, "2024-04-20", ""),
    ("MonoX", ["Halborn", "PeckShield"], 31400000, "2021-11-30", ""),
    ("Grim Finance", ["Solidity Finance"], 30000000, "2021-12-18", ""),
    ("Penpie", ["WatchPug", "Zokyo"], 27000000, "2024-09-03", ""),
    ("StableMagnet", ["Techrate"], 27000000, "2021-06-23", ""),
    ("XToken", ["PeckShield"], 24000000, "2021-05-12", ""),
    ("Harvest Finance", ["Haechi", "PeckShield"], 25000000, "2020-10-26", ""),
    ("Unizen", ["Halborn", "Verichains"], 21000000, "2024-03-08", ""),
    ("Sonne Finance", ["yAudit.dev"], 20000000, "2024-05-15", ""),
    ("Popsicle Finance", ["PeckShield"], 20000000, "2021-08-03", ""),
    ("Uwulend", ["PeckShield"], 19400000, "2024-06-10", ""),
    ("Alpha Finance", ["Quantstamp", "PeckShield"], 37500000, "2021-02-13", ""),
    ("Vee Finance", ["SlowMist"], 34000000, "2021-09-21", ""),
    ("Munchables", ["Entersof"], 62500000, "2024-03-26", ""),
    ("Velocore", ["Zokyo", "Hacken", "ScaleBit"], 6800000, "2024-06-02", ""),
    ("Seneca Protocol", ["Halborn"], 6400000, "2024-02-28", ""),
    ("Audius", ["Kudelski", "OpenZeppelin"], 6000000, "2022-07-23", ""),
    ("Raft", ["Trail of Bits", "Hats Finance"], 3300000, "2023-11-10", ""),
    ("Super Sushi Samurai", ["Verichains"], 4800000, "2024-03-21", ""),
    ("Saddle Finance", ["OpenZeppelin", "CertiK", "Quantstamp"], 275735, "2021-01-20", ""),
    ("ResupplyFi", ["ChainSecurity", "Electi"], 9800000, "2025-06-25", ""),
    ("Cork Protocol", ["Spearbit", "Cantina"], 12000000, "2025-05-28", ""),
    ("Abracadabra", ["Guardian"], 12913691, "2025-03-25", ""),
    ("Team Finance", ["Zokyo"], 15800000, "2022-10-27", ""),
    ("Elephant Money", ["Solidity Finance"], 22200000, "2021-04-12", ""),
    ("Revest Finance", ["Solidity Finance"], 2010000, "2022-03-27", ""),
    ("Dego Finance", ["PeckShield"], 10000000, "2022-02-10", ""),
    ("Arbix Finance", ["CertiK"], 10000000, "2022-01-04", ""),
    ("Rari Capital", ["Quantstamp"], 10000000, "2021-05-08", ""),
    ("Superfluid", ["PeckShield"], 8700000, "2022-02-08", ""),
    ("DeltaPrime", ["PeckShield"], 4850000, "2024-11-11", ""),
    ("Akropolis", ["CertiK", "SmartDec"], 2000000, "2020-11-12", ""),
    ("Onyx Protocol", ["CertiK"], 3800000, "2024-09-25", ""),
    ("Merlin DEX", ["CertiK"], 1820000, "2023-04-25", ""),
    ("Autoshark", ["Techrate"], 745000, "2021-05-24", ""),
    ("Merlin Labs", ["Hacken"], 680000, "2021-05-26", ""),
    ("Warp Finance", ["Hacken"], 7800000, "2020-12-18", ""),
    ("AlexLab", ["CoinFabrik"], 4300000, "2024-05-14", ""),
    ("Zunami Protocol", ["HashEx"], 2100000, "2023-08-13", ""),
    ("The Big Combo (Growth DeFi)", ["Consensys Diligence"], 1300000, "2021-02-09", ""),
    ("Cover", ["Arcadia Group"], 9400000, "2020-12-29", ""),
    ("Crema Finance", ["Bramah Systems"], 8800000, "2022-07-02", ""),
    ("Level Finance", ["Obelisk"], 1100000, "2023-05-01", ""),
    ("Clober Dex", ["Kupia Security"], 500000, "2024-12-10", ""),
    ("SIR Trading", ["Egis Security"], 355000, "2025-03-30", ""),
]

# Auditor name normalization
AUDITOR_MAP = {
    'Certik': 'CertiK',
    'CertiK': 'CertiK',
    'PeckShield': 'PeckShield',
    'Peckshield': 'PeckShield',
    'Quantstamp': 'Quantstamp',
    'QuantStamp': 'Quantstamp',
    'OpenZeppelin': 'OpenZeppelin',
    'Openzeppelin': 'OpenZeppelin',
    'Consensys Diligence': 'Consensys Diligence',
    'Consensys Dilligence': 'Consensys Diligence',
    'ChainSecurity': 'ChainSecurity',
    'Sherlock': 'Sherlock',
    'Halborn': 'Halborn',
    'Verichains': 'Verichains',
    'Zokyo': 'Zokyo',
    'Zokyo Security': 'Zokyo',
    'Watch Pug': 'WatchPug',
    'WatchPug': 'WatchPug',
    'yAudit': 'yAudit.dev',
    'yAudit.dev': 'yAudit.dev',
    'Solidity Finance': 'Solidity Finance',
    'Hacken': 'Hacken',
    'SlowMist': 'SlowMist',
    'Slowmist': 'SlowMist',
    'ScaleBit': 'ScaleBit',
    'Scalebit': 'ScaleBit',
    'Trail of Bits': 'Trail of Bits',
    'Guardian': 'Guardian',
    'Guardian Audits': 'Guardian',
    'Spearbit': 'Spearbit',
    'HashEx': 'HashEx',
    'Hashex': 'HashEx',
    'CoinFabrik': 'CoinFabrik',
    'Techrate': 'Techrate',
    'Haechi': 'Haechi',
    'Neodyme': 'Neodyme',
    'Anchain': 'Anchain',
    'Entersof': 'Entersof',
    'Electi': 'Electi',
    'Cantina': 'Cantina',  # Not in our list, but keep for reference
    'Hats Finance': 'Hats Finance',  # Not in our list
    'Kudelski': 'Kudelski',  # Not in our list
    'SmartDec': 'SmartDec',  # Not in our list
    'Arcadia Group': 'Arcadia Group',  # Not in our list
    'Bramah Systems': 'Bramah Systems',  # Not in our list
    'Obelisk': 'Obelisk',  # Not in our list
    'Kupia Security': 'Kupia Security',  # Not in our list
    'Egis Security': 'Egis Security',  # Not in our list
}

def normalize_auditor(auditor_name):
    """Normalize auditor name"""
    return AUDITOR_MAP.get(auditor_name, auditor_name)

def create_audit_entries():
    """Create audit entries from incident data"""
    entries = []
    
    for protocol, auditors, amount, date, notes in INCIDENTS:
        for auditor in auditors:
            normalized_auditor = normalize_auditor(auditor)
            
            # Only include auditors from our company list
            # We'll filter later, but include all for now
            entries.append({
                'Auditor': normalized_auditor,
                'Protocol': protocol,
                'Audit Date': '',  # We don't have audit dates
                'Scope Covered (Y/N)': 'Y',
                'TVL at Audit ($)': '',  # Estimate based on loss amount
                'Critical Infra (Y/N)': 'Y' if amount >= 10000000 else 'N',
                'Post-Audit Incident (Y/N)': 'Y',
                'Loss ($)': str(amount),
                'Code Changed After Audit (Y/N)': 'N',  # Default assumption
                'Time to Incident (days)': '',  # Can't calculate without audit date
            })
    
    return entries

def main():
    entries = create_audit_entries()
    
    # Read existing entries
    existing = []
    try:
        with open('audits_raw_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            existing = [row for row in reader if row.get('Post-Audit Incident (Y/N)', '').upper() == 'Y']
    except FileNotFoundError:
        pass
    
    # Combine (avoid duplicates based on protocol + auditor)
    seen = set()
    all_entries = []
    
    for entry in existing:
        key = (entry['Auditor'], entry['Protocol'])
        if key not in seen:
            seen.add(key)
            all_entries.append(entry)
    
    for entry in entries:
        key = (entry['Auditor'], entry['Protocol'])
        if key not in seen:
            seen.add(key)
            all_entries.append(entry)
    
    # Write to CSV
    fieldnames = [
        'Auditor', 'Protocol', 'Audit Date', 'Scope Covered (Y/N)',
        'TVL at Audit ($)', 'Critical Infra (Y/N)', 'Post-Audit Incident (Y/N)',
        'Loss ($)', 'Code Changed After Audit (Y/N)', 'Time to Incident (days)'
    ]
    
    with open('audits_raw_data.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_entries)
    
    print(f"Processed {len(entries)} incident entries")
    print(f"Total entries in CSV: {len(all_entries)}")
    
    # Count by auditor
    from collections import Counter
    auditor_counts = Counter([e['Auditor'] for e in all_entries if e.get('Post-Audit Incident (Y/N)', '').upper() == 'Y'])
    print("\nIncidents by Auditor:")
    for auditor, count in auditor_counts.most_common(10):
        print(f"  {auditor}: {count}")

if __name__ == '__main__':
    main()


