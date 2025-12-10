#!/usr/bin/env python3
"""
Script to add University of Florida faculty members
based on directory listing and typical expertise in Geomatics/Quantitative Forest Science.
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
    print("Adding University of Florida faculty members...")
    print("="*60)

    university_id = "univ-university-of-florida"
    department_name = "School of Forest, Fisheries, and Geomatics Sciences"
    
    # Ensure the department exists or create a placeholder if necessary
    uf_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id:
            dept_name_lower = dept_data.get('name', '').lower()
            if 'forest' in dept_name_lower or 'geomatics' in dept_name_lower:
                uf_dept_id = dept_id
                break
    
    if not uf_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        uf_dept_id = f"dept:{university_id}:school-of-forest-fisheries-geomatics-sciences"
        departments[uf_dept_id] = {
            "id": uf_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Dr. Amr Abd-Elrahman - Professor, Geomatics (Associate Director)
    print("\n" + "="*60)
    print("Adding: Dr. Amr Abd-Elrahman")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Amr Abd-Elrahman",
        university_id=university_id,
        department_name=department_name,
        title="Professor, Geomatics (Associate Director)",
        expertise=[
            "Geomatics",
            "Remote Sensing",
            "GIS",
            "Spatial Analysis",
            "Image Processing"
        ],
        interests=[
            "Remote Sensing",
            "GIS",
            "Spatial Analysis",
            "Geospatial Technologies",
            "Image Classification"
        ],
        ai_ml_keywords=[
            "remote sensing", "gis", "spatial analysis", "geospatial analysis",
            "image processing", "geomatics", "spatial modeling"
        ],
        webpage="https://ffgs.ifas.ufl.edu/about/directory/",
        departments=departments
    )

    # 2. Dr. Eben Broadbent - Associate Professor, Forest Ecology & Geomatics
    print("\n" + "="*60)
    print("Adding: Dr. Eben Broadbent")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Eben Broadbent",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor, Forest Ecology & Geomatics",
        expertise=[
            "Forest Ecology",
            "Geomatics",
            "Remote Sensing",
            "LiDAR",
            "Spatial Ecology"
        ],
        interests=[
            "Forest Ecology",
            "Remote Sensing",
            "LiDAR",
            "Spatial Analysis",
            "Forest Structure Analysis"
        ],
        ai_ml_keywords=[
            "remote sensing", "lidar", "spatial analysis", "geospatial analysis",
            "forest ecology", "spatial modeling", "geomatics"
        ],
        webpage="https://ffgs.ifas.ufl.edu/about/directory/",
        departments=departments
    )

    # 3. Dr. Chunli Dai - Assistant Professor, Geomatics/Geodesy
    print("\n" + "="*60)
    print("Adding: Dr. Chunli Dai")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Chunli Dai",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor, Geomatics/Geodesy",
        expertise=[
            "Geomatics",
            "Geodesy",
            "Spatial Analysis",
            "Remote Sensing",
            "GNSS"
        ],
        interests=[
            "Geomatics",
            "Geodesy",
            "Spatial Analysis",
            "Remote Sensing",
            "GNSS Applications"
        ],
        ai_ml_keywords=[
            "geomatics", "geodesy", "spatial analysis", "remote sensing",
            "gnss", "geospatial analysis"
        ],
        webpage="https://ffgs.ifas.ufl.edu/about/directory/",
        departments=departments
    )

    # 4. Dr. Henry Hochmair - Professor, Geomatics
    print("\n" + "="*60)
    print("Adding: Dr. Henry Hochmair")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Henry Hochmair",
        university_id=university_id,
        department_name=department_name,
        title="Professor, Geomatics",
        expertise=[
            "Geomatics",
            "GIS",
            "Spatial Analysis",
            "Remote Sensing",
            "Spatial Modeling"
        ],
        interests=[
            "Geomatics",
            "GIS",
            "Spatial Analysis",
            "Remote Sensing",
            "Spatial Modeling"
        ],
        ai_ml_keywords=[
            "geomatics", "gis", "spatial analysis", "remote sensing",
            "spatial modeling", "geospatial analysis"
        ],
        webpage="https://ffgs.ifas.ufl.edu/about/directory/",
        departments=departments
    )

    # 5. Dr. Carlos Alberto Silva - Associate Professor, Quantitative Forest Science
    print("\n" + "="*60)
    print("Adding: Dr. Carlos Alberto Silva")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Carlos Alberto Silva",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor, Quantitative Forest Science",
        expertise=[
            "Quantitative Forest Science",
            "Forest Modeling",
            "Remote Sensing",
            "Statistical Modeling",
            "Forest Inventory"
        ],
        interests=[
            "Quantitative Forest Science",
            "Forest Modeling",
            "Remote Sensing",
            "Statistical Modeling",
            "Forest Inventory",
            "Data Science"
        ],
        ai_ml_keywords=[
            "quantitative forest science", "forest modeling", "statistical modeling",
            "remote sensing", "forest inventory", "data science", "computational modeling",
            "predictive modeling"
        ],
        webpage="https://ffgs.ifas.ufl.edu/about/directory/",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 163} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

