#!/usr/bin/env python3
"""
Script to add Utah State University faculty members
based on RS/GIS Laboratory investigation.
"""

import json
import sys
from pathlib import Path
from typing import List, Dict, Optional
import csv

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
    print("Adding Utah State University faculty members...")
    print("="*60)

    university_id = "univ-utah-state-university"
    department_name = "Wildland Resources"
    
    # Ensure the department exists or create a placeholder if necessary
    usu_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           department_name.lower() in dept_data.get('name', '').lower():
            usu_dept_id = dept_id
            break
    
    if not usu_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        usu_dept_id = f"dept:{university_id}:wildland-resources"
        departments[usu_dept_id] = {
            "id": usu_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # Dr. R. Douglas Ramsey - Director of RS/GIS Laboratory
    print("\n" + "="*60)
    print("Adding: Dr. R. Douglas Ramsey")
    print("="*60)
    add_faculty_member(
        faculty,
        name="R. Douglas Ramsey",
        university_id=university_id,
        department_name=department_name,
        title="Professor, Director of Remote Sensing and GIS Laboratory",
        expertise=[
            "Remote Sensing",
            "Geographic Information Systems (GIS)",
            "Rangeland Ecology",
            "Landscape Ecology",
            "Geospatial Science",
            "Land Cover Classification",
            "Spatial Modeling",
            "Machine Learning Applications in Remote Sensing"
        ],
        interests=[
            "Remote Sensing of Natural and Anthropogenic Environments",
            "Land Cover and Land Use Modeling and Mapping",
            "Random Forest Classification",
            "Classification Tree Algorithms",
            "Spatial Analysis",
            "Geospatial Data Analysis"
        ],
        ai_ml_keywords=[
            "random forest",
            "classification tree algorithm",
            "machine learning",
            "land cover classification",
            "remote sensing",
            "gis",
            "spatial modeling",
            "geospatial analysis",
            "image classification",
            "pattern recognition"
        ],
        webpage="https://qanr.usu.edu/directory/ramsey-douglas",
        email="doug.ramsey@usu.edu",
        departments=departments
    )

    print(f"\n✓ Added {len(faculty) - 216} faculty members for Utah State University")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

