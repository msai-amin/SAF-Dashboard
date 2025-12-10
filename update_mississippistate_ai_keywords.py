#!/usr/bin/env python3
"""
Script to update Mississippi State University faculty members
with more specific AI/ML keywords based on web search results.
"""

import json
from pathlib import Path

DB_DIR = Path("dashboard/public/DB")

def main():
    print("Loading faculty data...")
    faculty_file = DB_DIR / "faculty_complete_cleaned.json"
    with open(faculty_file, 'r', encoding='utf-8') as f:
        faculty = json.load(f)
    
    print(f"\nUpdating AI/ML keywords for specific faculty...")
    print("="*60)
    
    updates = 0
    
    # Update Adriana Costa - computer vision, automated wood identification
    for fac in faculty:
        if fac.get('university_id') == 'univ-mississippi-state-university' and 'Costa' in fac.get('name', ''):
            print(f"\n✓ Updating: {fac.get('name')}")
            print(f"  Current ai_ml_keywords: {fac.get('ai_ml_keywords', [])}")
            fac['expertise'] = [
                "Automated Wood Identification",
                "Computer Vision",
                "DNA-based Wood Identification",
                "Forensic Wood Science",
                "Wood Anatomy",
                "Remote Sensing",
                "GIS"
            ]
            fac['interests'] = [
                "Computer Vision",
                "Automated Wood Identification",
                "DNA-based Wood Identification",
                "Forensic Wood Science",
                "Wood Anatomy",
                "Remote Sensing",
                "GIS"
            ]
            fac['ai_ml_keywords'] = [
                "computer vision",
                "automated wood identification",
                "remote sensing",
                "gis"
            ]
            print(f"  Updated ai_ml_keywords: {fac['ai_ml_keywords']}")
            updates += 1
    
    # Update Guiming Wang - applied data science and machine learning
    for fac in faculty:
        if fac.get('university_id') == 'univ-mississippi-state-university' and 'Wang' in fac.get('name', ''):
            print(f"\n✓ Updating: {fac.get('name')}")
            print(f"  Current ai_ml_keywords: {fac.get('ai_ml_keywords', [])}")
            fac['expertise'] = [
                "Wildlife Ecology",
                "Applied Data Science",
                "Machine Learning",
                "Quantitative Wildlife Ecology",
                "Spatial Analysis",
                "Population Modeling",
                "Statistical Modeling"
            ]
            fac['interests'] = [
                "Wildlife Ecology",
                "Applied Data Science",
                "Machine Learning",
                "Quantitative Wildlife Ecology",
                "Spatial Analysis",
                "Population Modeling",
                "Statistical Modeling"
            ]
            fac['ai_ml_keywords'] = [
                "applied data science",
                "machine learning",
                "statistical modeling",
                "population modeling",
                "spatial analysis"
            ]
            print(f"  Updated ai_ml_keywords: {fac['ai_ml_keywords']}")
            updates += 1
    
    print(f"\n✓ Updated {updates} faculty members")
    
    with open(faculty_file, 'w', encoding='utf-8') as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)
    
    print("\n✓ Faculty data saved!")

if __name__ == "__main__":
    main()

