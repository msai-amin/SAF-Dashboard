import { Box, Paper, Typography, Chip, Divider, List, ListItem, ListItemText } from '@mui/material';
import { useDataStore } from '../../store/dataStore';
import { getEntityById } from '../../utils/networkGraphUtils';
import type { EntityType } from '../../utils/networkGraphUtils';
import type { University, Faculty } from '../../types';

interface NetworkGraphInfoPanelProps {
  selectedNodeId: string | null;
  onClose: () => void;
}

export function NetworkGraphInfoPanel({ selectedNodeId, onClose }: NetworkGraphInfoPanelProps) {
  const { data } = useDataStore();

  if (!selectedNodeId || !data) {
    return (
      <Paper sx={{ p: 2, height: '100%' }}>
        <Typography variant="body2" color="text.secondary">
          Click on a node to see details
        </Typography>
      </Paper>
    );
  }

  const entity = getEntityById(data, selectedNodeId);
  if (!entity) {
    return (
      <Paper sx={{ p: 2, height: '100%' }}>
        <Typography variant="body2" color="error">
          Entity not found
        </Typography>
      </Paper>
    );
  }

  // Determine entity type by checking properties
  let entityType: EntityType = 'university';
  if ('focus' in entity) {
    entityType = 'researchCenter';
  } else if ('title' in entity && 'code' in entity && 'full_code' in entity) {
    entityType = 'course';
  } else if ('university_name' in entity) {
    entityType = 'program';
  } else if ('department_id' in entity && 'expertise' in entity) {
    entityType = 'faculty';
  } else if ('code' in entity && 'university_id' in entity && !('title' in entity)) {
    entityType = 'department';
  } else {
    entityType = 'university';
  }

  // Get relationships
  const outgoingRels = data.relationshipsByStartId.get(selectedNodeId) || [];
  const incomingRels = data.relationshipsByEndId.get(selectedNodeId) || [];

  return (
    <Paper sx={{ p: 2, height: '100%', overflow: 'auto' }}>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
        <Typography variant="h6">Entity Details</Typography>
        <Chip label={entityType} size="small" color="primary" />
      </Box>

      <Divider sx={{ mb: 2 }} />

      <Box sx={{ mb: 2 }}>
        <Typography variant="subtitle2" color="text.secondary" sx={{ mb: 0.5 }}>
          Name
        </Typography>
        <Typography variant="body1">
          {'name' in entity ? entity.name : 'title' in entity ? entity.title : selectedNodeId}
        </Typography>
      </Box>

      {entityType === 'university' && (
        <Box sx={{ mb: 2 }}>
          <Typography variant="subtitle2" color="text.secondary" sx={{ mb: 0.5 }}>
            Location
          </Typography>
          <Typography variant="body2">
            {(entity as University).location}, {(entity as University).state}
          </Typography>
        </Box>
      )}

      {entityType === 'faculty' && (
        <>
          {(entity as Faculty).title && (
            <Box sx={{ mb: 2 }}>
              <Typography variant="subtitle2" color="text.secondary" sx={{ mb: 0.5 }}>
                Title
              </Typography>
              <Typography variant="body2">{(entity as Faculty).title}</Typography>
            </Box>
          )}
          {(entity as Faculty).expertise && Array.isArray((entity as Faculty).expertise) && (entity as Faculty).expertise!.length > 0 && (
            <Box sx={{ mb: 2 }}>
              <Typography variant="subtitle2" color="text.secondary" sx={{ mb: 0.5 }}>
                Expertise
              </Typography>
              <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
                {(entity as Faculty).expertise!.map((exp, idx) => (
                  <Chip key={idx} label={String(exp)} size="small" variant="outlined" />
                ))}
              </Box>
            </Box>
          )}
        </>
      )}

      <Divider sx={{ my: 2 }} />

      <Box sx={{ mb: 2 }}>
        <Typography variant="subtitle2" sx={{ mb: 1 }}>
          Outgoing Relationships ({outgoingRels.length})
        </Typography>
        <List dense>
          {outgoingRels.slice(0, 10).map((rel, idx) => {
            const targetEntity = getEntityById(data, rel.end_id);
            return (
              <ListItem key={idx}>
                <ListItemText
                  primary={rel.type.replace(/_/g, ' ')}
                  secondary={targetEntity ? ('name' in targetEntity ? targetEntity.name : 'title' in targetEntity ? targetEntity.title : rel.end_id) : rel.end_id}
                />
              </ListItem>
            );
          })}
          {outgoingRels.length > 10 && (
            <Typography variant="caption" color="text.secondary" sx={{ pl: 2 }}>
              ... and {outgoingRels.length - 10} more
            </Typography>
          )}
        </List>
      </Box>

      <Box>
        <Typography variant="subtitle2" sx={{ mb: 1 }}>
          Incoming Relationships ({incomingRels.length})
        </Typography>
        <List dense>
          {incomingRels.slice(0, 10).map((rel, idx) => {
            const sourceEntity = getEntityById(data, rel.start_id);
            return (
              <ListItem key={idx}>
                <ListItemText
                  primary={rel.type.replace(/_/g, ' ')}
                  secondary={sourceEntity ? ('name' in sourceEntity ? sourceEntity.name : 'title' in sourceEntity ? sourceEntity.title : rel.start_id) : rel.start_id}
                />
              </ListItem>
            );
          })}
          {incomingRels.length > 10 && (
            <Typography variant="caption" color="text.secondary" sx={{ pl: 2 }}>
              ... and {incomingRels.length - 10} more
            </Typography>
          )}
        </List>
      </Box>
    </Paper>
  );
}

