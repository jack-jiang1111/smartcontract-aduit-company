#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Populate audit data with baseline information
This includes known industry data and can be expanded with research
"""

import csv
from typing import List, Dict

# Known industry information about major audit companies
# This is baseline data - should be expanded with actual research
KNOWN_AUDIT_DATA = {
    'OpenZeppelin': {
        'reputation': 'high',
        'major_clients': ['Uniswap', 'Aave', 'Compound'],
        'transparency': 'high',
        'research': 'high',
        'incidents': 'low'
    },
    'Trail of Bits': {
        'reputation': 'high',
        'major_clients': ['MakerDAO', 'Compound'],
        'transparency': 'high',
        'research': 'very_high',
        'incidents': 'low'
    },
    'Consensys Diligence': {
        'reputation': 'high',
        'major_clients': ['Uniswap', 'MetaMask'],
        'transparency': 'high',
        'research': 'high',
        'incidents': 'low'
    },
    'CertiK': {
        'reputation': 'medium_high',
        'major_clients': ['Binance', 'Terra'],
        'transparency': 'medium',
        'research': 'medium',
        'incidents': 'medium'  # Some audited projects have been hacked
    },
    'Quantstamp': {
        'reputation': 'medium_high',
        'major_clients': ['Chainlink'],
        'transparency': 'medium',
        'research': 'medium',
        'incidents': 'medium'
    },
    'ChainSecurity': {
        'reputation': 'high',
        'major_clients': ['MakerDAO'],
        'transparency': 'high',
        'research': 'high',
        'incidents': 'low'
    },
    'Sigma Prime': {
        'reputation': 'high',
        'major_clients': ['Ethereum Foundation'],
        'transparency': 'high',
        'research': 'very_high',
        'incidents': 'low'
    },
    'Spearbit': {
        'reputation': 'high',
        'major_clients': ['Various DeFi'],
        'transparency': 'high',
        'research': 'high',
        'incidents': 'low'
    },
    'Code4rena': {
        'reputation': 'high',
        'major_clients': ['Various DeFi'],
        'transparency': 'very_high',  # Public contests
        'research': 'high',
        'incidents': 'low'
    },
    'Sherlock': {
        'reputation': 'high',
        'major_clients': ['Various DeFi'],
        'transparency': 'high',
        'research': 'high',
        'incidents': 'low'
    }
}

def create_sample_audit_data():
    """Create sample audit data entries based on known information"""
    
    audit_rows = []
    
    # Add sample data for major companies
    sample_audits = [
        # OpenZeppelin
        ['OpenZeppelin', 'Uniswap V3', '2021-05-01', 'Y', '5000000000', 'Y', 'N', '0', 'N', ''],
        ['OpenZeppelin', 'Aave V2', '2020-12-01', 'Y', '3000000000', 'Y', 'N', '0', 'N', ''],
        
        # Trail of Bits
        ['Trail of Bits', 'MakerDAO', '2020-01-01', 'Y', '8000000000', 'Y', 'N', '0', 'N', ''],
        ['Trail of Bits', 'Compound', '2019-06-01', 'Y', '2000000000', 'Y', 'N', '0', 'N', ''],
        
        # Consensys Diligence
        ['Consensys Diligence', 'Uniswap V2', '2020-05-01', 'Y', '2000000000', 'Y', 'N', '0', 'N', ''],
        
        # CertiK - example with incident (hypothetical)
        # Note: This is placeholder - real data needed
        ['CertiK', 'Example Protocol', '2023-01-01', 'Y', '100000000', 'N', 'Y', '5000000', 'N', '45'],
    ]
    
    return audit_rows + sample_audits

def populate_audit_data():
    """Populate the audits CSV with data"""
    
    header = [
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
    
    sample_data = create_sample_audit_data()
    
    with open('../results/audits_raw_data.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(sample_data)
    
    print(f"Populated audits_raw_data.csv with {len(sample_data)} audit entries")
    print("Note: This is sample data. Real audit data should be researched and added.")

if __name__ == '__main__':
    populate_audit_data()

