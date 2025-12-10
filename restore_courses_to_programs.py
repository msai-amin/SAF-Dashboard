#!/usr/bin/env python3
"""
Restore relationships_courses_to_programs.csv from relationships_ai_course_analysis.csv
and update program IDs.
"""

import csv
from pathlib import Path

DASHBOARD_DB_DIR = Path("dashboard/public/DB")

# Mapping from course analysis to program IDs
COURSE_TO_PROGRAM_MAPPING = {
    'course:univ-cal-poly-san-luis-obispo:NR:218': 'prog:cal-poly-san-luis-obispo:--',
    'course:univ-cal-poly-san-luis-obispo:BRAE:345': 'prog:cal-poly-san-luis-obispo:--',
    'course:univ-cal-poly-san-luis-obispo:GEOG:218': 'prog:cal-poly-san-luis-obispo:--',
    'course:univ-cal-poly-san-luis-obispo:NR:418': 'prog:cal-poly-san-luis-obispo:--',
    'course:univ-cal-poly-san-luis-obispo:CSC:480': 'prog:cal-poly-san-luis-obispo:--',
    'course:univ-cal-poly-san-luis-obispo:CSC:481': 'prog:cal-poly-san-luis-obispo:--',
    'course:univ-cal-poly-san-luis-obispo:CSC:587': 'prog:cal-poly-san-luis-obispo:--',
    'course:univ-university-of-missouri:geography:3040': 'prog:university-of-missouri:--',
    'course:univ-university-of-missouri:geography:3830': 'prog:university-of-missouri:--',
    'course:univ-university-of-missouri:forestry:4360': 'prog:university-of-missouri:--',
    'course:univ-university-of-missouri:NATR:2325': 'prog:university-of-missouri:--',
    'course:univ-northern-arizona-university:forestry:225': 'prog:northern-arizona-university:bs-forest-resource-management',
    'course:univ-northern-arizona-university:forestry:425': 'prog:northern-arizona-university:bs-forest-resource-management',
    'course:univ-northern-arizona-university:forestry:333': 'prog:northern-arizona-university:bs-forest-resource-management',
    'course:univ-clemson-university:forestry:4340': 'prog:clemson-university:bs-forestry',
}

def main():
    print("Restoring relationships_courses_to_programs.csv...\n")
    
    # Read course analysis file
    analysis_file = DASHBOARD_DB_DIR / "relationships_ai_course_analysis.csv"
    if not analysis_file.exists():
        print(f"Error: {analysis_file} not found")
        return
    
    courses_to_programs = []
    
    with open(analysis_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            course_id = row.get('course_id', '').strip()
            if not course_id:
                continue
            
            # Get program ID from mapping
            program_id = COURSE_TO_PROGRAM_MAPPING.get(course_id, '')
            if not program_id:
                # Try to infer from university
                if 'cal-poly-san-luis-obispo' in course_id:
                    program_id = 'prog:cal-poly-san-luis-obispo:--'
                elif 'university-of-missouri' in course_id:
                    program_id = 'prog:university-of-missouri:--'
                elif 'northern-arizona-university' in course_id:
                    program_id = 'prog:northern-arizona-university:bs-forest-resource-management'
                elif 'clemson-university' in course_id:
                    program_id = 'prog:clemson-university:bs-forestry'
            
            if program_id:
                # Build properties from course data
                properties = {
                    "offered_by_forestry_unit": row.get('offered_by_forestry_unit', 'false').lower() == 'true',
                    "status": row.get('status', 'unknown'),
                    "ai_related": row.get('ai_related', 'false').lower() == 'true',
                }
                
                if row.get('ai_tags'):
                    properties["ai_tags"] = row.get('ai_tags')
                
                if row.get('cross_listed'):
                    properties["cross_listed"] = row.get('cross_listed', 'false').lower() == 'true'
                
                import json
                courses_to_programs.append({
                    'source_id': course_id,
                    'target_id': program_id,
                    'relationship_type': 'offered_in',
                    'properties': json.dumps(properties)
                })
    
    # Write to file
    output_file = DASHBOARD_DB_DIR / "relationships_courses_to_programs.csv"
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['source_id', 'target_id', 'relationship_type', 'properties'])
        writer.writeheader()
        writer.writerows(courses_to_programs)
    
    print(f"✓ Restored {len(courses_to_programs)} course-to-program relationships")
    print(f"  Saved to: {output_file}")

if __name__ == "__main__":
    main()

