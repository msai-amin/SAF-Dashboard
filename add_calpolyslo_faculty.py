#!/usr/bin/env python3
"""
Script to check/update Cal Poly San Luis Obispo faculty members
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
    
    university_id = "univ-cal-poly-san-luis-obispo"
    department_name = "College of Agriculture, Food & Environmental Sciences"
    
    print(f"\nChecking Cal Poly San Luis Obispo faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_calpoly = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_calpoly)} existing faculty members:")
    for fac in existing_calpoly:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Title: {fac.get('title', 'N/A')}")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print(f"    Topics: {fac.get('topics', [])}")
        print()
    
    # Based on web search results:
    # - Dr. Aakash Ahamed: Assistant Professor of Geospatial Sciences
    #   - Has ai_ml_keywords: mobile sensing, drones, satellite imagery
    #   - Topics: remote-sensing, uav-drone, gis
    #   - But no explicit AI/ML in expertise or interests
    #   - May need to check if he uses ML methods
    
    # - David Yun: Lecturer (GIS & IT)
    #   - Has ai_ml_keywords: geospatial IT, GIS instruction
    #   - Topics: gis
    #   - Not explicitly AI/ML research
    
    print("\n⚠️  Analysis:")
    print("   - Found 2 faculty members (Aakash Ahamed, David Yun)")
    print("   - Both have geospatial/GIS expertise")
    print("   - Ahamed has ai_ml_keywords but no explicit AI/ML in expertise")
    print("   - Web searches did not find explicit AI/ML research")
    print("   - University has AI/ML programs in Computer Science")
    print()
    print("   Recommendation: Review if geospatial/GIS work qualifies for AI-tagging.")
    print("   Current entries have ai_ml_keywords but may not be explicitly AI/ML research.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Check if they would be filtered as AI-tagged
    from dashboard.src.utils.aiFacultyFilter import isAITaggedFaculty
    ai_tagged = [f for f in existing_calpoly if isAITaggedFaculty(f)]
    print(f"\nAI-tagged faculty count: {len(ai_tagged)}")
    if ai_tagged:
        print("AI-tagged faculty:")
        for fac in ai_tagged:
            print(f"  - {fac.get('name')} (has ai_ml_keywords: {fac.get('ai_ml_keywords', [])})")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

