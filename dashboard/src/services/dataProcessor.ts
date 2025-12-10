import type {
  University,
  Department,
  Program,
  Course,
  Faculty,
  ResearchCenter,
  Relationship,
  ProcessedData,
} from '../types';
import { filterAIFaculty } from '../utils/aiFacultyFilter';

export function processData(
  universities: University[],
  departments: Department[],
  programs: Program[],
  courses: Course[],
  faculty: Faculty[],
  researchCenters: ResearchCenter[],
  relationships: Relationship[]
): ProcessedData {
  // Create lookup maps
  const universityById = new Map<string, University>();
  universities.forEach((u) => universityById.set(u.id, u));

  const departmentsByUniversity = new Map<string, Department[]>();
  departments.forEach((dept) => {
    const existing = departmentsByUniversity.get(dept.university_id) || [];
    existing.push(dept);
    departmentsByUniversity.set(dept.university_id, existing);
  });

  const programsByUniversity = new Map<string, Program[]>();
  programs.forEach((prog) => {
    const existing = programsByUniversity.get(prog.university_id) || [];
    existing.push(prog);
    programsByUniversity.set(prog.university_id, existing);
  });

  const coursesByUniversity = new Map<string, Course[]>();
  const coursesByDepartment = new Map<string, Course[]>();
  courses.forEach((course) => {
    // By university
    const existingUniv = coursesByUniversity.get(course.university_id) || [];
    existingUniv.push(course);
    coursesByUniversity.set(course.university_id, existingUniv);

    // By department
    const existingDept = coursesByDepartment.get(course.department_id) || [];
    existingDept.push(course);
    coursesByDepartment.set(course.department_id, existingDept);
  });

  const facultyByUniversity = new Map<string, Faculty[]>();
  const facultyByDepartment = new Map<string, Faculty[]>();
  faculty.forEach((fac) => {
    // By university
    if (fac.university_id) {
      const existingUniv = facultyByUniversity.get(fac.university_id) || [];
      existingUniv.push(fac);
      facultyByUniversity.set(fac.university_id, existingUniv);
    }

    // By department
    if (fac.department_id) {
      const existingDept = facultyByDepartment.get(fac.department_id) || [];
      existingDept.push(fac);
      facultyByDepartment.set(fac.department_id, existingDept);
    }
  });

  // Create AI-tagged faculty maps (filtered)
  const aiFacultyByUniversity = new Map<string, Faculty[]>();
  const aiFacultyByDepartment = new Map<string, Faculty[]>();
  
  // Filter and organize AI-tagged faculty by university
  facultyByUniversity.forEach((facultyList, universityId) => {
    const aiFaculty = filterAIFaculty(facultyList);
    if (aiFaculty.length > 0) {
      aiFacultyByUniversity.set(universityId, aiFaculty);
    }
  });

  // Filter and organize AI-tagged faculty by department
  facultyByDepartment.forEach((facultyList, departmentId) => {
    const aiFaculty = filterAIFaculty(facultyList);
    if (aiFaculty.length > 0) {
      aiFacultyByDepartment.set(departmentId, aiFaculty);
    }
  });

  const researchCentersByUniversity = new Map<string, ResearchCenter[]>();
  researchCenters.forEach((center) => {
    const existing = researchCentersByUniversity.get(center.university_id) || [];
    existing.push(center);
    researchCentersByUniversity.set(center.university_id, existing);
  });

  const relationshipsByStartId = new Map<string, Relationship[]>();
  const relationshipsByEndId = new Map<string, Relationship[]>();
  // Validate and process relationships
  const validRelationships: Relationship[] = [];
  const entityIds = new Set<string>();
  
  // Collect all entity IDs
  universities.forEach(u => entityIds.add(u.id));
  departments.forEach(d => entityIds.add(d.id));
  programs.forEach(p => entityIds.add(p.id));
  courses.forEach(c => entityIds.add(c.id));
  faculty.forEach(f => entityIds.add(f.id));
  researchCenters.forEach(rc => entityIds.add(rc.id));
  
  // Validate relationships
  relationships.forEach((rel) => {
    // Only include relationships where both IDs exist
    if (rel.start_id && rel.end_id && entityIds.has(rel.start_id) && entityIds.has(rel.end_id)) {
      validRelationships.push(rel);
      
      // By start ID
      const existingStart = relationshipsByStartId.get(rel.start_id) || [];
      existingStart.push(rel);
      relationshipsByStartId.set(rel.start_id, existingStart);

      // By end ID
      const existingEnd = relationshipsByEndId.get(rel.end_id) || [];
      existingEnd.push(rel);
      relationshipsByEndId.set(rel.end_id, existingEnd);
    }
  });
  
  // Calculate relationship statistics
  const relationshipTypeCounts = new Map<string, number>();
  validRelationships.forEach(rel => {
    const count = relationshipTypeCounts.get(rel.type) || 0;
    relationshipTypeCounts.set(rel.type, count + 1);
  });

  return {
    universities,
    departments,
    programs,
    courses,
    faculty,
    researchCenters,
    relationships: validRelationships, // Use validated relationships
    universityById,
    departmentsByUniversity,
    programsByUniversity,
    coursesByUniversity,
    coursesByDepartment,
    facultyByUniversity,
    facultyByDepartment,
    aiFacultyByUniversity,
    aiFacultyByDepartment,
    researchCentersByUniversity,
    relationshipsByStartId,
    relationshipsByEndId,
  };
}

