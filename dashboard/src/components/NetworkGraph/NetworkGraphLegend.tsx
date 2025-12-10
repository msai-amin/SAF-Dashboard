import { Box, Paper, Typography, Chip } from '@mui/material';
import type { EntityType } from '../../utils/networkGraphUtils';

const ENTITY_COLORS: Record<EntityType, string> = {
  university: '#1976d2',
  department: '#388e3c',
  program: '#f57c00',
  course: '#fbc02d',
  faculty: '#7b1fa2',
  researchCenter: '#c2185b',
};

const RELATIONSHIP_COLORS: Record<string, string> = {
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

interface NetworkGraphLegendProps {
  relationshipTypes: string[];
}

export function NetworkGraphLegend({ relationshipTypes }: NetworkGraphLegendProps) {
  const entityTypes: EntityType[] = ['university', 'department', 'program', 'course', 'faculty', 'researchCenter'];

  return (
    <Paper sx={{ p: 2 }}>
      <Typography variant="h6" sx={{ mb: 2 }}>
        Legend
      </Typography>

      <Box sx={{ mb: 3 }}>
        <Typography variant="subtitle2" sx={{ mb: 1 }}>
          Entity Types
        </Typography>
        {entityTypes.map((type) => (
          <Box key={type} sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
            <Box
              sx={{
                width: 16,
                height: 16,
                borderRadius: '50%',
                backgroundColor: ENTITY_COLORS[type],
                border: `2px solid ${ENTITY_COLORS[type]}`,
              }}
            />
            <Typography variant="body2">
              {type.charAt(0).toUpperCase() + type.slice(1)}
            </Typography>
          </Box>
        ))}
      </Box>

      <Box>
        <Typography variant="subtitle2" sx={{ mb: 1 }}>
          Relationship Types
        </Typography>
        {relationshipTypes.map((type) => {
          const color = RELATIONSHIP_COLORS[type] || '#888888';
          return (
            <Box key={type} sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
              <Box
                sx={{
                  width: 20,
                  height: 2,
                  backgroundColor: color,
                }}
              />
              <Typography variant="body2">
                {type.replace(/_/g, ' ')}
              </Typography>
            </Box>
          );
        })}
      </Box>
    </Paper>
  );
}

