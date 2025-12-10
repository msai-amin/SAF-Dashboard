# CSV Relationship Files Validation Summary

## Validation Results

**Date:** Validation completed  
**Total Files:** 8  
**Total Rows:** 111  
**Valid Rows:** 85 (76.6%)  
**Invalid Rows:** 44 (23.4%)

---

## File-by-File Results

### ✅ **relationships_ai_course_analysis.csv**
- **Status:** ✅ **VALID** (100%)
- **Total Rows:** 13
- **Valid:** 13
- **Invalid:** 0
- **Issues:** None

This file contains course data with AI-related information. All course IDs, university IDs, and department IDs are valid.

---

### ⚠️ **relationships_courses_to_programs.csv**
- **Status:** ⚠️ **INVALID** (0% valid relationships)
- **Total Rows:** 15
- **Valid:** 15 (source IDs valid)
- **Invalid:** 15 (target IDs invalid)
- **Issues:** 
  - **All 15 program IDs are missing** from the programs data
  - Programs in CSV use specific names (e.g., `prog:cal-poly-san-luis-obispo:b-s-natural-resources-management`)
  - Programs in data use placeholder format (e.g., `prog:cal-poly-san-luis-obispo:--`)
  - **Root Cause:** The programs data file groups multiple programs together, so individual program IDs don't exist

**Missing Program IDs:**
- `prog:cal-poly-san-luis-obispo:b-s-natural-resources-management` (appears 7 times)
- `prog:university-of-missouri:b-s-forestry` (appears 4 times)
- `prog:northern-arizona-university:b-s-forestry` (appears 3 times)
- `prog:clemson-university:b-s-forest-resource-management` (appears 1 time)

**Recommendation:** Either:
1. Create individual program entries in the programs data file, OR
2. Update the CSV to reference the grouped program IDs (e.g., `prog:cal-poly-san-luis-obispo:--`)

---

### ✅ **relationships_cross_departmental_faculty.csv**
- **Status:** ✅ **VALID** (100%)
- **Total Rows:** 7
- **Valid:** 7
- **Invalid:** 0
- **Issues:** None

All faculty and department IDs are valid.

---

### ⚠️ **relationships_departments_to_universities.csv**
- **Status:** ⚠️ **PARTIALLY VALID** (90%)
- **Total Rows:** 20
- **Valid:** 18
- **Invalid:** 4
- **Issues:**
  - **2 missing department IDs** (truncated names):
    - `dept:north-carolina-state-university:department-of-forestry-and-environm` (row 17)
    - `dept:pennsylvania-state-university:department-of-ecosystem-science-and-m` (row 21)
  - **2 missing university IDs** (incorrect IDs in CSV):
    - `univ-iowa-state-university` (row 12) - Should be `univ-iowa-state`
    - `univ-louisiana-tech-university` (row 13) - Should be `univ-louisiana-tech`
  - **2 missing department IDs** (truncated in CSV):
    - `dept:north-carolina-state-university:department-of-forestry-and-environm` (row 17) - Should be `dept:north-carolina-state-university:department-of-forestry`
    - `dept:pennsylvania-state-university:department-of-ecosystem-science-and-m` (row 21) - Should be `dept:pennsylvania-state-university:department-of-ecosystem-science-and-manag`

**Recommendation:** 
1. Update university IDs: `univ-iowa-state-university` → `univ-iowa-state`, `univ-louisiana-tech-university` → `univ-louisiana-tech`
2. Update department IDs to match the full IDs in the departments file

---

### ✅ **relationships_faculty_to_departments.csv**
- **Status:** ✅ **VALID** (100%)
- **Total Rows:** 13
- **Valid:** 13
- **Invalid:** 0
- **Issues:** None

All faculty and department IDs are valid.

---

