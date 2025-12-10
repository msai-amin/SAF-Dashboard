# Program ID Fix Guide

## Summary

The `all_programs_extracted.csv` file has been updated to include **281 individual program entries** extracted from grouped entries. This preserves all original data while adding individual program rows with proper IDs.

## What Was Done

1. **Extracted Individual Programs**: Created 281 new program entries from grouped entries
2. **Preserved Original Data**: All 57 original grouped entries are still in the file
3. **Total Programs**: Now 338 program entries (57 original + 281 individual)

## Current Status

### ✅ Fixed
- Individual programs now have their own rows with proper IDs
- Original grouped entries preserved for backward compatibility

### ⚠️ Still Needs Manual Fix

Some program IDs in relationship CSV files don't match the extracted program IDs. You have two options:

#### Option 1: Update Relationship CSV Files (Recommended)
Update the relationship CSV files to use the correct program IDs from the programs file.

#### Option 2: Add Missing Program IDs
Add the missing program IDs to the programs file if they represent programs that should exist.

## Missing Program IDs

The following program IDs are referenced in relationship CSV files but don't exist in the programs data:

1. `prog:cal-poly-san-luis-obispo:b-s-natural-resources-management`
2. `prog:colorado-state-university:bs-forest-and-rangeland-stewardship-forest-biology`
3. `prog:state-university-of-new-york-college-of-environmental-science-and-forestry:bs-forest-ecosystem-science`
4. `prog:university-of-idaho:remote-sensing-environment-graduate-certificate`
5. `prog:university-of-montana:bs-forestry-applied-restoration-forest-operations-`
6. `prog:university-of-washington:master-of-forest-resources-forest-management`

## How to Fix

### Step 1: Check if Programs Exist with Different IDs

Run this to find similar program names:
```bash
python3 fix_program_id_mapping.py
```

This will create `dashboard/public/DB/program_id_mapping.csv` with suggested mappings.

### Step 2: Update Relationship CSV Files

Once you have the correct program IDs, update the relationship CSV files:

1. `relationships_courses_to_programs.csv` - Update `target_id` column
2. `relationships_programs_to_departments.csv` - Update `source_id` column  
3. `relationships_programs_to_universities.csv` - Update `source_id` column

### Step 3: Re-validate

Run the validation script again:
```bash
python3 validate_csv_relationships.py
```

## Data Preservation

✅ **No data loss**: All original program entries are preserved
✅ **Backward compatible**: Existing code using grouped program IDs will still work
✅ **Enhanced**: Individual programs can now be referenced directly

## Files Modified

- `dashboard/public/DB/all_programs_extracted_cleaned.csv` - Added 281 individual program entries
- `dashboard/public/DB/program_id_mapping.csv` - Created mapping file for review

## Next Steps

1. Review `program_id_mapping.csv` to see suggested ID mappings
2. Either:
   - Update relationship CSV files with correct program IDs, OR
   - Add missing program entries to the programs file
3. Re-run validation to confirm all IDs match

