#!/usr/bin/env python3
"""
Script to add North Carolina State University faculty members
based on faculty profile pages.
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
    
    university_id = "univ-north-carolina-state-university"
    department_name = "Department of Forestry and Environmental Resources"
    
    print(f"\nAdding North Carolina State University faculty members...")
    print("="*60)
    
    # 1. Dr. Marcelo Ardon - CLEAR AI/ML EXPERTISE
    print("\n" + "="*60)
    print("Adding: Dr. Marcelo Ardon")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Marcelo Ardon",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Artificial Intelligence",
            "Machine Learning",
            "Remote Sensing",
            "LiDAR",
            "Environmental Predictions",
            "Coastal Wetlands",
            "Biogeochemistry"
        ],
        interests=[
            "Artificial Intelligence",
            "Machine Learning",
            "Remote Sensing",
            "LiDAR",
            "Environmental Predictions",
            "Time-series Satellite Data",
            "Coastal Wetlands",
            "Biogeochemistry"
        ],
        ai_ml_keywords=[
            "artificial intelligence",
            "machine learning",
            "remote sensing",
            "lidar",
            "environmental predictions",
            "time-series satellite data"
        ],
        departments=departments
    )
    
    # 2. Dr. Ross Meentemeyer - Geospatial Analytics, Machine Learning
    print("\n" + "="*60)
    print("Adding: Dr. Ross Meentemeyer")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Ross Meentemeyer",
        university_id=university_id,
        department_name=department_name,
        title="Professor and Executive Director, Center for Geospatial Analytics",
        expertise=[
            "Geospatial Analytics",
            "Machine Learning",
            "Spatial Analysis",
            "Landscape Ecology",
            "Environmental Change"
        ],
        interests=[
            "Geospatial Analytics",
            "Machine Learning",
            "Spatial Analysis",
            "Landscape Ecology",
            "Environmental Change",
            "Geospatial Participatory Modeling"
        ],
        ai_ml_keywords=[
            "machine learning",
            "geospatial analytics",
            "spatial analysis",
            "geospatial participatory modeling"
        ],
        departments=departments
    )
    
    # 3. Dr. Mirela Tulbure - Remote Sensing, Spatial Analysis
    print("\n" + "="*60)
    print("Adding: Dr. Mirela Tulbure")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Mirela Tulbure",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Remote Sensing",
            "Spatial Analysis",
            "Geospatial Analytics",
            "Environmental Change"
        ],
        interests=[
            "Remote Sensing",
            "Spatial Analysis",
            "Geospatial Analytics",
            "Environmental Change"
        ],
        ai_ml_keywords=[
            "remote sensing",
            "spatial analysis",
            "geospatial analytics"
        ],
        departments=departments
    )
    
    # 4. Dr. Justin Baker - Forestry and Land Use Modeling
    print("\n" + "="*60)
    print("Adding: Dr. Justin Baker")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Justin Baker",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Forestry Modeling",
            "Land Use Modeling",
            "Resource Economics",
            "Global Change Analysis"
        ],
        interests=[
            "Forestry Modeling",
            "Land Use Modeling",
            "Resource Economics",
            "Global Change Analysis",
            "Integrated Water Resource Management"
        ],
        ai_ml_keywords=[
            "forestry modeling",
            "land use modeling",
            "resource economics"
        ],
        departments=departments
    )
    
    # 5. Dr. Caren Cooper - Citizen Science, Data Analysis
    print("\n" + "="*60)
    print("Adding: Dr. Caren Cooper")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Caren Cooper",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Citizen Science",
            "Open Science",
            "Data Analysis",
            "Ornithology",
            "Conservation"
        ],
        interests=[
            "Citizen Science",
            "Open Science",
            "Data Analysis",
            "Ornithology",
            "Conservation",
            "Science Communication"
        ],
        ai_ml_keywords=[
            "data analysis",
            "citizen science",
            "open science"
        ],
        departments=departments
    )
    
    print(f"\n✓ Added 5 faculty members")
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()
