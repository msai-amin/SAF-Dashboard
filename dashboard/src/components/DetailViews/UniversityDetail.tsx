import { Box, Typography, Paper, Chip, List, ListItem, ListItemText, Tabs, Tab } from '@mui/material';
import { useState } from 'react';
import { useDataStore } from '../../store/dataStore';
import { useParams } from 'react-router-dom';
import { UniversityProfileView } from './UniversityProfileView';

export function UniversityDetail() {
  const { id } = useParams<{ id: string }>();
  const { data } = useDataStore();
  const [tabValue, setTabValue] = useState(0);

  if (!data || !id) return null;

  const university = data.universityById.get(id);
  if (!university) {
    return <Typography>University not found</Typography>;
  }

  const departments = data.departmentsByUniversity.get(id) || [];
  const programs = data.programsByUniversity.get(id) || [];
  const courses = data.coursesByUniversity.get(id) || [];
  const faculty = data.aiFacultyByUniversity.get(id) || []; // Only AI-tagged faculty
  const researchCenters = data.researchCentersByUniversity.get(id) || [];

  const handleTabChange = (_event: React.SyntheticEvent, newValue: number) => {
    setTabValue(newValue);
  };

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 2 }}>
        {university.name}
      </Typography>

      <Tabs value={tabValue} onChange={handleTabChange} sx={{ mb: 3, borderBottom: 1, borderColor: 'divider' }}>
        <Tab label="Overview" />
        <Tab label="AI Readiness Profile" />
      </Tabs>

      {tabValue === 0 && (
        <Box>

      <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 3, mb: 3 }}>
        <Paper sx={{ p: 2, flex: '1 1 300px' }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            Information
          </Typography>
          <Typography variant="body2">
            <strong>Location:</strong> {university.location}, {university.state}
          </Typography>
          <Typography variant="body2">
            <strong>Region:</strong> {university.region}
          </Typography>
          <Typography variant="body2">
            <strong>Control:</strong> {university.control}
          </Typography>
          {university.is_saf_accredited === 'TRUE' && (
            <Chip label="SAF Accredited" color="primary" size="small" sx={{ mt: 1 }} />
          )}
          {university.is_land_grant === 'TRUE' && (
            <Chip label="Land Grant" color="secondary" size="small" sx={{ mt: 1, ml: 1 }} />
          )}
        </Paper>
        <Paper sx={{ p: 2, flex: '1 1 300px' }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            Statistics
          </Typography>
          <Typography variant="body2">
            <strong>Departments:</strong> {departments.length}
          </Typography>
          <Typography variant="body2">
            <strong>Programs:</strong> {programs.length}
          </Typography>
          <Typography variant="body2">
            <strong>Courses:</strong> {courses.length}
          </Typography>
          <Typography variant="body2">
            <strong>Faculty:</strong> {faculty.length}
          </Typography>
          <Typography variant="body2">
            <strong>Research Centers:</strong> {researchCenters.length}
          </Typography>
        </Paper>
      </Box>

      {departments.length > 0 && (
        <Paper sx={{ p: 2, mb: 2 }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            Departments ({departments.length})
          </Typography>
          <List dense>
            {departments.map((dept) => (
              <ListItem key={dept.id}>
                <ListItemText primary={dept.name} secondary={dept.code || 'No code'} />
              </ListItem>
            ))}
          </List>
        </Paper>
      )}

      {programs.length > 0 && (
        <Paper sx={{ p: 2, mb: 2 }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            Programs ({programs.length})
          </Typography>
          <List dense>
            {programs.map((prog) => (
              <ListItem key={prog.id}>
                <ListItemText primary={prog.name} />
              </ListItem>
            ))}
          </List>
        </Paper>
      )}

      {faculty.length > 0 && (
        <Paper sx={{ p: 2, mb: 2 }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            Faculty ({faculty.length})
          </Typography>
          <List dense>
            {faculty.slice(0, 20).map((fac) => (
              <ListItem key={fac.id}>
                <ListItemText
                  primary={fac.name}
                  secondary={fac.expertise?.join(', ') || 'No expertise listed'}
                />
              </ListItem>
            ))}
            {faculty.length > 20 && (
              <Typography variant="body2" sx={{ p: 2, textAlign: 'center', color: 'text.secondary' }}>
                ... and {faculty.length - 20} more
              </Typography>
            )}
          </List>
        </Paper>
      )}

      {researchCenters.length > 0 && (
        <Paper sx={{ p: 2 }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            Research Centers ({researchCenters.length})
          </Typography>
          <List dense>
            {researchCenters.map((center) => (
              <ListItem key={center.id}>
                <ListItemText
                  primary={center.name}
                  secondary={`Focus: ${center.focus} | Tags: ${center.tags.join(', ')}`}
                />
              </ListItem>
            ))}
          </List>
        </Paper>
      )}
        </Box>
      )}

      {tabValue === 1 && (
        <Box>
          <UniversityProfileView university={university} />
        </Box>
      )}
    </Box>
  );
}

