#!/usr/bin/env python3
"""
Script to check/add Cal Poly Humboldt faculty members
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
    
    university_id = "univ-cal-poly-humboldt"
    department_name = "Department of Forestry, Fire & Rangeland Management"
    
    print(f"\nChecking Cal Poly Humboldt faculty members...")
    print("="*60)
    
    # Check existing faculty
    existing_humboldt = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_humboldt)} existing faculty members:")
    for fac in existing_humboldt:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print()
    
    # Based on web search results:
    # - No explicit AI/ML expertise found in Forestry Department
    # - University has AI/ML initiatives (NVIDIA supercomputers, ML certificate)
    # - Faculty in other departments (Math, CS) have AI/ML expertise
    # - No forestry faculty with confirmed AI/ML research found
    
    print("\n⚠️  Analysis:")
    print("   - No faculty members found in database for Cal Poly Humboldt")
    print("   - Web searches did not find explicit AI/ML expertise in Forestry Department")
    print("   - University has strong AI/ML infrastructure (NVIDIA supercomputers)")
    print("   - Machine Learning Certificate program available")
    print("   - AI/ML expertise exists in other departments (Math, CS)")
    print()
    print("   Recommendation: No forestry faculty with confirmed AI/ML expertise found.")
    print("   The university has AI/ML resources, but no forestry faculty are explicitly")
    print("   using AI/ML in their research based on available information.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

