#!/usr/bin/env python3
"""
Script to add Yale University faculty members
based on web search results.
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
    print("Adding Yale University faculty members...")
    print("="*60)

    university_id = "univ-yale-university"
    department_name = "Yale School of the Environment"
    
    # Ensure the department exists or create a placeholder if necessary
    yale_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           ("environment" in dept_data.get('name', '').lower() or \
            "forest" in dept_data.get('name', '').lower()):
            yale_dept_id = dept_id
            break
    
    if not yale_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        yale_dept_id = f"dept:{university_id}:yale-school-of-the-environment"
        departments[yale_dept_id] = {
            "id": yale_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Dr. Jennifer R. Marlon - Director of Data Science
    print("\n" + "="*60)
    print("Adding: Jennifer R. Marlon")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Jennifer R. Marlon",
        university_id=university_id,
        department_name=department_name,
        title="Senior Research Scientist, Lecturer, and Director of Data Science; Executive Director, Yale Center for Geospatial Solutions",
        expertise=[
            "Data Science",
            "Climate Science",
            "Climate Change Communication",
            "Forest Fire Research",
            "Geospatial Solutions",
            "Environmental Data Visualization"
        ],
        interests=[
            "Climate Science and Policy",
            "Climate Change Communication",
            "Extreme Weather and Climate Change",
            "Forestry",
            "Forest Fire",
            "Global Fire Simulations",
            "Environmental Data Visualization"
        ],
        ai_ml_keywords=[
            "data science", "geospatial solutions", "environmental data visualization",
            "climate modeling", "fire modeling", "big data", "spatial analysis",
            "geospatial technology", "remote sensing", "satellite data"
        ],
        webpage="https://environment.yale.edu/directory/faculty/jennifer-marlon",
        email="jennifer.marlon@yale.edu",
        departments=departments
    )

    # 2. Dr. Arianna Salazar-Miranda - Assistant Professor of Urban Planning and Data Science
    print("\n" + "="*60)
    print("Adding: Arianna Salazar-Miranda")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Arianna Salazar-Miranda",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor of Urban Planning and Data Science",
        expertise=[
            "Urban Planning",
            "Data Science",
            "Artificial Intelligence",
            "Machine Learning",
            "Computer Vision",
            "Urban Data Science"
        ],
        interests=[
            "Sustainability",
            "Sustainable Design",
            "Sustainable Development",
            "Urban",
            "Urban Parks and Green Space",
            "Urban Heat",
            "Urban Land Use",
            "Urbanization",
            "AI-based Analysis",
            "Computer Vision Applications"
        ],
        ai_ml_keywords=[
            "artificial intelligence", "ai", "machine learning", "data science",
            "computer vision", "urban data science", "ai-based analysis",
            "spatial analysis", "smart cities"
        ],
        webpage="https://environment.yale.edu/directory/faculty/arianna-salazar-miranda",
        email="arianna.salazarmiranda@yale.edu",
        departments=departments
    )

    # 3. Dr. Karen C. Seto - Professor of Geography and Urbanization Science
    print("\n" + "="*60)
    print("Adding: Karen C. Seto")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Karen C. Seto",
        university_id=university_id,
        department_name=department_name,
        title="Frederick C. Hixon Professor of Geography and Urbanization Science; Director of the Hixon Center for Urban Sustainability; Co-Director of the Yale Center for Geospatial Solutions",
        expertise=[
            "Geography",
            "Urbanization Science",
            "Geospatial Solutions",
            "Remote Sensing",
            "Satellite Imagery",
            "Urban Ecology",
            "Urban Land Use"
        ],
        interests=[
            "Sustainability",
            "Sustainable Design",
            "Sustainable Development",
            "Urban",
            "Sustainable and Green Design",
            "Urban Ecology",
            "Urban Parks and Green Space",
            "Urban Heat",
            "Urban Land Use",
            "Urbanization"
        ],
        ai_ml_keywords=[
            "geospatial solutions", "remote sensing", "satellite imagery",
            "spatial analysis", "geospatial technology", "urban land use analysis",
            "geographic information systems", "gis"
        ],
        webpage="https://environment.yale.edu/directory/faculty/karen-seto",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 229} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

