import type { ProcessedData, SearchResult, EntityType } from '../types';
import { searchProfilesSemantically, type SemanticSearchResult } from './semanticSearchService';

export type SearchMode = 'keyword' | 'semantic';

export interface SearchOptions {
  mode?: SearchMode;
  entityTypes?: EntityType[];
}

export function searchData(
  data: ProcessedData,
  query: string,
  entityTypes?: EntityType[]
): SearchResult[] {
  const results: SearchResult[] = [];
  
  if (!query || !data) return results;
  
  const lowerQuery = query.toLowerCase().trim();
  if (!lowerQuery) return results;

  const typesToSearch = entityTypes || [
    'university',
    'department',
    'program',
    'course',
    'faculty',
    'researchCenter',
  ];

  // Search universities
  if (typesToSearch.includes('university')) {
    data.universities.forEach((univ) => {
      if (
        (univ.name?.toLowerCase() || '').includes(lowerQuery) ||
        (univ.state?.toLowerCase() || '').includes(lowerQuery) ||
        (univ.region?.toLowerCase() || '').includes(lowerQuery) ||
        (univ.location?.toLowerCase() || '').includes(lowerQuery)
      ) {
        results.push({
          type: 'university',
          id: univ.id,
          title: univ.name || 'Unknown University',
          subtitle: `${univ.location || ''}, ${univ.state || ''}`,
          entity: univ,
        });
      }
    });
  }

  // Search departments
  if (typesToSearch.includes('department')) {
    data.departments.forEach((dept) => {
      if (
        (dept.name?.toLowerCase() || '').includes(lowerQuery) ||
        (dept.code && dept.code.toLowerCase().includes(lowerQuery))
      ) {
        const univ = data.universityById.get(dept.university_id);
        results.push({
          type: 'department',
          id: dept.id,
          title: dept.name || 'Unknown Department',
          subtitle: univ?.name,
          entity: dept,
        });
      }
    });
  }

  // Search programs
  if (typesToSearch.includes('program')) {
    data.programs.forEach((prog) => {
      if ((prog.name?.toLowerCase() || '').includes(lowerQuery)) {
        results.push({
          type: 'program',
          id: prog.id,
          title: prog.name || 'Unknown Program',
          subtitle: prog.university_name,
          entity: prog,
        });
      }
    });
  }

  // Search courses
  if (typesToSearch.includes('course')) {
    data.courses.forEach((course) => {
      if (
        (course.title?.toLowerCase() || '').includes(lowerQuery) ||
        (course.full_code?.toLowerCase() || '').includes(lowerQuery) ||
        (course.department?.toLowerCase() || '').includes(lowerQuery)
      ) {
        const univ = data.universityById.get(course.university_id);
        results.push({
          type: 'course',
          id: course.id,
          title: `${course.full_code || 'N/A'}: ${course.title || 'Unknown Course'}`,
          subtitle: univ?.name,
          entity: course,
        });
      }
    });
  }

  // Search faculty
  if (typesToSearch.includes('faculty')) {
    data.faculty.forEach((fac) => {
      if (
        (fac.name?.toLowerCase() || '').includes(lowerQuery) ||
        fac.expertise?.some((e) => e?.toLowerCase().includes(lowerQuery)) ||
        fac.interests?.some((i) => i?.toLowerCase().includes(lowerQuery)) ||
        fac.ai_ml_keywords?.some((k) => k?.toLowerCase().includes(lowerQuery))
      ) {
        const univ = data.universityById.get(fac.university_id);
        results.push({
          type: 'faculty',
          id: fac.id,
          title: fac.name || 'Unknown Faculty',
          subtitle: univ?.name,
          entity: fac,
        });
      }
    });
  }

  // Search research centers
  if (typesToSearch.includes('researchCenter')) {
    data.researchCenters.forEach((center) => {
      if (
        (center.name?.toLowerCase() || '').includes(lowerQuery) ||
        (center.focus?.toLowerCase() || '').includes(lowerQuery) ||
        (center.tags || []).some((t) => t?.toLowerCase().includes(lowerQuery))
      ) {
        const univ = data.universityById.get(center.university_id);
        results.push({
          type: 'researchCenter',
          id: center.id,
          title: center.name || 'Unknown Research Center',
          subtitle: univ?.name,
          entity: center,
        });
      }
    });
  }

  return results;
}

/**
 * Search profiles semantically using embeddings.
 * Returns university search results with similarity scores.
 */
export async function searchProfiles(
  data: ProcessedData,
  query: string,
  topK: number = 10
): Promise<SearchResult[]> {
  if (!query || !query.trim()) {
    return [];
  }

  try {
    const semanticResults = await searchProfilesSemantically(query, topK);
    
    return semanticResults.map((result): SearchResult => {
      const university = data.universityById.get(result.universityId);
      if (!university) {
        // Skip if university not found in data
        return null as any;
      }

      return {
        type: 'university' as EntityType,
        id: result.universityId,
        title: result.universityName,
        subtitle: `${university.location || ''}, ${university.state || ''}`,
        entity: university,
        similarity: result.similarity,
        matchedChunk: result.matchedChunk,
      };
    }).filter((r): r is SearchResult => r !== null);
  } catch (error: any) {
    // Silently fall back to keyword search if semantic search is unavailable
    // (This is expected if the embedding model isn't loaded)
    if (error?.message?.includes('unavailable')) {
      // Model unavailable - this is expected, just use keyword search
    } else {
      console.warn('Error in semantic search, falling back to keyword search:', error);
    }
    // Fall back to keyword search if semantic search fails
    return searchData(data, query, ['university']);
  }
}

/**
 * Unified search function that supports both keyword and semantic search.
 */
export async function search(
  data: ProcessedData,
  query: string,
  options: SearchOptions = {}
): Promise<SearchResult[]> {
  const { mode = 'keyword', entityTypes } = options;

  if (mode === 'semantic' && (!entityTypes || entityTypes.includes('university'))) {
    // For semantic search, we primarily search profiles
    // But we can also do keyword search for other entity types
    const profileResults = await searchProfiles(data, query, 10);
    
    // If other entity types are specified, also do keyword search for them
    if (entityTypes && entityTypes.some(t => t !== 'university')) {
      const otherTypes = entityTypes.filter(t => t !== 'university');
      const keywordResults = searchData(data, query, otherTypes);
      return [...profileResults, ...keywordResults];
    }
    
    return profileResults;
  }

  // Default to keyword search
  return searchData(data, query, entityTypes);
}

