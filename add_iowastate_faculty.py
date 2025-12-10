#!/usr/bin/env python3
"""
Script to check/add Iowa State University faculty members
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
    
    university_id = "univ-iowa-state-university"
    department_name = "Department of Natural Resource Ecology and Management"
    
    print(f"\nChecking Iowa State University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_iastate = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_iastate)} existing faculty members:")
    for fac in existing_iastate:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Title: {fac.get('title', 'N/A')}")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print()
    
    # Based on web search results:
    # - No forestry faculty with explicit AI/ML expertise found
    # - University has strong AI/ML programs in agriculture (Arti Singh - ML for plant phenotyping)
    # - AI/ML courses and programs available
    # - But no specific forestry faculty using AI/ML
    
    print("\n⚠️  Analysis:")
    print("   - No faculty members found in database for Iowa State University")
    print("   - Web searches did not find explicit AI/ML expertise in forestry department")
    print("   - University has strong AI/ML programs:")
    print("     * Arti Singh (Agronomy) - ML for plant phenotyping, InsectNet")
    print("     * Soumik Sarkar (Mechanical Engineering) - Cyber-agricultural systems")
    print("     * Undergraduate Minor in AI")
    print("     * Scientific Machine Learning courses")
    print("   - But no forestry-specific AI/ML research found")
    print()
    print("   Recommendation: No forestry faculty with confirmed AI/ML expertise found.")
    print("   University has AI/ML resources, but no forestry faculty are explicitly")
    print("   using AI/ML in their research based on available information.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

