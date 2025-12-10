import { Box, Typography, CircularProgress, Alert } from '@mui/material';
import { Header } from './Header';
import { Sidebar } from './Sidebar';
import { useDataLoader } from '../../hooks/useDataLoader';

interface MainLayoutProps {
  children: React.ReactNode;
}

export function MainLayout({ children }: MainLayoutProps) {
  const { loading, error } = useDataLoader();

  if (loading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', width: '100vw' }}>
        <Box sx={{ textAlign: 'center' }}>
          <Typography variant="h6" sx={{ mb: 2 }}>Loading data...</Typography>
          <CircularProgress />
        </Box>
      </Box>
    );
  }

  if (error) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', width: '100vw', p: 3 }}>
        <Alert severity="error" sx={{ maxWidth: 600 }}>
          <Typography variant="h6" sx={{ mb: 1 }}>Error loading data</Typography>
          <Typography>{error}</Typography>
          <Typography variant="body2" sx={{ mt: 2 }}>
            Please check the browser console for more details.
          </Typography>
        </Alert>
      </Box>
    );
  }

  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', height: '100vh' }}>
      <Header />
      <Box sx={{ display: 'flex', flex: 1, overflow: 'hidden' }}>
        <Sidebar />
        <Box
          component="main"
          sx={{
            flexGrow: 1,
            p: 3,
            overflow: 'auto',
            backgroundColor: '#fafafa',
          }}
        >
          {children}
        </Box>
      </Box>
    </Box>
  );
}

