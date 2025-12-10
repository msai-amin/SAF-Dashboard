#!/usr/bin/env python3
"""
Script to update/add Auburn University faculty members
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
    
    university_id = "univ-auburn-university"
    department_name = "Department of Forestry"
    
    print(f"\nUpdating Auburn University faculty members...")
    print("="*60)
    
    # Find existing faculty
    existing_auburn = [f for f in faculty if f.get('university_id') == university_id]
    print(f"\nFound {len(existing_auburn)} existing faculty members:")
    for fac in existing_auburn:
        print(f"  - {fac.get('name')} ({fac.get('id')})")
        print(f"    Expertise: {fac.get('expertise', [])}")
        print(f"    Interests: {fac.get('interests', [])}")
        print(f"    AI/ML Keywords: {fac.get('ai_ml_keywords', [])}")
        print()
    
    # Based on web search results, update faculty with AI/ML expertise
    updates_made = False
    
    for fac in existing_auburn:
        fac_id = fac.get('id')
        name = fac.get('name')
        updated = False
        
        # 1. Dr. Lana L. Narine - Assistant Professor of Geospatial Analytics
        # Machine learning and deep learning for forest sustainability
        if 'narine' in fac_id.lower():
            if not fac.get('expertise'):
                fac['expertise'] = []
            if 'Machine Learning' not in fac.get('expertise', []):
                fac['expertise'].append('Machine Learning')
            if 'Deep Learning' not in fac.get('expertise', []):
                fac['expertise'].append('Deep Learning')
            if not fac.get('ai_ml_keywords'):
                fac['ai_ml_keywords'] = []
            if 'deep learning' not in [k.lower() for k in fac.get('ai_ml_keywords', [])]:
                fac['ai_ml_keywords'].extend(['machine learning', 'deep learning', 'geospatial analytics'])
            if not fac.get('title'):
                fac['title'] = 'Assistant Professor of Geospatial Analytics'
            updated = True
            print(f"✓ Updated: {name} - Added ML/DL expertise")
        
        # 2. Dr. Sanjiv Kumar - Associate Professor of Earth System Modeling
        # AI and big data for soil moisture forecasting
        elif 'kumar' in fac_id.lower() and 'sanjiv' in fac_id.lower():
            if not fac.get('expertise'):
                fac['expertise'] = []
            if 'Artificial Intelligence' not in fac.get('expertise', []):
                fac['expertise'].append('Artificial Intelligence')
            if 'Machine Learning' not in fac.get('expertise', []):
                fac['expertise'].append('Machine Learning')
            if not fac.get('ai_ml_keywords'):
                fac['ai_ml_keywords'] = []
            if 'artificial intelligence' not in [k.lower() for k in fac.get('ai_ml_keywords', [])]:
                fac['ai_ml_keywords'].extend(['artificial intelligence', 'machine learning', 'big data', 'earth system modeling'])
            if not fac.get('title'):
                fac['title'] = 'Associate Professor of Earth System Modeling and Observation'
            updated = True
            print(f"✓ Updated: {name} - Added AI/ML expertise")
        
        # 3. Dr. Latif Kalin - Clinton-McClure Professor
        # AI for hydrology and salinity prediction
        elif 'kalin' in fac_id.lower():
            if not fac.get('expertise'):
                fac['expertise'] = []
            if 'Artificial Intelligence' not in fac.get('expertise', []):
                fac['expertise'].append('Artificial Intelligence')
            if not fac.get('ai_ml_keywords'):
                fac['ai_ml_keywords'] = []
            if 'artificial intelligence' not in [k.lower() for k in fac.get('ai_ml_keywords', [])]:
                fac['ai_ml_keywords'].extend(['artificial intelligence', 'neural networks', 'hydrologic modeling'])
            if not fac.get('title'):
                fac['title'] = 'Clinton-McClure Professor'
            updated = True
            print(f"✓ Updated: {name} - Added AI expertise (ANN already in interests)")
        
        # 4. Dr. Li An - Solon & Martha Dixon Endowed Professor
        # AI for ecosystem modeling and decision-making
        elif 'li-an' in fac_id.lower() or (fac.get('name') and 'Li An' in fac.get('name')):
            if not fac.get('expertise'):
                fac['expertise'] = []
            if 'Artificial Intelligence' not in fac.get('expertise', []):
                fac['expertise'].append('Artificial Intelligence')
            if not fac.get('ai_ml_keywords'):
                fac['ai_ml_keywords'] = []
            if 'artificial intelligence' not in [k.lower() for k in fac.get('ai_ml_keywords', [])]:
                fac['ai_ml_keywords'].extend(['artificial intelligence', 'ecosystem modeling', 'decision-making'])
            if not fac.get('title'):
                fac['title'] = 'Solon & Martha Dixon Endowed Professor of Ecosystem Modeling'
            updated = True
            print(f"✓ Updated: {name} - Added AI expertise (AI already in interests)")
        
        # 5. Dr. Timothy M. Shearman - Already has Machine Learning in interests
        elif 'shearman' in fac_id.lower():
            if not fac.get('expertise'):
                fac['expertise'] = []
            if 'Machine Learning' not in fac.get('expertise', []):
                fac['expertise'].append('Machine Learning')
            if not fac.get('ai_ml_keywords'):
                fac['ai_ml_keywords'] = []
            if 'machine learning' not in [k.lower() for k in fac.get('ai_ml_keywords', [])]:
                fac['ai_ml_keywords'].append('machine learning')
            updated = True
            print(f"✓ Updated: {name} - Added ML to expertise")
        
        if updated:
            updates_made = True
    
    if not updates_made:
        print("\n⚠️  No updates needed - faculty already have appropriate tags")
    else:
        print(f"\n✓ Made updates to {sum(1 for f in existing_auburn if 'expertise' in f or 'ai_ml_keywords' in f)} faculty members")
    
    print(f"\nCurrent faculty count: {len(faculty)}")
    
    # Save updated faculty
    if updates_made:
        save_faculty(faculty)
        print("\n✓ Faculty data saved!")
    else:
        print("\n⚠️  No changes to save")

if __name__ == "__main__":
    main()

