import { Box, Typography, CircularProgress } from '@mui/material';
import { useDataStore } from '../store/dataStore';
import { StatsDashboard } from '../components/Statistics/StatsDashboard';

export function Overview() {
  const { data } = useDataStore();

  if (!data) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: '400px' }}>
        <Box sx={{ textAlign: 'center' }}>
          <CircularProgress />
          <Typography variant="body1" sx={{ mt: 2 }}>Loading dashboard data...</Typography>
        </Box>
      </Box>
    );
  }

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 2 }}>
        Dashboard Overview
      </Typography>
      <Typography variant="body1" color="text.secondary" sx={{ mb: 4 }}>
        Welcome to the SAF AI Dashboard. Explore universities, faculty, courses, and research centers
        in forestry and natural resources.
      </Typography>
      <StatsDashboard />
    </Box>
  );
}

