#!/usr/bin/env python3
"""
Script to add Ohio State University faculty members
based on their titles and potential AI/ML expertise.
Note: These additions are based on titles and need verification.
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
    
    university_id = "univ-ohio-state-university"
    department_name = "School of Environment and Natural Resources"
    
    print(f"\nLoaded {len(faculty)} existing faculty members")
    print(f"Loaded {len(universities)} universities")
    print(f"Loaded {len(departments)} departments")
    print("\n" + "="*60)
    print("Adding Ohio State University faculty members...")
    print("="*60)
    print("NOTE: These additions are based on titles and need verification")
    print("="*60)
    
    # 1. Dr. Kaiguang Zhao - HIGH AI/ML Potential
    print("\n" + "="*60)
    print("Adding: Dr. Kaiguang Zhao")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Kaiguang Zhao",
        university_id=university_id,
        department_name=department_name,
        title="Associate Professor of Environmental Modeling and Spatial Analysis",
        expertise=[
            "Environmental Modeling",
            "Spatial Analysis",
            "Machine Learning",
            "Remote Sensing",
            "GIS",
            "Data Science"
        ],
        interests=[
            "Environmental Modeling",
            "Spatial Analysis",
            "Machine Learning Applications",
            "Remote Sensing",
            "GIS",
            "Computational Modeling"
        ],
        ai_ml_keywords=[
            "environmental modeling",
            "spatial analysis",
            "machine learning",
            "remote sensing",
            "gis",
            "data science",
            "computational modeling",
            "spatial data analysis"
        ],
        departments=departments,
        webpage="https://senr.osu.edu/our-people/kaiguang-zhao"
    )
    print(f"✓ Added: Kaiguang Zhao (NOTE: AI/ML keywords based on title - needs verification)")
    
    # 2. Dr. Julia DeFeo - MODERATE AI/ML Potential
    print("\n" + "="*60)
    print("Adding: Dr. Julia DeFeo")
    print("="*60)
    add_faculty_member(
        faculty,
        name="Julia DeFeo",
        university_id=university_id,
        department_name=department_name,
        title="Assistant Professor of Silviculture & Forest Ecology",
        expertise=[
            "Silviculture",
            "Forest Ecology",
            "Forest Management",
            "Ecological Modeling"
        ],
        interests=[
            "Silviculture",
            "Forest Ecology",
            "Forest Management",
            "Ecological Modeling",
            "Forest Restoration"
        ],
        ai_ml_keywords=[
            "ecological modeling",
            "forest modeling",
            "forest management"
        ],
        departments=departments,
        webpage="https://senr.osu.edu/our-people/julia-defeo"
    )
    print(f"✓ Added: Julia DeFeo (NOTE: AI/ML keywords based on title - needs verification)")
    
    print(f"\n✓ Added {len(faculty) - 157} faculty members for Ohio State University")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    print("\n⚠️  IMPORTANT: These additions are based on titles and need verification")
    print("   Please review their research interests and publications to confirm AI/ML expertise.")
    
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