### ⚠️ **relationships_programs_to_departments.csv**
- **Status:** ⚠️ **INVALID** (0% valid)
- **Total Rows:** 12
- **Valid:** 0
- **Invalid:** 13
- **Issues:**
  - **12 missing program IDs** (same issue as courses_to_programs.csv)
  - **1 missing department ID** (truncated):
    - `dept:state-university-of-new-york-college-of-environmental-science-and-forestry:department-of-sustainable-resources-manage` (row 5)

**Missing Program IDs:**
- `prog:cal-poly-humboldt:bs-forestry`
- `prog:colorado-state-university:bs-forest-and-rangeland-stewardship-forest-biology`
- `prog:duke-university:master-of-forestry-mf`
- `prog:state-university-of-new-york-college-of-environmental-science-and-forestry:bs-forest-ecosystem-science`
- `prog:university-of-montana:bs-forestry-applied-restoration-forest-operations-`
- `prog:university-of-washington:master-of-forest-resources-forest-management`
- `prog:university-of-wisconsin-stevens-point:bs-forestry`
- `prog:university-of-idaho:ai-ml-undergraduate-certificate`
- `prog:university-of-idaho:gis-certificate`
- `prog:university-of-idaho:ai-ml-graduate-certificate`
- `prog:university-of-idaho:remote-sensing-environment-graduate-certificate`
- `prog:university-of-missouri:gis-certificate`

**Recommendation:** Same as `relationships_courses_to_programs.csv` - need to align program IDs.

---

### ⚠️ **relationships_programs_to_universities.csv**
- **Status:** ⚠️ **INVALID** (0% valid)
- **Total Rows:** 12
- **Valid:** 0
- **Invalid:** 12
- **Issues:**
  - **All 12 program IDs are missing** (same issue as above)

**Missing Program IDs:** Same list as `relationships_programs_to_departments.csv`

**Recommendation:** Same as above - need to align program IDs.

---

### ✅ **relationships_research_centers_to_universities.csv**
- **Status:** ✅ **VALID** (100%)
- **Total Rows:** 19
- **Valid:** 19
- **Invalid:** 0
- **Issues:** None

All research center and university IDs are valid.

---

## Summary of Issues

### Critical Issues (Must Fix)

1. **Program ID Mismatch (39 rows affected)**
   - Programs in CSV files use specific program names
   - Programs in data file use `:--` placeholder format
   - Affects: `relationships_courses_to_programs.csv`, `relationships_programs_to_departments.csv`, `relationships_programs_to_universities.csv`

### Minor Issues (Should Fix)

2. **Truncated Department IDs (3 rows)**
   - Department names are truncated in CSV files
   - Need to check full department IDs in departments file

3. **University ID Mismatch (2 rows)**
   - `univ-iowa-state-university` should be `univ-iowa-state`
   - `univ-louisiana-tech-university` should be `univ-louisiana-tech`

---

## Recommendations

### Immediate Actions

1. **Fix Program IDs:**
   - Option A: Update CSV files to use placeholder program IDs (e.g., `prog:cal-poly-san-luis-obispo:--`)
   - Option B: Create individual program entries in the programs data file

2. **Fix Truncated Department IDs:**
   - Check the full department IDs in `departments_cleaned_aligned.json`
   - Update CSV files with complete department IDs

3. **Verify University IDs:**
   - Check if `univ-iowa-state-university` and `univ-louisiana-tech-university` exist
   - Update to correct IDs if they differ

### Data Quality Notes

- **4 files are 100% valid:** `relationships_ai_course_analysis.csv`, `relationships_cross_departmental_faculty.csv`, `relationships_faculty_to_departments.csv`, `relationships_research_centers_to_universities.csv`
- **4 files have issues:** All related to program IDs or truncated department/university IDs
- **Overall validation rate:** 76.6% (85/111 rows valid)

---

## Next Steps

1. Review and fix program ID mismatches
2. Fix truncated department and university IDs
3. Re-run validation after fixes
4. Update dashboard to use validated relationship files

