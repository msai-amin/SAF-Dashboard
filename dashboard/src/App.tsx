import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { MainLayout } from './components/Layout/MainLayout';
import { MainMapView } from './components/Map/MainMapView';
import { Overview } from './pages/Overview';
import { MapPage } from './pages/MapPage';
import { NetworkPage } from './pages/NetworkPage';
import { StatisticsPage } from './pages/StatisticsPage';
import { SearchPage } from './pages/SearchPage';
import { UniversityDetail } from './components/DetailViews/UniversityDetail';

const theme = createTheme({
  palette: {
    primary: {
      main: '#2c5f2d',
    },
    secondary: {
      main: '#4a7c59',
    },
  },
});

function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<MainMapView />} />
          <Route path="/overview" element={<MainLayout><Overview /></MainLayout>} />
          <Route path="/map" element={<MainLayout><MapPage /></MainLayout>} />
          <Route path="/network" element={<MainLayout><NetworkPage /></MainLayout>} />
          <Route path="/statistics" element={<MainLayout><StatisticsPage /></MainLayout>} />
          <Route path="/search" element={<MainLayout><SearchPage /></MainLayout>} />
          <Route path="/university/:id" element={<MainLayout><UniversityDetail /></MainLayout>} />
        </Routes>
      </BrowserRouter>
    </ThemeProvider>
  );
}

export default App;
