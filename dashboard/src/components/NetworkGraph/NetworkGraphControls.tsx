import {
  Box,
  Paper,
  Typography,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Checkbox,
  FormControlLabel,
  TextField,
  Button,
  Slider,
  Chip,
  Divider,
} from '@mui/material';
import { FilterList, Search, Refresh } from '@mui/icons-material';
import type { EntityType } from '../../types';
import type { GraphFilters } from '../../utils/networkGraphUtils';

interface NetworkGraphControlsProps {
  filters: GraphFilters;
  onFiltersChange: (filters: GraphFilters) => void;
  relationshipTypes: string[];
  universities: Array<{ id: string; name: string }>;
  onReset: () => void;
  onSearch: (query: string) => void;
}

export function NetworkGraphControls({
  filters,
  onFiltersChange,
  relationshipTypes,
  universities,
  onReset,
  onSearch,
}: NetworkGraphControlsProps) {
  const entityTypes: EntityType[] = ['university', 'department', 'program', 'course', 'faculty', 'researchCenter'];

  const handleEntityTypeToggle = (type: EntityType) => {
    const newTypes = filters.entityTypes.includes(type)
      ? filters.entityTypes.filter(t => t !== type)
      : [...filters.entityTypes, type];
    onFiltersChange({ ...filters, entityTypes: newTypes });
  };

  const handleRelationshipTypeToggle = (type: string) => {
    const newTypes = filters.relationshipTypes.includes(type)
      ? filters.relationshipTypes.filter(t => t !== type)
      : [...filters.relationshipTypes, type];
    onFiltersChange({ ...filters, relationshipTypes: newTypes });
  };

  return (
    <Paper sx={{ p: 2, height: '100%', overflow: 'auto' }}>
      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
        <FilterList />
        <Typography variant="h6">Filters & Controls</Typography>
      </Box>

      <Divider sx={{ mb: 2 }} />

      {/* Search */}
      <Box sx={{ mb: 3 }}>
        <TextField
          fullWidth
          size="small"
          placeholder="Search entities..."
          InputProps={{
            startAdornment: <Search fontSize="small" sx={{ mr: 1, color: 'text.secondary' }} />,
          }}
          onChange={(e) => onSearch(e.target.value)}
        />
      </Box>

      {/* Entity Type Filters */}
      <Box sx={{ mb: 3 }}>
        <Typography variant="subtitle2" sx={{ mb: 1 }}>
          Entity Types
        </Typography>
        {entityTypes.map((type) => (
          <FormControlLabel
            key={type}
            control={
              <Checkbox
                checked={filters.entityTypes.includes(type)}
                onChange={() => handleEntityTypeToggle(type)}
                size="small"
              />
            }
            label={type.charAt(0).toUpperCase() + type.slice(1)}
          />
        ))}
      </Box>

      <Divider sx={{ my: 2 }} />

      {/* Relationship Type Filters */}
      <Box sx={{ mb: 3 }}>
        <Typography variant="subtitle2" sx={{ mb: 1 }}>
          Relationship Types
        </Typography>
        <Box sx={{ display: 'flex', flexDirection: 'column', gap: 0.5 }}>
          <FormControlLabel
            control={
              <Checkbox
                checked={filters.relationshipTypes.length === 0}
                onChange={(e) => {
                  if (e.target.checked) {
                    onFiltersChange({ ...filters, relationshipTypes: [] });
                  }
                }}
                size="small"
              />
            }
            label="All Types"
          />
          {relationshipTypes.map((type) => (
            <FormControlLabel
              key={type}
              control={
                <Checkbox
                  checked={filters.relationshipTypes.includes(type)}
                  onChange={() => handleRelationshipTypeToggle(type)}
                  size="small"
                />
              }
              label={type.replace(/_/g, ' ')}
            />
          ))}
        </Box>
      </Box>

      <Divider sx={{ my: 2 }} />

      {/* University Filter */}
      <Box sx={{ mb: 3 }}>
        <FormControl fullWidth size="small">
          <InputLabel>University</InputLabel>
          <Select
            value={filters.universityId || 'all'}
            label="University"
            onChange={(e) =>
              onFiltersChange({
                ...filters,
                universityId: e.target.value === 'all' ? undefined : e.target.value,
              })
            }
          >
            <MenuItem value="all">All Universities</MenuItem>
            {universities.map((univ) => (
              <MenuItem key={univ.id} value={univ.id}>
                {univ.name}
              </MenuItem>
            ))}
          </Select>
        </FormControl>
      </Box>

      <Divider sx={{ my: 2 }} />

      {/* Minimum Connections */}
      <Box sx={{ mb: 3 }}>
        <Typography variant="subtitle2" sx={{ mb: 1 }}>
          Minimum Connections: {filters.minConnections}
        </Typography>
        <Slider
          value={filters.minConnections}
          onChange={(_, value) =>
            onFiltersChange({ ...filters, minConnections: value as number })
          }
          min={0}
          max={10}
          step={1}
          marks
          valueLabelDisplay="auto"
        />
      </Box>

      <Divider sx={{ my: 2 }} />

      {/* Show Labels */}
      <Box sx={{ mb: 3 }}>
        <FormControlLabel
          control={
            <Checkbox
              checked={filters.showLabels}
              onChange={(e) =>
                onFiltersChange({ ...filters, showLabels: e.target.checked })
              }
              size="small"
            />
          }
          label="Show Labels"
        />
      </Box>

      <Divider sx={{ my: 2 }} />

      {/* Reset Button */}
      <Button
        fullWidth
        variant="outlined"
        startIcon={<Refresh />}
        onClick={onReset}
      >
        Reset View
      </Button>
    </Paper>
  );
}

