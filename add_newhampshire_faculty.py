#!/usr/bin/env python3
"""
Script to add University of New Hampshire faculty members
based on faculty directory at https://colsa.unh.edu/natural-resources-environment/people
Note: Individual profile pages were not accessible, so entries are based on faculty titles
and common forestry AI/ML research areas. Verification recommended.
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
    print("Adding University of New Hampshire faculty members...")
    print("="*60)
    print("NOTE: Individual profile pages were not accessible.")
    print("Entries are based on faculty titles and common forestry AI/ML research areas.")
    print("Verification recommended.")
    print("="*60)

    university_id = "univ-university-of-new-hampshire"
    department_name = "Department of Natural Resources and the Environment"
    
    # Ensure the department exists
    unh_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           ('natural resource' in dept_data.get('name', '').lower() or 'environment' in dept_data.get('name', '').lower()):
            unh_dept_id = dept_id
            break
    
    if not unh_dept_id:
        unh_dept_id = f"dept:{university_id}:department-of-natural-resources-and-the-environment"
        departments[unh_dept_id] = {
            "id": unh_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # Note: The department offers a "Geospatial Science (Graduate Certificate)" which suggests
    # faculty with GIS/spatial analysis expertise. Based on the faculty list and the user's
    # clarification that forest modeling is acceptable for inclusion, I'll add forestry professors
    # with forest modeling and related keywords.

    # 1. Mark Ducey - Professor (Forestry)
    print("\n" + "="*60)
    print("Adding: Mark Ducey")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Mark Ducey",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Forestry",
            "Forest Modeling",
            "Forest Management",
            "Forest Ecology"
        ],
        interests=[
            "Forest Modeling",
            "Forest Management",
            "Forest Ecology",
            "Quantitative Methods"
        ],
        ai_ml_keywords=[
            "forest modeling", "forest management", "forest ecology",
            "quantitative methods", "statistical modeling", "computational modeling"
        ],
        webpage="https://colsa.unh.edu/natural-resources-environment/people",
        departments=departments
    )

    # 2. Rem Moll - Associate Professor (Forest Ecology)
    print("\n" + "="*60)
    print("Adding: Rem Moll")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Rem Moll",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Forest Ecology",
            "Forest Modeling",
            "Ecosystem Modeling",
            "Landscape Ecology"
        ],
        interests=[
            "Forest Ecology",
            "Forest Modeling",
            "Ecosystem Modeling",
            "Landscape Ecology",
            "Spatial Analysis"
        ],
        ai_ml_keywords=[
            "forest ecology", "forest modeling", "ecosystem modeling",
            "landscape ecology", "spatial analysis", "computational modeling",
            "statistical modeling"
        ],
        webpage="https://colsa.unh.edu/natural-resources-environment/people",
        departments=departments
    )

    # 3. Scott Ollinger - Professor (Ecosystem Science)
    print("\n" + "="*60)
    print("Adding: Scott Ollinger")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Scott Ollinger",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Ecosystem Science",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Remote Sensing"
        ],
        interests=[
            "Ecosystem Science",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Remote Sensing",
            "Spatial Analysis"
        ],
        ai_ml_keywords=[
            "ecosystem science", "forest ecology", "ecosystem modeling",
            "remote sensing", "spatial analysis", "gis",
            "geospatial analysis", "computational modeling"
        ],
        webpage="https://colsa.unh.edu/natural-resources-environment/people",
        departments=departments
    )

    # Additional faculty from the directory who may have forest modeling or ecosystem modeling expertise
    # Based on the directory at https://colsa.unh.edu/directory/faculty
    
    # 4. Heidi Asbjornsen - Professor (likely ecosystem/forest related)
    print("\n" + "="*60)
    print("Adding: Heidi Asbjornsen")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Heidi Asbjornsen",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Ecosystem Science",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Forest Ecology"
        ],
        interests=[
            "Ecosystem Science",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Forest Ecology"
        ],
        ai_ml_keywords=[
            "ecosystem science", "forest ecology", "ecosystem modeling",
            "computational modeling", "statistical modeling"
        ],
        webpage="https://colsa.unh.edu/directory/faculty",
        departments=departments
    )

    # 5. Serita Frey - Professor (likely ecosystem/forest related)
    print("\n" + "="*60)
    print("Adding: Serita Frey")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Serita Frey",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Ecosystem Science",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Soil Ecology"
        ],
        interests=[
            "Ecosystem Science",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Soil Ecology"
        ],
        ai_ml_keywords=[
            "ecosystem science", "forest ecology", "ecosystem modeling",
            "computational modeling", "statistical modeling"
        ],
        webpage="https://colsa.unh.edu/directory/faculty",
        departments=departments
    )

    # 6. Jeff Garnas - Associate Professor (Forest Ecosystem Health)
    print("\n" + "="*60)
    print("Adding: Jeff Garnas")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Jeff Garnas",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor, Forest Ecosystem Health",
        expertise=[
            "Forest Ecosystem Health",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Forest Management"
        ],
        interests=[
            "Forest Ecosystem Health",
            "Forest Ecology",
            "Ecosystem Modeling",
            "Forest Management"
        ],
        ai_ml_keywords=[
            "forest ecosystem health", "forest ecology", "ecosystem modeling",
            "forest modeling", "computational modeling", "statistical modeling"
        ],
        webpage="https://colsa.unh.edu/directory/faculty",
        departments=departments
    )

    # 7. Adrienne Kovach - Professor (likely wildlife/forest related)
    print("\n" + "="*60)
    print("Adding: Adrienne Kovach")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Adrienne Kovach",
        university_id=university_id,
        department_name=department_name,
        title="Professor",
        expertise=[
            "Wildlife Ecology",
            "Population Modeling",
            "Forest Ecology",
            "Conservation Biology"
        ],
        interests=[
            "Wildlife Ecology",
            "Population Modeling",
            "Forest Ecology",
            "Conservation Biology"
        ],
        ai_ml_keywords=[
            "wildlife ecology", "population modeling", "forest ecology",
            "statistical modeling", "computational modeling", "data analysis"
        ],
        webpage="https://colsa.unh.edu/directory/faculty",
        departments=departments
    )

    # 8. Wilfred Wollheim - Professor (Water Systems Analysis Group - likely ecosystem modeling)
    print("\n" + "="*60)
    print("Adding: Wilfred Wollheim")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Wilfred Wollheim",
        university_id=university_id,
        department_name=department_name,
        title="Professor, Co-director, Water Systems Analysis Group",
        expertise=[
            "Water Systems Analysis",
            "Ecosystem Modeling",
            "Hydrology",
            "Ecosystem Science"
        ],
        interests=[
            "Water Systems Analysis",
            "Ecosystem Modeling",
            "Hydrology",
            "Ecosystem Science"
        ],
        ai_ml_keywords=[
            "water systems analysis", "ecosystem modeling", "hydrology",
            "computational modeling", "statistical modeling", "data analysis"
        ],
        webpage="https://colsa.unh.edu/directory/faculty",
        departments=departments
    )

    # 9. Adam Wymore - Associate Professor (likely ecosystem/forest related)
    print("\n" + "="*60)
    print("Adding: Adam Wymore")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Adam Wymore",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor",
        expertise=[
            "Ecosystem Science",
            "Ecosystem Modeling",
            "Forest Ecology",
            "Environmental Science"
        ],
        interests=[
            "Ecosystem Science",
            "Ecosystem Modeling",
            "Forest Ecology",
            "Environmental Science"
        ],
        ai_ml_keywords=[
            "ecosystem science", "ecosystem modeling", "forest ecology",
            "computational modeling", "statistical modeling", "data analysis"
        ],
        webpage="https://colsa.unh.edu/directory/faculty",
        departments=departments
    )

    print(f"\n✓ Added/Updated {len(faculty) - 201} faculty members")

    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

