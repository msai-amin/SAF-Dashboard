#!/usr/bin/env python3
"""
Script to add/update University of Minnesota programs
based on web validation from official UMN website.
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
    
    # Remove any existing University of Minnesota programs
    programs = [p for p in programs if p.get('university_id') != university_id]
    print(f"Removed any existing programs for {university_name}")
    
    # Add programs based on validated web search
    # The main program is B.S. in Forest and Natural Resource Management (FNRM) with three tracks
    new_programs = [
        # Undergraduate Program - Main degree with tracks
        {
            'id': 'prog:univ-minnesota:bs-forest-natural-resource-management',
            'name': 'B.S. Forest and Natural Resource Management (FNRM, SAF-accredited) - Tracks: Forest Ecosystem Management and Conservation (FEMC), Park and Protected Area Management (PPAM), Urban and Community Forestry (UCF)',
            'university_id': university_id,
            'university_name': university_name
        },
        # Note: The department also offers minors, but we're focusing on degree programs
        # Graduate programs would need to be verified separately
    ]
    
    print(f"\nAdding {len(new_programs)} programs:")
    for prog in new_programs:
        programs.append(prog)
        print(f"  ✓ {prog['name'][:100]}...")
    
    save_programs(programs)
    
    # Verify
    minnesota_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"\n✓ Total programs for {university_name}: {len(minnesota_progs)}")
    print("\nPrograms added:")
    for p in minnesota_progs:
        print(f"  - {p['name']}")
    
    print("\nNote: Graduate programs (MS/PhD) may need to be added separately if they exist.")

if __name__ == "__main__":
    main()

