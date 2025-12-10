#!/usr/bin/env python3
"""
Data cleaning and validation script for SAF AI Dashboard
Cleans CSV and JSON files while preserving all data
"""

import json
import csv
import re
from collections import defaultdict
from pathlib import Path

DB_DIR = Path("DB")

def load_json(filepath):
    """Load JSON file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(data, filepath, indent=2):
    """Save JSON file with proper formatting"""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)

def clean_programs_csv_simple():
    """Simple programs cleaner - uses specialized script output if available"""
    output_file = DB_DIR / "all_programs_extracted_cleaned.csv"
    
    if output_file.exists():
        programs = []
        with open(output_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                prog_id = row.get('id', '').strip()
                # Accept all program IDs, even if they have :-- (they're still valid entries)
                if prog_id and prog_id.startswith('prog:'):
                    programs.append(row)
        print(f"✓ Loaded cleaned programs CSV: {len(programs)} programs")
        return programs
    else:
        print("⚠ Programs CSV not cleaned yet - run clean_programs.py first")
        return []

def clean_programs_csv():
    """Clean the programs CSV file - handle multi-line entries properly"""
    input_file = DB_DIR / "all_programs_extracted.csv"
    output_file = DB_DIR / "all_programs_extracted_cleaned.csv"
    
    programs = []
    current_program = None
    buffer = []
    
    # Read entire file first to handle multi-line entries
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Use csv.reader with proper quote handling
    import io
    reader = csv.reader(io.StringIO(content), quotechar='"', delimiter=',', quoting=csv.QUOTE_ALL, skipinitialspace=True)
    
    try:
        header = next(reader)
        for row in reader:
            if len(row) < 4:
                continue
                
            prog_id = row[0].strip() if row[0] else None
            name = row[1].strip() if len(row) > 1 and row[1] else ""
            univ_id = row[2].strip() if len(row) > 2 and row[2] else ""
            univ_name = row[3].strip() if len(row) > 3 and row[3] else ""
            
            # Skip placeholder rows
            if prog_id and (prog_id.endswith(":--") or prog_id == "--"):
                continue
            
            # Check if this is a new program (has a valid ID)
            if prog_id and prog_id.startswith("prog:") and not prog_id.endswith(":--"):
                # Save previous program if exists
                if current_program:
                    # Extract meaningful program names from the buffer
                    program_names = []
                    for line in buffer:
                        # Look for markdown formatted program names
                        matches = re.findall(r'\*\*([^*]+)\*\*', line)
                        for match in matches:
                            cleaned = match.strip()
                            if cleaned and len(cleaned) > 3:
                                program_names.append(cleaned)
                    
                    # If no markdown found, try to extract from plain text
                    if not program_names:
                        for line in buffer:
                            # Look for lines that might be program names
                            if re.search(r'[A-Z]\.?[SM]\.?|Bachelor|Master|PhD|Certificate|Minor|Major', line, re.IGNORECASE):
                                cleaned = re.sub(r'\|.*', '', line)  # Remove table separators
                                cleaned = re.sub(r'\*\*', '', cleaned)  # Remove bold
                                cleaned = re.sub(r'\s+', ' ', cleaned).strip()
                                if cleaned and len(cleaned) > 5:
                                    program_names.append(cleaned)
                    
                    if program_names:
                        current_program['name'] = ' | '.join(program_names[:5])  # Limit to 5 programs
                    elif current_program.get('name'):
                        # Keep existing name if it's meaningful
                        pass
                    else:
                        # Extract from first meaningful line
                        for line in buffer:
                            cleaned = re.sub(r'[|*\-]+', ' ', line)
                            cleaned = re.sub(r'\s+', ' ', cleaned).strip()
                            if cleaned and len(cleaned) > 10:
                                current_program['name'] = cleaned[:200]  # Limit length
                                break
                    
                    if current_program.get('name'):
                        programs.append(current_program)
                
                # Start new program
                buffer = []
                current_program = {
                    'id': prog_id,
                    'name': name if name and not name.startswith('-') else "",
                    'university_id': univ_id,
                    'university_name': univ_name
                }
            else:
                # Add to buffer for processing
                if name:
                    buffer.append(name)
    
    except Exception as e:
        print(f"Warning: Error parsing CSV: {e}")
    
    # Add last program
    if current_program:
        if buffer and not current_program.get('name'):
            # Try to extract name from buffer
            for line in buffer:
                matches = re.findall(r'\*\*([^*]+)\*\*', line)
                if matches:
                    current_program['name'] = ' | '.join(matches[:3])
                    break
        
        if current_program.get('name'):
            programs.append(current_program)
    
    # Write cleaned CSV
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(['id', 'name', 'university_id', 'university_name'])
        for prog in programs:
            # Clean up the name field
            name = prog['name']
            name = re.sub(r'\s+', ' ', name).strip()
            name = name[:500]  # Limit length
            
            writer.writerow([
                prog['id'],
                name,
                prog['university_id'],
                prog['university_name']
            ])
    
    print(f"✓ Cleaned programs CSV: {len(programs)} programs")
    return programs

def validate_ids():
    """Validate and collect all IDs from all files"""
    ids = {
        'universities': set(),
        'departments': set(),
        'programs': set(),
        'courses': set(),
        'faculty': set(),
        'research_centers': set()
    }
    
    # Load universities (PRIMARY SOURCE - this is the authoritative count)
    primary_universities = set()
    with open(DB_DIR / "universities-with-geolocation..csv", 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('id'):
                univ_id = row['id']
                primary_universities.add(univ_id)
                ids['universities'].add(univ_id)
    
    # Load departments
    depts = load_json(DB_DIR / "departments_cleaned_aligned.json")
    for dept in depts:
        if dept.get('id'):
            ids['departments'].add(dept['id'])
        if dept.get('university_id'):
            ids['universities'].add(dept['university_id'])
    
    # Load programs (from cleaned version if exists)
    prog_file = DB_DIR / "all_programs_extracted_cleaned.csv"
    if not prog_file.exists():
        prog_file = DB_DIR / "all_programs_extracted.csv"
    
    with open(prog_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            prog_id = row.get('id', '').strip()
            # Accept all program IDs, even with :-- placeholder (they're still valid entries)
            if prog_id and prog_id.startswith('prog:'):
                ids['programs'].add(prog_id)
            if row.get('university_id'):
                ids['universities'].add(row['university_id'])
    
    # Load courses
    courses = load_json(DB_DIR / "courses.json")
    for course in courses:
        if course.get('id'):
            ids['courses'].add(course['id'])
        if course.get('university_id'):
            ids['universities'].add(course['university_id'])
        if course.get('department_id'):
            ids['departments'].add(course['department_id'])
    
    # Load faculty
    faculty = load_json(DB_DIR / "faculty_complete.json")
    for fac in faculty:
        if fac.get('id'):
            ids['faculty'].add(fac['id'])
        if fac.get('university_id'):
            ids['universities'].add(fac['university_id'])
        if fac.get('department_id'):
            ids['departments'].add(fac['department_id'])
    
    # Load research centers
    centers = load_json(DB_DIR / "research_centers_complete.json")
    for center in centers:
        if center.get('id'):
            ids['research_centers'].add(center['id'])
        if center.get('university_id'):
            ids['universities'].add(center['university_id'])
    
    # Count primary universities separately
    primary_univ_count = len(primary_universities)
    
    print(f"✓ Collected IDs:")
    print(f"  - Universities (primary): {primary_univ_count}")
    print(f"  - Universities (referenced): {len(ids['universities'])} (includes references from other files)")
    print(f"  - Departments: {len(ids['departments'])}")
    print(f"  - Programs: {len(ids['programs'])}")
    print(f"  - Courses: {len(ids['courses'])}")
    print(f"  - Faculty: {len(ids['faculty'])}")
    print(f"  - Research Centers: {len(ids['research_centers'])}")
    
    # Store primary count for reporting
    ids['_primary_universities'] = primary_universities
    ids['_primary_university_count'] = primary_univ_count
    
    return ids

def fix_truncated_ids(all_ids):
    """Fix truncated IDs in relationships by matching to actual IDs"""
    # Create lookup maps for fuzzy matching
    id_lookup = {}
    
    # Build lookup for all IDs (skip special keys that start with _)
    for key, id_set in all_ids.items():
        if key.startswith('_') or not isinstance(id_set, set):
            continue
        for entity_id in id_set:
            # Create variations for matching
            base = entity_id.lower().replace('-', '').replace('_', '').replace(':', '')
            id_lookup[base] = entity_id
            
            # Also index by prefix + first part
            parts = entity_id.split('-') if '-' in entity_id else entity_id.split(':')
            if len(parts) > 1:
                prefix = parts[0]
                first_part = parts[1] if len(parts) > 1 else ""
                key = f"{prefix}_{first_part}".lower()
                id_lookup[key] = entity_id
    
    return id_lookup

def validate_relationships(all_ids):
    """Validate relationships file against collected IDs"""
    relationships = load_json(DB_DIR / "relationships.json")
    
    # Build ID lookup for fuzzy matching
    id_lookup = fix_truncated_ids(all_ids)
    
    # Flatten all IDs for lookup (skip special keys that start with _)
    all_ids_flat = set()
    for key, id_set in all_ids.items():
        if key.startswith('_') or not isinstance(id_set, set):
            continue
        all_ids_flat.update(id_set)
    
    valid_rels = []
    invalid_rels = []
    fixed_rels = []
    missing_start = set()
    missing_end = set()
    
    for rel in relationships:
        start_id = rel.get('start_id', '').strip()
        end_id = rel.get('end_id', '').strip()
        
        # Try to fix truncated IDs
        original_start = start_id
        original_end = end_id
        
        # Check if start_id exists
        if start_id not in all_ids_flat:
            # Try fuzzy match
            start_base = start_id.lower().replace('-', '').replace('_', '').replace(':', '')
            if start_base in id_lookup:
                start_id = id_lookup[start_base]
                if start_id != original_start:
                    fixed_rels.append(f"Fixed start_id: {original_start} -> {start_id}")
        
        # Check if end_id exists
        if end_id not in all_ids_flat:
            # Try fuzzy match
            end_base = end_id.lower().replace('-', '').replace('_', '').replace(':', '')
            if end_base in id_lookup:
                end_id = id_lookup[end_base]
                if end_id != original_end:
                    fixed_rels.append(f"Fixed end_id: {original_end} -> {end_id}")
        
        # Check if IDs are valid (they might reference entities in other files)
        start_valid = (start_id in all_ids_flat or 
                      any(start_id.startswith(prefix) for prefix in ['univ-', 'dept:', 'prog:', 'course:', 'fac-', 'center-', 'univ-dept-', 'univ-prog-']))
        end_valid = (end_id in all_ids_flat or 
                    any(end_id.startswith(prefix) for prefix in ['univ-', 'dept:', 'prog:', 'course:', 'fac-', 'center-', 'univ-dept-', 'univ-prog-']))
        
        if start_valid and end_valid:
            # Update IDs if they were fixed
            if start_id != original_start or end_id != original_end:
                rel['start_id'] = start_id
                rel['end_id'] = end_id
            valid_rels.append(rel)
        else:
            invalid_rels.append(rel)
            if not start_valid:
                missing_start.add(original_start)
            if not end_valid:
                missing_end.add(original_end)
    
    # Save validated relationships
    save_json(valid_rels, DB_DIR / "relationships_validated.json")
    
    print(f"✓ Validated relationships:")
    print(f"  - Valid: {len(valid_rels)}")
    print(f"  - Invalid: {len(invalid_rels)}")
    print(f"  - Fixed: {len(fixed_rels)}")
    if missing_start:
        print(f"  - Missing start IDs: {len(missing_start)} (sample: {list(missing_start)[:5]})")
    if missing_end:
        print(f"  - Missing end IDs: {len(missing_end)} (sample: {list(missing_end)[:5]})")
    
    return valid_rels, invalid_rels

def clean_faculty_data():
    """Clean faculty data - remove duplicates, standardize fields"""
    faculty = load_json(DB_DIR / "faculty_complete.json")
    
    # Track seen IDs to avoid duplicates
    seen_ids = set()
    cleaned_faculty = []
    
    for fac in faculty:
        fac_id = fac.get('id')
        if not fac_id:
            continue
        
        # Skip duplicates
        if fac_id in seen_ids:
            continue
        seen_ids.add(fac_id)
        
        # Clean and standardize
        cleaned = {
            'id': fac_id,
            'name': fac.get('name', '').strip(),
            'university_id': fac.get('university_id', '').strip(),
            'department_id': fac.get('department_id', '').strip(),
        }
        
        # Add optional fields if they exist
        if fac.get('expertise'):
            cleaned['expertise'] = [e.strip() for e in fac['expertise'] if e.strip()]
        if fac.get('interests'):
            cleaned['interests'] = [i.strip() for i in fac['interests'] if i.strip()]
        if fac.get('title'):
            cleaned['title'] = fac['title'].strip()
        if fac.get('webpage'):
            cleaned['webpage'] = fac['webpage'].strip()
        if fac.get('email'):
            cleaned['email'] = fac['email'].strip()
        if fac.get('topics'):
            cleaned['topics'] = [t.strip() for t in fac['topics'] if t and t.strip()]
        if fac.get('ai_ml_keywords'):
            cleaned['ai_ml_keywords'] = [k.strip() for k in fac['ai_ml_keywords'] if k and k.strip()]
        
        cleaned_faculty.append(cleaned)
    
    save_json(cleaned_faculty, DB_DIR / "faculty_complete_cleaned.json")
    print(f"✓ Cleaned faculty: {len(cleaned_faculty)} entries (removed {len(faculty) - len(cleaned_faculty)} duplicates)")
    return cleaned_faculty

def generate_data_model_schema(all_ids):
    """Generate a comprehensive data model schema document"""
    # Use primary university count
    univ_count = all_ids.get('_primary_university_count', len(all_ids['universities']))
    
    schema = {
        'data_model': {
            'entities': {
                'University': {
                    'file': 'universities-with-geolocation..csv',
                    'count': univ_count,
                    'id_format': 'univ-{name}',
                    'key_fields': ['id', 'name', 'region', 'state', 'latitude', 'longitude', 'is_saf_accredited'],
                    'relationships': ['HAS_DEPARTMENT', 'HAS_PROGRAM', 'HAS_FACULTY', 'HAS_COURSE', 'HAS_RESEARCH_CENTER']
                },
                'Department': {
                    'file': 'departments_cleaned_aligned.json',
                    'count': len(all_ids['departments']),
                    'id_format': 'dept:{university-id}:{name}',
                    'key_fields': ['id', 'name', 'university_id', 'code'],
                    'relationships': ['BELONGS_TO_UNIVERSITY', 'OFFERS_PROGRAM', 'HAS_FACULTY', 'OFFERS_COURSE']
                },
                'Program': {
                    'file': 'all_programs_extracted_cleaned.csv',
                    'count': len(all_ids['programs']),
                    'id_format': 'prog:{university-id}:{name}',
                    'key_fields': ['id', 'name', 'university_id', 'university_name'],
                    'relationships': ['OFFERED_BY_UNIVERSITY', 'OFFERED_BY_DEPARTMENT']
                },
                'Course': {
                    'file': 'courses.json',
                    'count': len(all_ids['courses']),
                    'id_format': 'course:{university-id}:{dept}:{code}',
                    'key_fields': ['id', 'title', 'full_code', 'university_id', 'department_id', 'ai_related', 'ai_tags'],
                    'relationships': ['OFFERED_BY_UNIVERSITY', 'OFFERED_BY_DEPARTMENT', 'TAUGHT_BY_FACULTY']
                },
                'Faculty': {
                    'file': 'faculty_complete_cleaned.json',
                    'count': len(all_ids['faculty']),
                    'id_format': 'fac-{name} or fac:{university-id}:{name}',
                    'key_fields': ['id', 'name', 'university_id', 'department_id', 'expertise', 'interests', 'ai_ml_keywords'],
                    'relationships': ['MEMBER_OF_DEPARTMENT', 'AFFILIATED_WITH_UNIVERSITY', 'TEACHES_COURSE']
                },
                'ResearchCenter': {
                    'file': 'research_centers_complete.json',
                    'count': len(all_ids['research_centers']),
                    'id_format': 'center-{university-id}-{name}',
                    'key_fields': ['id', 'name', 'focus', 'tags', 'university_id'],
                    'relationships': ['AFFILIATED_WITH_UNIVERSITY', 'HAS_FACULTY']
                }
            },
            'relationships': {
                'HAS_DEPARTMENT': 'University -> Department',
                'HAS_PROGRAM': 'University -> Program',
                'OFFERS_PROGRAM': 'Department -> Program',
                'MEMBER_OF': 'Faculty -> Department',
                'TEACHES': 'Faculty -> Course',
                'AFFILIATED_WITH': 'Faculty/ResearchCenter -> University',
                'HAS_COURSE': 'University/Department -> Course',
                'OFFERS_COURSE': 'Department -> Course'
            }
        },
        'file_structure': {
            'universities': 'CSV format with geolocation data',
            'departments': 'JSON array of department objects',
            'programs': 'CSV format (cleaned)',
            'courses': 'JSON array of course objects',
            'faculty': 'JSON array of faculty objects (cleaned)',
            'research_centers': 'JSON array of research center objects',
            'relationships': 'JSON array of relationship edges (validated)'
        }
    }
    
    save_json(schema, DB_DIR / "data_model_schema.json", indent=2)
    print(f"✓ Generated data model schema")

def generate_validation_report(all_ids, valid_rels, invalid_rels):
    """Generate a validation report"""
    # Use primary university count
    univ_count = all_ids.get('_primary_university_count', len(all_ids['universities']))
    
    report = {
        'summary': {
            'universities': univ_count,
            'departments': len(all_ids['departments']),
            'programs': len(all_ids['programs']),
            'courses': len(all_ids['courses']),
            'faculty': len(all_ids['faculty']),
            'research_centers': len(all_ids['research_centers']),
            'valid_relationships': len(valid_rels),
            'invalid_relationships': len(invalid_rels)
        },
        'id_formats': {
            'universities': list(all_ids['universities'])[:5],
            'departments': list(all_ids['departments'])[:5],
            'programs': list(all_ids['programs'])[:5],
        },
        'issues': []
    }
    
    if invalid_rels:
        report['issues'].append(f"Found {len(invalid_rels)} invalid relationships")
    
    save_json(report, DB_DIR / "validation_report.json", indent=2)
    print(f"✓ Generated validation report")

def main():
    print("Starting data cleaning and validation...\n")
    
    # Load cleaned programs CSV (created by clean_programs.py)
    programs = clean_programs_csv_simple()
    
    # Clean faculty data
    faculty = clean_faculty_data()
    
    # Validate IDs
    all_ids = validate_ids()
    
    # Validate relationships
    valid_rels, invalid_rels = validate_relationships(all_ids)
    
    # Generate report
    generate_validation_report(all_ids, valid_rels, invalid_rels)
    
    # Generate data model schema
    generate_data_model_schema(all_ids)
    
    print("\n✓ Data cleaning and validation complete!")
    print("\nCleaned files:")
    print("  - all_programs_extracted_cleaned.csv")
    print("  - faculty_complete_cleaned.json")
    print("  - relationships_validated.json")
    print("  - validation_report.json")
    print("  - data_model_schema.json")

if __name__ == "__main__":
    main()

