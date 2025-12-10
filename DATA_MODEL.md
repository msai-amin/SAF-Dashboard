# SAF AI Dashboard - Data Model Documentation

## Overview
This document describes the data model for the SAF AI Dashboard, which tracks universities, their forestry programs, faculty, courses, research centers, and relationships between these entities.

## Entity Types

### 1. Universities
**File:** `universities-with-geolocation..csv`
**Count:** 51 universities
**ID Format:** `univ-{university-name}`

**Key Fields:**
- `id`: Unique identifier
- `name`: University name
- `region`: Geographic region (e.g., "Southeast (Region 4)")
- `state`: US state or province
- `control`: Public, Private, or Tribal
- `land_grant`: Boolean indicating land-grant status
- `is_saf_accredited`: Boolean for SAF accreditation
- `latitude`, `longitude`: Geographic coordinates

**Relationships:**
- HAS_DEPARTMENT → Departments
- HAS_PROGRAM → Programs
- HAS_FACULTY → Faculty
- HAS_COURSE → Courses
- HAS_RESEARCH_CENTER → Research Centers

### 2. Departments
**File:** `departments_cleaned_aligned.json`
**Count:** 558 departments
**ID Format:** `dept:{university-id}:{department-name}`

**Key Fields:**
- `id`: Unique identifier
- `name`: Department name
- `university_id`: Reference to University
- `code`: Department code (optional)

**Relationships:**
- BELONGS_TO_UNIVERSITY → University
- OFFERS_PROGRAM → Programs
- HAS_FACULTY → Faculty
- OFFERS_COURSE → Courses

### 3. Programs
**File:** `all_programs_extracted_cleaned.csv`
**Count:** 57 program entries (may contain multiple programs per entry)
**ID Format:** `prog:{university-id}:{program-name}`

**Key Fields:**
- `id`: Unique identifier
- `name`: Program name(s) - may contain multiple programs separated by "|"
- `university_id`: Reference to University
- `university_name`: University name (denormalized)

**Note:** Each entry may represent multiple related programs (e.g., all undergraduate programs for a university).

### 4. Courses
**File:** `courses.json`
**Count:** 1,190 courses
**ID Format:** `course:{university-id}:{dept}:{code}`

**Key Fields:**
- `id`: Unique identifier
- `title`: Course title
- `full_code`: Full course code (e.g., "NR 218")
- `university_id`: Reference to University
- `department_id`: Reference to Department
- `ai_related`: Boolean indicating AI/ML relevance
- `ai_tags`: Array of AI-related tags (e.g., ["GIS", "Remote Sensing"])
- `cross_listed`: Boolean for cross-listed courses
- `offered_by_forestry_unit`: Boolean

**Relationships:**
- OFFERED_BY_UNIVERSITY → University
- OFFERED_BY_DEPARTMENT → Department
- TAUGHT_BY_FACULTY → Faculty (via relationships)

### 5. Faculty
**File:** `faculty_complete_cleaned.json`
**Count:** 143 faculty members
**ID Format:** `fac-{name}` or `fac:{university-id}:{name}`

**Key Fields:**
- `id`: Unique identifier
- `name`: Faculty member name
- `university_id`: Reference to University
- `department_id`: Reference to Department
- `expertise`: Array of expertise areas
- `interests`: Array of research interests
- `ai_ml_keywords`: Array of AI/ML keywords
- `title`: Job title (optional)
- `webpage`: Personal webpage (optional)
- `email`: Email address (optional)
- `topics`: Array of research topics (optional)

**Relationships:**
- MEMBER_OF → Department
- AFFILIATED_WITH → University
- TEACHES → Courses

### 6. Research Centers
**File:** `research_centers_complete.json`
**Count:** 74 research centers
**ID Format:** `center-{university-id}-{center-name}`

**Key Fields:**
- `id`: Unique identifier
- `name`: Research center name
- `focus`: Primary focus area
- `tags`: Array of tags (e.g., ["AI", "Machine Learning", "Data Science"])
- `university_id`: Reference to University

