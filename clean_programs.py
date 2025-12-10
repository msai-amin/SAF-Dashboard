#!/usr/bin/env python3
"""
Specialized program CSV cleaner - handles complex multi-line format
"""

import csv
import re
from pathlib import Path

DB_DIR = Path("DB")
input_file = DB_DIR / "all_programs_extracted.csv"
output_file = DB_DIR / "all_programs_extracted_cleaned.csv"

def extract_program_names(text):
    """Extract program names from markdown formatted text"""
    programs = []
    
    # Look for markdown bold program names
    pattern = r'\*\*([^*]+)\*\*'
    matches = re.findall(pattern, text)
    
    for match in matches:
        cleaned = match.strip()
        # Remove common prefixes/suffixes
        cleaned = re.sub(r'^[|]\s*', '', cleaned)
        cleaned = re.sub(r'\s*[|]\s*$', '', cleaned)
        if cleaned and len(cleaned) > 3:
            programs.append(cleaned)
    
    return programs

def clean_programs():
    """Parse the complex multi-line CSV format"""
    programs = []
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split by lines but preserve quoted content
    lines = []
    current_line = []
    in_quotes = False
    
    for char in content:
        if char == '"':
            in_quotes = not in_quotes
            current_line.append(char)
        elif char == '\n' and not in_quotes:
            if current_line:
                lines.append(''.join(current_line))
                current_line = []
        else:
            current_line.append(char)
    
    if current_line:
        lines.append(''.join(current_line))
    
    # Process lines
    i = 1  # Skip header
    while i < len(lines):
        line = lines[i].strip()
        
        # Check if this is a program ID line
        if line.startswith('prog:') and not line.endswith(':--'):
            # Extract program ID and university info
            parts = line.split(',')
            if len(parts) >= 4:
                prog_id = parts[0].strip().strip('"')
                univ_id = parts[2].strip().strip('"') if len(parts) > 2 else ""
                univ_name = parts[3].strip().strip('"') if len(parts) > 3 else ""
                
                # Look ahead for program names in markdown format
                program_names = []
                j = i + 1
                while j < len(lines) and j < i + 20:  # Look ahead up to 20 lines
                    next_line = lines[j]
                    
                    # Check if we hit the next program or separator
                    if next_line.startswith('prog:') or next_line.strip() == 'prog:cal-poly-san-luis-obispo:--':
                        break
                    
                    # Extract program names from this line
                    names = extract_program_names(next_line)
                    program_names.extend(names)
                    
                    # Also check if this line has university info (end of entry)
                    if univ_id in next_line and univ_name in next_line:
                        # Extract any remaining names
                        names = extract_program_names(next_line)
                        program_names.extend(names)
                        break
                    
                    j += 1
                
                # Create program entry
                if program_names:
                    # Group programs by level (BS, MS, PhD, etc.)
                    program_text = ' | '.join(program_names[:10])  # Limit to 10 programs
                else:
                    # Fallback: use a simplified version of the ID
                    program_text = prog_id.split(':')[-1].replace('-', ' ').title()
                
                programs.append({
                    'id': prog_id,
                    'name': program_text[:500],  # Limit length
                    'university_id': univ_id,
                    'university_name': univ_name
                })
        
        i += 1
    
    # Write cleaned CSV
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(['id', 'name', 'university_id', 'university_name'])
        for prog in programs:
            writer.writerow([
                prog['id'],
                prog['name'],
                prog['university_id'],
                prog['university_name']
            ])
    
    print(f"✓ Cleaned {len(programs)} programs")
    return programs

if __name__ == "__main__":
    clean_programs()

