import { Box } from '@mui/material';
import { UniversityMap } from '../components/Map/UniversityMap';
import { FilterPanel } from '../components/Search/FilterPanel';

export function MapPage() {
  return (
    <Box>
      <Box sx={{ display: 'flex', gap: 3 }}>
        <Box sx={{ flex: '0 0 300px' }}>
          <FilterPanel />
        </Box>
        <Box sx={{ flex: 1 }}>
          <UniversityMap />
        </Box>
      </Box>
    </Box>
  );
}

