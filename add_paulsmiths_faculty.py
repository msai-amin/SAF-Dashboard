#!/usr/bin/env python3
"""
Script to add Paul Smith's College faculty members
based on web search results.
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
    print("Adding Paul Smith's College faculty members...")
    print("="*60)

    university_id = "univ-paul-smiths-college-of-arts-and-sciences"
    department_name = "Forestry Department"
    
    # Ensure the department exists or create a placeholder if necessary
    psc_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           "forestry" in dept_data.get('name', '').lower():
            psc_dept_id = dept_id
            break
    
    if not psc_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        psc_dept_id = f"dept:{university_id}:forestry-department"
        departments[psc_dept_id] = {
            "id": psc_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Dr. Russell Aicher - Associate Professor of Forestry & GIS
    print("\n" + "="*60)
    print("Adding: Russell Aicher")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Russell Aicher",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor - Forestry & GIS",
        expertise=[
            "Forestry",
            "Geographic Information Systems",
            "GIS",
            "Spatial Analysis",
            "Geospatial Technology"
        ],
        interests=[
            "Forestry",
            "Geographic Information Systems",
            "Spatial Analysis",
            "Geospatial Technology",
            "Remote Sensing Applications"
        ],
        ai_ml_keywords=[
            "gis", "geographic information systems", "spatial analysis",
            "geospatial technology", "remote sensing", "spatial data analysis"
        ],
        webpage="https://www.paulsmiths.edu/directory/",
        email="raicher@paulsmiths.edu",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 232} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

