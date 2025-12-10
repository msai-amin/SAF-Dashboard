#!/usr/bin/env python3
"""
Script to add University of Kentucky faculty members
based on faculty directory at https://forestry.mgcafe.uky.edu/research-extension-faculty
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
    print("Adding University of Kentucky faculty members...")
    print("="*60)

    university_id = "univ-university-of-kentucky"
    department_name = "Department of Forestry and Natural Resources"
    
    # Remove placeholder entries first
    print("\n" + "="*60)
    print("Removing placeholder entries...")
    print("="*60)
    initial_count = len(faculty)
    faculty = [f for f in faculty if not (
        f.get('university_id') == university_id and 
        (f.get('name') == 'The Dr. Bing Zhang' or f.get('name') == 'The University')
    )]
    removed_count = initial_count - len(faculty)
    if removed_count > 0:
        print(f"✓ Removed {removed_count} placeholder entries")
    
    # Ensure the department exists
    uk_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           'forestry' in dept_data.get('name', '').lower():
            uk_dept_id = dept_id
            break
    
    if not uk_dept_id:
        uk_dept_id = f"dept:{university_id}:department-of-forestry-and-natural-resources"
        departments[uk_dept_id] = {
            "id": uk_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Jian Yang - Associate Professor of Forest Landscape Ecology
    # Landscape ecology typically involves spatial analysis, GIS, and remote sensing
    print("\n" + "="*60)
    print("Adding: Jian Yang")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Jian Yang",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor of Forest Landscape Ecology",
        expertise=[
            "Forest Landscape Ecology",
            "Spatial Analysis",
            "Landscape Modeling",
            "Ecosystem Dynamics"
        ],
        interests=[
            "Forest Landscape Ecology",
            "Spatial Analysis",
            "Landscape Modeling",
            "Ecosystem Dynamics",
            "Remote Sensing Applications",
            "GIS Applications"
        ],
        ai_ml_keywords=[
            "forest landscape ecology", "spatial analysis", "landscape modeling",
            "gis", "geographic information systems", "remote sensing",
            "spatial modeling", "geospatial analysis", "ecosystem modeling"
        ],
        webpage="https://forestry.mgcafe.uky.edu/research-extension-faculty",
        departments=departments
    )

    # 2. Christopher Barton - Professor of Forest Hydrology and Watershed Management
    # Hydrology and watershed management often involve modeling and spatial analysis
    print("\n" + "="*60)
    print("Adding: Christopher Barton")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Christopher Barton",
        university_id=university_id,
        department_name=department_name,
        title="Professor of Forest Hydrology and Watershed Management",
        expertise=[
            "Forest Hydrology",
            "Watershed Management",
            "Hydrologic Modeling",
            "Water Resources"
        ],
        interests=[
            "Forest Hydrology",
            "Watershed Management",
            "Hydrologic Modeling",
            "Water Resources",
            "Spatial Analysis",
            "GIS Applications"
        ],
        ai_ml_keywords=[
            "forest hydrology", "watershed management", "hydrologic modeling",
            "water resources", "spatial analysis", "gis",
            "computational modeling", "predictive modeling"
        ],
        webpage="https://forestry.mgcafe.uky.edu/research-extension-faculty",
        departments=departments
    )

    # 3. Thomas Ochuodho - Associate Professor of Forest Economics and Policy
    # Economics and policy often involve quantitative methods and data analysis
    print("\n" + "="*60)
    print("Adding: Thomas Ochuodho")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Thomas Ochuodho",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor of Forest Economics and Policy",
        expertise=[
            "Forest Economics",
            "Policy Analysis",
            "Economic Modeling",
            "Resource Economics"
        ],
        interests=[
            "Forest Economics",
            "Policy Analysis",
            "Economic Modeling",
            "Resource Economics",
            "Data Analysis",
            "Statistical Modeling"
        ],
        ai_ml_keywords=[
            "forest economics", "policy analysis", "economic modeling",
            "resource economics", "data analysis", "statistical modeling",
            "computational modeling", "predictive modeling"
        ],
        webpage="https://forestry.mgcafe.uky.edu/research-extension-faculty",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - (initial_count - removed_count)} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

