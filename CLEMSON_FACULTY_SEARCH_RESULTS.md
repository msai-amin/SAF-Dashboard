# Clemson University - Faculty Search Results

**Date:** December 7, 2025  
**University ID:** `univ-clemson-university`  
**Department:** Department of Forestry and Environmental Conservation (`dept:clemson-university:forestry`)

## Faculty Members Found

### 1. Brian Ritter ✅ IN DATABASE
- **Title:** Lecturer / Extension (GIS/RS/UAV)
- **Status:** ✅ Already in database (2 entries - duplicates)
- **Database Entries:**
  - ID 1: `fac:clemson:brian-ritter`
  - ID 2: `fac:clemson:ritter` (duplicate)
- **Current Data:**
  - Expertise: (empty)
  - Interests: (empty)
  - AI/ML Keywords: `['UAV data extraction']`
  - Topics: `['topic:gis', 'topic:remote-sensing', 'topic:uav-drone']` or `['topic:rs']`
  - Webpage: https://www.clemson.edu/cafls/faculty_staff/profiles/britter
- **AI/ML Expertise:** ⚠️ Indirect (UAV data extraction may use ML)
- **Notes:** 
  - Has `ai_ml_keywords` populated, which makes them AI-tagged per filter logic
  - Web searches did not find explicit AI/ML research publications
  - UAV data extraction often uses ML methods, but not confirmed

### 2. Christopher Post ✅ IN DATABASE
- **Title:** Professor (GIS & Remote Sensing)
- **Status:** ✅ Already in database (2 entries - duplicates)
- **Database Entries:**
  - ID 1: `fac:clemson:christopher-post`
  - ID 2: `fac:clemson:post` (duplicate)
- **Current Data:**
  - Expertise: (empty)
  - Interests: (empty)
  - AI/ML Keywords: `['LiDAR', 'UAV mapping']`
  - Topics: `['topic:gis', 'topic:remote-sensing', 'topic:uav-drone']` or `['topic:rs']`
  - Webpage: https://www.clemson.edu/cafls/faculty_staff/profiles/cpost
- **AI/ML Expertise:** ⚠️ Indirect (LiDAR/UAV mapping may use ML)
- **Notes:**
  - Has `ai_ml_keywords` populated, which makes them AI-tagged per filter logic
  - Web searches did not find explicit AI/ML research publications
  - LiDAR and UAV mapping often use ML methods, but not confirmed

## Additional Faculty Mentioned (Not Confirmed at Clemson)

### Dr. Donald Hagan
- **Research:** Forest structure and composition dynamics
- **Methods:** Statistical, spatial, and machine learning methods
- **Data:** UAV, LiDAR, field data
- **Status:** ⚠️ Mentioned in search results but not confirmed as Clemson faculty
- **Notes:** Search results may have confused with University of Washington faculty

### Dr. Nilesh Timilsina
- **Research:** Forest structure and composition dynamics
- **Methods:** Machine learning methods
- **Data:** UAV, LiDAR, multispectral, satellite data
- **Status:** ⚠️ Mentioned in search results but not confirmed as Clemson faculty
- **Notes:** Search results may have confused with University of Washington faculty

## University AI/ML Infrastructure

Clemson University has extensive AI/ML infrastructure and programs:

### 1. Artificial Intelligence Research Institute for Science and Engineering (AIRISE)
- **Status:** Active research institute
- **Faculty:** Over 90 faculty members from 30+ disciplines
- **Director:** Dr. Feng Luo (Professor, School of Computing)
- **Focus Areas:** Advanced manufacturing, materials sciences, bioinformatics, cyberinfrastructure, intelligent transportation
- **Source:** [AIRISE Website](https://www.clemson.edu/cecas/research/airise/index.html)

### 2. Watt AI Program
- **Status:** Active since 2017
- **Collaboration:** Students and faculty from 20+ academic departments
- **Courses:** Creative Inquiry course on applied AI methodology
- **Topics:** IBM Watson, cloud computing, machine learning, statistical reasoning
- **Source:** [Watt AI Website](https://watt-ai.github.io/about/)

### 3. Clemson Data Lab
- **Status:** Active
- **Focus:** Advanced machine learning and AI across interdisciplinary domains
- **Services:** Training on analytics software platforms and AI methods
- **Source:** [Clemson Data Lab](https://cecas.clemson.edu/datalab/)

### 4. Applied Machine Learning Support (CCIT)
- **Director:** Dr. Carl Ehrett
- **Specializations:** Machine learning, NLP, large language models, computer vision, social media analysis, data augmentation
- **Services:** Consultations, workshops, training resources
- **Source:** [CCIT AI/ML Support](https://www.clemson.edu/ccit/research/service-areas/aiml.html)

## Search Methodology

1. Navigated to Clemson University website: https://www.clemson.edu
2. Searched for Department of Forestry and Environmental Conservation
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
4. **Geospatial Focus:** Both faculty focus on GIS/remote sensing/UAV, which may use ML but not confirmed
5. **Strong Infrastructure:** University has excellent AI/ML infrastructure (AIRISE, Watt AI, Data Lab)
6. **Duplicate Entries:** Need to clean up duplicate faculty entries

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
- `fac:clemson:brian-ritter` and `fac:clemson:ritter` (same person)
- `fac:clemson:christopher-post` and `fac:clemson:post` (same person)

**Recommendation:** Clean up duplicate entries to avoid double-counting.

## Next Steps

1. ✅ **Current Status:** Faculty are AI-tagged due to `ai_ml_keywords`
2. ⚠️ **Data Quality:** Consider removing duplicate entries
3. 📋 **Future:** Monitor for explicit AI/ML research publications
4. 🔍 **Verification:** Check faculty webpages for research details
5. 🤝 **Collaboration:** University has strong AI/ML infrastructure for potential collaborations

