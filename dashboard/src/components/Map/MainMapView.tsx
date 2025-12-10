import { useState, useEffect } from 'react';
import { MapContainer, TileLayer, Marker, useMap } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import { Box, Typography, Paper, IconButton, Drawer, CircularProgress, Alert } from '@mui/material';
import { FilterList } from '@mui/icons-material';
import { useDataStore } from '../../store/dataStore';
import { useFilters } from '../../hooks/useFilters';
import { useDataLoader } from '../../hooks/useDataLoader';
import { UniversityDetailOverlay } from './UniversityDetailOverlay';
import { FilterPanel } from '../Search/FilterPanel';
import { MapNavigationMenu } from './MapNavigationMenu';
import type { University } from '../../types';

// Fix default marker icons
delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
});

// Custom marker icon with better visibility
const createCustomIcon = (isAccredited: boolean) => {
  return L.divIcon({
    className: 'custom-marker',
    html: `<div style="
      background-color: ${isAccredited ? '#2c5f2d' : '#4a7c59'};
      width: 24px;
      height: 24px;
      border-radius: 50%;
      border: 2px solid white;
      box-shadow: 0 2px 4px rgba(0,0,0,0.3);
    "></div>`,
    iconSize: [24, 24],
    iconAnchor: [12, 12],
  });
};

function MapBounds() {
  const { filteredUniversities } = useFilters();
  const map = useMap();

  useEffect(() => {
    if (filteredUniversities.length > 0) {
      const bounds = filteredUniversities
        .filter((u) => u.Latitude && u.Longitude)
        .map((u) => [parseFloat(u.Latitude), parseFloat(u.Longitude)] as [number, number]);
      
      if (bounds.length > 0) {
        // Fit bounds to show US and Canada
        const latlngs = bounds.map(b => L.latLng(b[0], b[1]));
        const boundsObj = L.latLngBounds(latlngs);
        map.fitBounds(boundsObj, { 
          padding: [50, 50],
          maxZoom: 6
        });
      }
    } else {
      // Default view for US and Canada - centered on North America
      map.setView([45, -95], 4);
    }
  }, [filteredUniversities, map]);

  return null;
}

export function MainMapView() {
  const { loading, error } = useDataLoader();
  const { data } = useDataStore();
  const { filteredUniversities } = useFilters();
  const [selectedUniversity, setSelectedUniversity] = useState<University | null>(null);
  const [filterDrawerOpen, setFilterDrawerOpen] = useState(false);

  if (loading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', flexDirection: 'column', gap: 2 }}>
        <CircularProgress />
        <Typography>Loading map data...</Typography>
      </Box>
    );
  }

  if (error) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', p: 3 }}>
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

  if (!data) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh' }}>
        <Typography>No data available</Typography>
      </Box>
    );
  }

  const universitiesToShow = filteredUniversities.filter(
    (u) => u.Latitude && u.Longitude && !isNaN(parseFloat(u.Latitude)) && !isNaN(parseFloat(u.Longitude))
  );

  // Default center for US and Canada - optimized for North America view
  const defaultCenter: [number, number] = [45, -95]; // Center of North America (US/Canada)
  const defaultZoom = 4; // Zoom level to show entire US and Canada

  const handleMarkerClick = (university: University) => {
    setSelectedUniversity(university);
  };

  const handleCloseOverlay = () => {
    setSelectedUniversity(null);
  };

  return (
    <Box sx={{ position: 'relative', width: '100%', height: '100vh', overflow: 'hidden' }}>
      {/* Map */}
      <MapContainer
        center={defaultCenter}
        zoom={defaultZoom}
        minZoom={3}
        maxZoom={18}
        style={{ height: '100%', width: '100%', zIndex: 0 }}
        zoomControl={true}
        scrollWheelZoom={true}
      >
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        />
        <MapBounds />
        {universitiesToShow.map((univ) => {
          const lat = parseFloat(univ.Latitude);
          const lng = parseFloat(univ.Longitude);
          if (isNaN(lat) || isNaN(lng)) return null;

          const isAccredited = univ.is_saf_accredited === 'TRUE';
          const customIcon = createCustomIcon(isAccredited);

          return (
            <Marker
              key={univ.id}
              position={[lat, lng]}
              icon={customIcon}
              eventHandlers={{
                click: () => handleMarkerClick(univ),
              }}
            />
          );
        })}
      </MapContainer>

      {/* Info Panel */}
      <Paper
        sx={{
          position: 'absolute',
          top: 16,
          left: 16,
          p: 2,
          zIndex: 1000,
          minWidth: 250,
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
          backdropFilter: 'blur(10px)',
        }}
      >
        <Typography variant="h6" sx={{ mb: 1 }}>
          SAF AI Dashboard
        </Typography>
        <Typography variant="body2" color="text.secondary">
          {universitiesToShow.length} of {data.universities.length} universities
        </Typography>
        <Box sx={{ mt: 1, display: 'flex', gap: 1, alignItems: 'center' }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
            <Box
              sx={{
                width: 12,
                height: 12,
                borderRadius: '50%',
                backgroundColor: '#2c5f2d',
                border: '1px solid white',
              }}
            />
            <Typography variant="caption">SAF Accredited</Typography>
          </Box>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5, ml: 1 }}>
            <Box
              sx={{
                width: 12,
                height: 12,
                borderRadius: '50%',
                backgroundColor: '#4a7c59',
                border: '1px solid white',
              }}
            />
            <Typography variant="caption">Other</Typography>
          </Box>
        </Box>
      </Paper>

      {/* Filter Button */}
      <IconButton
        sx={{
          position: 'absolute',
          top: 16,
          right: 16,
          zIndex: 1000,
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
          '&:hover': {
            backgroundColor: 'rgba(255, 255, 255, 1)',
          },
        }}
        onClick={() => setFilterDrawerOpen(true)}
      >
        <FilterList />
      </IconButton>

      {/* Navigation Menu */}
      <MapNavigationMenu />

      {/* Filter Drawer */}
      <Drawer
        anchor="right"
        open={filterDrawerOpen}
        onClose={() => setFilterDrawerOpen(false)}
        PaperProps={{
          sx: { width: 320, p: 2 },
        }}
      >
        <FilterPanel />
      </Drawer>

      {/* University Detail Overlay */}
      {selectedUniversity && (
        <UniversityDetailOverlay
          university={selectedUniversity}
          onClose={handleCloseOverlay}
        />
      )}
    </Box>
  );
}

