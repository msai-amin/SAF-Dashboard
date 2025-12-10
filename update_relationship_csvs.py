#!/usr/bin/env python3
"""
Update relationship CSV files with correct program IDs.
This script reads the program_id_mapping.csv and updates all relationship CSV files.
"""

import csv
import re
from pathlib import Path
from collections import defaultdict

DB_DIR = Path("DB")
DASHBOARD_DB_DIR = Path("dashboard/public/DB")

def load_program_mapping():
    """Load the program ID mapping file"""
    mapping = {}
    
    # Try manual mapping first
    manual_file = DASHBOARD_DB_DIR / "program_id_mapping_manual.csv"
    if manual_file.exists():
        with open(manual_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                target_id = row['target_id'].strip()
                correct_id = row['correct_id'].strip()
                if target_id and correct_id:
                    mapping[target_id] = correct_id
    
    # Also load from automatic mapping
    mapping_file = DASHBOARD_DB_DIR / "program_id_mapping.csv"
    if mapping_file.exists():
        with open(mapping_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                target_id = row['target_id'].strip()
                correct_id = row['correct_id'].strip()
                status = row.get('status', '').strip()
                
                if status == 'EXISTS':
                    mapping[target_id] = target_id  # Already correct
                elif status == 'MATCHED' and correct_id and target_id not in mapping:
                    mapping[target_id] = correct_id
    
    return mapping

def create_mapping_from_programs():
    """Create mapping by finding best matches in programs file"""
    programs_file = DASHBOARD_DB_DIR / "all_programs_extracted_cleaned.csv"
    all_programs = {}
    
    if programs_file.exists():
        with open(programs_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                prog_id = row['id'].strip()
                prog_name = row['name'].strip().lower()
                all_programs[prog_id] = prog_name
    
    # Find program IDs referenced in relationship files
    relationship_files = [
        DASHBOARD_DB_DIR / "relationships_courses_to_programs.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_departments.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_universities.csv",
    ]
    
    missing_ids = set()
    for rel_file in relationship_files:
        if rel_file.exists():
            with open(rel_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if 'source_id' in row and row['source_id'].startswith('prog:'):
                        missing_ids.add(row['source_id'].strip())
                    if 'target_id' in row and row['target_id'].startswith('prog:'):
                        missing_ids.add(row['target_id'].strip())
    
    mapping = {}
    for target_id in missing_ids:
        # Extract university and program name from target_id
        if ':' in target_id:
            parts = target_id.split(':')
            if len(parts) >= 3:
                univ_part = parts[1]
                prog_suffix = parts[2]
                
                # Find matching program for this university
                for prog_id, prog_name in all_programs.items():
                    if univ_part in prog_id and prog_suffix.lower() in prog_name.lower():
                        mapping[target_id] = prog_id
                        break
                    # Also check if it's a close match
                    if univ_part in prog_id:
                        # Check if program name contains key words from suffix
                        suffix_words = set(prog_suffix.replace('-', ' ').split())
                        name_words = set(prog_name.replace('-', ' ').split())
                        if suffix_words.intersection(name_words):
                            mapping[target_id] = prog_id
                            break
    
    return mapping

def normalize_program_id(prog_id, all_programs):
    """Try to find the correct program ID"""
    if not prog_id.startswith('prog:'):
        return prog_id
    
    # Extract university and program parts
    if ':' in prog_id:
        parts = prog_id.split(':')
        if len(parts) >= 3:
            univ_part = parts[1]
            target_suffix = parts[2].lower()
            
            # Look for exact match first
            for prog_id_key, prog_name in all_programs.items():
                if univ_part in prog_id_key:
                    prog_suffix = prog_id_key.split(':')[-1].lower() if ':' in prog_id_key else ''
                    if target_suffix == prog_suffix or target_suffix in prog_suffix or prog_suffix in target_suffix:
                        return prog_id_key
            
            # Look for name match
            for prog_id_key, prog_name in all_programs.items():
                if univ_part in prog_id_key:
                    name_lower = prog_name.lower()
                    # Check if key words match
                    target_words = set(target_suffix.replace('-', ' ').split())
                    name_words = set(name_lower.replace('-', ' ').split())
                    if target_words.intersection(name_words) and len(target_words.intersection(name_words)) >= 2:
                        return prog_id_key
    
    return prog_id

def update_relationship_file(file_path, mapping, all_programs):
    """Update a single relationship CSV file"""
    if not file_path.exists():
        return 0, []
    
    rows = []
    updated_count = 0
    updates = []
    
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fieldnames = [f for f in reader.fieldnames if f]  # Remove None values
        
        for row in reader:
            # Clean row - remove None keys
            row = {k: v for k, v in row.items() if k is not None}
            updated = False
            
            # Update source_id if it's a program ID
            if 'source_id' in row and row['source_id'].startswith('prog:'):
                original = row['source_id'].strip()
                if original in mapping:
                    row['source_id'] = mapping[original]
                    updated = True
                    updates.append(f"  Row {len(rows)+2}: {original} -> {mapping[original]}")
                else:
                    # Try to normalize
                    corrected = normalize_program_id(original, all_programs)
                    if corrected != original:
                        row['source_id'] = corrected
                        updated = True
                        updates.append(f"  Row {len(rows)+2}: {original} -> {corrected}")
            
            # Update target_id if it's a program ID
            if 'target_id' in row and row['target_id'].startswith('prog:'):
                original = row['target_id'].strip()
                if original in mapping:
                    row['target_id'] = mapping[original]
                    updated = True
                    updates.append(f"  Row {len(rows)+2}: {original} -> {mapping[original]}")
                else:
                    # Try to normalize
                    corrected = normalize_program_id(original, all_programs)
                    if corrected != original:
                        row['target_id'] = corrected
                        updated = True
                        updates.append(f"  Row {len(rows)+2}: {original} -> {corrected}")
            
            if updated:
                updated_count += 1
            
            rows.append(row)
    
    # Write updated file
    with open(file_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    
    return updated_count, updates

def main():
    print("Updating relationship CSV files with correct program IDs...\n")
    
    # Load all programs for matching
    programs_file = DASHBOARD_DB_DIR / "all_programs_extracted_cleaned.csv"
    all_programs = {}
    
    if programs_file.exists():
        with open(programs_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                prog_id = row['id'].strip()
                prog_name = row['name'].strip()
                all_programs[prog_id] = prog_name
    
    print(f"Loaded {len(all_programs)} programs\n")
    
    # Load mapping
    mapping = load_program_mapping()
    print(f"Loaded {len(mapping)} program ID mappings\n")
    
    # Update relationship files
    relationship_files = [
        DASHBOARD_DB_DIR / "relationships_courses_to_programs.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_departments.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_universities.csv",
    ]
    
    total_updated = 0
    
    for rel_file in relationship_files:
        if rel_file.exists():
            print(f"Updating {rel_file.name}...")
            updated_count, updates = update_relationship_file(rel_file, mapping, all_programs)
            total_updated += updated_count
            print(f"  Updated {updated_count} rows")
            if updates and len(updates) <= 10:
                for update in updates:
                    print(update)
            elif updates:
                print(f"  (showing first 5 updates)")
                for update in updates[:5]:
                    print(update)
            print()
    
    print(f"✓ Done! Updated {total_updated} program ID references across all relationship files.")

if __name__ == "__main__":
    main()

