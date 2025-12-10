#!/usr/bin/env python3
"""
Script to add/update Yale University programs
based on web validation from official Yale School of the Environment website.
Note: Yale School of the Environment is graduate-only (no undergraduate programs).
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
    
    university_id = "univ-yale-university"
    university_name = "Yale University"
    
    # Remove any existing Yale programs
    programs = [p for p in programs if p.get('university_id') != university_id]
    print(f"Removed any existing programs for {university_name}")
    
    # Add programs based on validated web search
    # Yale School of the Environment is graduate-only
    new_programs = [
        # Master's Programs
        {
            'id': 'prog:yale:mf-forestry',
            'name': 'Master of Forestry (MF, SAF-accredited, 2-year program)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:yale:mfs-forest-science',
            'name': 'Master of Forest Science (MFS)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:yale:emf-executive-master-forestry',
            'name': 'Executive Master of Forestry (EMF, 10-month residential program)',
            'university_id': university_id,
            'university_name': university_name
        },
        # Doctoral Programs
        {
            'id': 'prog:yale:phd-forestry-environmental-sciences',
            'name': 'Ph.D. Forestry and Environmental Sciences',
            'university_id': university_id,
            'university_name': university_name
        },
    ]
    
    print(f"\nAdding {len(new_programs)} programs:")
    for prog in new_programs:
        programs.append(prog)
        print(f"  ✓ {prog['name']}")
    
    save_programs(programs)
    
    # Verify
    yale_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"\n✓ Total programs for {university_name}: {len(yale_progs)}")
    print("\nPrograms added:")
    for p in yale_progs:
        print(f"  - {p['name']}")
    
    print("\nNote: Yale School of the Environment is graduate-only (no undergraduate programs).")

if __name__ == "__main__":
    main()

