#!/usr/bin/env python3
"""
Create a mapping file to fix program ID mismatches between relationship CSVs and programs data.
This script identifies the correct program IDs and creates a mapping for manual review.
"""

import csv
import re
from pathlib import Path
from collections import defaultdict

DB_DIR = Path("DB")
DASHBOARD_DB_DIR = Path("dashboard/public/DB")

def normalize_for_matching(text):
    """Normalize text for fuzzy matching"""
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)  # Remove special chars
    text = re.sub(r'\s+', ' ', text)  # Normalize whitespace
    return text.strip()

def find_matching_program(target_id, all_programs):
    """Find the best matching program ID from the programs data"""
    # Extract the program name part from target_id
    # e.g., "prog:cal-poly-san-luis-obispo:b-s-natural-resources-management"
    # -> "b-s-natural-resources-management"
    if ':' in target_id:
        target_suffix = target_id.split(':', 2)[-1]
        target_normalized = normalize_for_matching(target_suffix)
    else:
        return None
    
    best_match = None
    best_score = 0
    
    for prog in all_programs:
        prog_id = prog['id']
        prog_name = prog['name']
        
        # Check if the ID suffix matches
        if ':' in prog_id:
            prog_suffix = prog_id.split(':', 2)[-1]
            prog_normalized = normalize_for_matching(prog_suffix)
            
            # Exact match
            if prog_normalized == target_normalized:
                return prog_id
            
            # Check if target is contained in program or vice versa
            if target_normalized in prog_normalized or prog_normalized in target_normalized:
                score = min(len(target_normalized), len(prog_normalized)) / max(len(target_normalized), len(prog_normalized))
                if score > best_score:
                    best_score = score
                    best_match = prog_id
        
        # Also check program name
        name_normalized = normalize_for_matching(prog_name)
        if target_normalized in name_normalized:
            score = len(target_normalized) / len(name_normalized) if name_normalized else 0
            if score > best_score:
                best_score = score
                best_match = prog_id
    
    return best_match if best_score > 0.5 else None

def main():
    print("Creating program ID mapping for relationship CSV files...\n")
    
    # Load all programs
    programs_file = DASHBOARD_DB_DIR / "all_programs_extracted_cleaned.csv"
    all_programs = []
    
    with open(programs_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            all_programs.append(row)
    
    print(f"Loaded {len(all_programs)} programs from programs file\n")
    
    # Find program IDs referenced in relationship CSVs
    relationship_files = [
        DASHBOARD_DB_DIR / "relationships_courses_to_programs.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_departments.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_universities.csv",
    ]
    
    missing_program_ids = set()
    
    for rel_file in relationship_files:
        if not rel_file.exists():
            continue
        
        with open(rel_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Check source_id (for programs_to_* files)
                if 'source_id' in row and row['source_id'].startswith('prog:'):
                    missing_program_ids.add(row['source_id'].strip())
                # Check target_id (for courses_to_programs file)
                if 'target_id' in row and row['target_id'].startswith('prog:'):
                    missing_program_ids.add(row['target_id'].strip())
    
    print(f"Found {len(missing_program_ids)} unique program IDs referenced in relationship files\n")
    
    # Create mapping
    mappings = []
    found_programs = set()
    
    for target_id in sorted(missing_program_ids):
        # Check if it exists in programs
        exists = any(p['id'] == target_id for p in all_programs)
        
        if exists:
            found_programs.add(target_id)
            mappings.append({
                'target_id': target_id,
                'correct_id': target_id,
                'status': 'EXISTS',
                'match_score': 1.0
            })
        else:
            # Try to find a match
            match = find_matching_program(target_id, all_programs)
            if match:
                mappings.append({
                    'target_id': target_id,
                    'correct_id': match,
                    'status': 'MATCHED',
                    'match_score': 0.8
                })
            else:
                mappings.append({
                    'target_id': target_id,
                    'correct_id': '',
                    'status': 'NOT_FOUND',
                    'match_score': 0.0
                })
    
    # Save mapping
    mapping_file = DASHBOARD_DB_DIR / "program_id_mapping.csv"
    with open(mapping_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['target_id', 'correct_id', 'status', 'match_score'])
        writer.writeheader()
        for mapping in mappings:
            writer.writerow(mapping)
    
    # Print summary
    exists_count = sum(1 for m in mappings if m['status'] == 'EXISTS')
    matched_count = sum(1 for m in mappings if m['status'] == 'MATCHED')
    not_found_count = sum(1 for m in mappings if m['status'] == 'NOT_FOUND')
    
    print("="*60)
    print("PROGRAM ID MAPPING SUMMARY")
    print("="*60)
    print(f"Total program IDs in relationships: {len(missing_program_ids)}")
    print(f"  ✓ Already exist: {exists_count}")
    print(f"  ⚠ Matched to similar: {matched_count}")
    print(f"  ✗ Not found: {not_found_count}")
    print(f"\nMapping file saved to: {mapping_file}")
    
    if matched_count > 0:
        print(f"\nMatched program IDs (need manual review):")
        for m in mappings:
            if m['status'] == 'MATCHED':
                print(f"  {m['target_id']}")
                print(f"    -> {m['correct_id']}")
    
    if not_found_count > 0:
        print(f"\nProgram IDs not found (need to be created or fixed):")
        for m in mappings:
            if m['status'] == 'NOT_FOUND':
                print(f"  {m['target_id']}")

if __name__ == "__main__":
    main()

