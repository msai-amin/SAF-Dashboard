#!/usr/bin/env python3
"""
Rebuild relationships.json from CSV relationship files.
The CSV files have the correct ID formats that match entity IDs.
"""

import json
import csv
from pathlib import Path
from collections import defaultdict

VALIDATED_DIR = Path('DB/validated')

# Map CSV relationship types to standard types
RELATIONSHIP_TYPE_MAP = {
    'belongs_to': 'PART_OF',
    'offered_by': 'OFFERED_BY',
    'offered_in': 'PART_OF',
    'works_in': 'MEMBER_OF',
    'located_at': 'HAS_CENTER',
    'has_program': 'HAS_PROGRAM',
    'has_department': 'HAS_DEPARTMENT',
    'offers_program': 'OFFERS_PROGRAM',
    'required_in': 'REQUIRED_IN',
    'elective_in': 'ELECTIVE_IN',
    'appointed_in': 'APPOINTED_IN',
}

def parse_properties(prop_str):
    """Parse properties string, handling JSON and malformed JSON"""
    if not prop_str or prop_str == '{}':
        return {}
    
    try:
        # Try to parse as JSON
        return json.loads(prop_str)
    except:
        # If it's malformed, try to extract key-value pairs
        props = {}
        # Simple extraction - look for key: value patterns
        # This is a fallback for malformed JSON
        return {}

def load_relationships_from_csv(csv_file, source_col='source_id', target_col='target_id', type_col='relationship_type'):
    """Load relationships from a CSV file"""
    relationships = []
    csv_path = VALIDATED_DIR / csv_file
    
    if not csv_path.exists():
        print(f"Warning: {csv_file} not found")
        return relationships
    
    try:
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                source_id = row.get(source_col, '').strip()
                target_id = row.get(target_col, '').strip()
                rel_type = row.get(type_col, '').strip()
                
                if not source_id or not target_id or not rel_type:
                    continue
                
                # Map relationship type
                mapped_type = RELATIONSHIP_TYPE_MAP.get(rel_type.lower(), rel_type.upper())
                
                # Parse properties
                props_str = row.get('properties', '{}')
                properties = parse_properties(props_str)
                
                relationships.append({
                    'start_id': source_id,
                    'end_id': target_id,
                    'type': mapped_type,
                    'properties': properties
                })
    except Exception as e:
        print(f"Error reading {csv_file}: {e}")
    
    return relationships

def main():
    print("=" * 60)
    print("Rebuilding relationships.json from CSV files")
    print("=" * 60)
    print()
    
    all_relationships = []
    
    # Load from all CSV relationship files
    csv_files = [
        ('relationships_departments_to_universities.csv', 'source_id', 'target_id', 'relationship_type'),
        ('relationships_programs_to_departments.csv', 'source_id', 'target_id', 'relationship_type'),
        ('relationships_programs_to_universities.csv', 'source_id', 'target_id', 'relationship_type'),
        ('relationships_courses_to_programs.csv', 'source_id', 'target_id', 'relationship_type'),
        ('relationships_faculty_to_departments.csv', 'source_id', 'target_id', 'relationship_type'),
        ('relationships_research_centers_to_universities.csv', 'source_id', 'target_id', 'relationship_type'),
        ('relationships_cross_departmental_faculty.csv', 'source_id', 'target_id', 'relationship_type'),
    ]
    
    for csv_file, source_col, target_col, type_col in csv_files:
        print(f"Loading {csv_file}...")
        rels = load_relationships_from_csv(csv_file, source_col, target_col, type_col)
        print(f"  Loaded {len(rels)} relationships")
        all_relationships.extend(rels)
    
    print()
    print(f"Total relationships loaded: {len(all_relationships)}")
    
    # Remove duplicates
    print("Removing duplicates...")
    seen = set()
    unique_relationships = []
    duplicates = 0
    
    for rel in all_relationships:
        key = (rel['start_id'], rel['end_id'], rel['type'])
        if key not in seen:
            seen.add(key)
            unique_relationships.append(rel)
        else:
            duplicates += 1
    
    print(f"Removed {duplicates} duplicates")
    print(f"Unique relationships: {len(unique_relationships)}")
    print()
    
    # Validate against entity IDs
    print("Validating against entity IDs...")
    entity_ids = set()
    
    # Load all entity IDs
    import csv as csv_module
    with open(VALIDATED_DIR / 'universities.csv', 'r') as f:
        reader = csv_module.DictReader(f)
        entity_ids.update(row['id'] for row in reader)
    
    with open(VALIDATED_DIR / 'departments.json', 'r') as f:
        depts = json.load(f)
        entity_ids.update(d['id'] for d in depts)
    
    with open(VALIDATED_DIR / 'programs.csv', 'r') as f:
        reader = csv_module.DictReader(f)
        entity_ids.update(row['id'] for row in reader)
    
    with open(VALIDATED_DIR / 'courses.json', 'r') as f:
        courses = json.load(f)
        entity_ids.update(c['id'] for c in courses)
    
    with open(VALIDATED_DIR / 'faculty.json', 'r') as f:
        faculty = json.load(f)
        entity_ids.update(f['id'] for f in faculty)
    
    with open(VALIDATED_DIR / 'research_centers.json', 'r') as f:
        rcs = json.load(f)
        entity_ids.update(rc['id'] for rc in rcs)
    
    print(f"Loaded {len(entity_ids)} entity IDs")
    
    # Filter valid relationships
    valid_relationships = []
    invalid_count = 0
    
    for rel in unique_relationships:
        start_id = rel['start_id']
        end_id = rel['end_id']
        
        if start_id in entity_ids and end_id in entity_ids:
            valid_relationships.append(rel)
        else:
            invalid_count += 1
            if invalid_count <= 5:  # Show first 5 invalid
                print(f"  Invalid: {start_id} -> {end_id} ({rel['type']})")
    
    print(f"Valid relationships: {len(valid_relationships)}")
    print(f"Invalid relationships: {invalid_count}")
    print()
    
    # Save relationships
    output_file = VALIDATED_DIR / 'relationships.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(valid_relationships, f, indent=2, ensure_ascii=False)
    
    print(f"Saved {len(valid_relationships)} relationships to {output_file}")
    
    # Also update dashboard file
    dashboard_file = Path('dashboard/public/DB/validated/relationships.json')
    if dashboard_file.parent.exists():
        with open(dashboard_file, 'w', encoding='utf-8') as f:
            json.dump(valid_relationships, f, indent=2, ensure_ascii=False)
        print(f"Updated dashboard file: {dashboard_file}")
    
    # Summary by type
    print()
    print("Relationship types:")
    type_counts = defaultdict(int)
    for rel in valid_relationships:
        type_counts[rel['type']] += 1
    
    for rel_type, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"  {rel_type}: {count}")
    
    print()
    print("=" * 60)
    print("Done!")
    print("=" * 60)

if __name__ == "__main__":
    main()

