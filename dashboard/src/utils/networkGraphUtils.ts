/**
 * Utility functions for network graph processing
 */

import type { ProcessedData, University, Department, Program, Course, Faculty, ResearchCenter } from '../types';

export type EntityType = 'university' | 'department' | 'program' | 'course' | 'faculty' | 'researchCenter';

export interface GraphNode {
  id: string;
  label: string;
  group: EntityType;
  title: string;
  value?: number; // For sizing by degree
  entity?: University | Department | Program | Course | Faculty | ResearchCenter;
}

export interface GraphEdge {
  from: string;
  to: string;
  label?: string;
  arrows?: string;
  color?: string;
  width?: number;
}

export interface GraphFilters {
  entityTypes: EntityType[];
  relationshipTypes: string[];
  universityId?: string;
  minConnections: number;
  showLabels: boolean;
}

/**
 * Calculate node degrees (number of connections) for each entity
 */
export function calculateNodeDegrees(data: ProcessedData): Map<string, number> {
  const degrees = new Map<string, number>();
  
  // Initialize all entities with degree 0
  data.universities.forEach(u => degrees.set(u.id, 0));
  data.departments.forEach(d => degrees.set(d.id, 0));
  data.programs.forEach(p => degrees.set(p.id, 0));
  data.courses.forEach(c => degrees.set(c.id, 0));
  data.faculty.forEach(f => degrees.set(f.id, 0));
  data.researchCenters.forEach(rc => degrees.set(rc.id, 0));
  
  // Count connections from relationships
  data.relationships.forEach(rel => {
    const startDegree = degrees.get(rel.start_id) || 0;
    const endDegree = degrees.get(rel.end_id) || 0;
    degrees.set(rel.start_id, startDegree + 1);
    degrees.set(rel.end_id, endDegree + 1);
  });
  
  return degrees;
}

/**
 * Build graph nodes from filtered data
 */
export function buildGraphNodes(
  data: ProcessedData,
  filters: GraphFilters,
  degrees: Map<string, number>
): GraphNode[] {
  const nodes: GraphNode[] = [];
  const nodeIds = new Set<string>();
  
  // Add universities
  if (filters.entityTypes.includes('university')) {
    data.universities.forEach(univ => {
      if (!filters.universityId || univ.id === filters.universityId) {
        const degree = degrees.get(univ.id) || 0;
        if (degree >= filters.minConnections) {
          nodeIds.add(univ.id);
          const name = univ.name || univ.id;
          nodes.push({
            id: univ.id,
            label: filters.showLabels ? name.substring(0, 30) : '',
            group: 'university',
            title: name,
            value: 10 + (degree * 2),
            entity: univ,
          });
        }
      }
    });
  }
  
  // Add departments
  if (filters.entityTypes.includes('department')) {
    data.departments.forEach(dept => {
      if (!filters.universityId || dept.university_id === filters.universityId) {
        const degree = degrees.get(dept.id) || 0;
        if (degree >= filters.minConnections) {
          nodeIds.add(dept.id);
          const name = dept.name || dept.id;
          nodes.push({
            id: dept.id,
            label: filters.showLabels ? name.substring(0, 30) : '',
            group: 'department',
            title: name,
            value: 8 + (degree * 2),
            entity: dept,
          });
        }
      }
    });
  }
  
  // Add programs
  if (filters.entityTypes.includes('program')) {
    data.programs.forEach(prog => {
      if (!filters.universityId || prog.university_id === filters.universityId) {
        const degree = degrees.get(prog.id) || 0;
        if (degree >= filters.minConnections) {
          nodeIds.add(prog.id);
          nodes.push({
            id: prog.id,
            label: filters.showLabels ? (prog.name || prog.id).substring(0, 30) : '',
            group: 'program',
            title: prog.name || prog.id,
            value: 8 + (degree * 2),
            entity: prog,
          });
        }
      }
    });
  }
  
  // Add courses
  if (filters.entityTypes.includes('course')) {
    data.courses.forEach(course => {
      if (!filters.universityId || course.university_id === filters.universityId) {
        const degree = degrees.get(course.id) || 0;
        if (degree >= filters.minConnections) {
          nodeIds.add(course.id);
          const title = course.title || course.full_code || course.code || course.id;
          nodes.push({
            id: course.id,
            label: filters.showLabels ? title.substring(0, 30) : '',
            group: 'course',
            title: title,
            value: 6 + (degree * 2),
            entity: course,
          });
        }
      }
    });
  }
  
  // Add faculty
  if (filters.entityTypes.includes('faculty')) {
    data.faculty.forEach(fac => {
      if (!filters.universityId || fac.university_id === filters.universityId) {
        const degree = degrees.get(fac.id) || 0;
        if (degree >= filters.minConnections) {
          nodeIds.add(fac.id);
          const name = fac.name || fac.id;
          nodes.push({
            id: fac.id,
            label: filters.showLabels ? name.substring(0, 30) : '',
            group: 'faculty',
            title: name,
            value: 8 + (degree * 2),
            entity: fac,
          });
        }
      }
    });
  }
  
  // Add research centers
  if (filters.entityTypes.includes('researchCenter')) {
    data.researchCenters.forEach(center => {
      if (!filters.universityId || center.university_id === filters.universityId) {
        const degree = degrees.get(center.id) || 0;
        if (degree >= filters.minConnections) {
          nodeIds.add(center.id);
          const name = center.name || center.id;
          nodes.push({
            id: center.id,
            label: filters.showLabels ? name.substring(0, 30) : '',
            group: 'researchCenter',
            title: name,
            value: 8 + (degree * 2),
            entity: center,
          });
        }
      }
    });
  }
  
  return nodes;
}

