#!/usr/bin/env python3
"""
Script to add University of Montana faculty members
based on web search results for W.A. Franke College of Forestry and Conservation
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
    print("Adding University of Montana faculty members...")
    print("="*60)

    university_id = "univ-university-of-montana"
    department_name = "W.A. Franke College of Forestry and Conservation"
    
    # Ensure the department exists
    montana_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           ('forestry' in dept_data.get('name', '').lower() or 'conservation' in dept_data.get('name', '').lower()):
            montana_dept_id = dept_id
            break
    
    if not montana_dept_id:
        montana_dept_id = f"dept:{university_id}:wa-franke-college-of-forestry-and-conservation"
        departments[montana_dept_id] = {
            "id": montana_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. David Affleck - Professor of Biometrics
    # Director of the Inland Northwest Growth & Yield Cooperative
    # Statistical modeling and data analysis in forestry
    print("\n" + "="*60)
    print("Adding: David Affleck")
    print("="*60)
    add_faculty_member(
        faculty,
        name="David Affleck",
        university_id=university_id,
        department_name=department_name,
        title="Professor of Biometrics, Director of the Inland Northwest Growth & Yield Cooperative",
        expertise=[
            "Biometrics",
            "Statistical Modeling",
            "Data Analysis",
            "Forestry",
            "Growth and Yield Modeling"
        ],
        interests=[
            "Biometrics",
            "Statistical Modeling",
            "Data Analysis",
            "Forestry",
            "Growth and Yield Modeling",
            "Quantitative Methods"
        ],
        ai_ml_keywords=[
            "biometrics", "statistical modeling", "data analysis",
            "growth and yield modeling", "quantitative methods",
            "predictive modeling", "computational modeling",
            "forest modeling", "statistical analysis"
        ],
        webpage="https://www.umt.edu/environment/undergrad/forestry/faculty.php",
        departments=departments
    )

    # 2. Solomon Dobrowski - Professor of Forest Landscape Ecology
    # Director of the Forestry Program
    # Spatial analysis and modeling of forest landscapes
    print("\n" + "="*60)
    print("Adding: Solomon Dobrowski")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Solomon Dobrowski",
        university_id=university_id,
        department_name=department_name,
        title="Professor of Forest Landscape Ecology, Director of the Forestry Program",
        expertise=[
            "Forest Landscape Ecology",
            "Spatial Analysis",
            "Landscape Modeling",
            "Forestry",
            "Ecosystem Modeling"
        ],
        interests=[
            "Forest Landscape Ecology",
            "Spatial Analysis",
            "Landscape Modeling",
            "Forestry",
            "Ecosystem Modeling",
            "Spatial Modeling"
        ],
        ai_ml_keywords=[
            "forest landscape ecology", "spatial analysis", "landscape modeling",
            "ecosystem modeling", "spatial modeling", "gis",
            "geographic information systems", "geospatial analysis",
            "landscape ecology", "spatial statistics"
        ],
        webpage="https://www.umt.edu/environment/undergrad/forestry/faculty.php",
        departments=departments
    )

    # 3. Lloyd Paul Queen - Professor of Remote Sensing
    # Director of the National Center for Landscape Fire Analysis
    # Remote sensing, data processing and analysis
    print("\n" + "="*60)
    print("Adding: Lloyd Paul Queen")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Lloyd Paul Queen",
        university_id=university_id,
        department_name=department_name,
        title="Professor of Remote Sensing, Director of the National Center for Landscape Fire Analysis",
        expertise=[
            "Remote Sensing",
            "Data Processing",
            "Data Analysis",
            "Fire Analysis",
            "Landscape Fire Analysis"
        ],
        interests=[
            "Remote Sensing",
            "Data Processing",
            "Data Analysis",
            "Fire Analysis",
            "Landscape Fire Analysis",
            "Spatial Analysis"
        ],
        ai_ml_keywords=[
            "remote sensing", "data processing", "data analysis",
            "fire analysis", "landscape fire analysis", "spatial analysis",
            "gis", "geographic information systems", "geospatial analysis",
            "satellite imagery", "image processing"
        ],
        webpage="https://www.umt.edu/environment/undergrad/forestry/faculty.php",
        departments=departments
    )

    # 4. Carl Seielstad - Professor of Fire Science
    # Assistant Director of the National Center for Landscape Fire Analysis
    # Fire science, predictive modeling and data analysis
    print("\n" + "="*60)
    print("Adding: Carl Seielstad")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Carl Seielstad",
        university_id=university_id,
        department_name=department_name,
        title="Professor of Fire Science, Assistant Director of the National Center for Landscape Fire Analysis",
        expertise=[
            "Fire Science",
            "Predictive Modeling",
            "Data Analysis",
            "Fire Analysis",
            "Landscape Fire Analysis"
        ],
        interests=[
            "Fire Science",
            "Predictive Modeling",
            "Data Analysis",
            "Fire Analysis",
            "Landscape Fire Analysis",
            "Fire Behavior Modeling"
        ],
        ai_ml_keywords=[
            "fire science", "predictive modeling", "data analysis",
            "fire analysis", "landscape fire analysis", "fire behavior modeling",
            "computational modeling", "statistical modeling",
            "machine learning", "data science"
        ],
        webpage="https://www.umt.edu/environment/undergrad/forestry/faculty.php",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 197} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

