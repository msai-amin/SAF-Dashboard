#!/usr/bin/env python3
"""
Script to add University of Idaho faculty members
based on faculty directory at https://www.uidaho.edu/natural-resources/our-people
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
    print("Adding University of Idaho faculty members...")
    print("="*60)

    university_id = "univ-university-of-idaho"
    department_name_cnr = "College of Natural Resources"
    department_name_frfs = "Department of Forest, Rangeland and Fire Sciences"
    department_name_fws = "Department of Fish and Wildlife Sciences"
    
    # Ensure departments exist
    frfs_dept_id = None
    fws_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id:
            dept_name_lower = dept_data.get('name', '').lower()
            if 'forest' in dept_name_lower and 'rangeland' in dept_name_lower:
                frfs_dept_id = dept_id
            elif 'fish' in dept_name_lower and 'wildlife' in dept_name_lower:
                fws_dept_id = dept_id
    
    if not frfs_dept_id:
        frfs_dept_id = f"dept:{university_id}:forest-rangeland-fire-sciences"
        departments[frfs_dept_id] = {
            "id": frfs_dept_id,
            "name": department_name_frfs,
            "university_id": university_id
        }
    
    if not fws_dept_id:
        fws_dept_id = f"dept:{university_id}:fish-wildlife-sciences"
        departments[fws_dept_id] = {
            "id": fws_dept_id,
            "name": department_name_fws,
            "university_id": university_id
        }

    # 1. Luigi Boschetti - Professor of Remote Sensing
    print("\n" + "="*60)
    print("Adding: Luigi Boschetti")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Luigi Boschetti",
        university_id=university_id,
        department_name=department_name_frfs,
        title="Professor of Remote Sensing",
        expertise=[
            "Remote Sensing",
            "Satellite Imagery",
            "Fire Mapping",
            "Land Cover Classification"
        ],
        interests=[
            "Remote Sensing",
            "Satellite Imagery",
            "Fire Mapping",
            "Land Cover Classification",
            "Machine Learning Applications in Remote Sensing"
        ],
        ai_ml_keywords=[
            "remote sensing", "satellite imagery", "machine learning",
            "land cover classification", "image analysis", "geospatial analysis",
            "spatial analysis", "pattern recognition"
        ],
        webpage="https://www.uidaho.edu/natural-resources/our-people",
        departments=departments
    )

    # 2. Paul Gessler - Professor of Remote Sensing and Geospatial Ecology
    print("\n" + "="*60)
    print("Adding: Paul Gessler")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Paul Gessler",
        university_id=university_id,
        department_name=department_name_frfs,
        title="Professor of Remote Sensing and Geospatial Ecology",
        expertise=[
            "Remote Sensing",
            "Geospatial Ecology",
            "Spatial Analysis",
            "GIS",
            "Landscape Ecology"
        ],
        interests=[
            "Remote Sensing",
            "Geospatial Ecology",
            "Spatial Analysis",
            "GIS",
            "Landscape Ecology",
            "Machine Learning in Ecology"
        ],
        ai_ml_keywords=[
            "remote sensing", "geospatial ecology", "spatial analysis",
            "gis", "geographic information systems", "machine learning",
            "landscape ecology", "geospatial analysis", "spatial modeling"
        ],
        webpage="https://www.uidaho.edu/natural-resources/our-people",
        departments=departments
    )

    # 3. Vladyslav Oles - Research Assistant Professor of Spatial and Data Analysis
    print("\n" + "="*60)
    print("Adding: Vladyslav Oles")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Vladyslav Oles",
        university_id=university_id,
        department_name=department_name_frfs,
        title="Research Assistant Professor of Spatial and Data Analysis",
        expertise=[
            "Spatial Analysis",
            "Data Analysis",
            "Statistical Modeling",
            "Geospatial Analysis"
        ],
        interests=[
            "Spatial Analysis",
            "Data Analysis",
            "Statistical Modeling",
            "Geospatial Analysis",
            "Machine Learning",
            "Data Science"
        ],
        ai_ml_keywords=[
            "spatial analysis", "data analysis", "statistical modeling",
            "geospatial analysis", "machine learning", "data science",
            "computational modeling", "predictive modeling"
        ],
        webpage="https://www.uidaho.edu/natural-resources/our-people",
        departments=departments
    )

    # 4. Jason W. Karl - Director of Rangeland Center, Professor of Rangeland Ecology
    print("\n" + "="*60)
    print("Adding: Jason W. Karl")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Jason W. Karl",
        university_id=university_id,
        department_name=department_name_frfs,
        title="Director of the U of I Rangeland Center, Professor of Rangeland Ecology, Harold F. and Ruth M. Heady Endowed Chair of Rangeland Ecology",
        expertise=[
            "Rangeland Ecology",
            "Spatial Analysis",
            "Remote Sensing",
            "GIS",
            "Landscape Ecology"
        ],
        interests=[
            "Rangeland Ecology",
            "Spatial Analysis",
            "Remote Sensing",
            "GIS",
            "Landscape Ecology",
            "Geospatial Modeling"
        ],
        ai_ml_keywords=[
            "rangeland ecology", "spatial analysis", "remote sensing",
            "gis", "geographic information systems", "landscape ecology",
            "geospatial modeling", "spatial modeling"
        ],
        webpage="https://www.uidaho.edu/natural-resources/our-people",
        departments=departments
    )

    # 5. Timothy E. Link - Professor of Hydrology
    print("\n" + "="*60)
    print("Adding: Timothy E. Link")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Timothy E. Link",
        university_id=university_id,
        department_name=department_name_frfs,
        title="Professor of Hydrology; Director, Water Resources Graduate Program",
        expertise=[
            "Hydrology",
            "Hydrologic Modeling",
            "Water Resources",
            "Climate Modeling"
        ],
        interests=[
            "Hydrology",
            "Hydrologic Modeling",
            "Water Resources",
            "Climate Modeling",
            "Statistical Modeling"
        ],
        ai_ml_keywords=[
            "hydrology", "hydrologic modeling", "water resources",
            "climate modeling", "statistical modeling", "computational modeling",
            "predictive modeling"
        ],
        webpage="https://www.uidaho.edu/natural-resources/our-people",
        departments=departments
    )

    # 6. Matt Falcy - Assistant Professor of Biometrics
    print("\n" + "="*60)
    print("Adding: Matt Falcy")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Matt Falcy",
        university_id=university_id,
        department_name=department_name_fws,
        title="Assistant Professor of Biometrics and Assistant Unit Leader, Idaho Cooperative Fish and Wildlife Research Unit",
        expertise=[
            "Biometrics",
            "Statistical Modeling",
            "Quantitative Ecology",
            "Population Modeling"
        ],
        interests=[
            "Biometrics",
            "Statistical Modeling",
            "Quantitative Ecology",
            "Population Modeling",
            "Data Analysis"
        ],
        ai_ml_keywords=[
            "biometrics", "statistical modeling", "quantitative ecology",
            "population modeling", "data analysis", "computational modeling",
            "predictive modeling", "statistical learning"
        ],
        webpage="https://www.uidaho.edu/natural-resources/our-people",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 178} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

