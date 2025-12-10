// TypeScript interfaces for SAF AI Dashboard data model

export interface University {
  id: string;
  name: string;
  region: string;
  control: 'Public' | 'Private' | 'Tribal';
  land_grant: string; // CSV has 'TRUE'/'FALSE' strings
  location: string;
  state: string;
  is_public: string; // CSV has 'TRUE'/'FALSE' strings
  is_land_grant: string;
  is_saf_accredited: string;
  Latitude: string;
  Longitude: string;
}

export interface Department {
  id: string;
  name: string;
  university_id: string;
  code: string | null;
  original_ids?: string[];
}

export interface Program {
  id: string;
  name: string;
  university_id: string;
  university_name: string;
}

export interface Course {
  id: string;
  university_id: string;
  department_id: string;
  department: string;
  code: string;
  full_code: string;
  title: string;
  status: string;
  ai_related: boolean;
  ai_tags: string[];
  cross_listed: boolean;
  offered_by_forestry_unit: boolean;
}

export interface Faculty {
  id: string;
  name: string;
  university_id: string;
  department_id: string;
  expertise?: string[];
  interests?: string[];
  ai_ml_keywords?: string[];
  title?: string;
  webpage?: string;
  email?: string;
  topics?: string[];
}

export interface ResearchCenter {
  id: string;
  name: string;
  focus: string;
  tags: string[];
  university_id: string;
}

export interface Relationship {
  start_id: string;
  end_id: string;
  type: string;
  properties: Record<string, any>;
}

export interface ProcessedData {
  universities: University[];
  departments: Department[];
  programs: Program[];
  courses: Course[];
  faculty: Faculty[];
  researchCenters: ResearchCenter[];
  relationships: Relationship[];
  
  // Lookup maps for fast access
  universityById: Map<string, University>;
  departmentsByUniversity: Map<string, Department[]>;
  programsByUniversity: Map<string, Program[]>;
  coursesByUniversity: Map<string, Course[]>;
  coursesByDepartment: Map<string, Course[]>;
  facultyByUniversity: Map<string, Faculty[]>;
  facultyByDepartment: Map<string, Faculty[]>;
  aiFacultyByUniversity: Map<string, Faculty[]>; // Only AI-tagged faculty
  aiFacultyByDepartment: Map<string, Faculty[]>; // Only AI-tagged faculty
  researchCentersByUniversity: Map<string, ResearchCenter[]>;
  relationshipsByStartId: Map<string, Relationship[]>;
  relationshipsByEndId: Map<string, Relationship[]>;
}

export type EntityType = 'university' | 'department' | 'program' | 'course' | 'faculty' | 'researchCenter';

export interface SearchResult {
  type: EntityType;
  id: string;
  title: string;
  subtitle?: string;
  entity: University | Department | Program | Course | Faculty | ResearchCenter;
  similarity?: number; // For semantic search results
  matchedChunk?: {
    section: string;
    text: string;
    similarity: number;
  };
}

