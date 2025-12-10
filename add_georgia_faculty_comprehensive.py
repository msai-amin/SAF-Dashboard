#!/usr/bin/env python3
"""
Script to add University of Georgia faculty members
based on provided URLs and web search results.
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
    print("Adding University of Georgia faculty members...")
    print("="*60)

    university_id = "univ-university-of-georgia"
    department_name = "Warnell School of Forestry and Natural Resources"
    
    # Ensure the department exists or create a placeholder if necessary
    uga_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id:
            dept_name_lower = dept_data.get('name', '').lower()
            if 'forestry' in dept_name_lower or 'warnell' in dept_name_lower:
                uga_dept_id = dept_id
                break
    
    if not uga_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        uga_dept_id = f"dept:{university_id}:warnell-school-of-forestry-and-natural-resources"
        departments[uga_dept_id] = {
            "id": uga_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Duncan Elkins - Lecturer, Data Literacy
    print("\n" + "="*60)
    print("Adding: Duncan Elkins")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Duncan Elkins",
        university_id=university_id,
        department_name=department_name,
        title="Lecturer, Data Literacy",
        expertise=[
            "Data Literacy",
            "Geospatial Information Science (GIS)",
            "Fisheries and Aquatic Sciences"
        ],
        interests=[
            "Data Literacy",
            "Geospatial Information Science (GIS)",
            "Fisheries and Aquatic Sciences"
        ],
        ai_ml_keywords=[
            "data literacy", "gis", "geospatial information science",
            "spatial analysis", "data science"
        ],
        webpage="https://warnell.uga.edu/directory/people/duncan-elkins",
        email="delkins@uga.edu",
        departments=departments
    )

    # 2. James Johnson - Continuing Education Program Director
    print("\n" + "="*60)
    print("Adding: James Johnson")
    print("="*60)
    add_faculty_member(
        faculty,
        name="James Johnson",
        university_id=university_id,
        department_name=department_name,
        title="Continuing Education Program Director",
        expertise=[
            "Spatial Information Technology",
            "Geographic Information Systems",
            "Wildlife Ecology and Management"
        ],
        interests=[
            "Spatial Information Technology",
            "Geographic Information Systems",
            "Wildlife Ecology and Management"
        ],
        ai_ml_keywords=[
            "spatial information technology", "gis", "geographic information systems",
            "spatial analysis", "geospatial analysis"
        ],
        webpage="https://warnell.uga.edu/directory/people/james-johnson",
        email="jtj59884@uga.edu",
        departments=departments
    )

    # 3. Stephen Kinane - Assistant Professor (with AI Institute affiliation!)
    print("\n" + "="*60)
    print("Adding: Stephen Kinane")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Stephen Kinane",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Forest Management",
            "Biometrics",
            "Silviculture",
            "Remote Sensing",
            "Precision Silviculture"
        ],
        interests=[
            "Forest Management",
            "Biometrics",
            "Silviculture",
            "Remote Sensing",
            "Precision Silviculture"
        ],
        ai_ml_keywords=[
            "remote sensing", "biometrics", "forest management",
            "precision silviculture", "statistical modeling",
            "forest modeling", "computational modeling"
        ],
        webpage="https://warnell.uga.edu/directory/people/stephen-kinane",
        email="smkinane@uga.edu",
        departments=departments
    )

    # 4. Michel T. Kohl - Assistant Professor
    print("\n" + "="*60)
    print("Adding: Michel T. Kohl")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Michel T. Kohl",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Wildlife Ecology",
            "Spatial Ecology",
            "Quantitative Ecology"
        ],
        interests=[
            "Wildlife Ecology",
            "Spatial Ecology",
            "Quantitative Ecology",
            "Statistical Modeling"
        ],
        ai_ml_keywords=[
            "spatial ecology", "quantitative ecology", "statistical modeling",
            "wildlife ecology", "spatial analysis", "computational modeling"
        ],
        webpage="https://warnell.uga.edu/directory/people/michel-t-kohl",
        departments=departments
    )

    # 5. Tao Liu - Already exists, but let's make sure it's updated
    print("\n" + "="*60)
    print("Checking/Updating: Tao Liu")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Tao Liu",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor of Smart Forestry",
        expertise=[
            "Smart Forestry",
            "Geospatial Computation",
            "Remote Sensing",
            "Machine Learning"
        ],
        interests=[
            "Smart Forestry",
            "Geospatial Computation",
            "Remote Sensing",
            "Machine Learning"
        ],
        ai_ml_keywords=[
            "smart forestry", "geospatial computation", "machine learning",
            "remote sensing", "gis", "spatial analysis"
        ],
        webpage="https://warnell.uga.edu/directory/people/tao-liu",
        departments=departments
    )

    # 6. Roger C. Lowe - Lecturer
    print("\n" + "="*60)
    print("Adding: Roger C. Lowe")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Roger C. Lowe",
        university_id=university_id,
        department_name=department_name,
        title="Lecturer",
        expertise=[
            "Spatial Information Technology",
            "Geographic Information Systems"
        ],
        interests=[
            "Spatial Information Technology",
            "Geographic Information Systems"
        ],
        ai_ml_keywords=[
            "spatial information technology", "gis", "geographic information systems",
            "spatial analysis", "geospatial analysis"
        ],
        webpage="https://warnell.uga.edu/directory/people/roger-c-lowe",
        departments=departments
    )

    # 7. Holly Munro - Lecturer
    print("\n" + "="*60)
    print("Adding: Holly Munro")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Holly Munro",
        university_id=university_id,
        department_name=department_name,
        title="Lecturer",
        expertise=[
            "Geospatial Information Science",
            "GIS"
        ],
        interests=[
            "Geospatial Information Science",
            "GIS"
        ],
        ai_ml_keywords=[
            "geospatial information science", "gis", "spatial analysis"
        ],
        webpage="https://warnell.uga.edu/directory/people/holly-munro",
        departments=departments
    )

    # 8. Dr. Nate Nibbelink - Associate Professor (Spatial Analysis Lab)
    print("\n" + "="*60)
    print("Adding: Dr. Nate Nibbelink")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Nate Nibbelink",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Spatial Analysis",
            "Geographic Information Systems",
            "Spatial Information Technology",
            "Geospatial Information Science (GIS)"
        ],
        interests=[
            "Spatial Analysis",
            "Geographic Information Systems",
            "Spatial Information Technology",
            "Geospatial Information Science (GIS)"
        ],
        ai_ml_keywords=[
            "spatial analysis", "gis", "geographic information systems",
            "spatial information technology", "geospatial information science",
            "spatial modeling", "geospatial analysis"
        ],
        webpage="https://warnell.uga.edu/directory/people/dr-nate-nibbelink",
        departments=departments
    )

    # 9. Dr. Sheng-I Yang - Assistant Professor
    print("\n" + "="*60)
    print("Adding: Dr. Sheng-I Yang")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Sheng-I Yang",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Spatial Information Technology",
            "Geographic Information Systems",
            "Geospatial Information Science (GIS)"
        ],
        interests=[
            "Spatial Information Technology",
            "Geographic Information Systems",
            "Geospatial Information Science (GIS)"
        ],
        ai_ml_keywords=[
            "spatial information technology", "gis", "geographic information systems",
            "geospatial information science", "spatial analysis", "geospatial analysis"
        ],
        webpage="https://warnell.uga.edu/directory/people/dr-sheng-i-yang",
        departments=departments
    )

    # 10. Dr. Dehai Zhao - Professor (extensive modeling work)
    print("\n" + "="*60)
    print("Adding: Dr. Dehai Zhao")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Dehai Zhao",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Forest Biometrics",
            "Forest Modeling",
            "Statistical Modeling",
            "Forest Inventory",
            "Growth and Yield Modeling"
        ],
        interests=[
            "Forest Biometrics",
            "Forest Modeling",
            "Statistical Modeling",
            "Forest Inventory",
            "Growth and Yield Modeling",
            "Site Productivity Assessment"
        ],
        ai_ml_keywords=[
            "forest biometrics", "forest modeling", "statistical modeling",
            "forest inventory", "growth and yield modeling", "site productivity assessment",
            "computational modeling", "predictive modeling", "quantitative forest science"
        ],
        webpage="https://warnell.uga.edu/directory/people/dr-dehai-zhao",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 168} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

