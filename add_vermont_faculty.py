#!/usr/bin/env python3
"""
Script to add University of Vermont faculty members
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
    print("Adding University of Vermont faculty members...")
    print("="*60)

    university_id = "univ-university-of-vermont"
    department_name = "Rubenstein School of Environment and Natural Resources"
    
    # Ensure the department exists or create a placeholder if necessary
    uvm_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or \
            "rubenstein" in dept_data.get('name', '').lower() or \
            "forestry" in dept_data.get('name', '').lower()):
            uvm_dept_id = dept_id
            break
    
    if not uvm_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        uvm_dept_id = f"dept:{university_id}:rubenstein-school-of-environment-and-natural-resources"
        departments[uvm_dept_id] = {
            "id": uvm_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # Dr. Nicholas Aflitto - CLEAR AI/ML EXPERTISE
    print("\n" + "="*60)
    print("Adding: Dr. Nicholas Aflitto")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Nicholas Aflitto",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor, Forest Ecosystem Health",
        expertise=[
            "Artificial Intelligence",
            "Machine Learning",
            "Deep Learning",
            "Large Language Models",
            "Remote Sensing",
            "Applied Sensory Ecology",
            "Forest Ecosystem Health",
            "Entomology",
            "Semiochemicals"
        ],
        interests=[
            "Artificial Intelligence Applications in Ecology",
            "Machine Learning",
            "Large Language Models (LLMs)",
            "Deep Learning Architectures",
            "Foundation Models",
            "Multi-modal Model Training",
            "Remote Sensing",
            "Applied Sensory Ecology",
            "Vibrational Communication",
            "Chemical Communication",
            "Forest Ecosystem Health"
        ],
        ai_ml_keywords=[
            "artificial intelligence", "machine learning", "large language models", "llms",
            "deep learning", "deep learning architectures", "foundation models",
            "multi-modal models", "remote sensing", "applied sensory ecology",
            "fine-tuned large language models", "sensory-driven behavior prediction"
        ],
        webpage="https://www.uvm.edu/rsenr/profile/nicholas-aflitto",
        email="nicholas.aflitto@uvm.edu",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 210} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

