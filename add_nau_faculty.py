#!/usr/bin/env python3
"""
Script to update/add Northern Arizona University faculty members
based on web search results and faculty profile pages.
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
    
    print(f"\nUpdating/Adding Northern Arizona University faculty members...")
    print("="*60)
    
    # Check existing faculty
    existing_nau = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_nau)} existing faculty members:")
    for fac in existing_nau:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Title: {fac.get('title', 'N/A')}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print()
    
    # 1. Update Andrew Sánchez Meador - CLEAR AI/ML EXPERTISE
    print("\n" + "="*60)
    print("Updating: Dr. Andrew J. Sánchez Meador")
    print("="*60)
    
    # Find existing faculty member
    andrew_id = None
    for fac in existing_nau:
        if "sanchez-meador" in fac.get('id', '').lower() or "andrew" in fac.get('name', '').lower():
            andrew_id = fac.get('id')
            # Update AI/ML keywords
            if 'ai_ml_keywords' not in fac:
                fac['ai_ml_keywords'] = []
            # Add comprehensive AI/ML keywords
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
            # Merge with existing keywords
            existing_keywords = set(fac.get('ai_ml_keywords', []))
            for kw in ai_keywords:
                existing_keywords.add(kw)
            fac['ai_ml_keywords'] = list(existing_keywords)
            
            # Update expertise and interests
            if 'expertise' not in fac:
                fac['expertise'] = []
            expertise_keywords = ["Artificial Intelligence", "Machine Learning", "Deep Learning", "LiDAR", "Remote Sensing", "Quantitative Ecology"]
            for exp in expertise_keywords:
                if exp not in fac['expertise']:
                    fac['expertise'].append(exp)
            
            if 'interests' not in fac:
                fac['interests'] = []
            interests_keywords = ["Artificial Intelligence", "Machine Learning", "Deep Learning", "LiDAR", "Remote Sensing", "Tree Species Classification"]
            for int in interests_keywords:
                if int not in fac['interests']:
                    fac['interests'].append(int)
            
            print(f"✓ Updated: {fac.get('name')} with AI/ML keywords")
            break
    
    if not andrew_id:
        # Add if not found
        add_faculty_member(
            faculty,
            name="Andrew J. Sánchez Meador",
            university_id=university_id,
            department_name=department_name,
            title="Professor of Forest Biometrics and Quantitative Ecology; ERI Executive Director",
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
            departments=departments
        )
        print(f"✓ Added: Andrew J. Sánchez Meador")
    
    # 2. Update Andrea Thode - Already has remote sensing, check if needs more AI/ML
    print("\n" + "="*60)
    print("Checking: Dr. Andrea E. Thode")
    print("="*60)
    
    thode_updated = False
    for fac in existing_nau:
        if "thode" in fac.get('id', '').lower() or "andrea" in fac.get('name', '').lower():
            # Check if already has good AI/ML keywords
            existing_keywords = set(fac.get('ai_ml_keywords', []))
            if "remote sensing" not in ' '.join(existing_keywords).lower():
                fac['ai_ml_keywords'] = list(existing_keywords) + ["remote sensing", "post-fire remote sensing"]
                thode_updated = True
                print(f"✓ Updated: {fac.get('name')} with additional AI/ML keywords")
            else:
                print(f"✓ Already has AI/ML keywords: {fac.get('name')}")
            break
    
    print(f"\n✓ Updated/Checked existing faculty")
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

