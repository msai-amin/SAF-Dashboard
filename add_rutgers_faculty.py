#!/usr/bin/env python3
"""
Script to add Rutgers University faculty members
with AI/ML keywords based on web search results.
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
    print("Adding Rutgers University faculty members...")
    print("="*60)

    university_id = "univ-rutgers-university"
    department_name = "Department of Ecology, Evolution, and Natural Resources"
    
    # Ensure the department exists or create a placeholder if necessary
    rutgers_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or \
            "ecology" in dept_data.get('name', '').lower() or \
            "natural resource" in dept_data.get('name', '').lower()):
            rutgers_dept_id = dept_id
            break
    
    if not rutgers_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        rutgers_dept_id = f"dept:{university_id}:ecology-evolution-natural-resources"
        departments[rutgers_dept_id] = {
            "id": rutgers_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Dr. Richard G. Lathrop Jr. - Remote Sensing, GIS, Landscape Ecology
    print("\n" + "="*60)
    print("Adding: Dr. Richard G. Lathrop Jr.")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Richard G. Lathrop Jr.",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Landscape Ecology",
            "Remote Sensing",
            "GIS",
            "Spatial Analysis",
            "Geospatial Analysis"
        ],
        interests=[
            "Landscape Ecology",
            "Remote Sensing",
            "GIS",
            "Spatial Analysis",
            "Geospatial Analysis",
            "Spatial Modeling"
        ],
        ai_ml_keywords=[
            "landscape ecology", "remote sensing", "gis", "spatial analysis",
            "geospatial analysis", "spatial modeling"
        ],
        webpage="https://deenr.rutgers.edu/personnel/faculty/richard-lathrop",
        departments=departments
    )

    # 2. Dr. Marci Meixler - Geostatistical Modeling, Spatial Analysis
    print("\n" + "="*60)
    print("Adding: Dr. Marci Meixler")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Marci Meixler",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Landscape Ecology",
            "Geostatistical Modeling",
            "Spatial Analysis",
            "GIS",
            "Freshwater Ecology",
            "Coastal Ecology"
        ],
        interests=[
            "Landscape Ecology",
            "Geostatistical Modeling",
            "Spatial Analysis",
            "GIS",
            "Statistical Modeling",
            "Computational Modeling",
            "Freshwater Ecology",
            "Coastal Ecology"
        ],
        ai_ml_keywords=[
            "geostatistical modeling", "spatial analysis", "gis",
            "landscape ecology", "statistical modeling", "computational modeling"
        ],
        webpage="https://deenr.rutgers.edu/personnel/faculty/marci-meixler",
        departments=departments
    )

    print(f"\n✓ Added {len(faculty) - 156} faculty members for Rutgers University")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

