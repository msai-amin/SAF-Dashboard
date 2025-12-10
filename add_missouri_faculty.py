#!/usr/bin/env python3
"""
Script to add University of Missouri faculty members
based on faculty directory at https://cafnr.missouri.edu/directory/?division=school-of-natural-resources&role=faculty
"""

import json
import sys
from pathlib import Path
from typing import List, Dict, Optional

# Add parent directory to path to import from update_faculty_from_web
sys.path.insert(0, str(Path(__file__).parent))
from update_faculty_from_web import (
    load_existing_faculty,
    load_departments,
    add_faculty_member,
    save_faculty,
    VALIDATED_DIR
)

def load_universities() -> Dict[str, Dict]:
    """Load universities and create a lookup map"""
    universities = {}
    univ_file = VALIDATED_DIR / "universities.csv"
    if univ_file.exists():
        import csv
        with open(univ_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                universities[row['id']] = row
    return universities

def main():
    print("Loading existing data...")
    faculty = load_existing_faculty()
    departments = load_departments()
    universities = load_universities()

    print(f"Loaded {len(faculty)} existing faculty members")
    print(f"Loaded {len(universities)} universities")
    print(f"Loaded {len(departments)} departments")
    print("\n" + "="*60)
    print("Adding University of Missouri faculty members...")
    print("="*60)

    university_id = "univ-university-of-missouri"
    department_name = "School of Natural Resources"
    
    # Ensure the department exists
    missouri_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           'natural resource' in dept_data.get('name', '').lower():
            missouri_dept_id = dept_id
            break
    
    if not missouri_dept_id:
        missouri_dept_id = f"dept:{university_id}:school-of-natural-resources"
        departments[missouri_dept_id] = {
            "id": missouri_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Hong S. He - Professor & Natural Resources Graduate Coordinator - Forestry
    # GIS Certificate Coordinator, teaches GIS courses, Landscape Ecology & GIS Analysis
    print("\n" + "="*60)
    print("Adding: Hong S. He")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Hong S. He",
        university_id=university_id,
        department_name=department_name,
        title="Professor & Natural Resources Graduate Coordinator - Forestry, GIS Certificate Coordinator",
        expertise=[
            "Landscape Ecology",
            "GIS",
            "Geographic Information Systems",
            "Forestry",
            "Spatial Analysis",
            "Ecosystems & Environment"
        ],
        interests=[
            "Landscape Ecology",
            "GIS",
            "Geographic Information Systems",
            "Forestry",
            "Spatial Analysis",
            "Ecosystems & Environment",
            "Landscape Ecology & GIS Analysis"
        ],
        ai_ml_keywords=[
            "landscape ecology", "gis", "geographic information systems",
            "spatial analysis", "geospatial analysis", "spatial modeling",
            "ecosystem modeling", "landscape modeling"
        ],
        webpage="https://cafnr.missouri.edu/directory/hong-s-he/",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 196} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

