#!/usr/bin/env python3
"""
Script to document and update UBC Forestry faculty with AI/ML expertise.
This script will be updated as we review all 76 faculty profiles.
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

# Confirmed AI/ML faculty from comprehensive review
# Based on focused review of profiles most likely to have AI/ML expertise
CONFIRMED_AI_ML_FACULTY = [
    {
        "name": "Nicholas Coops",
        "title": "Professor and Canada Research Chair in Remote Sensing",
        "department": "Forest Resources Management",
        "expertise": ["Remote Sensing", "Forest Inventory", "Ecosystem Modeling", "AI", "ML"],
        "interests": ["Remote Sensing", "Forest Inventory", "Ecosystem Modeling", "AI", "ML", "LiDAR"],
        "ai_ml_keywords": ["remote sensing", "forest inventory", "ecosystem modeling", "ai", "ml", "lidar", "spectral condition mapping"],
        "webpage": "https://forestry.ubc.ca/faculty-profile/nicholas-coops/"
    },
    {
        "name": "Paul Pickell",
        "title": "Assistant Professor of Teaching in Forest Resources Management",
        "department": "Forest Resources Management",
        "expertise": ["Deep Learning", "Artificial Intelligence", "Geospatial Data", "Wildfire Monitoring"],
        "interests": ["Deep Learning", "AI", "Geospatial Data", "Wildfire Hazards", "Online Cartography"],
        "ai_ml_keywords": ["deep learning", "artificial intelligence", "geospatial data", "wildfire hazards", "online cartography", "geovisualization", "web mapping"],
        "webpage": "https://forestry.ubc.ca/faculty-profile/paul-pickell/"
    },
    {
        "name": "Sarah Gergel",
        "title": "Associate Professor and Assistant Dean of Diversity and Inclusion",
        "department": "Forest Resources Management",
        "expertise": ["Remote Sensing", "Image Analysis", "Spatial Analysis", "Ecosystem Services"],
        "interests": ["High-resolution Image Analysis", "Satellite Imagery", "Aerial Photographs", "AI", "ML", "Ecosystem Services Mapping"],
        "ai_ml_keywords": ["high-resolution image analysis", "satellite imagery", "aerial photographs", "ai", "ml", "ecosystem services mapping", "social-ecological landscapes"],
        "webpage": "https://forestry.ubc.ca/faculty-profile/sarah-gergel/"
    },
    {
        "name": "Bianca Eskelson",
        "title": "Assistant Professor in Forest Measurements and Biometrics",
        "department": "Forest Resources Management",
        "expertise": ["Forest Measurements", "Biometrics", "Statistical Modeling", "Spatial Analysis"],
        "interests": ["Spatial Copula Models", "Nearest Neighbor Imputation", "Statistical Methods", "Machine Learning", "Disturbance Effects Estimation"],
        "ai_ml_keywords": ["spatial copula models", "nearest neighbor imputation", "statistical methods", "machine learning", "disturbance effects estimation", "recovery dynamics"],
        "webpage": "https://forestry.ubc.ca/faculty-profile/bianca-eskelson/"
    },
]

def main():
    print("Loading existing data...")
    faculty = load_existing_faculty()
    departments = load_departments()
    universities = load_universities()

    print(f"Loaded {len(faculty)} existing faculty members")
    print(f"Loaded {len(universities)} universities")
    print(f"Loaded {len(departments)} departments")
    print("\n" + "="*60)
    print("Adding/Updating UBC Forestry faculty members with AI/ML expertise...")
    print("="*60)

    university_id = "univ-university-of-british-columbia"
    
    # Find or create department IDs
    dept_frm = None
    dept_fcs = None
    dept_ws = None
    
    for dept_id, dept_data in departments.items():
        if dept_data.get('university_id') == university_id:
            dept_name = dept_data.get('name', '').lower()
            if 'forest resources management' in dept_name or 'frm' in dept_name:
                dept_frm = dept_id
            elif 'forest and conservation' in dept_name or 'fcs' in dept_name:
                dept_fcs = dept_id
            elif 'wood science' in dept_name:
                dept_ws = dept_id
    
    # Add confirmed AI/ML faculty
    for fac_data in CONFIRMED_AI_ML_FACULTY:
        department_name = fac_data.get("department", "Forest Resources Management")
        add_faculty_member(
            faculty,
            name=fac_data["name"],
            university_id=university_id,
            department_name=department_name,
            title=fac_data.get("title"),
            expertise=fac_data.get("expertise", []),
            interests=fac_data.get("interests", []),
            ai_ml_keywords=fac_data.get("ai_ml_keywords", []),
            webpage=fac_data.get("webpage"),
            departments=departments
        )
        print(f"✓ Added/Updated: {fac_data['name']}")

    print(f"\n✓ Processed {len(CONFIRMED_AI_ML_FACULTY)} faculty members")
    print(f"\nCurrent total faculty count: {len(faculty)}")
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")
    print("\n⚠️  NOTE: This script will be updated as we continue reviewing all 76 faculty profiles.")

if __name__ == "__main__":
    main()

