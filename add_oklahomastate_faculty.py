#!/usr/bin/env python3
"""
Script to add/update Oklahoma State University faculty members
based on web search results and faculty profiles.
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
        with open(univ_file, 'r', encoding='utf-8') as f:
            next(f) # Skip header
            for line in f:
                parts = line.strip().split(',')
                if len(parts) > 1:
                    univ_id = parts[0]
                    universities[univ_id] = {"id": univ_id, "name": parts[1]}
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
    print("Adding/Updating Oklahoma State University faculty members...")
    print("="*60)

    university_id = "univ-oklahoma-state-university"
    department_name = "Department of Natural Resource Ecology and Management"
    
    # Ensure the department exists or create a placeholder if necessary
    okstate_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or \
            "natural resource" in dept_data.get('name', '').lower()):
            okstate_dept_id = dept_id
            break
    
    if not okstate_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        okstate_dept_id = f"dept:{university_id}:natural-resource-ecology-management"
        departments[okstate_dept_id] = {
            "id": okstate_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Dr. Jia Yang - CONFIRMED AI/ML EXPERTISE
    print("\n" + "="*60)
    print("Adding/Updating: Dr. Jia Yang")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Jia Yang",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor | Ecosystem Modeling / Fire Ecology",
        expertise=[
            "Ecosystem Modeling",
            "Fire Ecology",
            "Geospatial Information Systems",
            "Geospatial Data Modelling",
            "Modelling and Simulation",
            "Photogrammetry",
            "Remote Sensing",
            "Climate Change Impacts",
            "Ecohydrology"
        ],
        interests=[
            "Ecosystem Modeling",
            "Fire Ecology",
            "Geospatial Information Systems",
            "Geospatial Data Modelling",
            "Modelling and Simulation",
            "Photogrammetry",
            "Remote Sensing",
            "Climate Change Impacts and Adaptation",
            "Ecohydrology"
        ],
        ai_ml_keywords=[
            "geospatial information systems", "geospatial data modelling",
            "modelling and simulation", "photogrammetry", "remote sensing",
            "ecosystem modeling", "fire ecology", "spatial analysis",
            "computational modeling"
        ],
        webpage="https://experts.okstate.edu/jia.yang11",
        email="jia.yang11@okstate.edu",
        departments=departments
    )

    # 2. Dr. Lu Zhai - Forest Biometrics / Quantitative Ecology
    print("\n" + "="*60)
    print("Adding/Updating: Dr. Lu Zhai")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Lu Zhai",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor | Forest Biometrics / Quantitative Ecology",
        expertise=[
            "Forest Biometrics",
            "Quantitative Ecology",
            "Statistical Modeling",
            "Data Analysis",
            "Forest Inventory"
        ],
        interests=[
            "Forest Biometrics",
            "Quantitative Ecology",
            "Statistical Modeling",
            "Data Analysis",
            "Computational Modeling",
            "Forest Inventory and Management"
        ],
        ai_ml_keywords=[
            "forest biometrics", "quantitative ecology", "statistical modeling",
            "data analysis", "computational modeling", "predictive modeling"
        ],
        webpage="https://agriculture.okstate.edu/departments-programs/natural-resource/people/faculty/",
        departments=departments
    )

    # 3. Dr. Bryan Murray - Forest Ecology and GIS
    print("\n" + "="*60)
    print("Adding/Updating: Dr. Bryan Murray")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Bryan Murray",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor | Forest Ecology and GIS",
        expertise=[
            "Forest Ecology",
            "GIS",
            "Remote Sensing",
            "Spatial Analysis",
            "Forest Management"
        ],
        interests=[
            "Forest Ecology",
            "GIS",
            "Remote Sensing",
            "Spatial Analysis",
            "Geospatial Analysis",
            "Forest Management"
        ],
        ai_ml_keywords=[
            "gis", "remote sensing", "spatial analysis", "geospatial analysis",
            "forest ecology", "spatial modeling", "geographic information systems"
        ],
        webpage="https://agriculture.okstate.edu/departments-programs/natural-resource/people/faculty/",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 159} faculty members for Oklahoma State University")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