/**
 * Build graph edges from filtered relationships
 */
export function buildGraphEdges(
  data: ProcessedData,
  filters: GraphFilters,
  nodeIds: Set<string>
): GraphEdge[] {
  const edges: GraphEdge[] = [];
  
  // Filter relationships
  let filteredRels = data.relationships.filter(rel => {
    // Check if both nodes are in the filtered set
    if (!nodeIds.has(rel.start_id) || !nodeIds.has(rel.end_id)) {
      return false;
    }
    
    // Filter by relationship type
    if (filters.relationshipTypes.length > 0 && !filters.relationshipTypes.includes(rel.type)) {
      return false;
    }
    
    return true;
  });
  
  // Create edges
  filteredRels.forEach(rel => {
    const edgeColor = getRelationshipColor(rel.type);
    edges.push({
      from: rel.start_id,
      to: rel.end_id,
      label: filters.showLabels ? rel.type : undefined,
      arrows: 'to',
      color: edgeColor, // Use simple string color - vis-network will handle it
      width: 3, // Make edges slightly thicker for better visibility
    });
  });
  
  return edges;
}

/**
 * Get color for relationship type
 */
function getRelationshipColor(relType: string): string {
  const colorMap: Record<string, string> = {
    'HAS_DEPARTMENT': '#4a90e2',
    'HAS_PROGRAM': '#50c878',
    'OFFERS_PROGRAM': '#50c878',
    'OFFERED_BY': '#ffa500',
    'PART_OF': '#9370db',
    'MEMBER_OF': '#ff6b6b',
    'HAS_CENTER': '#ff1493',
    'REQUIRED_IN': '#20b2aa',
    'ELECTIVE_IN': '#87ceeb',
    'APPOINTED_IN': '#da70d6',
    'JOINT_APPOINTMENT': '#ff69b4',
  };
  
  return colorMap[relType] || '#888888';
}

/**
 * Get entity by ID
 */
export function getEntityById(
  data: ProcessedData,
  entityId: string
): University | Department | Program | Course | Faculty | ResearchCenter | null {
  // Check all entity types
  const univ = data.universityById.get(entityId);
  if (univ) return univ;
  
  const dept = data.departments.find(d => d.id === entityId);
  if (dept) return dept;
  
  const prog = data.programs.find(p => p.id === entityId);
  if (prog) return prog;
  
  const course = data.courses.find(c => c.id === entityId);
  if (course) return course;
  
  const fac = data.faculty.find(f => f.id === entityId);
  if (fac) return fac;
  
  const rc = data.researchCenters.find(r => r.id === entityId);
  if (rc) return rc;
  
  return null;
}

