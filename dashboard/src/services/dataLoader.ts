import { parseCSV } from '../utils/csvParser';
import { getUniversityProfileFilename } from '../utils/universityProfileMapper';
import type {
  University,
  Department,
  Program,
  Course,
  Faculty,
  ResearchCenter,
  Relationship,
} from '../types';

const DATA_BASE_PATH = '/DB/validated';
const PROFILES_BASE_PATH = '/DB/university-profiles';

export async function loadUniversities(): Promise<University[]> {
  return parseCSV<University>(`${DATA_BASE_PATH}/universities.csv`);
}

export async function loadDepartments(): Promise<Department[]> {
  const response = await fetch(`${DATA_BASE_PATH}/departments.json`);
  return response.json();
}

export async function loadPrograms(): Promise<Program[]> {
  return parseCSV<Program>(`${DATA_BASE_PATH}/programs.csv`);
}

export async function loadCourses(): Promise<Course[]> {
  const response = await fetch(`${DATA_BASE_PATH}/courses.json`);
  return response.json();
}

export async function loadFaculty(): Promise<Faculty[]> {
  const response = await fetch(`${DATA_BASE_PATH}/faculty.json`);
  return response.json();
}

export async function loadResearchCenters(): Promise<ResearchCenter[]> {
  const response = await fetch(`${DATA_BASE_PATH}/research_centers.json`);
  return response.json();
}

export async function loadRelationships(): Promise<Relationship[]> {
  const response = await fetch(`${DATA_BASE_PATH}/relationships.json`);
  return response.json();
}

export async function loadUniversityProfile(
  universityId: string,
  universityName: string
): Promise<string | null> {
  const filename = getUniversityProfileFilename(universityId, universityName);
  if (!filename) {
    return null;
  }

  try {
    // Try primary filename
    let response = await fetch(`${PROFILES_BASE_PATH}/${filename}`);
    
    if (!response.ok) {
      // Try alternative filename patterns
      const cleanId = universityId.replace(/^univ-/, '');
      const alternatives = [
        universityName + '.md',
        universityName.toLowerCase().replace(/\s+/g, '-') + '.md',
        cleanId + '.md',
        cleanId.replace(/-/g, ' ').split(' ').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ') + '.md',
      ];

      for (const alt of alternatives) {
        if (alt === filename) continue; // Skip if already tried
        try {
          const altResponse = await fetch(`${PROFILES_BASE_PATH}/${alt}`);
          if (altResponse.ok) {
            response = altResponse;
            break;
          }
        } catch {
          // Continue to next alternative
        }
      }
    }

    if (!response.ok) {
      return null;
    }

    return await response.text();
  } catch (error) {
    console.error(`Error loading profile for ${universityName}:`, error);
    return null;
  }
}

export async function loadAllData() {
  const [
    universities,
    departments,
    programs,
    courses,
    faculty,
    researchCenters,
    relationships,
  ] = await Promise.all([
    loadUniversities(),
    loadDepartments(),
    loadPrograms(),
    loadCourses(),
    loadFaculty(),
    loadResearchCenters(),
    loadRelationships(),
  ]);

  return {
    universities,
    departments,
    programs,
    courses,
    faculty,
    researchCenters,
    relationships,
  };
}

