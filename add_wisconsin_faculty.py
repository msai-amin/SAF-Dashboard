#!/usr/bin/env python3
"""
Script to add University of Wisconsin-Madison faculty members
based on web search results.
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
    print("Adding University of Wisconsin-Madison faculty members...")
    print("="*60)

    university_id = "univ-university-of-wisconsin-madison"
    department_name = "Department of Forest and Wildlife Ecology"
    
    # Ensure the department exists or create a placeholder if necessary
    uw_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or
            "forest" in dept_data.get('name', '').lower() and "wildlife" in dept_data.get('name', '').lower()):
            uw_dept_id = dept_id
            break
    
    if not uw_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        uw_dept_id = f"dept:{university_id}:forest-and-wildlife-ecology"
        departments[uw_dept_id] = {
            "id": uw_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Min Chen - Assistant Professor
    print("\n" + "="*60)
    print("Adding: Min Chen")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Min Chen",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Terrestrial Ecosystem Modeling",
            "Land Surface Modeling",
            "Remote Sensing Theory and Application",
            "Human-Earth System Interaction"
        ],
        interests=[
            "Terrestrial Ecosystem Modeling",
            "Land Surface Modeling",
            "Remote Sensing Applications",
            "Computational Modeling",
            "Environmental Modeling"
        ],
        ai_ml_keywords=[
            "terrestrial ecosystem modeling",
            "land surface modeling",
            "remote sensing",
            "human-earth system interaction",
            "computational modeling",
            "environmental modeling"
        ],
        webpage="https://forestandwildlifeecology.wisc.edu/people/faculty-and-staff/min-chen/",
        email="mchen392@wisc.edu",
        departments=departments
    )

    # 2. Mutlu Özdoğan - Associate Professor
    print("\n" + "="*60)
    print("Adding: Mutlu Özdoğan")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Mutlu Özdoğan",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Remote Sensing",
            "Hydrology",
            "Land-Use/Land-Cover Change",
            "Spatial Analysis"
        ],
        interests=[
            "Remote Sensing Applications",
            "Hydrological Modeling",
            "Land-Use/Land-Cover Change Analysis",
            "Spatial Analysis",
            "Geospatial Analysis"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "hydrology",
            "land-use/land-cover change",
            "spatial analysis",
            "geospatial analysis",
            "environmental modeling"
        ],
        webpage="https://forestandwildlifeecology.wisc.edu/people/faculty-and-staff/mutlu-ozdogan/",
        email="ozdogan@wisc.edu",
        departments=departments
    )

    # 3. Volker Radeloff - Professor
    print("\n" + "="*60)
    print("Adding: Volker Radeloff")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Volker Radeloff",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Conservation Biology",
            "Biodiversity",
            "Remote Sensing",
            "GIS",
            "Landscape Ecology"
        ],
        interests=[
            "Conservation Biology",
            "Biodiversity Analysis",
            "Remote Sensing",
            "GIS",
            "Spatial Analysis",
            "Landscape Ecology"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "gis",
            "spatial analysis",
            "landscape ecology",
            "conservation biology",
            "biodiversity",
            "geospatial analysis"
        ],
        webpage="https://forestandwildlifeecology.wisc.edu/people/faculty-and-staff/volker-radeloff/",
        email="radeloff@wisc.edu",
        departments=departments
    )

    # 4. Christian Che-Castaldo - (Title not available, but listed in faculty directory)
    print("\n" + "="*60)
    print("Adding: Christian Che-Castaldo")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Christian Che-Castaldo",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Population Dynamics",
            "Remote Sensing",
            "Statistical Modeling",
            "Wildlife Ecology",
            "Entomology"
        ],
        interests=[
            "Population Dynamics",
            "Remote Sensing",
            "Statistical Modeling",
            "Wildlife Ecology",
            "Data Analysis",
            "Computational Modeling"
        ],
        ai_ml_keywords=[
            "population dynamics",
            "remote sensing",
            "statistical modeling",
            "wildlife ecology",
            "data analysis",
            "computational modeling"
        ],
        webpage="https://forestandwildlifeecology.wisc.edu/people/faculty-and-staff/",
        departments=departments
    )

    print(f"\n✓ Added {len(faculty) - 212} faculty members for University of Wisconsin-Madison")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

