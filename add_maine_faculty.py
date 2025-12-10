#!/usr/bin/env python3
"""
Script to add University of Maine faculty members
based on faculty directory at https://forest.umaine.edu/people/department/faculty-staff/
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
    print("Adding University of Maine faculty members...")
    print("="*60)

    university_id = "univ-university-of-maine"
    department_name = "School of Forest Resources"
    
    # Ensure the department exists
    maine_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           'forest' in dept_data.get('name', '').lower():
            maine_dept_id = dept_id
            break
    
    if not maine_dept_id:
        maine_dept_id = f"dept:{university_id}:school-of-forest-resources"
        departments[maine_dept_id] = {
            "id": maine_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Daniel Hayes - Associate Professor of Geospatial Analysis & Remote Sensing
    # Director, Barbara Wheatland Geospatial Analysis Laboratory
    print("\n" + "="*60)
    print("Adding: Daniel Hayes")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Daniel Hayes",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor of Geospatial Analysis & Remote Sensing; Director, Barbara Wheatland Geospatial Analysis Laboratory",
        expertise=[
            "Geospatial Analysis",
            "Remote Sensing",
            "Ecosystem Science",
            "Spatial Analysis",
            "GIS"
        ],
        interests=[
            "Geospatial Analysis",
            "Remote Sensing",
            "Ecosystem Science",
            "Spatial Analysis",
            "GIS",
            "Machine Learning Applications in Remote Sensing"
        ],
        ai_ml_keywords=[
            "geospatial analysis", "remote sensing", "spatial analysis",
            "gis", "geographic information systems", "ecosystem science",
            "machine learning", "image analysis", "satellite imagery",
            "geospatial modeling", "spatial modeling"
        ],
        webpage="https://forest.umaine.edu/faculty-staff/daniel-hayes/",
        departments=departments
    )

    # 2. Anthony Guay - Remote Sensing Technical Specialist
    print("\n" + "="*60)
    print("Adding: Anthony Guay")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Anthony Guay",
        university_id=university_id,
        department_name=department_name,
        title="Remote Sensing Technical Specialist",
        expertise=[
            "Remote Sensing",
            "Technical Applications",
            "Image Processing",
            "Spatial Analysis"
        ],
        interests=[
            "Remote Sensing",
            "Technical Applications",
            "Image Processing",
            "Spatial Analysis",
            "GIS Applications"
        ],
        ai_ml_keywords=[
            "remote sensing", "image processing", "spatial analysis",
            "gis", "geographic information systems", "satellite imagery",
            "geospatial analysis", "technical applications"
        ],
        webpage="https://forest.umaine.edu/faculty-staff/anthony-guay/",
        departments=departments
    )

    # 3. Adam Daigneault - Director and Associate Professor of Forest Policy and Economics
    # Economics and policy often involve quantitative methods and modeling
    print("\n" + "="*60)
    print("Adding: Adam Daigneault")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Adam Daigneault",
        university_id=university_id,
        department_name=department_name,
        title="Director and Associate Professor of Forest Policy and Economics",
        expertise=[
            "Forest Policy",
            "Forest Economics",
            "Economic Modeling",
            "Policy Analysis",
            "Resource Economics"
        ],
        interests=[
            "Forest Policy",
            "Forest Economics",
            "Economic Modeling",
            "Policy Analysis",
            "Resource Economics",
            "Data Analysis",
            "Statistical Modeling"
        ],
        ai_ml_keywords=[
            "forest economics", "forest policy", "economic modeling",
            "policy analysis", "resource economics", "data analysis",
            "statistical modeling", "computational modeling", "predictive modeling"
        ],
        webpage="https://forest.umaine.edu/faculty-staff/adam-daigneault/",
        departments=departments
    )

    # 4. Rose Abramoff - Assistant Professor of Forest Science
    # Forest science may involve modeling and data analysis
    print("\n" + "="*60)
    print("Adding: Rose Abramoff")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Rose Abramoff",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor of Forest Science",
        expertise=[
            "Forest Science",
            "Ecosystem Science",
            "Forest Ecology",
            "Climate Science"
        ],
        interests=[
            "Forest Science",
            "Ecosystem Science",
            "Forest Ecology",
            "Climate Science",
            "Data Analysis",
            "Modeling"
        ],
        ai_ml_keywords=[
            "forest science", "ecosystem science", "forest ecology",
            "climate science", "data analysis", "modeling",
            "computational modeling", "ecosystem modeling"
        ],
        webpage="https://forest.umaine.edu/people/rose-abramoff/",
        departments=departments
    )

    # 5. Aaron Weiskittel - Professor of Forest Biometrics and Modeling
    # Irving Chair of Forest Ecosystem Management
    # Director, Center for Advanced Forestry Systems
    print("\n" + "="*60)
    print("Adding: Aaron Weiskittel")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Aaron Weiskittel",
        university_id=university_id,
        department_name=department_name,
        title="Professor of Forest Biometrics and Modeling; Irving Chair of Forest Ecosystem Management; Director, Center for Advanced Forestry Systems",
        expertise=[
            "Forest Biometrics",
            "Forest Modeling",
            "Growth and Yield Modeling",
            "Statistical Modeling",
            "Quantitative Ecology",
            "Climate Modeling"
        ],
        interests=[
            "Growth and Yield Modeling",
            "Stem Taper/Volume Equations",
            "Climate Influence on Forest Growth",
            "Forest Ecosystem Management",
            "Statistical Analysis",
            "Predictive Modeling"
        ],
        ai_ml_keywords=[
            "forest biometrics", "forest modeling", "growth and yield modeling",
            "statistical modeling", "quantitative ecology", "climate modeling",
            "predictive modeling", "data analysis", "computational modeling",
            "stem taper equations", "volume equations", "forest ecosystem modeling"
        ],
        webpage="https://forest.umaine.edu/faculty-staff/aaron-weiskittel/",
        departments=departments
    )

    # 6. Shawn Fraver - Associate Professor, Forest Ecology
    # Studies forest dynamics, carbon and climate dynamics, and disturbance ecology
    print("\n" + "="*60)
    print("Adding: Shawn Fraver")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Shawn Fraver",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor, Forest Ecology",
        expertise=[
            "Forest Ecology",
            "Forest Dynamics",
            "Carbon Dynamics",
            "Climate Dynamics",
            "Disturbance Ecology",
            "Ecosystem Modeling"
        ],
        interests=[
            "Forest Dynamics",
            "Carbon and Climate Dynamics",
            "Disturbance Ecology",
            "Ecosystem Modeling",
            "Data Analysis"
        ],
        ai_ml_keywords=[
            "forest ecology", "forest dynamics", "carbon dynamics",
            "climate dynamics", "disturbance ecology", "ecosystem modeling",
            "data analysis", "ecological modeling", "forest ecosystem analysis"
        ],
        webpage="https://forest.umaine.edu/faculty-staff/shawn-fraver/",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 185} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

