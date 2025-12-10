#!/usr/bin/env python3
"""
Script to add University of Minnesota faculty members
based on faculty directory at https://forestry.umn.edu/faculty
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
    print("Adding University of Minnesota faculty members...")
    print("="*60)

    university_id = "univ-university-of-minnesota"
    department_name = "Department of Forest Resources"
    
    # Ensure the department exists
    umn_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           'forest' in dept_data.get('name', '').lower():
            umn_dept_id = dept_id
            break
    
    if not umn_dept_id:
        umn_dept_id = f"dept:{university_id}:department-of-forest-resources"
        departments[umn_dept_id] = {
            "id": umn_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Chad Babcock - Assistant Professor
    # Remote Sensing, Forest Inventory, Geospatial Analysis, and Bayesian Statistics
    print("\n" + "="*60)
    print("Adding: Chad Babcock")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Chad Babcock",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Remote Sensing",
            "Forest Inventory",
            "Geospatial Analysis",
            "Bayesian Statistics",
            "Statistical Modeling"
        ],
        interests=[
            "Remote Sensing",
            "Forest Inventory",
            "Geospatial Analysis",
            "Bayesian Statistics",
            "Statistical Modeling",
            "Machine Learning Applications"
        ],
        ai_ml_keywords=[
            "remote sensing", "forest inventory", "geospatial analysis",
            "bayesian statistics", "statistical modeling", "gis",
            "geographic information systems", "spatial analysis",
            "machine learning", "data analysis", "predictive modeling"
        ],
        webpage="https://forestry.umn.edu/people/chad-babcock",
        departments=departments
    )

    # 2. Adriana Uscanga - Assistant Professor
    # Landscape Ecology; Remote Sensing & GIS; Social-Ecological Systems; Global Change; Environmental Justice
    print("\n" + "="*60)
    print("Adding: Adriana Uscanga")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Adriana Uscanga",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Landscape Ecology",
            "Remote Sensing",
            "GIS",
            "Social-Ecological Systems",
            "Global Change",
            "Environmental Justice"
        ],
        interests=[
            "Landscape Ecology",
            "Remote Sensing",
            "GIS",
            "Social-Ecological Systems",
            "Global Change",
            "Environmental Justice",
            "Spatial Analysis"
        ],
        ai_ml_keywords=[
            "landscape ecology", "remote sensing", "gis",
            "geographic information systems", "social-ecological systems",
            "global change", "environmental justice", "spatial analysis",
            "geospatial analysis", "spatial modeling"
        ],
        webpage="https://forestry.umn.edu/people/adriana-uscanga",
        departments=departments
    )

    # 3. John Zobel - Associate Professor
    # Forest and natural resource biometrics, measurements and modeling
    print("\n" + "="*60)
    print("Adding: John Zobel")
    print("="*60)
    add_faculty_member(
        faculty,
        name="John Zobel",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Forest Biometrics",
            "Natural Resource Biometrics",
            "Measurements",
            "Modeling",
            "Statistical Analysis"
        ],
        interests=[
            "Forest Biometrics",
            "Natural Resource Biometrics",
            "Measurements",
            "Modeling",
            "Statistical Analysis",
            "Predictive Modeling"
        ],
        ai_ml_keywords=[
            "forest biometrics", "natural resource biometrics", "measurements",
            "modeling", "statistical analysis", "predictive modeling",
            "data analysis", "computational modeling", "quantitative methods"
        ],
        webpage="https://forestry.umn.edu/people/john-zobel",
        departments=departments
    )

    # 4. Chris Edgar - Research Associate Professor
    # Measurements and biometrics
    print("\n" + "="*60)
    print("Adding: Chris Edgar")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Chris Edgar",
        university_id=university_id,
        department_name=department_name,
        title="Research Associate Professor",
        expertise=[
            "Measurements",
            "Biometrics",
            "Statistical Analysis",
            "Data Analysis"
        ],
        interests=[
            "Measurements",
            "Biometrics",
            "Statistical Analysis",
            "Data Analysis",
            "Modeling"
        ],
        ai_ml_keywords=[
            "measurements", "biometrics", "statistical analysis",
            "data analysis", "modeling", "quantitative methods",
            "computational methods"
        ],
        webpage="https://forestry.umn.edu/people/chris-edgar",
        departments=departments
    )

    # 5. Irene De Pellegrin Llorente - Research Assistant Professor
    # Forest management planning, bioeconomy, spatially explicit forest planning, and uncertainty in forest management planning
    print("\n" + "="*60)
    print("Adding: Irene De Pellegrin Llorente")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Irene De Pellegrin Llorente",
        university_id=university_id,
        department_name=department_name,
        title="Research Assistant Professor",
        expertise=[
            "Forest Management Planning",
            "Bioeconomy",
            "Spatially Explicit Forest Planning",
            "Uncertainty in Forest Management Planning",
            "Spatial Analysis"
        ],
        interests=[
            "Forest Management Planning",
            "Bioeconomy",
            "Spatially Explicit Forest Planning",
            "Uncertainty in Forest Management Planning",
            "Spatial Analysis",
            "Decision Support Systems"
        ],
        ai_ml_keywords=[
            "forest management planning", "bioeconomy", "spatially explicit forest planning",
            "uncertainty in forest management planning", "spatial analysis",
            "decision support systems", "gis", "geographic information systems",
            "spatial modeling", "computational modeling", "optimization"
        ],
        webpage="https://forestry.umn.edu/people/irene-de-pellegrin-llorente",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 191} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

