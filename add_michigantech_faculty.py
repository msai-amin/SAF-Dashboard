#!/usr/bin/env python3
"""
Script to add/update Michigan Technological University faculty members
based on faculty directory page.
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

def find_department_id(university_id, department_name, departments):
    """Find department ID for a given university and department name"""
    if isinstance(departments, list):
        for dept in departments:
            if isinstance(dept, dict) and dept.get('university_id') == university_id:
                dept_name_lower = dept.get('name', '').lower()
                if department_name.lower() in dept_name_lower or dept_name_lower in department_name.lower():
                    return dept.get('id')
    return None

def main():
    print("Loading existing data...")
    faculty = load_existing_faculty()
    universities = []
    departments = load_departments()
    
    university_id = "univ-michigan-technological-university"
    department_name = "College of Forest Resources and Environmental Science"
    
    print(f"\nUpdating Michigan Technological University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_mtu = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_mtu)} existing faculty members:")
    for fac in existing_mtu:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
    
    # Find department ID
    dept_id = find_department_id(university_id, department_name, departments)
    if not dept_id:
        # Try alternative names
        dept_id = find_department_id(university_id, "forest", departments)
    
    print(f"\nDepartment ID: {dept_id}")
    
    # Based on faculty directory: https://www.mtu.edu/forest/about/faculty-staff/faculty/
    
    # 1. Parth P Bhatt - CLEAR AI/ML EXPERTISE
    print("\n" + "="*60)
    print("Adding/Updating: Parth P Bhatt")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Parth P Bhatt",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Teaching Professor/Researcher, Program Director, MGIS Online Program",
        expertise=[
            "Geographical Information Systems",
            "Remote Sensing",
            "Web GIS/ArcGIS Online",
            "Digital Image Processing and Image Enhancement",
            "Machine Learning/Deep Learning/Artificial Intelligence",
            "Forest Health and Natural Resource Management",
            "Spatial Data and Statistical Analysis",
            "Invasive Species Mapping"
        ],
        interests=[
            "Geographical Information Systems",
            "Remote Sensing",
            "Machine Learning",
            "Deep Learning",
            "Artificial Intelligence",
            "Digital Image Processing",
            "LiDAR",
            "UAV",
            "Hyperspectral",
            "Land use/cover Mapping",
            "Natural Habitat Community Mapping",
            "Forest Health",
            "Natural Resource Management"
        ],
        ai_ml_keywords=[
            "machine learning",
            "deep learning",
            "artificial intelligence",
            "digital image processing",
            "remote sensing",
            "gis",
            "spatial data analysis",
            "lidar",
            "uav",
            "hyperspectral"
        ],
        departments=departments
    )
    
    # 2. Hairong Wei - Bioinformatics/Systems Biology (may use ML)
    print("\n" + "="*60)
    print("Adding/Updating: Hairong Wei")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Hairong Wei",
        university_id=university_id,
        department_name=department_name,
        title="Professor, Affiliated Professor, Department of Computer Science & Department of Mathematics",
        expertise=[
            "Bioinformatics",
            "Systems Biology",
            "Gene Network Construction",
            "Genomics",
            "Functional Genomics",
            "Genome Assembly and Annotation"
        ],
        interests=[
            "Bioinformatics tool and software development",
            "Identification of genes regulating complex traits via systems biology approaches",
            "Algorithms for gene network construction",
            "Genomics of wood formation",
            "Functional genomics",
            "Genome Assembly and annotation"
        ],
        ai_ml_keywords=[
            "bioinformatics",
            "systems biology",
            "algorithms",
            "gene network construction",
            "genomics"
        ],
        departments=departments
    )
    
    print(f"\n✓ Made updates to faculty members")
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()
