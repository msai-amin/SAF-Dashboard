#!/usr/bin/env python3
"""
Script to add Abraham Baldwin Agricultural College programs
based on profile information and web search results.
"""

import csv
from pathlib import Path
from typing import List, Dict

VALIDATED_DIR = Path('DB/validated')

def load_programs() -> List[Dict]:
    """Load existing programs from CSV"""
    programs = []
    prog_file = VALIDATED_DIR / "programs.csv"
    if prog_file.exists():
        with open(prog_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            programs = list(reader)
    return programs

def save_programs(programs: List[Dict]):
    """Save programs to CSV"""
    prog_file = VALIDATED_DIR / "programs.csv"
    fieldnames = ['id', 'name', 'university_id', 'university_name']
    
    with open(prog_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(programs)
    
    print(f"✓ Saved {len(programs)} programs to {prog_file}")

def generate_program_id(university_id: str, program_name: str) -> str:
    """Generate a unique program ID"""
    # Clean the program name for ID generation
    clean_name = program_name.lower()
    clean_name = clean_name.replace(' ', '-')
    clean_name = clean_name.replace('&', 'and')
    clean_name = clean_name.replace('/', '-')
    clean_name = clean_name.replace('(', '')
    clean_name = clean_name.replace(')', '')
    clean_name = clean_name.replace(',', '')
    clean_name = clean_name.replace('.', '')
    clean_name = clean_name.replace("'", '')
    clean_name = ''.join(c for c in clean_name if c.isalnum() or c == '-')
    clean_name = '-'.join(filter(None, clean_name.split('-')))
    
    # Extract university short name
    univ_short = university_id.replace('univ-', '').replace('university-of-', '').replace('-university', '')
    univ_short = univ_short.replace('abraham-baldwin-agricultural-college', 'abac')
    
    return f"prog:{univ_short}:{clean_name[:50]}"

def main():
    print("Loading existing programs...")
    programs = load_programs()
    
    print(f"Loaded {len(programs)} existing programs")
    print("\n" + "="*60)
    print("Adding Abraham Baldwin Agricultural College programs...")
    print("="*60)
    
    university_id = "univ-abraham-baldwin-agricultural-college"
    university_name = "Abraham Baldwin Agricultural College"
    
    # Check if programs already exist
    existing_abac_programs = [p for p in programs if p['university_id'] == university_id]
    if existing_abac_programs:
        print(f"\nFound {len(existing_abac_programs)} existing programs for ABAC:")
        for p in existing_abac_programs:
            print(f"  - {p['id']}: {p['name'][:80]}...")
        response = input("\nDo you want to replace them? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            return
        # Remove existing programs
        programs = [p for p in programs if p['university_id'] != university_id]
    
    # Based on web search and profile information:
    # 1. Bachelor of Science in Natural Resource Management (Forestry track) - SAF-accredited
    # 2. Bachelor of Science in Natural Resource Management (Wildlife track)
    # 3. Associate of Science in Core Curriculum (with various pathways)
    
    new_programs = [
        {
            'id': generate_program_id(university_id, 'B.S. Natural Resource Management - Forestry Track'),
            'name': 'B.S. Natural Resource Management (Forestry Track, SAF-accredited)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Natural Resource Management - Wildlife Track'),
            'name': 'B.S. Natural Resource Management (Wildlife Track)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'Associate of Science in Core Curriculum'),
            'name': 'Associate of Science in Core Curriculum (pathways: Criminal Justice, Elementary Education, Engineering, General Studies, Teacher Preparation)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Agriculture'),
            'name': 'B.S. Agriculture (tracks: Animal Science, Crop and Soil Science)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Agribusiness'),
            'name': 'B.S. Agribusiness',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Biology'),
            'name': 'B.S. Biology (tracks: Biochemistry, General Biology, Pre-professional, Health Sciences)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Business'),
            'name': 'B.S. Business',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Criminal Justice'),
            'name': 'B.S. Criminal Justice (online)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. History and Government'),
            'name': 'B.S. History and Government',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Writing and Communication'),
            'name': 'B.S. Writing and Communication',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'Associate of Science in Nursing'),
            'name': 'Associate of Science in Nursing (ASN)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Nursing'),
            'name': 'B.S. Nursing (RN to BSN, online)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Agricultural Education'),
            'name': 'B.S. Agricultural Education (tracks: Agricultural Studies, Teacher Preparation)',
            'university_id': university_id,
            'university_name': university_name
        },
        {
            'id': generate_program_id(university_id, 'B.S. Environmental Horticulture'),
            'name': 'B.S. Environmental Horticulture',
            'university_id': university_id,
            'university_name': university_name
        },
    ]
    
    print(f"\nAdding {len(new_programs)} programs:")
    for prog in new_programs:
        print(f"  - {prog['id']}")
        print(f"    Name: {prog['name']}")
        programs.append(prog)
    
    print(f"\n✓ Total programs after update: {len(programs)}")
    save_programs(programs)
    print("\n✓ Programs updated successfully!")

if __name__ == "__main__":
    main()

