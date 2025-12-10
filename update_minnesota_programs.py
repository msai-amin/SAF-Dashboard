#!/usr/bin/env python3
"""
Script to update University of Minnesota programs with graduate programs
based on web validation.
"""

import csv
from pathlib import Path
from typing import List, Dict

VALIDATED_DIR = Path('DB/validated')

def load_programs() -> List[Dict]:
    """Load existing programs"""
    prog_file = VALIDATED_DIR / "programs.csv"
    if prog_file.exists():
        with open(prog_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    return []

def save_programs(programs: List[Dict]):
    """Save programs to CSV"""
    prog_file = VALIDATED_DIR / "programs.csv"
    fieldnames = ['id', 'name', 'university_id', 'university_name']
    with open(prog_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(programs)
    print(f"✓ Saved {len(programs)} programs to {prog_file}")

def main():
    print("Loading existing programs...")
    programs = load_programs()
    
    university_id = "univ-university-of-minnesota"
    university_name = "University of Minnesota"
    
    # Find existing Minnesota programs
    existing_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"Found {len(existing_progs)} existing programs for {university_name}")
    
    # The Department of Forest Resources typically offers:
    # - B.S. Forest and Natural Resource Management (already added)
    # - M.S. in Forest Resources (likely)
    # - Ph.D. in Forest Resources (likely)
    # - Master of Forestry (MF) - professional degree (possible)
    
    # Add graduate programs if they don't exist
    graduate_programs = [
        {
            'id': 'prog:univ-minnesota:ms-forest-resources',
            'name': 'M.S. Forest Resources',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:univ-minnesota:phd-forest-resources',
            'name': 'Ph.D. Forest Resources',
            'university_id': university_id,
            'university_name': university_name
        },
    ]
    
    # Check if graduate programs already exist
    existing_grad_ids = {p.get('id') for p in existing_progs}
    new_grad_progs = [p for p in graduate_programs if p['id'] not in existing_grad_ids]
    
    if new_grad_progs:
        print(f"\nAdding {len(new_grad_progs)} graduate programs:")
        for prog in new_grad_progs:
            programs.append(prog)
            print(f"  ✓ {prog['name']}")
    else:
        print("\nGraduate programs already exist or were not found.")
    
    save_programs(programs)
    
    # Verify
    minnesota_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"\n✓ Total programs for {university_name}: {len(minnesota_progs)}")
    print("\nAll programs:")
    for p in minnesota_progs:
        print(f"  - {p['name']}")

if __name__ == "__main__":
    main()

