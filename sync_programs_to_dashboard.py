#!/usr/bin/env python3
"""
Sync programs from DB/validated/programs.csv to dashboard/public/DB/validated/programs.csv

This script ensures that all programs in the source file are present in the dashboard file.
It should be run whenever programs are updated in the source file.
"""

import csv
from pathlib import Path
from collections import defaultdict

SOURCE_FILE = Path("DB/validated/programs.csv")
DASHBOARD_FILE = Path("dashboard/public/DB/validated/programs.csv")
FIELDNAMES = ['id', 'name', 'university_id', 'university_name']

def sync_programs():
    """Sync programs from source to dashboard."""
    print("=== Syncing Programs from Source to Dashboard ===\n")
    
    # Read source programs
    if not SOURCE_FILE.exists():
        print(f"❌ Error: Source file not found: {SOURCE_FILE}")
        return False
    
    with open(SOURCE_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        source_programs = list(reader)
    
    print(f"Source file: {len(source_programs)} programs")
    
    # Read dashboard programs
    if not DASHBOARD_FILE.exists():
        print(f"⚠️  Dashboard file not found, creating new file: {DASHBOARD_FILE}")
        dashboard_programs = []
    else:
        with open(DASHBOARD_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            dashboard_programs = list(reader)
    
    print(f"Dashboard file: {len(dashboard_programs)} programs")
    
    # Create lookup by ID
    dashboard_by_id = {p.get('id'): p for p in dashboard_programs}
    
    # Find missing and updated programs
    added = 0
    updated = 0
    added_programs = []
    
    for source_prog in source_programs:
        prog_id = source_prog.get('id')
        if not prog_id:
            continue
            
        if prog_id in dashboard_by_id:
            # Check if content is different
            source_name = source_prog.get('name', '')
            dash_name = dashboard_by_id[prog_id].get('name', '')
            if source_name != dash_name:
                # Update existing
                dashboard_by_id[prog_id] = source_prog
                updated += 1
        else:
            # Add new
            dashboard_programs.append(source_prog)
            dashboard_by_id[prog_id] = source_prog
            added += 1
            added_programs.append(source_prog)
            univ_id = source_prog.get('university_id', 'unknown')
            print(f"  ➕ Adding: {source_prog.get('name', '')[:70]}... ({univ_id})")
    
    # Write back
    DASHBOARD_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DASHBOARD_FILE, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for p in dashboard_programs:
            row = {k: p.get(k, '') for k in FIELDNAMES}
            writer.writerow(row)
    
    print(f"\n=== Sync Complete ===")
    print(f"✅ Added: {added} programs")
    print(f"🔄 Updated: {updated} programs")
    print(f"📊 Total programs in dashboard: {len(dashboard_programs)}")
    print(f"📊 Total programs in source: {len(source_programs)}")
    
    # Verify by university
    print(f"\n=== Verification by University ===")
    source_by_univ = defaultdict(list)
    dashboard_by_univ = defaultdict(list)
    
    for prog in source_programs:
        univ_id = prog.get('university_id', '')
        if univ_id:
            source_by_univ[univ_id].append(prog)
    
    for prog in dashboard_programs:
        univ_id = prog.get('university_id', '')
        if univ_id:
            dashboard_by_univ[univ_id].append(prog)
    
    all_synced = True
    issues = []
    for univ_id in sorted(source_by_univ.keys()):
        source_count = len(source_by_univ[univ_id])
        dashboard_count = len(dashboard_by_univ.get(univ_id, []))
        if source_count != dashboard_count:
            all_synced = False
            issues.append((univ_id, source_count, dashboard_count))
            print(f"⚠️  {univ_id}: Source={source_count}, Dashboard={dashboard_count}")
    
    if all_synced:
        print("✅ All universities are in sync!")
    else:
        print(f"\n⚠️  {len(issues)} universities still have mismatches")
    
    return True

if __name__ == "__main__":
    success = sync_programs()
    exit(0 if success else 1)

