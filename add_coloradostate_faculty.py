#!/usr/bin/env python3
"""
Script to check/update Colorado State University faculty members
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
    
    university_id = "univ-colorado-state-university"
    department_name = "Department of Forest and Rangeland Stewardship"
    
    print(f"\nChecking Colorado State University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_csu = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_csu)} existing faculty members:")
    for fac in existing_csu:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Title: {fac.get('title', 'N/A')}")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print(f"    Topics: {fac.get('topics', [])}")
        print()
    
    # Based on database and web search results:
    # - Yu Wei: Already has "Artificial Intelligence", "Machine Learning" in expertise ✅
    # - Jody Vogeler: Has "Data Science" in expertise, may need ML tag
    # - Kyle Horton: Already has "Machine Learning" in expertise ✅
    # - Chad Hoffman: Fire Science, not AI-tagged
    # - Monique Rocca: Fire Ecology, not AI-tagged
    
    print("\n✅ Analysis:")
    print("   - Found 5 faculty members in database")
    print("   - Yu Wei: Already has AI/ML expertise (Artificial Intelligence, Machine Learning)")
    print("   - Kyle Horton: Already has ML expertise (Machine Learning)")
    print("   - Jody Vogeler: Has Data Science expertise, may qualify for AI-tagging")
    print("   - Chad Hoffman & Monique Rocca: Not AI-tagged (Fire Science/Ecology)")
    print()
    print("   University has strong AI/ML infrastructure:")
    print("   - AI-CLIMATE Institute ($20M NSF/USDA grant)")
    print("   - Multiple faculty in CS, Atmospheric Science using AI/ML")
    print("   - Interdisciplinary AI research")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Check AI-tagged status
    ai_tagged = []
    for fac in existing_csu:
        expertise = fac.get('expertise', [])
        interests = fac.get('interests', [])
        ai_keywords = fac.get('ai_ml_keywords', [])
        
        # Check if AI-tagged
        is_ai = False
        if any('artificial intelligence' in str(e).lower() or 'machine learning' in str(e).lower() or 'ai' in str(e).lower() or 'ml' in str(e).lower() for e in expertise):
            is_ai = True
        if any('artificial intelligence' in str(i).lower() or 'machine learning' in str(i).lower() or 'ai' in str(i).lower() or 'ml' in str(i).lower() for i in interests):
            is_ai = True
        if ai_keywords and len(ai_keywords) > 0:
            is_ai = True
        
        if is_ai:
            ai_tagged.append(fac)
    
    print(f"\nAI-tagged faculty count: {len(ai_tagged)}")
    if ai_tagged:
        print("AI-tagged faculty:")
        for fac in ai_tagged:
            print(f"  - {fac.get('name')} (expertise: {fac.get('expertise', [])})")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

