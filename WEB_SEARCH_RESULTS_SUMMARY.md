# Web Search Results Summary for Forestry Faculty with AI/ML Expertise

## Search Strategy
Conducted targeted web searches for forestry faculty with AI/ML expertise at SAF-accredited universities. Searches focused on:
- Forestry department websites
- Faculty directories
- Research interests in AI, machine learning, remote sensing, GIS, data science

## Findings

### Challenge
Web searches are returning **general AI faculty** from computer science departments rather than **forestry-specific faculty** with AI/ML expertise. This is because:

1. Forestry departments may not explicitly list "AI" or "Machine Learning" in faculty profiles
2. Forestry faculty using AI/ML tools may describe their work as "remote sensing", "GIS", "modeling", or "data analysis" rather than "AI"
3. University websites may not have easily searchable forestry faculty directories

### Current Data Status
- **Total faculty in dataset**: 143
- **AI-tagged faculty**: 31 (based on expertise/interests containing AI keywords)
- **Universities with AI-tagged faculty**: 12

### Universities with Existing AI-Tagged Faculty
1. Cal Poly San Luis Obispo (4)
2. Clemson University (4)
3. Northern Arizona University (4)
4. Colorado State University (3)
5. Auburn University (3)
6. University of Vermont (2)
7. University of Tennessee (2)
8. Michigan State University (2)
9. University of Kentucky (2)
10. University of Missouri (2)
11. Southern University A&M College (2)
12. University of Georgia (1)

## Recommended Approach

### Option 1: Manual Review of University Websites
1. Visit each university's forestry department website directly
2. Review faculty profiles for:
   - Research interests mentioning: remote sensing, GIS, modeling, data science, machine learning
   - Publications in AI/ML journals
   - Use of AI/ML tools in research
3. Add faculty using the `update_faculty_from_web.py` script

### Option 2: Expand AI-Tag Criteria
Consider expanding the AI-tag criteria to include faculty with:
- **Remote Sensing** expertise (often uses ML/AI)
- **GIS** expertise (uses spatial analysis tools)
- **Quantitative Ecology** (uses statistical learning)
- **Forest Modeling** (uses predictive models)
- **Data Science** (uses ML techniques)

This would capture more forestry faculty who use AI/ML tools even if they don't explicitly call it "AI".

### Option 3: Contact Universities Directly
Reach out to forestry department administrators to request:
- List of faculty with AI/ML research interests
- Faculty research profiles
- Recent publications in AI/ML areas

## Next Steps

1. **Review existing faculty data** - Many faculty may already have AI-related keywords in their interests but not in expertise
2. **Expand keyword matching** - Update the AI filter to include more forestry-relevant terms
3. **Manual verification** - Systematically review each university's forestry department website
4. **Use the update script** - Add faculty as they're found using `update_faculty_from_web.py`

## Tools Created

1. **`update_faculty_from_web.py`** - Script to add/update faculty data
2. **`add_faculty_batch.py`** - Batch processing script
3. **`FACULTY_UPDATE_GUIDE.md`** - Comprehensive guide for updates

## Notes

- Forestry faculty may use AI/ML tools without explicitly listing it as expertise
- Terms like "remote sensing", "GIS", "modeling" often indicate AI/ML usage
- Some faculty may have AI expertise but it's not listed in their public profiles
- Regular updates will be needed as faculty research interests evolve

