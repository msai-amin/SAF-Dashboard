#!/usr/bin/env python3
"""
Validate CSV relationship files against the data model.
"""

import json
import csv
from pathlib import Path
from collections import defaultdict

DB_DIR = Path("DB")
DASHBOARD_DB_DIR = Path("dashboard/public/DB")

def load_json(filepath):
    """Load JSON file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def collect_all_ids():
    """Collect all entity IDs from the data files"""
    ids = {
        'universities': set(),
        'departments': set(),
        'programs': set(),
        'courses': set(),
        'faculty': set(),
        'research_centers': set()
    }
    
    # Load universities
    with open(DB_DIR / "universities-with-geolocation..csv", 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('id'):
                ids['universities'].add(row['id'])
    
    # Load departments
    depts = load_json(DB_DIR / "departments_cleaned_aligned.json")
    for dept in depts:
        if dept.get('id'):
            ids['departments'].add(dept['id'])
    
    # Load programs
    prog_file = DB_DIR / "all_programs_extracted_cleaned.csv"
    if prog_file.exists():
        with open(prog_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                prog_id = row.get('id', '').strip()
                if prog_id and prog_id.startswith('prog:'):
                    ids['programs'].add(prog_id)
    
    # Load courses
    courses = load_json(DB_DIR / "courses.json")
    for course in courses:
        if course.get('id'):
            ids['courses'].add(course['id'])
    
    # Load faculty
    faculty = load_json(DB_DIR / "faculty_complete_cleaned.json")
    for fac in faculty:
        if fac.get('id'):
            ids['faculty'].add(fac['id'])
    
    # Load research centers
    centers = load_json(DB_DIR / "research_centers_complete.json")
    for center in centers:
        if center.get('id'):
            ids['research_centers'].add(center['id'])
    
    return ids

def identify_entity_type(entity_id):
    """Identify entity type from ID"""
    if entity_id.startswith('univ-'):
        return 'universities'
    elif entity_id.startswith('dept:'):
        return 'departments'
    elif entity_id.startswith('prog:'):
        return 'programs'
    elif entity_id.startswith('course:'):
        return 'courses'
    elif entity_id.startswith('fac-'):
        return 'faculty'
    elif entity_id.startswith('center-'):
        return 'research_centers'
    return None

def validate_csv_relationships(csv_file, all_ids):
    """Validate a CSV relationship file"""
    results = {
        'file': csv_file.name,
        'total_rows': 0,
        'valid_rows': 0,
        'invalid_rows': 0,
        'missing_source_ids': [],
        'missing_target_ids': [],
        'format_errors': [],
        'warnings': []
    }
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row_num, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                results['total_rows'] += 1
                
                # Get source and target IDs based on file structure
                source_id = None
                target_id = None
                
                if 'source_id' in row:
                    source_id = row['source_id'].strip()
                    target_id = row['target_id'].strip()
                elif 'course_id' in row:
                    # Special case for relationships_ai_course_analysis.csv
                    source_id = row['course_id'].strip()
                    target_id = None  # This file doesn't have relationships, just course data
                else:
                    results['format_errors'].append(f"Row {row_num}: Unknown CSV structure")
                    results['invalid_rows'] += 1
                    continue
                
                # Validate source_id
                if source_id:
                    source_type = identify_entity_type(source_id)
                    if source_type:
                        if source_id not in all_ids[source_type]:
                            results['missing_source_ids'].append({
                                'row': row_num,
                                'id': source_id,
                                'type': source_type
                            })
                            results['invalid_rows'] += 1
                        else:
                            results['valid_rows'] += 1
                    else:
                        results['format_errors'].append(f"Row {row_num}: Invalid source_id format: {source_id}")
                        results['invalid_rows'] += 1
                
                # Validate target_id (if present)
                if target_id:
                    target_type = identify_entity_type(target_id)
                    if target_type:
                        if target_id not in all_ids[target_type]:
                            results['missing_target_ids'].append({
                                'row': row_num,
                                'id': target_id,
                                'type': target_type
                            })
                            results['invalid_rows'] += 1
                    else:
                        results['format_errors'].append(f"Row {row_num}: Invalid target_id format: {target_id}")
                        results['invalid_rows'] += 1
                
                # Special validation for relationships_ai_course_analysis.csv
                if 'course_id' in row:
                    # Check university_id and department_id
                    if 'university_id' in row:
                        univ_id = row['university_id'].strip()
                        if univ_id and univ_id not in all_ids['universities']:
                            results['warnings'].append(f"Row {row_num}: University ID not found: {univ_id}")
                    
                    if 'department_id' in row:
                        dept_id = row['department_id'].strip()
                        if dept_id and dept_id not in all_ids['departments']:
                            results['warnings'].append(f"Row {row_num}: Department ID not found: {dept_id}")
    
    except Exception as e:
        results['format_errors'].append(f"Error reading file: {str(e)}")
    
    return results

def main():
    print("Validating CSV relationship files...\n")
    
    # Collect all entity IDs
    print("Collecting entity IDs from data files...")
    all_ids = collect_all_ids()
    print(f"✓ Collected IDs:")
    print(f"  - Universities: {len(all_ids['universities'])}")
    print(f"  - Departments: {len(all_ids['departments'])}")
    print(f"  - Programs: {len(all_ids['programs'])}")
    print(f"  - Courses: {len(all_ids['courses'])}")
    print(f"  - Faculty: {len(all_ids['faculty'])}")
    print(f"  - Research Centers: {len(all_ids['research_centers'])}")
    print()
    
    # Find all CSV relationship files
    csv_files = [
        DASHBOARD_DB_DIR / "relationships_ai_course_analysis.csv",
        DASHBOARD_DB_DIR / "relationships_courses_to_programs.csv",
        DASHBOARD_DB_DIR / "relationships_cross_departmental_faculty.csv",
        DASHBOARD_DB_DIR / "relationships_departments_to_universities.csv",
        DASHBOARD_DB_DIR / "relationships_faculty_to_departments.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_departments.csv",
        DASHBOARD_DB_DIR / "relationships_programs_to_universities.csv",
        DASHBOARD_DB_DIR / "relationships_research_centers_to_universities.csv",
    ]
    
    all_results = []
    
    for csv_file in csv_files:
        if not csv_file.exists():
            print(f"⚠ File not found: {csv_file.name}")
            continue
        
        print(f"Validating {csv_file.name}...")
        results = validate_csv_relationships(csv_file, all_ids)
        all_results.append(results)
        
        # Print summary
        print(f"  Total rows: {results['total_rows']}")
        print(f"  Valid: {results['valid_rows']}")
        print(f"  Invalid: {results['invalid_rows']}")
        
        if results['missing_source_ids']:
            print(f"  Missing source IDs: {len(results['missing_source_ids'])}")
            for missing in results['missing_source_ids'][:5]:
                print(f"    - Row {missing['row']}: {missing['id']} ({missing['type']})")
            if len(results['missing_source_ids']) > 5:
                print(f"    ... and {len(results['missing_source_ids']) - 5} more")
        
        if results['missing_target_ids']:
            print(f"  Missing target IDs: {len(results['missing_target_ids'])}")
            for missing in results['missing_target_ids'][:5]:
                print(f"    - Row {missing['row']}: {missing['id']} ({missing['type']})")
            if len(results['missing_target_ids']) > 5:
                print(f"    ... and {len(results['missing_target_ids']) - 5} more")
        
        if results['format_errors']:
            print(f"  Format errors: {len(results['format_errors'])}")
            for error in results['format_errors'][:3]:
                print(f"    - {error}")
        
        if results['warnings']:
            print(f"  Warnings: {len(results['warnings'])}")
            for warning in results['warnings'][:3]:
                print(f"    - {warning}")
        
        print()
    
    # Save validation report
    report = {
        'summary': {
            'total_files': len(all_results),
            'total_rows': sum(r['total_rows'] for r in all_results),
            'total_valid': sum(r['valid_rows'] for r in all_results),
            'total_invalid': sum(r['invalid_rows'] for r in all_results),
        },
        'files': all_results
    }
    
    report_path = DASHBOARD_DB_DIR / "csv_relationships_validation_report.json"
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    
    print(f"✓ Validation complete! Report saved to: {report_path}")
    
    # Print overall summary
    print("\n" + "="*60)
    print("OVERALL SUMMARY")
    print("="*60)
    print(f"Total files validated: {report['summary']['total_files']}")
    print(f"Total rows: {report['summary']['total_rows']}")
    print(f"Valid rows: {report['summary']['total_valid']}")
    print(f"Invalid rows: {report['summary']['total_invalid']}")
    
    if report['summary']['total_invalid'] == 0:
        print("\n✅ All CSV relationship files are valid!")
    else:
        print(f"\n⚠ Found {report['summary']['total_invalid']} invalid rows. See details above.")

if __name__ == "__main__":
    main()

