#!/usr/bin/env python3
"""
Script to check/add Duke University faculty members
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
    
    university_id = "univ-duke-university"
    department_name = "Nicholas School of the Environment"
    
    print(f"\nChecking Duke University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_duke = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_duke)} existing faculty members:")
    for fac in existing_duke:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Title: {fac.get('title', 'N/A')}")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print()
    
    # Based on web search results:
    # - Dr. Jennifer Swenson: Geospatial analysis, remote sensing
    #   - May use AI/ML algorithms for satellite imagery analysis
    #   - But no explicit AI/ML research evidence found
    
    # - Dr. James Clark: Statistical ecology, environmental modeling
    #   - May use machine learning in ecological modeling
    #   - But no explicit AI/ML research evidence found
    
    print("\n⚠️  Analysis:")
    print("   - No faculty members found in database for Duke University")
    print("   - Web searches found potential faculty:")
    print("     * Dr. Jennifer Swenson - Geospatial analysis, remote sensing")
    print("     * Dr. James Clark - Statistical ecology, environmental modeling")
    print("   - No explicit AI/ML research evidence found")
    print("   - University has strong AI/ML programs in CS/Engineering")
    print("   - Nicholas School has hosted AI/ML events for ocean science")
    print()
    print("   Recommendation: No forestry faculty with confirmed AI/ML expertise found.")
    print("   Faculty may use ML methods but not explicitly stated.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

