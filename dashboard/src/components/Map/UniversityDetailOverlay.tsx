import { Box, Typography, Paper, Chip, IconButton, Accordion, AccordionSummary, AccordionDetails, List, ListItem, ListItemText, Divider } from '@mui/material';
import { Close, ExpandMore, LocationOn, School, MenuBook, People, Science, Description } from '@mui/icons-material';
import type { University } from '../../types';
import { useDataStore } from '../../store/dataStore';
import { UniversityProfileView } from '../DetailViews/UniversityProfileView';

interface UniversityDetailOverlayProps {
  university: University;
  onClose: () => void;
}

export function UniversityDetailOverlay({ university, onClose }: UniversityDetailOverlayProps) {
  const { data } = useDataStore();

  if (!data) return null;

  const universityId = university.id;
  const departments = data.departmentsByUniversity.get(universityId) || [];
  const programs = data.programsByUniversity.get(universityId) || [];
  const courses = data.coursesByUniversity.get(universityId) || [];
  const faculty = data.aiFacultyByUniversity.get(universityId) || []; // Only AI-tagged faculty
  const researchCenters = data.researchCentersByUniversity.get(universityId) || [];

  // Filter AI-related courses
  const aiCourses = courses.filter(c => {
    if (typeof c.ai_related === 'boolean') return c.ai_related === true;
    if (typeof c.ai_related === 'string') return c.ai_related === 'TRUE';
    return false;
  });

  return (
    <Box
      sx={{
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        backgroundColor: 'rgba(0, 0, 0, 0.5)',
        zIndex: 1300,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        p: 2,
      }}
      onClick={onClose}
    >
      <Paper
        sx={{
          maxWidth: '90vw',
          maxHeight: '90vh',
          width: '100%',
          overflow: 'auto',
          position: 'relative',
        }}
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <Box
          sx={{
            position: 'sticky',
            top: 0,
            backgroundColor: 'background.paper',
            zIndex: 1,
            p: 2,
            borderBottom: 1,
            borderColor: 'divider',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
          }}
        >
          <Box>
            <Typography variant="h4" component="h2">
              {university.name}
            </Typography>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 1 }}>
              <LocationOn fontSize="small" color="action" />
              <Typography variant="body2" color="text.secondary">
                {university.location}, {university.state}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                • {university.region}
              </Typography>
            </Box>
          </Box>
          <IconButton onClick={onClose} size="small">
            <Close />
          </IconButton>
        </Box>

        {/* Content */}
        <Box sx={{ p: 3 }}>
          {/* Basic Information */}
          <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 2, mb: 3 }}>
            <Paper sx={{ p: 2, flex: '1 1 300px' }}>
              <Typography variant="h6" sx={{ mb: 1, display: 'flex', alignItems: 'center', gap: 1 }}>
                <School fontSize="small" />
                University Information
              </Typography>
              <Divider sx={{ mb: 1 }} />
              <Typography variant="body2" sx={{ mb: 0.5 }}>
                <strong>Control:</strong> {university.control}
              </Typography>
              {university.land_grant && (
                <Typography variant="body2" sx={{ mb: 0.5 }}>
                  <strong>Land Grant:</strong> {university.land_grant === 'TRUE' ? 'Yes' : 'No'}
                </Typography>
              )}
              <Box sx={{ mt: 1, display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                {university.is_saf_accredited === 'TRUE' && (
                  <Chip label="SAF Accredited" color="primary" size="small" />
                )}
                {university.is_land_grant === 'TRUE' && (
                  <Chip label="Land Grant" color="secondary" size="small" />
                )}
              </Box>
            </Paper>
            <Paper sx={{ p: 2, flex: '1 1 300px' }}>
              <Typography variant="h6" sx={{ mb: 1, display: 'flex', alignItems: 'center', gap: 1 }}>
                <MenuBook fontSize="small" />
                Statistics
              </Typography>
              <Divider sx={{ mb: 1 }} />
              <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                <Box sx={{ display: 'flex', gap: 2 }}>
                  <Typography variant="body2" sx={{ flex: 1 }}>
                    <strong>Departments:</strong> {departments.length}
                  </Typography>
                  <Typography variant="body2" sx={{ flex: 1 }}>
                    <strong>Programs:</strong> {programs.length}
                  </Typography>
                </Box>
                <Box sx={{ display: 'flex', gap: 2 }}>
                  <Typography variant="body2" sx={{ flex: 1 }}>
                    <strong>Courses:</strong> {courses.length}
                  </Typography>
                  <Typography variant="body2" sx={{ flex: 1 }}>
                    <strong>AI Courses:</strong> {aiCourses.length}
                  </Typography>
                </Box>
                <Box sx={{ display: 'flex', gap: 2 }}>
                  <Typography variant="body2" sx={{ flex: 1 }}>
                    <strong>Faculty:</strong> {faculty.length}
                  </Typography>
                  <Typography variant="body2" sx={{ flex: 1 }}>
                    <strong>Research Centers:</strong> {researchCenters.length}
                  </Typography>
                </Box>
              </Box>
            </Paper>
          </Box>

          {/* Layered Information - Accordions */}
          <Box>
            {/* Departments */}
            <Accordion defaultExpanded={departments.length > 0}>
              <AccordionSummary expandIcon={<ExpandMore />}>
                <Typography variant="h6" sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                  <School fontSize="small" />
                  Departments ({departments.length})
                </Typography>
              </AccordionSummary>
              <AccordionDetails>
                {departments.length > 0 ? (
                  <List dense>
                    {departments.map((dept) => (
                      <ListItem key={dept.id}>
                        <ListItemText
                          primary={dept.name}
                          secondary={dept.code ? `Code: ${dept.code}` : 'No code'}
                        />
                      </ListItem>
                    ))}
                  </List>
                ) : (
                  <Typography variant="body2" color="text.secondary">
                    No departments listed
                  </Typography>
                )}
              </AccordionDetails>
            </Accordion>

            {/* Programs */}
            <Accordion defaultExpanded={programs.length > 0 && programs.length <= 10}>
              <AccordionSummary expandIcon={<ExpandMore />}>
                <Typography variant="h6" sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                  <MenuBook fontSize="small" />
                  Programs ({programs.length})
                </Typography>
              </AccordionSummary>
              <AccordionDetails>
                {programs.length > 0 ? (
                  <List dense>
                    {programs.slice(0, 20).map((prog, index) => (
                      <ListItem key={`${prog.id}-${index}`}>
                        <ListItemText primary={prog.name || 'Unnamed Program'} />
                      </ListItem>
                    ))}
                    {programs.length > 20 && (
                      <Typography variant="body2" sx={{ p: 2, textAlign: 'center', color: 'text.secondary' }}>
                        ... and {programs.length - 20} more programs
                      </Typography>
                    )}
                  </List>
                ) : (
                  <Typography variant="body2" color="text.secondary">
                    No programs listed
                  </Typography>
                )}
              </AccordionDetails>
            </Accordion>

            {/* Courses */}
            <Accordion>
              <AccordionSummary expandIcon={<ExpandMore />}>
                <Typography variant="h6" sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                  <MenuBook fontSize="small" />
                  Courses ({courses.length})
                  {aiCourses.length > 0 && (
                    <Chip label={`${aiCourses.length} AI-related`} size="small" color="primary" sx={{ ml: 1 }} />
                  )}
                </Typography>
              </AccordionSummary>
              <AccordionDetails>
                {courses.length > 0 ? (
                  <>
                    {aiCourses.length > 0 && (
                      <Box sx={{ mb: 2 }}>
                        <Typography variant="subtitle2" sx={{ mb: 1 }}>
                          AI-Related Courses ({aiCourses.length})
                        </Typography>
                        <List dense>
                          {aiCourses.slice(0, 10).map((course) => (
                            <ListItem key={course.id}>
                              <ListItemText
                                primary={`${course.full_code || 'N/A'}: ${course.title || 'Unknown Course'}`}
                                secondary={
                                  course.ai_tags && course.ai_tags.length > 0
                                    ? `Tags: ${Array.isArray(course.ai_tags) ? course.ai_tags.join(', ') : course.ai_tags}`
                                    : 'AI-related course'
                                }
                              />
                            </ListItem>
                          ))}
                          {aiCourses.length > 10 && (
                            <Typography variant="body2" sx={{ p: 1, textAlign: 'center', color: 'text.secondary' }}>
                              ... and {aiCourses.length - 10} more AI-related courses
                            </Typography>
                          )}
                        </List>
                      </Box>
                    )}
                    <Typography variant="body2" color="text.secondary">
                      Showing {Math.min(10, aiCourses.length)} of {courses.length} total courses
                    </Typography>
                  </>
                ) : (
                  <Typography variant="body2" color="text.secondary">
                    No courses listed
                  </Typography>
                )}
              </AccordionDetails>
            </Accordion>

            {/* Faculty */}
            <Accordion>
              <AccordionSummary expandIcon={<ExpandMore />}>
                <Typography variant="h6" sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                  <People fontSize="small" />
                  Faculty ({faculty.length})
                </Typography>
              </AccordionSummary>
              <AccordionDetails>
                {faculty.length > 0 ? (
                  <List dense>
                    {faculty.slice(0, 20).map((fac) => {
                      const expertiseText = fac.expertise && fac.expertise.length > 0
                        ? `Expertise: ${Array.isArray(fac.expertise) ? fac.expertise.join(', ') : fac.expertise}`
                        : '';
                      const aiMlText = fac.ai_ml_keywords && fac.ai_ml_keywords.length > 0
                        ? `AI/ML: ${Array.isArray(fac.ai_ml_keywords) ? fac.ai_ml_keywords.join(', ') : fac.ai_ml_keywords}`
                        : '';
                      const secondaryText = [expertiseText, aiMlText].filter(Boolean).join(' • ');
                      
                      return (
                        <ListItem key={fac.id}>
                          <ListItemText
                            primary={fac.name || 'Unknown Faculty'}
                            secondary={secondaryText || undefined}
                          />
                        </ListItem>
                      );
                    })}
                    {faculty.length > 20 && (
                      <Typography variant="body2" sx={{ p: 2, textAlign: 'center', color: 'text.secondary' }}>
                        ... and {faculty.length - 20} more faculty members
                      </Typography>
                    )}
                  </List>
                ) : (
                  <Typography variant="body2" color="text.secondary">
                    No faculty listed
                  </Typography>
                )}
              </AccordionDetails>
            </Accordion>

            {/* Research Centers */}
            <Accordion>
              <AccordionSummary expandIcon={<ExpandMore />}>
                <Typography variant="h6" sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                  <Science fontSize="small" />
                  Research Centers ({researchCenters.length})
                </Typography>
              </AccordionSummary>
              <AccordionDetails>
                {researchCenters.length > 0 ? (
                  <List dense>
                    {researchCenters.map((center) => {
                      const tagsText = center.tags && center.tags.length > 0
                        ? `Tags: ${Array.isArray(center.tags) ? center.tags.join(', ') : center.tags}`
                        : '';
                      const secondaryText = [
                        `Focus: ${center.focus || 'Not specified'}`,
                        tagsText
                      ].filter(Boolean).join(' • ');
                      
                      return (
                        <ListItem key={center.id}>
                          <ListItemText
                            primary={center.name || 'Unknown Center'}
                            secondary={secondaryText}
                          />
                        </ListItem>
                      );
                    })}
                  </List>
                ) : (
                  <Typography variant="body2" color="text.secondary">
                    No research centers listed
                  </Typography>
                )}
              </AccordionDetails>
            </Accordion>

            {/* AI Readiness Profile */}
            <Accordion>
              <AccordionSummary expandIcon={<ExpandMore />}>
                <Typography variant="h6" sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                  <Description fontSize="small" />
                  AI Readiness Profile
                </Typography>
              </AccordionSummary>
              <AccordionDetails>
                <Box sx={{ maxHeight: '60vh', overflow: 'auto' }}>
                  <UniversityProfileView university={university} />
                </Box>
              </AccordionDetails>
            </Accordion>
          </Box>
        </Box>
      </Paper>
    </Box>
  );
}

