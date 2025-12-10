#!/usr/bin/env python3
"""
Script to add Pennsylvania State University faculty members
based on web search results and faculty profiles.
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
        with open(univ_file, 'r', encoding='utf-8') as f:
            next(f) # Skip header
            for line in f:
                parts = line.strip().split(',')
                if len(parts) > 1:
                    univ_id = parts[0]
                    universities[univ_id] = {"id": univ_id, "name": parts[1]}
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
    print("Adding Pennsylvania State University faculty members...")
    print("="*60)

    university_id = "univ-pennsylvania-state-university"
    department_name = "Department of Ecosystem Science and Management"
    
    # Ensure the department exists or create a placeholder if necessary
    psu_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or \
            "ecosystem" in dept_data.get('name', '').lower()):
            psu_dept_id = dept_id
            break
    
    if not psu_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        psu_dept_id = f"dept:{university_id}:ecosystem-science-management"
        departments[psu_dept_id] = {
            "id": psu_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Dr. Frances E. Buderman - Quantitative Wildlife Ecology
    print("\n" + "="*60)
    print("Adding: Dr. Frances E. Buderman")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Frances E. Buderman",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor of Quantitative Wildlife Ecology",
        expertise=[
            "Quantitative Wildlife Ecology",
            "Statistical Modeling",
            "Wildlife Ecology",
            "Data Analysis",
            "Computational Modeling"
        ],
        interests=[
            "Quantitative Wildlife Ecology",
            "Statistical Modeling",
            "Wildlife Ecology",
            "Data Analysis",
            "Computational Modeling",
            "Predictive Modeling"
        ],
        ai_ml_keywords=[
            "quantitative ecology", "statistical modeling", "wildlife ecology",
            "data analysis", "computational modeling", "predictive modeling",
            "machine learning", "statistical learning"
        ],
        email="fbuderman@psu.edu",
        webpage="https://ecosystems.psu.edu/directory/faculty",
        departments=departments
    )

    # 2. Dr. Laura P. Leites - Quantitative Forest Ecology
    print("\n" + "="*60)
    print("Adding: Dr. Laura P. Leites")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Laura P. Leites",
        university_id=university_id,
        department_name=department_name,
        title="Research Professor of Quantitative Forest Ecology; Assistant Dean for Access and Equity",
        expertise=[
            "Quantitative Forest Ecology",
            "Statistical Modeling",
            "Forest Ecology",
            "Data Analysis",
            "Computational Modeling"
        ],
        interests=[
            "Quantitative Forest Ecology",
            "Statistical Modeling",
            "Forest Ecology",
            "Data Analysis",
            "Computational Modeling",
            "Predictive Modeling",
            "Forest Modeling"
        ],
        ai_ml_keywords=[
            "quantitative forest ecology", "statistical modeling", "forest ecology",
            "data analysis", "computational modeling", "predictive modeling",
            "forest modeling", "machine learning", "statistical learning"
        ],
        email="lpl3@psu.edu",
        webpage="https://ecosystems.psu.edu/directory/faculty",
        departments=departments
    )

    print(f"\n✓ Added {len(faculty) - 156} faculty members for Pennsylvania State University")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

