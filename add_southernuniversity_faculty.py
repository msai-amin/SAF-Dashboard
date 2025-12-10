#!/usr/bin/env python3
"""
Script to update Southern University and A&M College faculty members
with AI/ML keywords based on existing data.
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
    print("Updating Southern University and A&M College faculty members...")
    print("="*60)

    university_id = "univ-southern-university-a-m-college"
    department_name = "Department of Forestry"
    
    # Find existing faculty for Southern University
    existing_southern_faculty = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_southern_faculty)} existing faculty members for Southern University")
    
    # Update existing faculty by finding them by name and university_id
    # 1. Dr. Yaw Twumasi - GIS, Remote Sensing
    print("\n" + "="*60)
    print("Updating: Dr. Yaw Twumasi")
    print("="*60)
    existing_twumasi = next((f for f in faculty if f.get('name') == "Yaw Twumasi" and f.get('university_id') == university_id), None)
    if existing_twumasi:
        existing_twumasi['expertise'] = ["GIS", "Remote Sensing", "Spatial Analysis", "Geospatial Analysis"]
        existing_twumasi['interests'] = ["Urban forestry geospatial analysis", "GIS", "Remote Sensing", "Spatial Analysis"]
        existing_twumasi['ai_ml_keywords'] = ["gis", "remote sensing", "spatial analysis", "geospatial analysis", "urban forestry geospatial analysis"]
        print(f"✓ Updated: Yaw Twumasi")
    else:
        print(f"⚠️  Warning: Yaw Twumasi not found in database")

    # 2. Dr. Zhu Hua Ning - Remote Sensing, Data Science
    print("\n" + "="*60)
    print("Updating: Dr. Zhu Hua Ning")
    print("="*60)
    existing_ning = next((f for f in faculty if f.get('name') == "Zhu Hua Ning" and f.get('university_id') == university_id), None)
    if existing_ning:
        existing_ning['expertise'] = ["Remote Sensing", "Data Science", "Ecophysiology", "Climate Change"]
        existing_ning['interests'] = ["Ecophysiology", "Climate change", "Remote Sensing", "Data Science", "Spatial Analysis"]
        existing_ning['ai_ml_keywords'] = ["remote sensing", "data science", "ecophysiology", "climate change", "spatial analysis", "geospatial analysis"]
        print(f"✓ Updated: Zhu Hua Ning")
    else:
        print(f"⚠️  Warning: Zhu Hua Ning not found in database")

    print(f"\n✓ Updated existing faculty members for Southern University and A&M College")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

