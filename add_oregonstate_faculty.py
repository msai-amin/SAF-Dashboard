#!/usr/bin/env python3
"""
Script to update Oregon State University faculty members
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
    print("Updating Oregon State University faculty members...")
    print("="*60)

    university_id = "univ-oregon-state-university"
    department_name = "College of Forestry"
    
    # Find existing faculty for Oregon State
    existing_osu_faculty = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_osu_faculty)} existing faculty members for Oregon State University:")
    for f in existing_osu_faculty:
        print(f"  - {f.get('name')} ({f.get('id')})")
        print(f"    Current AI/ML Keywords: {f.get('ai_ml_keywords', [])}\n")

    # Ensure the department exists or create a placeholder if necessary
    osu_dept_id = None
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id and \
           (department_name.lower() in dept_data.get('name', '').lower() or \
            "forestry" in dept_data.get('name', '').lower()):
            osu_dept_id = dept_id
            break
    
    if not osu_dept_id:
        print(f"Warning: Department '{department_name}' not found for {university_id}. Creating a placeholder.")
        osu_dept_id = f"dept:{university_id}:college-of-forestry"
        departments[osu_dept_id] = {
            "id": osu_dept_id,
            "name": department_name,
            "university_id": university_id
        }

    # Update existing faculty by finding them by name and university_id
    # 1. Dr. Bogdan Strimbu - Update with AI/ML keywords
    print("\n" + "="*60)
    print("Updating: Dr. Bogdan Strimbu")
    print("="*60)
    existing_strimbu = next((f for f in faculty if f.get('name') == "Bogdan Strimbu" and f.get('university_id') == university_id), None)
    if existing_strimbu:
        existing_strimbu['expertise'] = ["Forest Modeling", "Remote Sensing", "Algorithms", "Computational Modeling"]
        existing_strimbu['interests'] = ["Forest Modeling", "Remote Sensing", "Algorithms", "Computational Modeling"]
        existing_strimbu['ai_ml_keywords'] = ["algorithms", "forest modeling", "remote sensing", "computational modeling", "machine learning", "data analysis"]
        print(f"✓ Updated: Bogdan Strimbu")
    else:
        add_faculty_member(
            faculty,
            name="Bogdan Strimbu",
            university_id=university_id,
            department_name=department_name,
            expertise=["Forest Modeling", "Remote Sensing", "Algorithms", "Computational Modeling"],
            interests=["Forest Modeling", "Remote Sensing", "Algorithms", "Computational Modeling"],
            ai_ml_keywords=["algorithms", "forest modeling", "remote sensing", "computational modeling", "machine learning", "data analysis"],
            departments=departments
        )

    # 2. Dr. Michael Wing - Update with AI/ML keywords
    print("\n" + "="*60)
    print("Updating: Dr. Michael Wing")
    print("="*60)
    existing_wing = next((f for f in faculty if f.get('name') == "Michael Wing" and f.get('university_id') == university_id), None)
    if existing_wing:
        existing_wing['expertise'] = ["GIS", "Remote Sensing", "Spatial Statistics", "UAS", "Geospatial Analysis"]
        existing_wing['interests'] = ["GIS", "Remote Sensing", "UAS", "Spatial Statistics", "Geospatial Analysis"]
        existing_wing['ai_ml_keywords'] = ["gis", "remote sensing", "spatial statistics", "uas", "spatial analysis", "geospatial analysis", "spatial modeling"]
        print(f"✓ Updated: Michael Wing")
    else:
        add_faculty_member(
            faculty,
            name="Michael Wing",
            university_id=university_id,
            department_name=department_name,
            expertise=["GIS", "Remote Sensing", "Spatial Statistics", "UAS", "Geospatial Analysis"],
            interests=["GIS", "Remote Sensing", "UAS", "Spatial Statistics", "Geospatial Analysis"],
            ai_ml_keywords=["gis", "remote sensing", "spatial statistics", "uas", "spatial analysis", "geospatial analysis", "spatial modeling"],
            departments=departments
        )

    # 3. Dr. Temesgen Hailemariam - Update with AI/ML keywords
    print("\n" + "="*60)
    print("Updating: Dr. Temesgen Hailemariam")
    print("="*60)
    existing_hailemariam = next((f for f in faculty if f.get('name') == "Temesgen Hailemariam" and f.get('university_id') == university_id), None)
    if existing_hailemariam:
        existing_hailemariam['expertise'] = ["Forest Biometrics", "Remote Sensing", "Forest Inventory", "LiDAR", "Statistical Modeling"]
        existing_hailemariam['interests'] = ["LiDAR applications", "Growth and yield modeling", "UAS in forestry", "Forest Biometrics", "Remote Sensing"]
        existing_hailemariam['ai_ml_keywords'] = ["forest biometrics", "remote sensing", "lidar", "uas", "growth and yield modeling", "forest inventory", "statistical modeling", "quantitative ecology", "predictive modeling"]
        print(f"✓ Updated: Temesgen Hailemariam")
    else:
        add_faculty_member(
            faculty,
            name="Temesgen Hailemariam",
            university_id=university_id,
            department_name=department_name,
            expertise=["Forest Biometrics", "Remote Sensing", "Forest Inventory", "LiDAR", "Statistical Modeling"],
            interests=["LiDAR applications", "Growth and yield modeling", "UAS in forestry", "Forest Biometrics", "Remote Sensing"],
            ai_ml_keywords=["forest biometrics", "remote sensing", "lidar", "uas", "growth and yield modeling", "forest inventory", "statistical modeling", "quantitative ecology", "predictive modeling"],
            departments=departments
        )

    print(f"\n✓ Updated existing faculty members for Oregon State University")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

