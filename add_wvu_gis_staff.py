#!/usr/bin/env python3
"""
Script to add West Virginia University GIS Technical Center staff members
based on https://wvgis.wvu.edu/about/about-staff.php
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
    print("Adding West Virginia University GIS Technical Center staff...")
    print("="*60)

    university_id = "univ-west-virginia-university"
    department_name = "Department of Geology & Geography"  # WV GIS Technical Center is in this department
    
    # Ensure the department exists or create a placeholder if necessary
    wvu_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           ("geology" in dept_data.get('name', '').lower() or \
            "geography" in dept_data.get('name', '').lower() or \
            "gis" in dept_data.get('name', '').lower()):
            wvu_dept_id = dept_id
            break
    
    if not wvu_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        wvu_dept_id = f"dept:{university_id}:geology-geography"
        departments[wvu_dept_id] = {
            "id": wvu_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Aaron Maxwell, Ph.D. - Co-Director
    print("\n" + "="*60)
    print("Adding: Aaron Maxwell")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Aaron Maxwell",
        university_id=university_id,
        department_name=department_name,
        title="Co-Director, WV GIS Technical Center",
        expertise=["GIS", "Geographic Information Systems", "Spatial Analysis", "Geospatial Technology"],
        interests=["GIS", "Spatial Analysis", "Geospatial Technology", "Remote Sensing Applications"],
        ai_ml_keywords=["gis", "geographic information systems", "spatial analysis", "geospatial technology", "remote sensing", "spatial data analysis"],
        webpage="https://wvgis.wvu.edu/about/about-staff.php",
        email="aaron.maxwell@mail.wvu.edu",
        departments=departments
    )

    # 2. Kurt Donaldson, GISP - Senior Project Manager
    print("\n" + "="*60)
    print("Adding: Kurt Donaldson")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Kurt Donaldson",
        university_id=university_id,
        department_name=department_name,
        title="Senior Project Manager, WV GIS Technical Center",
        expertise=["GIS", "Geographic Information Systems", "Spatial Analysis", "Project Management"],
        interests=["GIS", "Spatial Analysis", "Geospatial Technology", "GIS Project Management"],
        ai_ml_keywords=["gis", "geographic information systems", "spatial analysis", "geospatial technology", "gis project management"],
        webpage="https://wvgis.wvu.edu/about/about-staff.php",
        email="kurt.donaldson@mail.wvu.edu",
        departments=departments
    )

    # 3. Behrang Bidadian - Research Associate and GIS Analyst
    print("\n" + "="*60)
    print("Adding: Behrang Bidadian")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Behrang Bidadian",
        university_id=university_id,
        department_name=department_name,
        title="Research Associate and GIS Analyst, WV GIS Technical Center",
        expertise=["GIS", "Geographic Information Systems", "Spatial Analysis", "Geospatial Analysis"],
        interests=["GIS", "Spatial Analysis", "Geospatial Analysis", "Remote Sensing"],
        ai_ml_keywords=["gis", "geographic information systems", "spatial analysis", "geospatial analysis", "remote sensing", "spatial data analysis"],
        webpage="https://wvgis.wvu.edu/about/about-staff.php",
        email="behrang.bidadian@mail.wvu.edu",
        departments=departments
    )

    # 4. Shannon Maynard - Geographic Information Specialist
    print("\n" + "="*60)
    print("Adding: Shannon Maynard")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Shannon Maynard",
        university_id=university_id,
        department_name=department_name,
        title="Geographic Information Specialist, WV GIS Technical Center",
        expertise=["GIS", "Geographic Information Systems", "Spatial Analysis"],
        interests=["GIS", "Spatial Analysis", "Geospatial Technology"],
        ai_ml_keywords=["gis", "geographic information systems", "spatial analysis", "geospatial technology"],
        webpage="https://wvgis.wvu.edu/about/about-staff.php",
        email="SMMAYNARD@mail.wvu.edu",
        departments=departments
    )

    # 5. Yalin Yang - GIS Programmer
    print("\n" + "="*60)
    print("Adding: Yalin Yang")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Yalin Yang",
        university_id=university_id,
        department_name=department_name,
        title="GIS Programmer, WV GIS Technical Center",
        expertise=["GIS Programming", "Geographic Information Systems", "Spatial Analysis", "Geospatial Software Development"],
        interests=["GIS Programming", "Spatial Analysis", "Geospatial Software Development", "GIS Automation"],
        ai_ml_keywords=["gis", "geographic information systems", "spatial analysis", "gis programming", "geospatial software development", "gis automation"],
        webpage="https://wvgis.wvu.edu/about/about-staff.php",
        email="yalin.yang@mail.wvu.edu",
        departments=departments
    )

    # 6. Yibing Han - GIS Programmer
    print("\n" + "="*60)
    print("Adding: Yibing Han")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Yibing Han",
        university_id=university_id,
        department_name=department_name,
        title="GIS Programmer, WV GIS Technical Center",
        expertise=["GIS Programming", "Geographic Information Systems", "Spatial Analysis", "Geospatial Software Development"],
        interests=["GIS Programming", "Spatial Analysis", "Geospatial Software Development", "GIS Automation"],
        ai_ml_keywords=["gis", "geographic information systems", "spatial analysis", "gis programming", "geospatial software development", "gis automation"],
        webpage="https://wvgis.wvu.edu/about/about-staff.php",
        email="yibing.han@mail.wvu.edu",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 223} faculty members")  # Assuming 223 was initial count
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

