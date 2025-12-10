#!/usr/bin/env python3
"""
Script to add/update Northern Arizona University faculty members
based on their personal directory pages.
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
    
    university_id = "univ-northern-arizona-university"
    department_name = "School of Forestry"
    
    print(f"\nAdding/Updating Northern Arizona University faculty members from personal pages...")
    print("="*60)
    
    # 1. Andrea E. Thode - from https://directory.nau.edu/faculty?department=School%20of%20Forestry&deptid=11100&person=at234
    print("\n" + "="*60)
    print("Adding/Updating: Dr. Andrea E. Thode")
    print("="*60)
    
    # Check if exists
    existing_thode = [f for f in faculty if "thode" in f.get('id', '').lower() or "andrea" in f.get('name', '').lower()]
    if existing_thode:
        print(f"Found existing entry: {existing_thode[0].get('name')} ({existing_thode[0].get('id')})")
        # Update existing entry
        thode = existing_thode[0]
        thode['name'] = "Andrea E. Thode"
        thode['title'] = "Professor of Fire Ecology and Fire Science"
        thode['webpage'] = "https://directory.nau.edu/faculty?department=School%20of%20Forestry&deptid=11100&person=at234"
        if 'ai_ml_keywords' not in thode:
            thode['ai_ml_keywords'] = []
        if 'post-fire remote sensing' not in ' '.join(thode.get('ai_ml_keywords', [])).lower():
            thode['ai_ml_keywords'].append('post-fire remote sensing')
        if 'remote sensing' not in ' '.join(thode.get('ai_ml_keywords', [])).lower():
            thode['ai_ml_keywords'].append('remote sensing')
        print(f"✓ Updated: {thode.get('name')}")
    else:
        add_faculty_member(
            faculty,
            name="Andrea E. Thode",
            university_id=university_id,
            department_name=department_name,
            title="Professor of Fire Ecology and Fire Science",
            expertise=["Fire Ecology", "Fire Science", "Remote Sensing"],
            interests=["Fire Ecology", "Fire Science", "Post-fire Remote Sensing"],
            ai_ml_keywords=["post-fire remote sensing", "remote sensing"],
            departments=departments,
            webpage="https://directory.nau.edu/faculty?department=School%20of%20Forestry&deptid=11100&person=at234"
        )
        print(f"✓ Added: Andrea E. Thode")
    
    # 2. Andrew J. Sánchez Meador - from https://directory.nau.edu/faculty?department=School%20of%20Forestry&deptid=11100&person=ajm69
    print("\n" + "="*60)
    print("Adding/Updating: Dr. Andrew J. Sánchez Meador")
    print("="*60)
    
    # Check if exists - be more specific
    existing_andrew = [f for f in faculty if ("sanchez-meador" in f.get('id', '').lower() or "sanchez" in f.get('id', '').lower()) and f.get('university_id') == university_id]
    if not existing_andrew:
        # Try by name
        existing_andrew = [f for f in faculty if ("sanchez" in f.get('name', '').lower() or "meador" in f.get('name', '').lower()) and f.get('university_id') == university_id]
    if existing_andrew:
        print(f"Found existing entry: {existing_andrew[0].get('name')} ({existing_andrew[0].get('id')})")
        # Update existing entry with comprehensive information
        andrew = existing_andrew[0]
        andrew['name'] = "Andrew J. Sánchez Meador"
        andrew['title'] = "Associate Professor of Forest Biometrics and Quantitative Ecology; ERI Executive Director"
        andrew['webpage'] = "https://directory.nau.edu/faculty?department=School%20of%20Forestry&deptid=11100&person=ajm69"
        
        # Ensure comprehensive AI/ML keywords
        if 'ai_ml_keywords' not in andrew:
            andrew['ai_ml_keywords'] = []
        ai_keywords = [
            "artificial intelligence",
            "machine learning",
            "deep learning",
            "convolutional neural networks",
            "lidar",
            "mobile lidar",
            "tree species classification",
            "eigenfeature-enhanced deep learning",
            "remote sensing",
            "quantitative ecology"
        ]
        existing_keywords = set(kw.lower() for kw in andrew.get('ai_ml_keywords', []))
        for kw in ai_keywords:
            if kw.lower() not in existing_keywords:
                andrew['ai_ml_keywords'].append(kw)
        
        # Update expertise and interests
        if 'expertise' not in andrew:
            andrew['expertise'] = []
        expertise_keywords = ["Artificial Intelligence", "Machine Learning", "Deep Learning", "LiDAR", "Remote Sensing", "Quantitative Ecology"]
        for exp in expertise_keywords:
            if exp not in andrew['expertise']:
                andrew['expertise'].append(exp)
        
        if 'interests' not in andrew:
            andrew['interests'] = []
        interests_keywords = ["Artificial Intelligence", "Machine Learning", "Deep Learning", "LiDAR", "Mobile LiDAR", "Remote Sensing", "Tree Species Classification"]
        for int in interests_keywords:
            if int not in andrew['interests']:
                andrew['interests'].append(int)
        
        print(f"✓ Updated: {andrew.get('name')} with comprehensive AI/ML keywords")
    else:
        add_faculty_member(
            faculty,
            name="Andrew J. Sánchez Meador",
            university_id=university_id,
            department_name=department_name,
            title="Associate Professor of Forest Biometrics and Quantitative Ecology; ERI Executive Director",
            expertise=[
                "Artificial Intelligence",
                "Machine Learning",
                "Deep Learning",
                "LiDAR",
                "Remote Sensing",
                "Quantitative Ecology",
                "Tree Species Classification"
            ],
            interests=[
                "Artificial Intelligence",
                "Machine Learning",
                "Deep Learning",
                "LiDAR",
                "Mobile LiDAR",
                "Remote Sensing",
                "Tree Species Classification",
                "Convolutional Neural Networks"
            ],
            ai_ml_keywords=[
                "artificial intelligence",
                "machine learning",
                "deep learning",
                "convolutional neural networks",
                "lidar",
                "mobile lidar",
                "tree species classification",
                "eigenfeature-enhanced deep learning",
                "remote sensing",
                "quantitative ecology"
            ],
            departments=departments,
            webpage="https://directory.nau.edu/faculty?department=School%20of%20Forestry&deptid=11100&person=ajm69"
        )
        print(f"✓ Added: Andrew J. Sánchez Meador")
    
    print(f"\n✓ Updated/Added faculty members")
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

