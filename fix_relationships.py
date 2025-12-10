#!/usr/bin/env python3
"""
Fix invalid relationships by removing references to non-existent entities.
Preserves all valid relationships.
"""

import json
from pathlib import Path
from collections import defaultdict

VALIDATED_DIR = Path('DB/validated')

def load_all_entity_ids():
    """Load all valid entity IDs from all entity files"""
    import csv
    
    entity_ids = set()
    
    # Universities
    univ_file = VALIDATED_DIR / 'universities.csv'
    if univ_file.exists():
        with open(univ_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                entity_ids.add(row['id'])
    
    # Departments
    dept_file = VALIDATED_DIR / 'departments.json'
    if dept_file.exists():
        with open(dept_file, 'r', encoding='utf-8') as f:
            depts = json.load(f)
            for dept in depts:
                entity_ids.add(dept['id'])
    
    # Programs
    prog_file = VALIDATED_DIR / 'programs.csv'
    if prog_file.exists():
        with open(prog_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                entity_ids.add(row['id'])
    
    # Courses
    course_file = VALIDATED_DIR / 'courses.json'
    if course_file.exists():
        with open(course_file, 'r', encoding='utf-8') as f:
            courses = json.load(f)
            for course in courses:
                entity_ids.add(course['id'])
    
    # Faculty
    faculty_file = VALIDATED_DIR / 'faculty.json'
    if faculty_file.exists():
        with open(faculty_file, 'r', encoding='utf-8') as f:
            faculty = json.load(f)
            for fac in faculty:
                entity_ids.add(fac['id'])
    
    # Research Centers
    rc_file = VALIDATED_DIR / 'research_centers.json'
    if rc_file.exists():
        with open(rc_file, 'r', encoding='utf-8') as f:
            rcs = json.load(f)
            for rc in rcs:
                entity_ids.add(rc['id'])
    
    return entity_ids

def remove_duplicates(relationships):
    """Remove duplicate relationships"""
    seen = set()
    unique = []
    duplicates = []
    
    for rel in relationships:
        # Create a key from the relationship
        key = (
            rel.get('start_id'),
            rel.get('end_id'),
            rel.get('type', 'unknown')
        )
        
        if key in seen:
            duplicates.append(rel)
        else:
            seen.add(key)
            unique.append(rel)
    
    return unique, duplicates

def main():
    print("=" * 60)
    print("Fixing Invalid Relationships")
    print("=" * 60)
    print()
    
    # Load entity IDs
    print("Loading entity IDs...")
    entity_ids = load_all_entity_ids()
    print(f"Loaded {len(entity_ids)} entity IDs")
    print()
    
    # Load relationships
    print("Loading relationships...")
    rel_file = VALIDATED_DIR / 'relationships.json'
    if not rel_file.exists():
        print(f"ERROR: {rel_file} not found")
        return
    
    with open(rel_file, 'r', encoding='utf-8') as f:
        relationships = json.load(f)
    
    print(f"Loaded {len(relationships)} relationships")
    print()
    
    # Remove duplicates first
    print("Removing duplicates...")
    unique_relationships, duplicates = remove_duplicates(relationships)
    print(f"Removed {len(duplicates)} duplicate relationships")
    print(f"Remaining unique relationships: {len(unique_relationships)}")
    print()
    
    # Filter valid relationships
    print("Filtering valid relationships...")
    valid_relationships = []
    invalid_count = 0
    
    for rel in unique_relationships:
        start_id = rel.get('start_id')
        end_id = rel.get('end_id')
        
        # Both IDs must exist
        if start_id and end_id and start_id in entity_ids and end_id in entity_ids:
            valid_relationships.append(rel)
        else:
            invalid_count += 1
    
    print(f"Valid relationships: {len(valid_relationships)}")
    print(f"Invalid relationships removed: {invalid_count}")
    print()
    
    # Save cleaned relationships
    print("Saving cleaned relationships...")
    output_file = VALIDATED_DIR / 'relationships.json'
    
    # Backup original
    backup_file = VALIDATED_DIR / 'relationships.json.backup'
    if output_file.exists() and not backup_file.exists():
        import shutil
        shutil.copy2(output_file, backup_file)
        print(f"Created backup: {backup_file}")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(valid_relationships, f, indent=2, ensure_ascii=False)
    
    print(f"Saved {len(valid_relationships)} valid relationships to {output_file}")
    print()
    
    # Also update dashboard public file
    dashboard_file = Path('dashboard/public/DB/validated/relationships.json')
    if dashboard_file.parent.exists():
        with open(dashboard_file, 'w', encoding='utf-8') as f:
            json.dump(valid_relationships, f, indent=2, ensure_ascii=False)
        print(f"Updated dashboard file: {dashboard_file}")
        print()
    
    # Generate summary
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Original relationships: {len(relationships)}")
    print(f"Duplicates removed: {len(duplicates)}")
    print(f"Invalid relationships removed: {invalid_count}")
    print(f"Final valid relationships: {len(valid_relationships)}")
    print(f"Reduction: {len(relationships) - len(valid_relationships)} relationships ({100 * (len(relationships) - len(valid_relationships)) / len(relationships):.1f}%)")
    print("=" * 60)

if __name__ == "__main__":
    main()

