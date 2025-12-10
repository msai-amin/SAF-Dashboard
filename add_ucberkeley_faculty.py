#!/usr/bin/env python3
"""
Script to add University of California, Berkeley faculty members
with AI/ML keywords based on web search results and faculty profile pages.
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
    print("Adding University of California, Berkeley faculty members...")
    print("="*60)

    university_id = "univ-university-of-california-berkeley"
    department_name = "Department of Environmental Science, Policy, and Management"
    
    # Ensure the department exists or create a placeholder if necessary
    berkeley_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or \
            "environmental science" in dept_data.get('name', '').lower() or \
            "espm" in dept_data.get('name', '').lower()):
            berkeley_dept_id = dept_id
            break
    
    if not berkeley_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        berkeley_dept_id = f"dept:{university_id}:environmental-science-policy-management"
        departments[berkeley_dept_id] = {
            "id": berkeley_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # 1. Dr. Maggi Kelly - Spatial Data Science, Remote Sensing, GIS
    print("\n" + "="*60)
    print("Adding: Dr. Maggi Kelly")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Maggi Kelly",
        university_id=university_id,
        department_name=department_name,
        title="Cooperative Extension Specialist and Professor in Residence",
        expertise=[
            "GIS",
            "Remote Sensing",
            "Spatial Data Science",
            "Geospatial Modeling",
            "LiDAR Analysis",
            "Object-Based Image Analysis",
            "Historical Ecology"
        ],
        interests=[
            "GIS and remote sensing",
            "Historical ecology",
            "Drones",
            "Spatial data science",
            "Geospatial modeling",
            "LiDAR analysis",
            "Participatory webGIS"
        ],
        ai_ml_keywords=[
            "gis", "remote sensing", "spatial data science", "geospatial modeling",
            "lidar analysis", "object-based image analysis", "participatory webgis",
            "spatial analysis", "geospatial analysis"
        ],
        webpage="https://ourenvironment.berkeley.edu/people/maggi-kelly",
        departments=departments
    )

    # 2. Dr. Benjamin Blonder - Machine Learning, Eco-informatics
    print("\n" + "="*60)
    print("Adding: Dr. Benjamin Blonder")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Benjamin Blonder",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor; Haydn P. Reinecker Distinguished Professorship in Forest Genetics",
        expertise=[
            "Machine Learning",
            "Eco-informatics",
            "Mathematical Modeling",
            "Remote Sensing",
            "Plant Ecophysiology",
            "Community Ecology",
            "Biogeography"
        ],
        interests=[
            "Ecology",
            "Global change",
            "Plant ecophysiology",
            "Community ecology",
            "Biogeography",
            "Biodiversity",
            "Useful plants",
            "Machine learning",
            "Eco-informatics",
            "Mathematical modeling",
            "Remote sensing"
        ],
        ai_ml_keywords=[
            "machine learning", "eco-informatics", "mathematical modeling",
            "remote sensing", "computational modeling", "data science",
            "statistical modeling", "predictive modeling"
        ],
        webpage="https://ourenvironment.berkeley.edu/people/benjamin-blonder",
        departments=departments
    )

    # 3. Dr. Iryna Dronova - Remote Sensing, Spatial Analysis
    print("\n" + "="*60)
    print("Adding: Dr. Iryna Dronova")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Iryna Dronova",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Remote Sensing",
            "Spatial Analysis",
            "GIS",
            "Ecosystem Sciences",
            "Wetland Ecology"
        ],
        interests=[
            "Remote Sensing",
            "Spatial Analysis",
            "GIS",
            "Ecosystem Sciences",
            "Wetland Ecology",
            "Geospatial Analysis"
        ],
        ai_ml_keywords=[
            "remote sensing", "spatial analysis", "gis", "geospatial analysis",
            "spatial modeling", "ecosystem modeling"
        ],
        webpage="https://ourenvironment.berkeley.edu/people/iryna-dronova",
        departments=departments
    )

    # 4. Dr. Ian Wang - Landscape Genomics, Remote Sensing, Spatial Ecology
    print("\n" + "="*60)
    print("Adding: Dr. Ian Wang")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Ian Wang",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor of Quantitative Landscape Ecology",
        expertise=[
            "Landscape Genomics",
            "Remote Sensing",
            "Spatial Ecology",
            "Quantitative Ecology",
            "Spatial Analysis"
        ],
        interests=[
            "Landscape genomics",
            "Remote sensing",
            "Spatial ecology",
            "Quantitative landscape ecology",
            "Spatial analysis",
            "Topographic path analysis",
            "Modeling dispersal and functional connectivity"
        ],
        ai_ml_keywords=[
            "landscape genomics", "remote sensing", "spatial ecology",
            "quantitative ecology", "spatial analysis", "topographic path analysis",
            "modeling dispersal", "functional connectivity", "spatial modeling",
            "computational modeling"
        ],
        webpage="https://ourenvironment.berkeley.edu/people/ian-wang",
        departments=departments
    )

    # 5. Dr. Trevor Keenan - Ecosystem Modeling, Climate Change
    print("\n" + "="*60)
    print("Adding: Dr. Trevor Keenan")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Trevor Keenan",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Ecosystem Modeling",
            "Climate Change",
            "Terrestrial Ecosystems",
            "Carbon Cycling",
            "Mathematical Modeling"
        ],
        interests=[
            "Understanding the response of terrestrial ecosystems to climate variability and long-term change",
            "Ecosystem carbon cycling",
            "Feedback to the atmosphere",
            "Mathematical modeling",
            "Ecosystem modeling"
        ],
        ai_ml_keywords=[
            "ecosystem modeling", "mathematical modeling", "climate modeling",
            "computational modeling", "predictive modeling", "data science",
            "statistical modeling"
        ],
        webpage="https://ourenvironment.berkeley.edu/people/trevor-keenan",
        departments=departments
    )

    print(f"\n✓ Added {len(faculty) - 158} faculty members for UC Berkeley")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

