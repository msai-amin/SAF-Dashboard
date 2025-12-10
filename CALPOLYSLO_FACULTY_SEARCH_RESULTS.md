# Cal Poly San Luis Obispo - Faculty Search Results

**Date:** December 7, 2025  
**University ID:** `univ-cal-poly-san-luis-obispo`  
**Department:** College of Agriculture, Food & Environmental Sciences (`dept:cal-poly-san-luis-obispo:college-of-agriculture-food-and-environm`)

## Faculty Members Found

### 1. Dr. Aakash Ahamed ✅ IN DATABASE
- **Title:** Assistant Professor of Geospatial Sciences
- **Status:** ✅ Already in database (2 entries - duplicates)
- **Database Entries:**
  - ID 1: `fac:calpoly-slo:aakash-ahamed`
  - ID 2: `fac:calpoly:ahamed` (duplicate)
- **Current Data:**
  - Expertise: (empty)
  - Interests: (empty)
  - AI/ML Keywords: `['mobile sensing', 'drones', 'satellite imagery']` or `['drones', 'satellite imagery', 'geospatial']`
  - Topics: `['topic:remote-sensing', 'topic:uav-drone', 'topic:gis']` or `['topic:rs']`
  - Webpage: https://nres.calpoly.edu/dr-aakash-ahamed
- **AI/ML Expertise:** ⚠️ Indirect (Geospatial/Remote Sensing may use ML)
- **Notes:** 
  - Has `ai_ml_keywords` populated, which makes them AI-tagged per filter logic
  - Web searches did not find explicit AI/ML research publications
  - Geospatial sciences and remote sensing often use ML methods, but not confirmed

### 2. David Yun ✅ IN DATABASE
- **Title:** Lecturer (GIS & IT)
- **Status:** ✅ Already in database (2 entries - duplicates)
- **Database Entries:**
  - ID 1: `fac:calpoly-slo:david-yun`
  - ID 2: `fac:calpoly:yun` (duplicate)
- **Current Data:**
  - Expertise: (empty)
  - Interests: (empty)
  - AI/ML Keywords: `['geospatial IT', 'GIS instruction']`
  - Topics: `['topic:gis']` or `[]`
  - Webpage: https://nres.calpoly.edu/mr-david-yun
- **AI/ML Expertise:** ⚠️ Indirect (GIS instruction, not research)
- **Notes:**
  - Has `ai_ml_keywords` populated, which makes them AI-tagged per filter logic
  - Lecturer position, focuses on GIS instruction
  - Not explicitly AI/ML research

## University AI/ML Infrastructure

Cal Poly SLO has strong AI/ML programs, but primarily in Computer Science:

### 1. AI and Machine Learning Concentration
- **Status:** Available within Computer Science major
- **Courses:** Knowledge Discovery from Data, Artificial Intelligence, Deep Learning
- **Source:** [Cal Poly Catalog](https://catalog.calpoly.edu/collegesandprograms/collegeofengineering/computersciencesoftwareengineering/bscomputerscience/artificial-intelligence-and-machine-learning-concentration/)

### 2. Computer Science Faculty with AI/ML Expertise
- **Dr. Paul Anderson:** Associate Professor, Director of Data Science Research Group
  - Research: Data mining, AI, machine learning (biomedical applications)
- **Dr. Alex Dekhtyar:** Professor
  - Research: Databases, data science, applied machine learning
  - Cross-disciplinary projects in bioinformatics, kinesiology, digital humanities

### 3. Interdisciplinary Initiatives
- **BEACoN Research Projects:** AI/ML applications across disciplines
- **Institute for Advanced Technology and Public Policy (IATPP):** AI applications in public policy and environmental issues
- **CS + AI Club:** Student organization focusing on ML problem-solving

## Search Methodology

1. Navigated to Cal Poly SLO website: https://www.calpoly.edu
2. Searched for Natural Resources Management and Environmental Sciences Department
3. Found existing faculty in database
4. Web searched for individual faculty research interests
5. Searched specifically for AI/ML, remote sensing, GIS keywords
6. Checked university-wide AI/ML programs

## Analysis

**Result:** ⚠️ **2 faculty members in database with ai_ml_keywords, but no explicit AI/ML research evidence**

### Key Findings:

1. **Existing Faculty:** 4 entries (2 faculty members, each with 2 duplicate entries)
2. **AI-Tagged Status:** Both faculty members have `ai_ml_keywords` populated
   - Per filter logic: `if (faculty.ai_ml_keywords && Array.isArray(faculty.ai_ml_keywords) && faculty.ai_ml_keywords.length > 0) { return true; }`
   - Therefore, they ARE currently AI-tagged
3. **No Explicit AI/ML Research:** Web searches did not find explicit AI/ML research publications
4. **Geospatial Focus:** Both faculty focus on geospatial sciences/GIS, which may use ML but not confirmed
5. **Duplicate Entries:** Need to clean up duplicate faculty entries

### Recommendation

**Option 1: Keep Current Status (Recommended)**
- Faculty already have `ai_ml_keywords` and are AI-tagged
- Geospatial/remote sensing work may use ML methods
- No changes needed

**Option 2: Remove AI Tags (Conservative)**
- Remove `ai_ml_keywords` if no explicit AI/ML research found
- Would remove them from AI-tagged faculty counts
- More conservative approach

**Option 3: Add Explicit AI/ML Expertise**
- Add "Machine Learning" or "Artificial Intelligence" to expertise fields
- Only if explicit research evidence found
- Currently no evidence found

### Data Quality Issue

**Duplicate Entries Found:**
- `fac:calpoly-slo:aakash-ahamed` and `fac:calpoly:ahamed` (same person)
- `fac:calpoly-slo:david-yun` and `fac:calpoly:yun` (same person)

**Recommendation:** Clean up duplicate entries to avoid double-counting.

## Next Steps

1. ✅ **Current Status:** Faculty are AI-tagged due to `ai_ml_keywords`
2. ⚠️ **Data Quality:** Consider removing duplicate entries
3. 📋 **Future:** Monitor for explicit AI/ML research publications
4. 🔍 **Verification:** Check faculty webpages for research details

