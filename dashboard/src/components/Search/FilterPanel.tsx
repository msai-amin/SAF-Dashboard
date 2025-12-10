import {
  Box,
  Paper,
  Typography,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  FormControlLabel,
  Checkbox,
  Chip,
  Stack,
} from '@mui/material';
import { useFilters } from '../../hooks/useFilters';

export function FilterPanel() {
  const { filters, setFilters, availableRegions, availableStates } = useFilters();

  return (
    <Paper sx={{ p: 2, mb: 3 }}>
      <Typography variant="h6" sx={{ mb: 2 }}>
        Filters
      </Typography>
      <Stack spacing={2}>
        <FormControl fullWidth size="small">
          <InputLabel>Region</InputLabel>
          <Select
            value={filters.region || ''}
            label="Region"
            onChange={(e) => setFilters({ ...filters, region: e.target.value || undefined })}
          >
            <MenuItem value="">All Regions</MenuItem>
            {availableRegions.map((region) => (
              <MenuItem key={region} value={region}>
                {region}
              </MenuItem>
            ))}
          </Select>
        </FormControl>

        <FormControl fullWidth size="small">
          <InputLabel>State</InputLabel>
          <Select
            value={filters.state || ''}
            label="State"
            onChange={(e) => setFilters({ ...filters, state: e.target.value || undefined })}
          >
            <MenuItem value="">All States</MenuItem>
            {availableStates.map((state) => (
              <MenuItem key={state} value={state}>
                {state}
              </MenuItem>
            ))}
          </Select>
        </FormControl>

        <FormControl fullWidth size="small">
          <InputLabel>Control Type</InputLabel>
          <Select
            value={filters.control || ''}
            label="Control Type"
            onChange={(e) =>
              setFilters({ ...filters, control: (e.target.value as any) || undefined })
            }
          >
            <MenuItem value="">All Types</MenuItem>
            <MenuItem value="Public">Public</MenuItem>
            <MenuItem value="Private">Private</MenuItem>
            <MenuItem value="Tribal">Tribal</MenuItem>
          </Select>
        </FormControl>

        <FormControlLabel
          control={
            <Checkbox
              checked={filters.isSafAccredited ?? false}
              onChange={(e) =>
                setFilters({
                  ...filters,
                  isSafAccredited: e.target.checked ? true : undefined,
                })
              }
            />
          }
          label="SAF Accredited"
        />

        <FormControlLabel
          control={
            <Checkbox
              checked={filters.isLandGrant ?? false}
              onChange={(e) =>
                setFilters({
                  ...filters,
                  isLandGrant: e.target.checked ? true : undefined,
                })
              }
            />
          }
          label="Land Grant"
        />

        {(filters.region || filters.state || filters.control || filters.isSafAccredited || filters.isLandGrant) && (
          <Box>
            <Chip
              label="Clear Filters"
              onClick={() => setFilters({})}
              color="secondary"
              variant="outlined"
              sx={{ cursor: 'pointer' }}
            />
          </Box>
        )}
      </Stack>
    </Paper>
  );
}

