#!/usr/bin/env python3
"""
Script to add Virginia Tech faculty members
based on FREC faculty directory investigation.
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
    print("Adding Virginia Tech faculty members...")
    print("="*60)

    university_id = "univ-virginia-tech"
    department_name = "Forest Resources and Environmental Conservation"
    
    # Ensure the department exists or create a placeholder if necessary
    vt_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           department_name.lower() in dept_data.get('name', '').lower():
            vt_dept_id = dept_id
            break
    
    if not vt_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        vt_dept_id = f"dept:{university_id}:forest-resources-and-environmental-conservation"
        departments[vt_dept_id] = {
            "id": vt_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Quinn Thomas - Environmental Data Science
    print("\n" + "="*60)
    print("Adding: Quinn Thomas")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Quinn Thomas",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Ecosystem Ecology",
            "Ecological Modeling",
            "Ecological Forecasting",
            "Environmental Data Science",
            "Statistical Modeling"
        ],
        interests=[
            "Ecosystem Ecology & Modeling",
            "Ecological Forecasting",
            "Environmental Data Science",
            "Machine Learning Applications in Ecology"
        ],
        ai_ml_keywords=[
            "environmental data science",
            "ecological modeling",
            "ecological forecasting",
            "statistical modeling",
            "machine learning",
            "data science",
            "predictive modeling"
        ],
        webpage="https://frec.vt.edu/people/Faculty.html",
        departments=departments
    )

    # 2. Valerie Thomas - Remote Sensing & Big Data
    print("\n" + "="*60)
    print("Adding: Valerie Thomas")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Valerie Thomas",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Remote Sensing",
            "Ecosystem Condition & Dynamics",
            "Big Data Analysis",
            "Spatial Analysis"
        ],
        interests=[
            "Remote Sensing",
            "Ecosystem Condition & Dynamics",
            "Big Data",
            "Machine Learning in Remote Sensing"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "big data",
            "spatial analysis",
            "machine learning",
            "data science",
            "image classification",
            "pattern recognition"
        ],
        webpage="https://frec.vt.edu/people/Faculty.html",
        departments=departments
    )

    # 3. Corey Green - Remote Sensing & Forest Biometrics
    print("\n" + "="*60)
    print("Adding: Corey Green")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Corey Green",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Forest Biometrics",
            "Forest Inventory",
            "Remote Sensing",
            "Spatial Analysis"
        ],
        interests=[
            "Forest Biometrics",
            "Forest Inventory",
            "Remote Sensing",
            "Machine Learning in Forest Inventory"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "forest biometrics",
            "forest inventory",
            "spatial analysis",
            "machine learning",
            "image classification"
        ],
        webpage="https://frec.vt.edu/people/Faculty.html",
        departments=departments
    )

    # 4. Phil Radtke - Digital Forest Modeling
    print("\n" + "="*60)
    print("Adding: Phil Radtke")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Phil Radtke",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Digital Forest Modeling",
            "Terrestrial Laser Scanning (TLS)",
            "Forest Inventory & Analytics",
            "Spatial Analysis"
        ],
        interests=[
            "Digital Forest Modeling",
            "Terrestrial Laser Scanning",
            "Forest Inventory & Analytics",
            "Computational Modeling"
        ],
        ai_ml_keywords=[
            "digital forest modeling",
            "terrestrial laser scanning",
            "forest inventory",
            "spatial analysis",
            "computational modeling",
            "machine learning",
            "lidar"
        ],
        webpage="https://frec.vt.edu/people/Faculty.html",
        departments=departments
    )

    # 5. Shane Furze - Digital Soil Mapping & Precision Silviculture
    print("\n" + "="*60)
    print("Adding: Shane Furze")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Shane Furze",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Precision Silviculture",
            "Digital Soil Mapping",
            "Forest Productivity Modeling",
            "Adaptive Silviculture Strategies"
        ],
        interests=[
            "Precision Silviculture",
            "Digital Soil Mapping",
            "Forest Productivity Modeling",
            "Machine Learning in Soil Mapping"
        ],
        ai_ml_keywords=[
            "precision silviculture",
            "digital soil mapping",
            "forest productivity modeling",
            "machine learning",
            "spatial modeling",
            "predictive modeling"
        ],
        webpage="https://frec.vt.edu/people/Faculty.html",
        departments=departments
    )

    # 6. J.P. Gannon - Remotely Sensed Data
    print("\n" + "="*60)
    print("Adding: J.P. Gannon")
    print("="*60)
    add_faculty_member(
        faculty,
        name="J.P. Gannon",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Streamflow Generation",
            "Remotely Sensed Data",
            "Hydrology",
            "Spatial Analysis"
        ],
        interests=[
            "Examining Streamflow Generation",
            "Remotely Sensed Data",
            "Remote Sensing Applications",
            "Spatial Analysis"
        ],
        ai_ml_keywords=[
            "remotely sensed data",
            "remote sensing",
            "spatial analysis",
            "machine learning",
            "image analysis"
        ],
        webpage="https://frec.vt.edu/people/Faculty.html",
        departments=departments
    )

    print(f"\n✓ Added {len(faculty) - 217} faculty members for Virginia Tech")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

