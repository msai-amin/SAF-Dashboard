#!/usr/bin/env python3
"""
Script to update Oklahoma State University programs based on web validation.
The actual structure is:
- Undergraduate: B.S. in Agriculture with major in Natural Resource Ecology and Management (with options)
- Graduate: M.S. and Ph.D. in Natural Resource Ecology and Management (with specializations)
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
    
    university_id = "univ-oklahoma-state-university"
    university_name = "Oklahoma State University"
    
    # Remove old Oklahoma State programs
    programs = [p for p in programs if p.get('university_id') != university_id]
    print(f"Removed old programs for {university_name}")
    
    # Add updated programs based on web validation
    new_programs = [
        # Undergraduate: B.S. in Agriculture with major in Natural Resource Ecology and Management
        {
            'id': 'prog:oklahoma-state-university:bs-agriculture-nrem',
            'name': 'B.S. in Agriculture - Natural Resource Ecology and Management (options: Fisheries and Aquatic Ecology, Forest Ecology and Management (SAF-accredited), Rangeland Ecology and Management, Wildlife Biology and Pre-Veterinary Science, Wildlife Ecology and Management)',
            'university_id': university_id,
            'university_name': university_name
        },
        # Graduate: M.S. in Natural Resource Ecology and Management
        {
            'id': 'prog:oklahoma-state-university:ms-natural-resource-ecology-management',
            'name': 'M.S. Natural Resource Ecology and Management (specializations: Fisheries and Aquatic Ecology, Forest Resources, Rangeland Ecology and Management, Wildlife Ecology and Management)',
            'university_id': university_id,
            'university_name': university_name
        },
        # Graduate: Ph.D. in Natural Resource Ecology and Management
        {
            'id': 'prog:oklahoma-state-university:phd-natural-resource-ecology-management',
            'name': 'Ph.D. Natural Resource Ecology and Management (specializations: Fisheries and Aquatic Ecology, Forest Resources, Rangeland Ecology and Management, Wildlife Ecology and Management)',
            'university_id': university_id,
            'university_name': university_name
        },
    ]
    
    print(f"\nAdding {len(new_programs)} updated programs:")
    for prog in new_programs:
        programs.append(prog)
        print(f"  ✓ {prog['name'][:80]}...")
    
    save_programs(programs)
    
    # Verify
    okla_progs = [p for p in programs if p.get('university_id') == university_id]
    print(f"\n✓ Total programs for {university_name}: {len(okla_progs)}")

if __name__ == "__main__":
    main()

