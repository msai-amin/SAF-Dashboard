#!/usr/bin/env python3
"""
Script to help update faculty data from web search results.
This script provides a structure for adding/updating faculty members.
"""

import json
import csv
from pathlib import Path
from typing import List, Dict, Optional

DB_DIR = Path("dashboard/public/DB")
VALIDATED_DIR = Path("DB/validated")

def load_existing_faculty() -> List[Dict]:
    """Load existing faculty data"""
    faculty_file = DB_DIR / "faculty_complete_cleaned.json"
    if faculty_file.exists():
        with open(faculty_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def load_universities() -> Dict[str, Dict]:
    """Load universities and create a lookup map"""
    universities = {}
    univ_file = VALIDATED_DIR / "universities.csv"
    if univ_file.exists():
        with open(univ_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                universities[row['id']] = row
    return universities

def load_departments() -> Dict[str, Dict]:
    """Load departments and create a lookup map"""
    departments = {}
    dept_file = VALIDATED_DIR / "departments.json"
    if dept_file.exists():
        with open(dept_file, 'r', encoding='utf-8') as f:
            dept_list = json.load(f)
            for dept in dept_list:
                departments[dept['id']] = dept
    return departments

def generate_faculty_id(name: str, university_id: str) -> str:
    """Generate a consistent faculty ID"""
    # Clean name for ID
    clean_name = name.lower().replace(' ', '-').replace('.', '').replace(',', '')
    clean_name = ''.join(c for c in clean_name if c.isalnum() or c == '-')
    return f"fac:{university_id}:{clean_name}"

def find_department_id(university_id: str, department_name: str, departments: Dict) -> Optional[str]:
    """Find department ID by university and department name"""
    for dept_id, dept in departments.items():
        if dept.get('university_id') == university_id:
            dept_name_lower = dept.get('name', '').lower()
            if department_name.lower() in dept_name_lower or dept_name_lower in department_name.lower():
                return dept_id
    return None

def add_faculty_member(
    faculty_list: List[Dict],
    name: str,
    university_id: str,
    department_name: str,
    expertise: List[str],
    interests: Optional[List[str]] = None,
    ai_ml_keywords: Optional[List[str]] = None,
    title: Optional[str] = None,
    webpage: Optional[str] = None,
    email: Optional[str] = None,
    topics: Optional[List[str]] = None,
    departments: Optional[Dict] = None
) -> bool:
    """Add a new faculty member or update existing one"""
    fac_id = generate_faculty_id(name, university_id)
    
    # Check if already exists
    existing = next((f for f in faculty_list if f['id'] == fac_id), None)
    
    # Find department ID
    department_id = None
    if departments:
        department_id = find_department_id(university_id, department_name, departments)
    
    faculty_data = {
        "id": fac_id,
        "name": name,
        "university_id": university_id,
        "department_id": department_id or f"dept:{university_id}:{department_name.lower().replace(' ', '-')}",
        "expertise": expertise,
        "interests": interests or [],
        "ai_ml_keywords": ai_ml_keywords or [],
        "title": title,
        "webpage": webpage,
        "email": email,
        "topics": topics or []
    }
    
    if existing:
        # Update existing
        existing.update(faculty_data)
        print(f"✓ Updated: {name} ({university_id})")
        return True
    else:
        # Add new
        faculty_list.append(faculty_data)
        print(f"✓ Added: {name} ({university_id})")
        return True

def save_faculty(faculty_list: List[Dict], output_file: Optional[Path] = None):
    """Save faculty data to JSON file"""
    if output_file is None:
        output_file = DB_DIR / "faculty_complete_cleaned.json"
    
    # Sort by university_id, then name
    faculty_list.sort(key=lambda x: (x.get('university_id', ''), x.get('name', '')))
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(faculty_list, f, indent=2, ensure_ascii=False)
    
    print(f"\n✓ Saved {len(faculty_list)} faculty members to {output_file}")

def main():
    """Main function to update faculty data"""
    print("Loading existing data...")
    faculty = load_existing_faculty()
    universities = load_universities()
    departments = load_departments()
    
    print(f"Loaded {len(faculty)} existing faculty members")
    print(f"Loaded {len(universities)} universities")
    print(f"Loaded {len(departments)} departments")
    print("\n" + "="*60)
    print("FACULTY UPDATE TEMPLATE")
    print("="*60)
    print("\nUse this function to add/update faculty:")
    print("""
add_faculty_member(
    faculty,
    name="Faculty Name",
    university_id="univ-university-name",
    department_name="Department Name",
    expertise=["Artificial Intelligence", "Machine Learning", "Data Science"],
    interests=["Forest management", "Remote sensing"],
    ai_ml_keywords=["deep learning", "neural networks"],
    title="Assistant Professor",
    webpage="https://example.com/faculty",
    email="faculty@university.edu",
    topics=["topic:ai", "topic:ml"],
    departments=departments
)
    """)
    
    # Example: Add a test entry (commented out)
    # add_faculty_member(
    #     faculty,
    #     name="Test Faculty",
    #     university_id="univ-colorado-state-university",
    #     department_name="Department of Forest and Rangeland Stewardship",
    #     expertise=["AI", "ML"],
    #     departments=departments
    # )
    
    # Save updated faculty
    # save_faculty(faculty)
    
    print("\nTo add faculty, uncomment the add_faculty_member calls above")
    print("or add new ones based on web search results.")

if __name__ == "__main__":
    main()

