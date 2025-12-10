#!/usr/bin/env python3
"""
Script to add University of Washington faculty members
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
    print("Adding University of Washington faculty members...")
    print("="*60)

    university_id = "univ-university-of-washington"
    department_name = "School of Environmental and Forest Sciences"
    
    # Ensure the department exists or create a placeholder if necessary
    uw_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           department_name.lower() in dept_data.get('name', '').lower():
            uw_dept_id = dept_id
            break
    
    if not uw_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        uw_dept_id = f"dept:{university_id}:school-of-environmental-and-forest-sciences"
        departments[uw_dept_id] = {
            "id": uw_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # Ernesto Alvarado - CLEAR AI/ML EXPERTISE
    print("\n" + "="*60)
    print("Adding: Ernesto Alvarado")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Ernesto Alvarado",
        university_id=university_id,
        department_name=department_name,
        title="Research Associate Professor",
        expertise=[
            "Wildland Fire Science",
            "Fire Ecology and Management",
            "Combustion and Fire Behavior",
            "Carbon Emissions",
            "Fire and Climate Change",
            "Quantitative Modeling",
            "International Forestry",
            "Traditional Ecological Knowledge"
        ],
        interests=[
            "Machine Learning in Fire Science",
            "Quantitative Modeling",
            "Spatial Analysis",
            "Statistical Modeling",
            "Fire Modeling",
            "Multi-Model Forecasting"
        ],
        ai_ml_keywords=[
            "machine learning", "quantitative modeling", "spatial analysis",
            "statistical modeling", "fire modeling", "multi-model forecasting",
            "wildfire smoke simulation", "high-resolution simulation"
        ],
        webpage="https://sefs.uw.edu/research/faculty-profile/ernesto-alvarado/",
        email="alvarado@uw.edu",
        departments=departments
    )

    print(f"\n✓ Added {len(faculty) - 211} faculty members for University of Washington")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

