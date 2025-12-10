#!/usr/bin/env python3
"""
Script to update/add Alabama A&M University faculty members
based on web search results.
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
    
    university_id = "univ-alabama-a-m-university"
    department_name = "Department of Forestry"
    
    print(f"\nChecking/Updating Alabama A&M University faculty members...")
    print("="*60)
    
    # Check existing faculty
    existing_aamu = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_aamu)} existing faculty members:")
    for fac in existing_aamu:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print()
    
    # Based on web search results, I found these faculty members:
    # 1. Dr. Wubishet Tadesse - Professor, Department Chair
    #    - Remote Sensing and GIS
    #    - Already in database
    
    # 2. Dr. Ranjani Kulawardhana - Associate Professor
    #    - Remote Sensing and GIS
    #    - Already in database
    
    # 3. Dr. Yong Wang - Professor
    #    - Wildlife Ecology and Biostatistics
    #    - Already in database
    
    # Note: Remote Sensing and GIS are closely related to AI/ML applications
    # in forestry, but I did not find explicit evidence of AI/ML research.
    # However, modern remote sensing and GIS work often involves ML methods.
    
    print("\n⚠️  Analysis:")
    print("   - Faculty with Remote Sensing/GIS expertise found")
    print("   - No explicit AI/ML research evidence found in web searches")
    print("   - Remote Sensing and GIS fields often use ML methods")
    print("   - University has AI/ML initiatives (Amazon MLU, Meta AI partnership)")
    print()
    print("   Recommendation: Review existing faculty entries to see if")
    print("   they should be tagged with AI/ML keywords based on RS/GIS expertise.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

