#!/usr/bin/env python3
"""
Script to check/add Louisiana Tech University faculty members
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
    
    university_id = "univ-louisiana-tech-university"
    department_name = "Department of Forestry"
    
    print(f"\nChecking Louisiana Tech University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_latech = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_latech)} existing faculty members:")
    for fac in existing_latech:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Title: {fac.get('title', 'N/A')}")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print()
    
    # Based on web search results:
    # - Dr. Paul Jackson: Director of School of Agricultural Sciences & Forestry
    #   - Research: Tree seedling nursery management
    #   - No explicit AI/ML evidence found
    
    # - Research project: "Using Machine Learning to Geospatially Predict Submerged Paleo Forests"
    #   - Demonstrates ML application to forestry-related research
    #   - But no specific faculty member identified
    
    # - Dr. Mike O'Neal: Computer Science professor
    #   - Research: AI and machine learning
    #   - But not in Forestry Department
    
    print("\n⚠️  Analysis:")
    print("   - No faculty members found in database for Louisiana Tech")
    print("   - Web searches found:")
    print("     * Dr. Paul Jackson - Director, School of Agricultural Sciences & Forestry")
    print("       Research: Tree seedling nursery management (no AI/ML evidence)")
    print("     * ML research project on submerged paleo forests (no faculty identified)")
    print("     * Dr. Mike O'Neal (Computer Science) - AI/ML expertise (not forestry)")
    print("   - University has interdisciplinary ML research (geospatial, paleo forests)")
    print("   - But no specific forestry faculty with AI/ML research found")
    print()
    print("   Recommendation: No forestry faculty with confirmed AI/ML expertise found.")
    print("   University has ML research projects, but no forestry faculty are explicitly")
    print("   using AI/ML in their research based on available information.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

