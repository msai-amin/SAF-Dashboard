#!/usr/bin/env python3
"""
Script to add Abraham Baldwin Agricultural College faculty members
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
    
    university_id = "univ-abraham-baldwin-agricultural-college"
    department_name = "Department of Forestry"
    
    print(f"\nAdding ABAC faculty members...")
    print("="*60)
    
    # Based on web search results, I found these faculty members:
    # However, I did not find specific evidence of AI/ML expertise.
    # I'll add them with conservative expertise/interests based on their backgrounds.
    
    # Dr. William F. Moore - Department Head
    # Ph.D. from Clemson, M.S./B.S. from UGA
    # No specific AI/ML evidence found
    # Not adding - no AI/ML expertise
    
    # Dr. Andrew F. Egan - Professor of Forestry
    # Ph.D. from Penn State
    # No specific AI/ML evidence found
    # Not adding - no AI/ML expertise
    
    # Dr. Umesh Chaudhari - Assistant Professor
    # Ph.D. from UGA (which has strong GIS/remote sensing programs)
    # Could potentially have GIS/remote sensing expertise, but no direct evidence
    # Not adding - no confirmed AI/ML expertise
    
    # Dr. Samuel Mensah Opoku - Assistant Professor
    # Ph.D. from Michigan Tech
    # No specific AI/ML evidence found
    # Not adding - no AI/ML expertise
    
    print("\n⚠️  No faculty members with confirmed AI/ML expertise found for ABAC.")
    print("   Based on web searches, the forestry faculty at ABAC focus on")
    print("   traditional forestry and natural resource management.")
    print("   No evidence of AI, ML, remote sensing, GIS, or computational methods.")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    print("\nIf you have additional information about AI/ML expertise,")
    print("you can manually add faculty using the update_faculty_from_web.py script.")
    
    # Uncomment to save (currently no changes)
    # save_faculty(faculty)

if __name__ == "__main__":
    main()

