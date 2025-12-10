#!/usr/bin/env python3
"""
Script to add/update University of Vermont programs
based on web validation from official UVM website.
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
    
    university_id = "univ-university-of-vermont"
    university_name = "University of Vermont"
    
    # Remove any existing University of Vermont programs
    programs = [p for p in programs if p.get('university_id') != university_id]
    print(f"Removed any existing programs for {university_name}")
    
    # Add programs based on validated web search
    new_programs = [
        # Undergraduate Program
        {
            'id': 'prog:univ-vermont:bs-forestry',
            'name': 'B.S. Forestry (SAF-accredited)',
            'university_id': university_id,
            'university_name': university_name
        },
        # Graduate Programs - Rubenstein School
        {
            'id': 'prog:univ-vermont:ms-natural-resources',
            'name': 'M.S. Natural Resources (Rubenstein School)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:univ-vermont:phd-natural-resources',
            'name': 'Ph.D. Natural Resources (Rubenstein School)',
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
    vermont_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"\n✓ Total programs for {university_name}: {len(vermont_progs)}")
    print("\nPrograms added:")
    for p in vermont_progs:
        print(f"  - {p['name']}")

if __name__ == "__main__":
    main()