**Relationships:**
- AFFILIATED_WITH → University
- HAS_FACULTY → Faculty (via relationships)

### 7. Relationships
**File:** `relationships_validated.json`
**Count:** 2,142 valid relationships
**Format:** Graph edges with start/end nodes

**Relationship Types:**
- `HAS_DEPARTMENT`: University → Department
- `HAS_PROGRAM`: University → Program
- `OFFERS_PROGRAM`: Department → Program
- `MEMBER_OF`: Faculty → Department
- `TEACHES`: Faculty → Course
- `AFFILIATED_WITH`: Faculty/ResearchCenter → University
- `HAS_COURSE`: University/Department → Course
- `OFFERS_COURSE`: Department → Course

**Structure:**
```json
{
  "start_id": "entity-id",
  "end_id": "entity-id",
  "type": "RELATIONSHIP_TYPE",
  "properties": {}
}
```

## Data Quality

### Validation Results
- **Valid Relationships:** 2,142
- **Invalid Relationships:** 63 (mostly truncated IDs in original data)
- **Data Completeness:**
  - Universities: 100% (51/51)
  - Departments: 100% (558/558)
  - Programs: ~90% (57 entries, some may contain multiple programs)
  - Courses: 100% (1,190/1,190)
  - Faculty: 100% (143/143)
  - Research Centers: 100% (74/74)

### Known Issues
1. Some program entries contain multiple programs grouped together
2. Some relationship IDs are truncated in the original data (63 invalid relationships)
3. Some faculty entries have incomplete expertise/interests data
4. Program CSV had complex multi-line formatting that required specialized parsing

## Data Files

### Original Files
- `universities-with-geolocation..csv` - University data with geolocation
- `all_programs_extracted.csv` - Programs (complex format)
- `courses.json` - Course catalog
- `departments_cleaned_aligned.json` - Department information
- `faculty_complete.json` - Faculty data
- `research_centers_complete.json` - Research centers
- `relationships.json` - Entity relationships

### Cleaned Files
- `all_programs_extracted_cleaned.csv` - Cleaned programs
- `faculty_complete_cleaned.json` - Cleaned faculty data
- `relationships_validated.json` - Validated relationships
- `validation_report.json` - Validation summary
- `data_model_schema.json` - Complete schema definition

## Usage for Dashboard

### Recommended Queries
1. **Find all AI-related courses at a university**
   - Filter courses by `university_id` and `ai_related = true`

2. **Find faculty with specific expertise**
   - Filter faculty by `expertise` or `ai_ml_keywords` arrays

3. **Get all programs for a university**
   - Filter programs by `university_id`

4. **Find research centers by focus**
   - Filter research centers by `focus` or `tags`

5. **Navigate relationships**
   - Use `relationships_validated.json` to traverse entity connections

### Dashboard Features
- **Geographic Map:** Display universities with markers using lat/long
- **Network Graph:** Visualize relationships between entities
- **Search & Filter:** By university, department, expertise, AI tags
- **Statistics:** Counts by region, expertise areas, AI-related courses
- **Detail Views:** University profiles with all related entities

## Data Cleaning Process

The data was cleaned using `clean_data.py` and `clean_programs.py`:
1. Programs CSV was parsed to handle complex multi-line format
2. Faculty data was deduplicated and standardized
3. Relationships were validated against entity IDs
4. Truncated IDs were attempted to be fixed (some remain invalid)
5. All data was preserved with minimal loss

## Next Steps

1. **Dashboard Implementation:**
   - Load cleaned JSON/CSV files
   - Create API endpoints or direct data access
   - Build visualization components
   - Implement search and filtering

2. **Data Enhancement:**
   - Fix remaining invalid relationships
   - Split grouped program entries if needed
   - Add missing faculty expertise/interests data
   - Validate all entity references

3. **Performance:**
   - Consider indexing for large datasets
   - Implement pagination for large result sets
   - Cache frequently accessed data

