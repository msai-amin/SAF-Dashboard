#!/usr/bin/env python3
"""
Script to systematically review UBC Forestry faculty profiles for AI/ML expertise.
This script will help track which faculty have been reviewed and their findings.
"""

import json
from pathlib import Path
from typing import List, Dict, Optional

# Faculty list from the directory (first batch visible)
FACULTY_LIST = [
    "Ahmed, Suborna",
    "Aitken, Sally",
    "Alila, Younes",
    "Almas, Andrew",
    "Andrews-Key, Sheri",
    "Atleo, Tara",
    "Avramidis, Stavros",
    "Barbeito, Ignacio",
    "Barron, Sara",
    "Benson-Amram, Sarah",
    "Bett, Nolan",
    "Boedhihartono, Agni Klintuni",
    "Bohlmann, Jörg",
    "Booker, Tom",
    "Brooks, Carellin",
    "Bulkan, Janette",
    # ... more to be added as we review
]

# Faculty with confirmed AI/ML expertise from web search
CONFIRMED_AI_ML = [
    {
        "name": "Nicholas Coops",
        "title": "Professor and Canada Research Chair in Remote Sensing",
        "department": "Forest Resources Management",
        "ai_ml_keywords": ["remote sensing", "forest inventory", "ecosystem modeling", "AI", "ML"],
        "research_areas": ["Remote Sensing", "Forest Inventory", "Ecosystem Modeling"],
        "url": "https://mufl.forestry.ubc.ca/faculty/"
    },
    {
        "name": "Paul Pickell",
        "title": "Assistant Professor of Teaching in Forest Resources Management",
        "department": "Forest Resources Management",
        "ai_ml_keywords": ["deep learning", "artificial intelligence", "geospatial data", "wildfire hazards"],
        "research_areas": ["Deep Learning", "AI", "Geospatial Data", "Wildfire Monitoring"],
        "url": "https://mufl.forestry.ubc.ca/faculty/"
    },
    {
        "name": "Sarah Gergel",
        "title": "Associate Professor and Assistant Dean of Diversity and Inclusion",
        "department": "Forest Resources Management",
        "ai_ml_keywords": ["high-resolution image analysis", "satellite imagery", "aerial photographs", "AI", "ML"],
        "research_areas": ["Remote Sensing", "Image Analysis", "Spatial Analysis"],
        "url": "https://mufl.forestry.ubc.ca/faculty/"
    },
    {
        "name": "Bianca Eskelson",
        "title": "Assistant Professor in Forest Measurements and Biometrics",
        "department": "Forest Resources Management",
        "ai_ml_keywords": ["spatial copula models", "nearest neighbor imputation", "statistical methods", "machine learning"],
        "research_areas": ["Forest Measurements", "Biometrics", "Statistical Modeling", "Spatial Analysis"],
        "url": "https://mufl.forestry.ubc.ca/faculty/"
    }
]

def save_review_progress(faculty_data: List[Dict], output_file: str = "ubc_faculty_review_progress.json"):
    """Save review progress to JSON file"""
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(faculty_data, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    print("UBC Forestry Faculty Review Tracker")
    print("=" * 60)
    print(f"Total faculty to review: 76")
    print(f"Confirmed AI/ML faculty found: {len(CONFIRMED_AI_ML)}")
    print("\nConfirmed AI/ML Faculty:")
    for i, faculty in enumerate(CONFIRMED_AI_ML, 1):
        print(f"\n{i}. {faculty['name']}")
        print(f"   Title: {faculty['title']}")
        print(f"   Department: {faculty['department']}")
        print(f"   AI/ML Keywords: {', '.join(faculty['ai_ml_keywords'])}")
    
    # Save confirmed faculty
    save_review_progress(CONFIRMED_AI_ML, "ubc_confirmed_ai_ml_faculty.json")
    print(f"\n✓ Saved confirmed AI/ML faculty to ubc_confirmed_ai_ml_faculty.json")

