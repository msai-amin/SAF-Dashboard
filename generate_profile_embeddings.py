#!/usr/bin/env python3
"""
Generate embeddings for university AI readiness profile markdown files.
Uses sentence-transformers to create semantic embeddings for each profile.
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple
import sys

try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
except ImportError:
    print("Error: sentence-transformers and numpy are required.")
    print("Install with: pip install sentence-transformers numpy")
    sys.exit(1)

# Configuration
PROFILES_DIR = Path("DB/university-profiles")
OUTPUT_FILE = Path("DB/validated/profile_embeddings.json")
VALIDATED_DIR = Path("DB/validated")
UNIVERSITIES_CSV = VALIDATED_DIR / "universities.csv"

# Use a lightweight, fast model that works well for semantic search
MODEL_NAME = "all-MiniLM-L6-v2"  # 384 dimensions, fast and good quality

def load_university_mapping() -> Dict[str, str]:
    """Load university ID to name mapping from CSV"""
    import csv
    mapping = {}
    if UNIVERSITIES_CSV.exists():
        with open(UNIVERSITIES_CSV, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                mapping[row['id']] = row['name']
    return mapping

def chunk_profile_by_sections(content: str) -> List[Dict[str, str]]:
    """
    Split profile into chunks by markdown sections (## headers).
    Each chunk includes the section title and its content.
    """
    chunks = []
    lines = content.split('\n')
    current_section = "Introduction"
    current_content = []
    
    for line in lines:
        # Check for markdown headers (## or ###)
        if line.startswith('##'):
            # Save previous chunk
            if current_content:
                chunks.append({
                    "section": current_section,
                    "text": '\n'.join(current_content).strip()
                })
            # Start new chunk
            current_section = line.lstrip('#').strip()
            current_content = [line]  # Include header in chunk
        else:
            current_content.append(line)
    
    # Add final chunk
    if current_content:
        chunks.append({
            "section": current_section,
            "text": '\n'.join(current_content).strip()
        })
    
    return chunks

def normalize_profile_filename(name: str) -> str:
    """Normalize university name to match profile filename"""
    # Remove common prefixes/suffixes
    name = name.strip()
    # Handle special cases
    special_cases = {
        "University of California, Berkeley": "University of California-Berkeley",
        "University of Arkansas at Monticello": "University of Arkansas at Monticello ",
        "State University of New York College of Environmental Science and Forestry": "State University of New York - ESF",
        "University of Massachusetts Amherst": "UMass Amherst",
        "Southern University and A&M College": "Southern University A&M College",
    }
    return special_cases.get(name, name)

def find_profile_file(university_name: str) -> Path:
    """Find the profile markdown file for a university"""
    normalized = normalize_profile_filename(university_name)
    
    # Try exact match
    exact_file = PROFILES_DIR / f"{normalized}.md"
    if exact_file.exists():
        return exact_file
    
    # Try lowercase kebab-case
    kebab = normalized.lower().replace(' ', '-').replace('&', 'and').replace("'", '').replace('.', '')
    kebab_file = PROFILES_DIR / f"{kebab}.md"
    if kebab_file.exists():
        return kebab_file
    
    # Try to find by partial match
    for profile_file in PROFILES_DIR.glob("*.md"):
        if normalized.lower() in profile_file.stem.lower() or profile_file.stem.lower() in normalized.lower():
            return profile_file
    
    return None

def main():
    print("=" * 60)
    print("Generating Embeddings for University AI Readiness Profiles")
    print("=" * 60)
    print()
    
    # Load university mapping
    print("Loading university mapping...")
    university_mapping = load_university_mapping()
    print(f"Found {len(university_mapping)} universities")
    print()
    
    # Initialize model
    print(f"Loading embedding model: {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)
    print(f"Model loaded. Embedding dimension: {model.get_sentence_embedding_dimension()}")
    print()
    
    # Process profiles
    embeddings_data: Dict[str, Dict] = {}
    processed = 0
    skipped = 0
    
    print("Processing profiles...")
    for university_id, university_name in university_mapping.items():
        profile_file = find_profile_file(university_name)
        
        if not profile_file or not profile_file.exists():
            print(f"⚠ Skipping {university_name}: profile file not found")
            skipped += 1
            continue
        
        try:
            # Read profile content
            with open(profile_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if not content.strip():
                print(f"⚠ Skipping {university_name}: empty profile")
                skipped += 1
                continue
            
            # Chunk by sections
            chunks = chunk_profile_by_sections(content)
            
            # Generate embeddings
            # Full profile embedding
            full_embedding = model.encode(content, normalize_embeddings=True).tolist()
            
            # Chunk embeddings
            chunk_embeddings = []
            for chunk in chunks:
                chunk_text = chunk["text"]
                if len(chunk_text.strip()) < 10:  # Skip very short chunks
                    continue
                
                chunk_embedding = model.encode(chunk_text, normalize_embeddings=True).tolist()
                chunk_embeddings.append({
                    "section": chunk["section"],
                    "text": chunk_text[:500],  # Store first 500 chars for preview
                    "embedding": chunk_embedding
                })
            
            embeddings_data[university_id] = {
                "university_name": university_name,
                "profile_file": profile_file.name,
                "embedding": full_embedding,
                "chunks": chunk_embeddings,
                "chunk_count": len(chunk_embeddings)
            }
            
            processed += 1
            print(f"✓ Processed {university_name} ({len(chunks)} chunks)")
            
        except Exception as e:
            print(f"✗ Error processing {university_name}: {e}")
            skipped += 1
            continue
    
    print()
    print("=" * 60)
    print(f"Processing complete: {processed} processed, {skipped} skipped")
    print()
    
    # Save embeddings
    print(f"Saving embeddings to {OUTPUT_FILE}...")
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(embeddings_data, f, indent=2, ensure_ascii=False)
    
    # Calculate file size
    file_size = OUTPUT_FILE.stat().st_size
    file_size_mb = file_size / (1024 * 1024)
    
    print(f"✓ Embeddings saved successfully")
    print(f"  File size: {file_size_mb:.2f} MB")
    print(f"  Universities: {len(embeddings_data)}")
    print(f"  Total chunks: {sum(d['chunk_count'] for d in embeddings_data.values())}")
    print()
    print("=" * 60)
    print("Next steps:")
    print("1. Copy profile_embeddings.json to dashboard/public/DB/validated/")
    print("2. Implement embedding loader service in dashboard")
    print("3. Implement semantic search service")
    print("=" * 60)

if __name__ == "__main__":
    main()

