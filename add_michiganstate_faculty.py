#!/usr/bin/env python3
"""
Script to update Michigan State University faculty members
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
    save_faculty
)

def main():
    print("Loading existing data...")
    faculty = load_existing_faculty()
    departments = load_departments()
    
    university_id = "univ-michigan-state-university"
    
    print(f"\nUpdating Michigan State University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_msu = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_msu)} existing faculty members")
    
    updates_made = 0
    
    # Update Andrew Finley - has "Data Science" in interests
    # "Data Science" is in AI_KEYWORDS, so should be AI-tagged
    # Adding explicit ai_ml_keywords for clarity
    for fac in faculty:
        if fac.get('id') == 'fac-michigan-state-university-andrew-finley':
            print(f"\n✓ Updating: {fac.get('name')}")
            print(f"  Current interests: {fac.get('interests', [])}")
            
            # Add ai_ml_keywords based on interests
            if 'Data Science' in fac.get('interests', []):
                fac['ai_ml_keywords'] = ['data science', 'spatial statistics', 'bayesian modeling']
                print(f"  Added ai_ml_keywords: {fac['ai_ml_keywords']}")
                updates_made += 1
    
    # Note: Phoebe Zarnetske has "Species distribution models" which often use ML
    # but web searches did not confirm explicit AI/ML research
    # Decision: Do not add AI/ML keywords without explicit confirmation
    
    print(f"\n✓ Made updates to {updates_made} faculty member(s)")
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    save_faculty(faculty)
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()
