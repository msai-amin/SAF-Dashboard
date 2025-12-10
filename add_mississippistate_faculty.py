#!/usr/bin/env python3
"""
Script to add Mississippi State University faculty members
based on faculty profile pages from FWRC.
"""

import json
import sys
from pathlib import Path

# Add parent directory to path to import from update_faculty_from_web
sys.path.insert(0, str(Path(__file__).parent))
from update_faculty_from_web import (
    load_existing_faculty,
    load_departments,
    add_faculty_member,
    save_faculty
)

def main():
    print("Loading existing data...")
    faculty = load_existing_faculty()
    departments = load_departments()
    
    university_id = "univ-mississippi-state-university"
    department_name = "College of Forest Resources"
    
    print(f"\nAdding Mississippi State University faculty members...")
    print("="*60)
    
    # Based on faculty profile pages from https://www.fwrc.msstate.edu/people/
    
    # 1. Dr. Melanie Boudreau
    print("\n" + "="*60)
    print("Adding: Dr. Melanie Boudreau")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Melanie Boudreau",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Research Professor",
        expertise=[
            "Spatial Analysis",
            "Remote Sensing",
            "GIS",
            "Movement Ecology",
            "Landscape Connectivity",
            "Spatial Modeling",
            "Hydrologic Connectivity"
        ],
        interests=[
            "Remote Sensing",
            "GIS",
            "Spatial Analysis",
            "Movement Ecology",
            "Landscape Connectivity",
            "Hydrologic Connectivity",
            "Spatial Modeling",
            "Bio-logger Data Analysis"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "gis",
            "spatial analysis",
            "spatial modeling",
            "landscape connectivity",
            "movement ecology"
        ],
        departments=departments
    )
    
    # 2. Dr. Adriana Costa
    print("\n" + "="*60)
    print("Adding: Dr. Adriana Costa")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Adriana Costa",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Remote Sensing",
            "GIS",
            "Spatial Analysis"
        ],
        interests=[
            "Remote Sensing",
            "GIS",
            "Spatial Analysis"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "gis",
            "spatial analysis"
        ],
        departments=departments
    )
    
    # 3. Dr. Raymond Iglay
    print("\n" + "="*60)
    print("Adding: Dr. Raymond Iglay")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Raymond Iglay",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor of Wildlife Ecology, WFA Graduate Program Coordinator",
        expertise=[
            "Wildlife Ecology",
            "Spatial Analysis",
            "Movement Ecology"
        ],
        interests=[
            "Wildlife Ecology",
            "Spatial Analysis",
            "Movement Ecology"
        ],
        ai_ml_keywords=[
            "spatial analysis",
            "movement ecology"
        ],
        departments=departments
    )
    
    # 4. Dr. Frank Owens
    print("\n" + "="*60)
    print("Adding: Dr. Frank Owens")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Frank Owens",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Forestry",
            "Remote Sensing",
            "GIS"
        ],
        interests=[
            "Forestry",
            "Remote Sensing",
            "GIS"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "gis"
        ],
        departments=departments
    )
    
    # 5. Dr. Krishna Poudel
    print("\n" + "="*60)
    print("Adding: Dr. Krishna Poudel")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Krishna Poudel",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor",
        expertise=[
            "Forest Economics",
            "Spatial Analysis",
            "GIS"
        ],
        interests=[
            "Forest Economics",
            "Spatial Analysis",
            "GIS"
        ],
        ai_ml_keywords=[
            "spatial analysis",
            "gis"
        ],
        departments=departments
    )
    
    # 6. Dr. Jason Street
    print("\n" + "="*60)
    print("Adding: Dr. Jason Street")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Jason Street",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Wildlife Ecology",
            "Spatial Analysis",
            "Movement Ecology"
        ],
        interests=[
            "Wildlife Ecology",
            "Spatial Analysis",
            "Movement Ecology"
        ],
        ai_ml_keywords=[
            "spatial analysis",
            "movement ecology"
        ],
        departments=departments
    )
    
    # 7. Dr. Guiming Wang
    print("\n" + "="*60)
    print("Adding: Dr. Guiming Wang")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Guiming Wang",
        university_id=university_id,
        department_name=department_name,
        title="Dale H. Arner Professor of Wildlife Ecology and Management",
        expertise=[
            "Wildlife Ecology",
            "Spatial Analysis",
            "Population Modeling",
            "Statistical Modeling"
        ],
        interests=[
            "Wildlife Ecology",
            "Spatial Analysis",
            "Population Modeling",
            "Statistical Modeling"
        ],
        ai_ml_keywords=[
            "spatial analysis",
            "statistical modeling",
            "population modeling"
        ],
        departments=departments
    )
    
    print(f"\n✓ Added {7} faculty members")
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()
