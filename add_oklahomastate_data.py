#!/usr/bin/env python3
"""
Script to add missing data for Oklahoma State University:
- Department: Natural Resource Ecology and Management (NREM)
- Programs
- Courses (if available)
"""

import csv
import json
from pathlib import Path
from typing import List, Dict

VALIDATED_DIR = Path('DB/validated')

def load_departments() -> List[Dict]:
    """Load existing departments"""
    dept_file = VALIDATED_DIR / "departments.json"
    if dept_file.exists():
        with open(dept_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_departments(departments: List[Dict]):
    """Save departments to JSON"""
    dept_file = VALIDATED_DIR / "departments.json"
    with open(dept_file, 'w', encoding='utf-8') as f:
        json.dump(departments, f, indent=2, ensure_ascii=False)
    print(f"✓ Saved {len(departments)} departments to {dept_file}")

def load_programs() -> List[Dict]:
    """Load existing programs"""
    prog_file = VALIDATED_DIR / "programs.csv"
    if prog_file.exists():
        with open(prog_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    return []

def save_programs(programs: List[Dict]):
    """Save programs to CSV"""
    prog_file = VALIDATED_DIR / "programs.csv"
    fieldnames = ['id', 'name', 'university_id', 'university_name']
    with open(prog_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(programs)
    print(f"✓ Saved {len(programs)} programs to {prog_file}")

def load_courses() -> List[Dict]:
    """Load existing courses"""
    course_file = VALIDATED_DIR / "courses.json"
    if course_file.exists():
        with open(course_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_courses(courses: List[Dict]):
    """Save courses to JSON"""
    course_file = VALIDATED_DIR / "courses.json"
    with open(course_file, 'w', encoding='utf-8') as f:
        json.dump(courses, f, indent=2, ensure_ascii=False)
    print(f"✓ Saved {len(courses)} courses to {course_file}")

def load_research_centers() -> List[Dict]:
    """Load existing research centers"""
    center_file = VALIDATED_DIR / "research_centers.json"
    if center_file.exists():
        with open(center_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_research_centers(centers: List[Dict]):
    """Save research centers to JSON"""
    center_file = VALIDATED_DIR / "research_centers.json"
    with open(center_file, 'w', encoding='utf-8') as f:
        json.dump(centers, f, indent=2, ensure_ascii=False)
    print(f"✓ Saved {len(centers)} research centers to {center_file}")

def main():
    print("Loading existing data...")
    departments = load_departments()
    programs = load_programs()
    courses = load_courses()
    research_centers = load_research_centers()
    
    university_id = "univ-oklahoma-state-university"
    university_name = "Oklahoma State University"
    
    print(f"\n=== Adding Department ===")
    # Check if department already exists
    dept_id = "dept:univ-oklahoma-state-university:natural-resource-ecology-management"
    existing_dept = next((d for d in departments if d.get('id') == dept_id), None)
    
    if existing_dept:
        print(f"Department already exists: {existing_dept.get('name')}")
    else:
        new_dept = {
            "id": dept_id,
            "name": "Department of Natural Resource Ecology and Management",
            "code": "NREM",
            "university_id": university_id
        }
        departments.append(new_dept)
        print(f"✓ Added department: {new_dept['name']}")
    
    print(f"\n=== Adding Programs ===")
    # Check existing programs
    existing_progs = [p for p in programs if p.get('university_id') == university_id]
    if existing_progs:
        print(f"Found {len(existing_progs)} existing programs, skipping...")
    else:
        new_programs = [
            {
                'id': 'prog:oklahoma-state-university:bs-natural-resource-ecology-management',
                'name': 'B.S. Natural Resource Ecology and Management (SAF-accredited)',
                'university_id': university_id,
                'university_name': university_name
            },
            {
                'id': 'prog:oklahoma-state-university:ms-natural-resource-ecology-management',
                'name': 'M.S. Natural Resource Ecology and Management',
                'university_id': university_id,
                'university_name': university_name
            },
            {
                'id': 'prog:oklahoma-state-university:phd-natural-resource-ecology-management',
                'name': 'Ph.D. Natural Resource Ecology and Management',
                'university_id': university_id,
                'university_name': university_name
            },
        ]
        
        for prog in new_programs:
            programs.append(prog)
            print(f"✓ Added program: {prog['name']}")
    
    print(f"\n=== Checking Courses ===")
    existing_courses = [c for c in courses if c.get('university_id') == university_id]
    print(f"Found {len(existing_courses)} existing courses for Oklahoma State University")
    if len(existing_courses) == 0:
        print("Note: No courses found. You may need to add courses manually based on the curriculum.")
    
    print(f"\n=== Checking Research Centers ===")
    existing_centers = [c for c in research_centers if c.get('university_id') == university_id]
    print(f"Found {len(existing_centers)} existing research centers for Oklahoma State University")
    if len(existing_centers) == 0:
        print("Note: No research centers found. You may need to add research centers manually.")
    
    # Save all data
    print(f"\n=== Saving Data ===")
    save_departments(departments)
    save_programs(programs)
    save_courses(courses)
    save_research_centers(research_centers)
    
    print(f"\n✓ Data update complete!")
    print(f"\nSummary:")
    print(f"  - Departments: {len([d for d in departments if d.get('university_id') == university_id])}")
    print(f"  - Programs: {len([p for p in programs if p.get('university_id') == university_id])}")
    print(f"  - Courses: {len([c for c in courses if c.get('university_id') == university_id])}")
    print(f"  - Research Centers: {len([c for c in research_centers if c.get('university_id') == university_id])}")

if __name__ == "__main__":
    main()

