#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract incident data from Rekt News leaderboard
This will be populated with data scraped from the browser
"""

import csv
import json
from datetime import datetime

# Data extracted from Rekt News leaderboard
# Format: Protocol, Auditor(s), Amount Lost, Date, URL
REKT_DATA = [
    # Top incidents with auditors
    ("Wormhole", "Neodyme", 326000000, "2022-02-02", "https://rekt.news/wormhole-rekt"),
    ("Euler Finance", "Sherlock", 197000000, "2023-03-13", "https://rekt.news/euler-rekt"),
    ("Gala Games", "Anchain, CertiK", 216000000, "2024-05-20", "https://rekt.news/gala-games-rekt"),
    ("KyberSwap", "ChainSecurity, Sherlock", 48000000, "2023-11-22", "https://rekt.news/kyberswap-rekt"),
    ("Hedgey Finance", "Consensys Diligence", 44700000, "2024-04-19", "https://rekt.news/hedgey-finance-rekt"),
    ("Woofi", "CertiK", 85000000, "2024-03-05", "https://rekt.news/woo-rekt"),
    ("ZKasino", "CertiK", 33000000, "2024-04-20", "https://rekt.news/zkasino-rekt"),
    ("MonoX", "Halborn, PeckShield", 31400000, "2021-11-30", "https://rekt.news/monox-rekt"),
    ("Grim Finance", "Solidity Finance", 30000000, "2021-12-18", "https://rekt.news/grim-finance-rekt"),
    ("Penpie", "WatchPug, Zokyo", 27000000, "2024-09-03", "https://rekt.news/penpie-rekt"),
    ("StableMagnet", "Techrate", 27000000, "2021-06-23", "https://rekt.news/stablemagnet-rekt"),
    ("XToken", "PeckShield", 24000000, "2021-05-12", "https://rekt.news/xtoken-rekt"),
    ("Harvest Finance", "Haechi, PeckShield", 25000000, "2020-10-26", "https://rekt.news/harvest-finance-rekt"),
    ("Unizen", "Halborn, Verichains", 21000000, "2024-03-08", "https://rekt.news/unizen-rekt"),
    ("Sonne Finance", "yAudit.dev", 20000000, "2024-05-15", "https://rekt.news/sonne-finance-rekt"),
    ("Popsicle Finance", "PeckShield", 20000000, "2021-08-03", "https://rekt.news/popsicle-rekt"),
    ("Uwulend", "PeckShield", 19400000, "2024-06-10", "https://rekt.news/uwulend-rekt"),
    ("Alpha Finance", "Quantstamp, PeckShield", 37500000, "2021-02-13", "https://rekt.news/alpha-finance-rekt"),
    ("Vee Finance", "SlowMist", 34000000, "2021-09-21", "https://rekt.news/veefinance-rekt"),
    ("Munchables", "Entersof", 62500000, "2024-03-26", "https://rekt.news/munchables-rekt"),
    ("Velocore", "Zokyo, Hacken, ScaleBit", 6800000, "2024-06-02", "https://rekt.news/velocore-rekt"),
    ("Seneca Protocol", "Halborn", 6400000, "2024-02-28", "https://rekt.news/seneca-protocol-rekt"),
    ("Audius", "Kudelski, OpenZeppelin", 6000000, "2022-07-23", "https://rekt.news/audius-rekt"),
    ("Raft", "Trail of Bits, Hats Finance", 3300000, "2023-11-10", "https://rekt.news/raft-rekt"),
    ("Super Sushi Samurai", "Verichains", 4800000, "2024-03-21", "https://rekt.news/sss-rekt"),
    ("Saddle Finance", "OpenZeppelin, CertiK, Quantstamp", 275735, "2021-01-20", "https://rekt.news/saddle-finance-rekt"),
    ("ResupplyFi", "ChainSecurity, Electi", 9800000, "2025-06-25", "https://rekt.news/resupplyfi-rekt"),
    ("Cork Protocol", "Spearbit, Cantina", 12000000, "2025-05-28", "https://rekt.news/cork-protocol-rekt"),
    ("Abracadabra", "Guardian", 12913691, "2025-03-25", "https://rekt.news/abracadabra-rekt2"),
    ("Team Finance", "Zokyo", 15800000, "2022-10-27", "https://rekt.news/teamfinance-rekt"),
    ("Elephant Money", "Solidity Finance", 22200000, "2021-04-12", "https://rekt.news/elephant-money-rekt"),
    ("Revest Finance", "Solidity Finance", 2010000, "2022-03-27", "https://rekt.news/revest-finance-rekt"),
    ("Dego Finance", "PeckShield", 10000000, "2022-02-10", "https://rekt.news/dego-finance-rekt"),
    ("Arbix Finance", "CertiK", 10000000, "2022-01-04", "https://rekt.news/arbix-rekt"),
    ("Rari Capital", "Quantstamp", 10000000, "2021-05-08", "https://rekt.news/rari-capital-rekt"),
    ("Superfluid", "PeckShield", 8700000, "2022-02-08", "https://rekt.news/superfluid-rekt"),
    ("DeltaPrime", "PeckShield", 4850000, "2024-11-11", "https://rekt.news/deltaprime-rekt2"),
    ("Akropolis", "CertiK, SmartDec", 2000000, "2020-11-12", "https://rekt.news/akropolis-rekt"),
    ("Onyx Protocol", "CertiK", 3800000, "2024-09-25", "https://rekt.news/onyx-protocol-rekt2"),
    ("Merlin DEX", "CertiK", 1820000, "2023-04-25", "https://rekt.news/merlin-dex-rekt"),
    ("Autoshark", "Techrate", 745000, "2021-05-24", "https://rekt.news/autoshark-rekt"),
    ("Merlin Labs", "Hacken", 680000, "2021-05-26", "https://rekt.news/merlinlabs-rekt"),
    ("Warp Finance", "Hacken", 7800000, "2020-12-18", "https://rekt.news/warp-finance-rekt"),
    ("AlexLab", "CoinFabrik", 4300000, "2024-05-14", "https://rekt.news/alexlab-rekt"),
    ("Zunami Protocol", "HashEx", 2100000, "2023-08-13", "https://rekt.news/zunami-protocol-rekt"),
]

def normalize_auditor_name(auditor_str):
    """Normalize auditor names to match our company list"""
    if not auditor_str or auditor_str.upper() in ['N/A', 'UNAUDITED', 'OUT OF SCOPE', 'OUT OF SCOPE', 'INTERNAL AUDIT']:
        return None
    
    # Map variations to standard names
    auditor_map = {
        'Certik': 'CertiK',
        'CertiK': 'CertiK',
        'PeckShield': 'PeckShield',
        'Peckshield': 'PeckShield',
        'PeckShield': 'PeckShield',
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
    }
    
    # Handle multiple auditors (comma-separated)
    auditors = [a.strip() for a in auditor_str.split(',')]
    normalized = []
    for auditor in auditors:
        normalized_name = auditor_map.get(auditor, auditor)
        if normalized_name:
            normalized.append(normalized_name)
    
    return normalized if normalized else None

def parse_date(date_str):
    """Parse date string to YYYY-MM-DD format"""
    try:
        # Handle various date formats
        if '/' in date_str:
            parts = date_str.split('/')
            if len(parts) == 3:
                month, day, year = parts
                if len(year) == 2:
                    year = '20' + year if int(year) < 50 else '19' + year
                return f"{year}-{month.zfill(2)}-{day.zfill(2)}"
    except:
        pass
    return date_str

def create_audit_entries():
    """Create audit entries from Rekt data"""
    entries = []
    
    for protocol, auditor_str, amount, date, url in REKT_DATA:
        auditors = normalize_auditor_name(auditor_str)
        if not auditors:
            continue  # Skip unaudited or N/A entries
        
        audit_date = parse_date(date)
        
        # For each auditor, create an entry
        for auditor in auditors:
            entries.append({
                'Auditor': auditor,
                'Protocol': protocol,
                'Audit Date': '',  # We don't have audit dates, only hack dates
                'Scope Covered (Y/N)': 'Y',  # Assume scope covered unless stated otherwise
                'TVL at Audit ($)': '',  # We don't have TVL data
                'Critical Infra (Y/N)': 'Y' if amount > 10000000 else 'N',  # Large hacks likely critical
                'Post-Audit Incident (Y/N)': 'Y',
                'Loss ($)': str(amount),
                'Code Changed After Audit (Y/N)': 'N',  # Assume no unless we know otherwise
                'Time to Incident (days)': '',  # Can't calculate without audit date
            })
    
    return entries

if __name__ == '__main__':
    entries = create_audit_entries()
    
    # Read existing data
    existing_entries = []
    try:
        with open('../results/audits_raw_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            existing_entries = list(reader)
    except FileNotFoundError:
        pass
    
    # Combine and write
    all_entries = existing_entries + entries
    
    fieldnames = [
        'Auditor', 'Protocol', 'Audit Date', 'Scope Covered (Y/N)',
        'TVL at Audit ($)', 'Critical Infra (Y/N)', 'Post-Audit Incident (Y/N)',
        'Loss ($)', 'Code Changed After Audit (Y/N)', 'Time to Incident (days)'
    ]
    
    with open('../results/audits_raw_data.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_entries)
    
    print(f"Added {len(entries)} new audit incident entries")
    print(f"Total entries: {len(all_entries)}")


