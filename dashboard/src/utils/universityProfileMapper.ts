/**
 * Maps university IDs and names to profile filenames
 * Handles variations in naming conventions between university data and profile files
 */

export function getUniversityProfileFilename(universityId: string, universityName: string): string | null {
  // Remove 'univ-' prefix if present
  const cleanId = universityId.replace(/^univ-/, '');
  
  // Special cases for known variations
  const specialCases: Record<string, string> = {
    'abraham-baldwin-agricultural-college': 'abraham-baldwin-agricultural-college.md',
    'university-of-arkansas-monticello': 'University of Arkansas at Monticello .md',
    'university-of-british-columbia': 'University of British Columbia.md',
    'university-of-california-berkeley': 'University of California-Berkeley.md',
    'state-university-of-new-york-college-of-environmental-science-and-forestry': 'State University of New York - ESF.md',
    'university-of-massachusetts-amherst': 'UMass Amherst.md',
    'oklahoma-state-university': 'Oklahoma State University.md',
    'southern-university-and-a-m-college': 'Southern University A&M College.md',
  };
  
  // Check special cases first
  if (specialCases[cleanId]) {
    return specialCases[cleanId];
  }
  
  // Try exact name match (most common case)
  return `${universityName}.md`;
}

/**
 * Get all possible filename candidates for a university
 * Useful for debugging or fallback matching
 */
export function getUniversityProfileFilenameCandidates(
  universityId: string,
  universityName: string
): string[] {
  const cleanId = universityId.replace(/^univ-/, '');
  const candidates: string[] = [];
  
  // Exact name
  candidates.push(`${universityName}.md`);
  
  // Normalized name
  const nameNormalized = universityName
    .replace(/&/g, 'and')
    .replace(/[^\w\s-]/g, '')
    .trim();
  candidates.push(`${nameNormalized}.md`);
  
  // ID-based
  const idBased = cleanId
    .replace(/-/g, ' ')
    .split(' ')
    .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
    .join(' ');
  candidates.push(`${idBased}.md`);
  
  // Lowercase kebab
  candidates.push(`${cleanId}.md`);
  
  return [...new Set(candidates)]; // Remove duplicates
}

