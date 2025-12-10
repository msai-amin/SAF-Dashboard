#!/usr/bin/env python3
"""
Script to check/update Clemson University faculty members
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
    
    university_id = "univ-clemson-university"
    department_name = "Department of Forestry and Environmental Conservation"
    
    print(f"\nChecking Clemson University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_clemson = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_clemson)} existing faculty members:")
    for fac in existing_clemson:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Title: {fac.get('title', 'N/A')}")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print(f"    Topics: {fac.get('topics', [])}")
        print()
    
    # Based on web search results:
    # - Brian Ritter: Lecturer/Extension (GIS/RS/UAV)
    #   - Has ai_ml_keywords: UAV data extraction
    #   - Topics: gis, remote-sensing, uav-drone
    #   - Already AI-tagged
    
    # - Christopher Post: Professor (GIS & Remote Sensing)
    #   - Has ai_ml_keywords: LiDAR, UAV mapping
    #   - Topics: gis, remote-sensing, uav-drone
    #   - Already AI-tagged
    
    print("\n⚠️  Analysis:")
    print("   - Found 2 faculty members (with duplicates)")
    print("   - Both have geospatial/GIS/remote sensing expertise")
    print("   - Both have ai_ml_keywords populated (AI-tagged)")
    print("   - Web searches did not find explicit AI/ML research")
    print("   - University has strong AI/ML infrastructure (AIRISE, Watt AI, Data Lab)")
    print()
    print("   Recommendation: Faculty are already AI-tagged due to ai_ml_keywords.")
    print("   No explicit AI/ML research evidence found, but geospatial work may use ML.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Check if they would be filtered as AI-tagged
    # Note: We can't import the filter here, but based on the logic,
    # having ai_ml_keywords makes them AI-tagged
    ai_tagged = [f for f in existing_clemson if f.get('ai_ml_keywords') and len(f.get('ai_ml_keywords', [])) > 0]
    print(f"\nAI-tagged faculty count (has ai_ml_keywords): {len(ai_tagged)}")
    if ai_tagged:
        print("AI-tagged faculty:")
        for fac in ai_tagged:
            print(f"  - {fac.get('name')} (keywords: {fac.get('ai_ml_keywords', [])})")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

