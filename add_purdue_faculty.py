#!/usr/bin/env python3
"""
Script to update Purdue University faculty members
with AI/ML keywords based on existing data and research interests.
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
    print("Updating Purdue University faculty members...")
    print("="*60)

    university_id = "univ-purdue-university"
    department_name = "Department of Forestry and Natural Resources"
    
    # Find existing faculty for Purdue
    existing_purdue_faculty = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_purdue_faculty)} existing faculty members for Purdue University")
    
    # Ensure the department exists or create a placeholder if necessary
    purdue_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or \
            "forestry" in dept_data.get('name', '').lower() or \
            "natural resource" in dept_data.get('name', '').lower()):
            purdue_dept_id = dept_id
            break
    
    if not purdue_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        purdue_dept_id = f"dept:{university_id}:forestry-natural-resources"
        departments[purdue_dept_id] = {
            "id": purdue_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # Update existing faculty by finding them by name and university_id
    # 1. Dr. Songlin Fei - CONFIRMED AI/ML EXPERTISE
    print("\n" + "="*60)
    print("Updating: Dr. Songlin Fei")
    print("="*60)
    existing_fei = next((f for f in faculty if f.get('name') == "Songlin Fei" and f.get('university_id') == university_id), None)
    if existing_fei:
        existing_fei['expertise'] = ["Remote Sensing", "Digital Forestry", "Data Management", "Geospatial Analysis", "Big Data Analytics"]
        existing_fei['interests'] = ["Remote Sensing", "Digital Forestry", "Data Management", "Geospatial Analysis", "Big Data Analytics", "AI/ML Applications"]
        existing_fei['ai_ml_keywords'] = ["remote sensing", "digital forestry", "machine learning", "artificial intelligence", "big data analytics", "geospatial analysis", "data management", "ai/ml applications"]
        existing_fei['title'] = "Professor; Dean's Chair of Remote Sensing, College of Agriculture"
        print(f"✓ Updated: Songlin Fei")
    else:
        add_faculty_member(
            faculty,
            name="Songlin Fei",
            university_id=university_id,
            department_name=department_name,
            title="Professor; Dean's Chair of Remote Sensing, College of Agriculture",
            expertise=["Remote Sensing", "Digital Forestry", "Data Management", "Geospatial Analysis", "Big Data Analytics"],
            interests=["Remote Sensing", "Digital Forestry", "Data Management", "Geospatial Analysis", "Big Data Analytics", "AI/ML Applications"],
            ai_ml_keywords=["remote sensing", "digital forestry", "machine learning", "artificial intelligence", "big data analytics", "geospatial analysis", "data management", "ai/ml applications"],
            departments=departments
        )

    # 2. Dr. Jingjing Liang - Quantitative Forest Ecology
    print("\n" + "="*60)
    print("Updating: Dr. Jingjing Liang")
    print("="*60)
    existing_liang = next((f for f in faculty if f.get('name') == "Jingjing Liang" and f.get('university_id') == university_id), None)
    if existing_liang:
        existing_liang['expertise'] = ["Quantitative Forest Ecology", "Statistical Modeling", "Forest Inventory", "Data Science"]
        existing_liang['interests'] = ["Quantitative Forest Ecology", "Statistical Modeling", "Forest Inventory", "Data Science", "Computational Modeling"]
        existing_liang['ai_ml_keywords'] = ["quantitative forest ecology", "statistical modeling", "data science", "forest inventory", "computational modeling", "predictive modeling", "machine learning"]
        existing_liang['title'] = "Assistant Professor of Quantitative Forest Ecology; University Faculty Scholar"
        print(f"✓ Updated: Jingjing Liang")
    else:
        add_faculty_member(
            faculty,
            name="Jingjing Liang",
            university_id=university_id,
            department_name=department_name,
            title="Assistant Professor of Quantitative Forest Ecology; University Faculty Scholar",
            expertise=["Quantitative Forest Ecology", "Statistical Modeling", "Forest Inventory", "Data Science"],
            interests=["Quantitative Forest Ecology", "Statistical Modeling", "Forest Inventory", "Data Science", "Computational Modeling"],
            ai_ml_keywords=["quantitative forest ecology", "statistical modeling", "data science", "forest inventory", "computational modeling", "predictive modeling", "machine learning"],
            departments=departments
        )

    # 3. Dr. Brady Hardiman - Remote Sensing, GIS
    print("\n" + "="*60)
    print("Updating: Dr. Brady Hardiman")
    print("="*60)
    existing_hardiman = next((f for f in faculty if f.get('name') == "Brady Hardiman" and f.get('university_id') == university_id), None)
    if existing_hardiman:
        existing_hardiman['expertise'] = ["Remote Sensing", "GIS", "Spatial Analysis", "Sustainability Engineering", "Ecological Systems"]
        existing_hardiman['interests'] = ["Remote Sensing", "GIS", "Spatial Analysis", "Sustainability Engineering", "Ecological Systems", "Spatial Modeling"]
        existing_hardiman['ai_ml_keywords'] = ["remote sensing", "gis", "spatial analysis", "sustainability engineering", "ecological systems", "spatial modeling", "geospatial analysis"]
        print(f"✓ Updated: Brady Hardiman")
    else:
        add_faculty_member(
            faculty,
            name="Brady Hardiman",
            university_id=university_id,
            department_name=department_name,
            title="Associate Professor",
            expertise=["Remote Sensing", "GIS", "Spatial Analysis", "Sustainability Engineering", "Ecological Systems"],
            interests=["Remote Sensing", "GIS", "Spatial Analysis", "Sustainability Engineering", "Ecological Systems", "Spatial Modeling"],
            ai_ml_keywords=["remote sensing", "gis", "spatial analysis", "sustainability engineering", "ecological systems", "spatial modeling", "geospatial analysis"],
            departments=departments
        )

    # 4. Dr. Zhao Ma - Machine Learning in Natural Resource Management
    print("\n" + "="*60)
    print("Updating: Dr. Zhao Ma")
    print("="*60)
    existing_ma = next((f for f in faculty if f.get('name') == "Zhao Ma" and f.get('university_id') == university_id), None)
    if existing_ma:
        existing_ma['expertise'] = ["Natural Resource Management", "Social-Ecological Systems", "Decision-Making", "Machine Learning"]
        existing_ma['interests'] = ["Natural Resource Management", "Social-Ecological Systems", "Decision-Making", "Machine Learning", "Data Science"]
        existing_ma['ai_ml_keywords'] = ["machine learning", "natural resource management", "social-ecological systems", "decision-making", "data science", "predictive modeling"]
        existing_ma['title'] = "Professor; University Faculty Scholar"
        print(f"✓ Updated: Zhao Ma")
    else:
        add_faculty_member(
            faculty,
            name="Zhao Ma",
            university_id=university_id,
            department_name=department_name,
            title="Professor; University Faculty Scholar",
            expertise=["Natural Resource Management", "Social-Ecological Systems", "Decision-Making", "Machine Learning"],
            interests=["Natural Resource Management", "Social-Ecological Systems", "Decision-Making", "Machine Learning", "Data Science"],
            ai_ml_keywords=["machine learning", "natural resource management", "social-ecological systems", "decision-making", "data science", "predictive modeling"],
            departments=departments
        )

    # Remove duplicate entry "Songlin Fei Awarded Forest Science Prize" if it exists
    duplicate_fei = next((f for f in faculty if f.get('name') == "Songlin Fei Awarded Forest Science Prize" and f.get('university_id') == university_id), None)
    if duplicate_fei:
        faculty.remove(duplicate_fei)
        print(f"\n✓ Removed duplicate entry: Songlin Fei Awarded Forest Science Prize")

    # Remove duplicate "Bryan Pijanowski" if "Bryan C. Pijanowski" exists
    bryan_c = next((f for f in faculty if f.get('name') == "Bryan C. Pijanowski" and f.get('university_id') == university_id), None)
    bryan = next((f for f in faculty if f.get('name') == "Bryan Pijanowski" and f.get('university_id') == university_id), None)
    if bryan_c and bryan:
        faculty.remove(bryan)
        print(f"✓ Removed duplicate entry: Bryan Pijanowski (keeping Bryan C. Pijanowski)")

    print(f"\n✓ Updated existing faculty members for Purdue University")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

