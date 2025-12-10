# Faculty Update Guide

## Overview
This guide helps systematically update forestry faculty with AI/ML expertise for each university in the SAF AI Dashboard.

## Current Status
- **Total faculty in dataset**: 143
- **AI-tagged faculty**: 31
- **Universities with AI-tagged faculty**: 12

## Update Process

### Step 1: Identify Target Universities
Review the list of 51 universities and prioritize those with:
- Large forestry programs
- Known AI/ML research programs
- Missing or incomplete faculty data

### Step 2: Search Strategy
For each university, search for:
1. "[University Name] forestry department faculty"
2. "[University Name] forestry AI machine learning"
3. "[University Name] forestry remote sensing GIS"
4. "[University Name] forestry data science"

### Step 3: Extract Faculty Information
For each faculty member found, collect:
- **Name**: Full name
- **Title**: Professor, Associate Professor, Assistant Professor, etc.
- **Department**: Exact department name
- **Expertise**: List of expertise areas (especially AI/ML related)
- **Research Interests**: Research focus areas
- **AI/ML Keywords**: Specific AI/ML technologies
- **Webpage**: Faculty profile URL
- **Email**: Contact email (if available)

### Step 4: Update Data File
Use the `update_faculty_from_web.py` script or manually edit `dashboard/public/DB/faculty_complete_cleaned.json`

## Faculty Data Structure

```json
{
  "id": "fac:{university-id}:{name-slug}",
  "name": "Faculty Name",
  "university_id": "univ-university-name",
  "department_id": "dept:{university-id}:{department-name}",
  "expertise": ["Artificial Intelligence", "Machine Learning", "Data Science"],
  "interests": ["Forest management", "Remote sensing"],
  "ai_ml_keywords": ["deep learning", "neural networks"],
  "title": "Assistant Professor",
  "webpage": "https://example.com/faculty",
  "email": "faculty@university.edu",
  "topics": ["topic:ai", "topic:ml"]
}
```

## AI-Tag Criteria
A faculty member should be included if they have:
- **Expertise** containing: "Artificial Intelligence", "AI", "Machine Learning", "ML", "Data Science", "Computer Vision", "Deep Learning", "Neural Networks", etc.
- **Interests** containing AI-related terms
- **ai_ml_keywords** array populated
- **topics** array containing "topic:ai" or "topic:ml"

## Priority Universities for Updates

### High Priority (Known to have AI/ML forestry faculty):
1. Colorado State University
2. University of Tennessee
3. Auburn University
4. Oregon State University
5. University of Georgia
6. Michigan State University
7. Clemson University
8. Northern Arizona University
9. Cal Poly San Luis Obispo
10. University of Vermont

### Medium Priority:
- Universities with large forestry programs
- Land-grant universities
- Universities with existing AI-tagged faculty

### Low Priority:
- Universities with small forestry programs
- Universities with no current AI-tagged faculty

## Using the Update Script

```python
from update_faculty_from_web import add_faculty_member, load_existing_faculty, save_faculty, load_departments

# Load existing data
faculty = load_existing_faculty()
departments = load_departments()

# Add a new faculty member
add_faculty_member(
    faculty,
    name="Dr. Jane Smith",
    university_id="univ-colorado-state-university",
    department_name="Department of Forest and Rangeland Stewardship",
    expertise=["Artificial Intelligence", "Machine Learning", "Remote Sensing"],
    interests=["Forest inventory", "LiDAR analysis", "Predictive modeling"],
    ai_ml_keywords=["deep learning", "neural networks", "computer vision"],
    title="Assistant Professor",
    webpage="https://warnercnr.colostate.edu/faculty/jane-smith",
    email="jane.smith@colostate.edu",
    topics=["topic:ai", "topic:ml"],
    departments=departments
)

# Save updated data
save_faculty(faculty)
```

## Verification Steps

After updating faculty data:
1. Run the AI filter to verify counts: `python3 -c "from update_faculty_from_web import *; ..."`
2. Check that faculty IDs are unique
3. Verify university_id and department_id match existing data
4. Test the dashboard to ensure new faculty appear
5. Verify AI-tagged faculty counts are correct

## Notes

- Faculty data should be kept up-to-date as faculty move, retire, or change research focus
- Regular updates (quarterly or annually) are recommended
- When in doubt, include faculty with any AI/ML related expertise - the filter will handle categorization
- Always verify information from official university websites

