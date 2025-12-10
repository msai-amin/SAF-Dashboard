#!/usr/bin/env python3
"""
Script to update University of New Hampshire programs
based on web validation from official UNH website.
Current programs use generic IDs and need to be restructured.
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
    
    university_id = "univ-university-of-new-hampshire"
    university_name = "University of New Hampshire"
    
    # Remove existing UNH programs (they use generic IDs)
    programs = [p for p in programs if p.get('university_id') != university_id]
    print(f"Removed existing programs for {university_name}")
    
    # Add programs based on validated web search
    # Focus on forestry-related programs from Department of Natural Resources and the Environment
    new_programs = [
        # Undergraduate Programs - Department of Natural Resources and the Environment
        {
            'id': 'prog:unh:bs-forestry',
            'name': 'B.S. in Forestry (B.S.F., SAF-accredited)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:bs-environmental-science-management',
            'name': 'B.S. Environmental Science and Management (ESM)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:bs-wildlife',
            'name': 'B.S. Wildlife',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:bs-fisheries-biology',
            'name': 'B.S. Fisheries Biology',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:bs-rangeland-resource-science',
            'name': 'B.S. Rangeland Resource Science',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:bs-data-science',
            'name': 'B.S. Data Science',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:bs-environmental-resources-engineering',
            'name': 'B.S. Environmental Resources Engineering (ERE)',
            'university_id': university_id,
            'university_name': university_name
        },
        # Graduate Programs
        {
            'id': 'prog:unh:ms-natural-resources-forestry',
            'name': 'M.S. Natural Resources: Forestry Option',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:ms-natural-resources',
            'name': 'M.S. Natural Resources',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:phd-natural-resources-earth-systems-science',
            'name': 'Ph.D. Natural Resources and Earth Systems Science (NRESS)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': 'prog:unh:ms-phd-civil-environmental-engineering',
            'name': 'M.S./Ph.D. Civil and Environmental Engineering',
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
    unh_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"\n✓ Total programs for {university_name}: {len(unh_progs)}")
    print("\nPrograms added:")
    for p in unh_progs:
        print(f"  - {p['name']}")

if __name__ == "__main__":
    main()

