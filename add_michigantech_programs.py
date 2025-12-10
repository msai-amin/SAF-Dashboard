#!/usr/bin/env python3
"""
Script to add/update Michigan Technological University programs
based on web validation from official MTU website.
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
    
    university_id = "univ-michigan-technological-university"
    university_name = "Michigan Technological University"
    
    # Remove any existing Michigan Tech programs
    programs = [p for p in programs if p.get('university_id') != university_id]
    print(f"Removed any existing programs for {university_name}")
    
    # Add programs based on validated web search
    new_programs = [
        # Undergraduate Programs - College of Forest Resources and Environmental Science
        {
            'id': 'prog:michigan-tech:bs-forestry',
            'name': 'B.S. Forestry (SAF-accredited)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:michigan-tech:bs-wildlife-ecology-conservation',
            'name': 'B.S. Wildlife Ecology and Conservation',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:michigan-tech:bs-applied-ecology-environmental-science',
            'name': 'B.S. Applied Ecology and Environmental Science',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:michigan-tech:bs-natural-resources-management',
            'name': 'B.S. Natural Resources Management',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:michigan-tech:bs-sustainable-bioproducts',
            'name': 'B.S. Sustainable Bioproducts',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:michigan-tech:bs-environmental-science-sustainability',
            'name': 'B.S. Environmental Science and Sustainability',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:michigan-tech:bs-environmental-data-science',
            'name': 'B.S. Environmental Data Science',
            'university_id': university_id,
            'university_name': university_name
        },
        # Graduate Programs
        {
            'id': 'prog:michigan-tech:mf-forestry',
            'name': 'Master of Forestry (MF, SAF-accredited)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:michigan-tech:accelerated-mf',
            'name': 'Accelerated Master of Forestry',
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
    mich_tech_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"\n✓ Total programs for {university_name}: {len(mich_tech_progs)}")
    print("\nPrograms added:")
    for p in mich_tech_progs:
        print(f"  - {p['name']}")

if __name__ == "__main__":
    main()

