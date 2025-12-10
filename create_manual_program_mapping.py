#!/usr/bin/env python3
"""
Create a manual mapping file for program IDs that need to be fixed.
This helps identify the correct program IDs to use.
"""

import csv
from pathlib import Path

DASHBOARD_DB_DIR = Path("dashboard/public/DB")

# Manual mappings based on program names
MANUAL_MAPPINGS = {
    # Cal Poly San Luis Obispo
    'prog:cal-poly-san-luis-obispo:b-s-natural-resources-management': 'prog:cal-poly-san-luis-obispo:forestry',  # Closest match
    
    # Colorado State
    'prog:colorado-state-university:bs-forest-and-rangeland-stewardship-forest-biology': 'prog:colorado-state-university:--',  # Use grouped entry
    
    # SUNY ESF
    'prog:state-university-of-new-york-college-of-environmental-science-and-forestry:bs-forest-ecosystem-science': 'prog:state-university-of-new-york--esf:--',  # Use grouped entry
    
    # University of Idaho
    'prog:university-of-idaho:remote-sensing-environment-graduate-certificate': 'prog:university-of-idaho:--',  # Use grouped entry
    
    # University of Montana
    'prog:university-of-montana:bs-forestry-applied-restoration-forest-operations-': 'prog:university-of-montana:--',  # Use grouped entry
    
    # University of Washington
    'prog:university-of-washington:master-of-forest-resources-forest-management': 'prog:university-of-washington:--',  # Use grouped entry
    
    # Fix cross-university mismatches - find correct ones
    'prog:cal-poly-humboldt:b-s-forestry': 'prog:cal-poly-humboldt:--',
    'prog:cal-poly-humboldt:bs-forestry': 'prog:cal-poly-humboldt:--',
    'prog:clemson-university:b-s-forest-resource-management': 'prog:clemson-university:bs-forestry',
    'prog:duke-university:master-of-forestry-mf': 'prog:duke-university:--',
    'prog:northern-arizona-university:b-s-forestry': 'prog:northern-arizona-university:bs-forest-resource-management',
    'prog:university-of-idaho:ai-ml-graduate-certificate': 'prog:university-of-idaho:--',
    'prog:university-of-idaho:ai-ml-undergraduate-certificate': 'prog:university-of-idaho:--',
    'prog:university-of-idaho:gis-certificate': 'prog:university-of-idaho:--',
    'prog:university-of-missouri:b-s-forestry': 'prog:university-of-missouri:--',
    'prog:university-of-missouri:gis-certificate': 'prog:university-of-missouri:--',
    'prog:university-of-wisconsin-stevens-point:bs-forestry': 'prog:university-of-wisconsin-stevens-point:--',
}

def main():
    # Save manual mapping
    mapping_file = DASHBOARD_DB_DIR / "program_id_mapping_manual.csv"
    
    with open(mapping_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['target_id', 'correct_id', 'notes'])
        for target, correct in MANUAL_MAPPINGS.items():
            writer.writerow([target, correct, 'Manual mapping'])
    
    print(f"✓ Created manual mapping file: {mapping_file}")
    print(f"  Mapped {len(MANUAL_MAPPINGS)} program IDs")

if __name__ == "__main__":
    main()

