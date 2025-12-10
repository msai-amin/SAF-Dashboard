import { useEffect } from 'react';
import { MapContainer, TileLayer, Marker, Popup, useMap } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import { useDataStore } from '../../store/dataStore';
import { useFilters } from '../../hooks/useFilters';
import { Box, Typography, Paper } from '@mui/material';

// Fix default marker icons
delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
});

function MapContent() {
  const { filteredUniversities } = useFilters();
  const map = useMap();

  useEffect(() => {
    if (filteredUniversities.length > 0) {
      const bounds = filteredUniversities
        .filter((u) => u.Latitude && u.Longitude)
        .map((u) => [parseFloat(u.Latitude), parseFloat(u.Longitude)] as [number, number]);
      
      if (bounds.length > 0) {
        map.fitBounds(bounds, { padding: [50, 50] });
      }
    }
  }, [filteredUniversities, map]);

  return null;
}

export function UniversityMap() {
  const { data } = useDataStore();
  const { filteredUniversities } = useFilters();

  if (!data) return null;

  const universitiesToShow = filteredUniversities.filter(
    (u) => u.Latitude && u.Longitude && !isNaN(parseFloat(u.Latitude)) && !isNaN(parseFloat(u.Longitude))
  );

  // Default center (US center)
  const defaultCenter: [number, number] = [39.8283, -98.5795];
  const defaultZoom = 4;

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 2 }}>
        University Map
      </Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
        Showing {universitiesToShow.length} of {data.universities.length} universities
      </Typography>
      <Paper sx={{ height: '600px', overflow: 'hidden' }}>
        <MapContainer
          center={defaultCenter}
          zoom={defaultZoom}
          style={{ height: '100%', width: '100%' }}
        >
          <TileLayer
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          />
          <MapContent />
          {universitiesToShow.map((univ) => {
            const lat = parseFloat(univ.Latitude);
            const lng = parseFloat(univ.Longitude);
            if (isNaN(lat) || isNaN(lng)) return null;

            return (
              <Marker key={univ.id} position={[lat, lng]}>
                <Popup>
                  <Box>
                    <Typography variant="h6">{univ.name}</Typography>
                    <Typography variant="body2">{univ.location}, {univ.state}</Typography>
                    <Typography variant="body2">{univ.region}</Typography>
                    {univ.is_saf_accredited === 'TRUE' && (
                      <Typography variant="body2" color="primary">
                        SAF Accredited
                      </Typography>
                    )}
                  </Box>
                </Popup>
              </Marker>
            );
          })}
        </MapContainer>
      </Paper>
    </Box>
  );
}

