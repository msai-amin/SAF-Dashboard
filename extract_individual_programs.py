#!/usr/bin/env python3
"""
Extract individual programs from grouped program entries.
This script adds individual program rows while preserving the original grouped entries.
"""

import csv
import re
from pathlib import Path
from collections import defaultdict

DB_DIR = Path("DB")
DASHBOARD_DB_DIR = Path("dashboard/public/DB")

def normalize_program_name_to_id(name):
    """Convert a program name to a valid program ID"""
    # Remove common prefixes and suffixes
    name = re.sub(r'^[|]\s*', '', name)
    name = re.sub(r'\s*[|]\s*$', '', name)
    
    # Extract the core program name (e.g., "B.S. Forestry" -> "b-s-forestry")
    # Remove degree level markers but keep them in a normalized form
    name = re.sub(r'\([^)]*\)', '', name)  # Remove parenthetical notes
    name = re.sub(r'SAF-accredited', '', name, flags=re.IGNORECASE)
    name = re.sub(r'TWS-accredited', '', name, flags=re.IGNORECASE)
    name = re.sub(r'ABET-accredited', '', name, flags=re.IGNORECASE)
    
    # Normalize to lowercase, replace spaces and special chars with hyphens
    normalized = name.lower()
    normalized = re.sub(r'[^\w\s-]', '', normalized)  # Remove special chars except hyphens
    normalized = re.sub(r'\s+', '-', normalized)  # Spaces to hyphens
    normalized = re.sub(r'-+', '-', normalized)  # Multiple hyphens to single
    normalized = normalized.strip('-')  # Remove leading/trailing hyphens
    
    # Handle common degree level abbreviations
    normalized = re.sub(r'^b-s-', 'b-s-', normalized)
    normalized = re.sub(r'^m-s-', 'm-s-', normalized)
    normalized = re.sub(r'^ph-d-', 'ph-d-', normalized)
    normalized = re.sub(r'^m-f-', 'm-f-', normalized)
    normalized = re.sub(r'^m-f-r-', 'm-f-r-', normalized)
    normalized = re.sub(r'^m-e-m-', 'm-e-m-', normalized)
    normalized = re.sub(r'^m-n-r-', 'm-n-r-', normalized)
    
    return normalized

def extract_individual_programs(text):
    """Extract individual program names from grouped program text"""
    programs = []
    
    # Split by pipe separator (common in grouped entries)
    if '|' in text:
        parts = text.split('|')
        for part in parts:
            part = part.strip()
            if part and len(part) > 5:
                # Remove markdown formatting
                part = re.sub(r'\*\*([^*]+)\*\*', r'\1', part)
                part = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', part)  # Remove markdown links
                programs.append(part.strip())
    else:
        # Try to find program names in markdown format
        matches = re.findall(r'\*\*([^*]+)\*\*', text)
        if matches:
            programs.extend([m.strip() for m in matches if len(m.strip()) > 5])
        else:
            # Single program, use the text itself
            cleaned = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
            cleaned = cleaned.strip()
            if cleaned and len(cleaned) > 5:
                programs.append(cleaned)
    
    return programs

def process_programs_file():
    """Process the programs CSV and extract individual programs"""
    input_file = DASHBOARD_DB_DIR / "all_programs_extracted_cleaned.csv"
    output_file = DASHBOARD_DB_DIR / "all_programs_extracted_cleaned.csv"
    
    if not input_file.exists():
        print(f"Error: {input_file} not found")
        return
    
    programs = []
    individual_programs = []
    seen_ids = set()
    
    # Read existing programs
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            prog_id = row['id'].strip()
            name = row['name'].strip()
            univ_id = row['university_id'].strip()
            univ_name = row['university_name'].strip()
            
            # Keep all original entries
            programs.append({
                'id': prog_id,
                'name': name,
                'university_id': univ_id,
                'university_name': univ_name
            })
            seen_ids.add(prog_id)
            
            # If this is a grouped entry (has :-- or multiple programs separated by |)
            if prog_id.endswith(':--') or '|' in name:
                # Extract individual programs
                individual_progs = extract_individual_programs(name)
                
                for prog_name in individual_progs:
                    # Generate ID for this individual program
                    prog_suffix = normalize_program_name_to_id(prog_name)
                    new_id = f"{prog_id.replace(':--', '')}:{prog_suffix}"
                    
                    # Avoid duplicates
                    if new_id not in seen_ids and prog_suffix:
                        seen_ids.add(new_id)
                        individual_programs.append({
                            'id': new_id,
                            'name': prog_name,
                            'university_id': univ_id,
                            'university_name': univ_name
                        })
    
    # Combine original and individual programs
    all_programs = programs + individual_programs
    
    # Write back to file
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'name', 'university_id', 'university_name'])
        writer.writeheader()
        for prog in all_programs:
            writer.writerow(prog)
    
    print(f"✓ Processed programs file")
    print(f"  - Original entries: {len(programs)}")
    print(f"  - Individual programs extracted: {len(individual_programs)}")
    print(f"  - Total entries: {len(all_programs)}")
    print(f"  - Output written to: {output_file}")
    
    # Show some examples
    if individual_programs:
        print(f"\n  Examples of extracted individual programs:")
        for prog in individual_programs[:5]:
            print(f"    - {prog['id']}: {prog['name'][:60]}...")
    
    return len(individual_programs)

def main():
    print("Extracting individual programs from grouped entries...\n")
    count = process_programs_file()
    print(f"\n✓ Done! Extracted {count} individual program entries.")
    print("\nNote: Original grouped entries are preserved.")
    print("Individual programs are added as new rows with proper IDs.")

if __name__ == "__main__":
    main()

