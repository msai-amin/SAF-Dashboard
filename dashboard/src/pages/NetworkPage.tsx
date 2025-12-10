import { useState, useMemo } from 'react';
import { Box, Typography, Paper } from '@mui/material';
import { RelationshipGraph } from '../components/NetworkGraph/RelationshipGraph';
import { NetworkGraphControls } from '../components/NetworkGraph/NetworkGraphControls';
import { NetworkGraphLegend } from '../components/NetworkGraph/NetworkGraphLegend';
import { NetworkGraphInfoPanel } from '../components/NetworkGraph/NetworkGraphInfoPanel';
import { useDataStore } from '../store/dataStore';
import type { GraphFilters } from '../utils/networkGraphUtils';

const DEFAULT_FILTERS: GraphFilters = {
  entityTypes: ['university', 'department', 'program'],
  relationshipTypes: [],
  minConnections: 0,
  showLabels: true,
};

export function NetworkPage() {
  const { data } = useDataStore();
  const [filters, setFilters] = useState<GraphFilters>(DEFAULT_FILTERS);
  const [selectedNodeId, setSelectedNodeId] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState('');

  const relationshipTypes = useMemo(() => {
    if (!data) return [];
    return Array.from(new Set(data.relationships.map(r => r.type))).sort();
  }, [data]);

  const universities = useMemo(() => {
    if (!data) return [];
    return data.universities.map(u => ({ id: u.id, name: u.name }));
  }, [data]);

  const handleReset = () => {
    setFilters(DEFAULT_FILTERS);
    setSelectedNodeId(null);
    setSearchQuery('');
  };

  const handleSearch = (query: string) => {
    setSearchQuery(query);
    // Optionally filter nodes based on search
  };

  if (!data) {
    return (
      <Box sx={{ p: 3 }}>
        <Typography>Loading data...</Typography>
      </Box>
    );
  }

  return (
    <Box sx={{ p: 3, height: 'calc(100vh - 64px)', display: 'flex', flexDirection: 'column' }}>
      <Typography variant="h4" sx={{ mb: 3 }}>
        Relationship Network Graph
      </Typography>

      <Box sx={{ display: 'grid', gridTemplateColumns: { xs: '1fr', md: '3fr 6fr 3fr' }, gap: 2, flex: 1, minHeight: 0 }}>
        {/* Left Sidebar - Controls */}
        <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: 0 }}>
          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2, height: '100%', overflow: 'hidden' }}>
            <NetworkGraphControls
              filters={filters}
              onFiltersChange={setFilters}
              relationshipTypes={relationshipTypes}
              universities={universities}
              onReset={handleReset}
              onSearch={handleSearch}
            />
            <Box sx={{ flex: 1, minHeight: 0, overflow: 'auto' }}>
              <NetworkGraphLegend relationshipTypes={relationshipTypes} />
            </Box>
          </Box>
        </Box>

        {/* Center - Graph */}
        <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: 0 }}>
          <Paper sx={{ flex: 1, minHeight: 0, position: 'relative' }}>
            <RelationshipGraph
              filters={filters}
              onNodeSelect={setSelectedNodeId}
              selectedNodeId={selectedNodeId}
              searchQuery={searchQuery}
            />
          </Paper>
        </Box>

        {/* Right Sidebar - Info Panel */}
        <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: 0 }}>
          <NetworkGraphInfoPanel
            selectedNodeId={selectedNodeId}
            onClose={() => setSelectedNodeId(null)}
          />
        </Box>
      </Box>

      {/* Statistics */}
      <Box sx={{ mt: 2, display: 'flex', gap: 2, flexWrap: 'wrap' }}>
        <Typography variant="body2" color="text.secondary">
          Total Relationships: {data.relationships.length}
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Universities: {data.universities.length}
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Departments: {data.departments.length}
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Programs: {data.programs.length}
        </Typography>
      </Box>
    </Box>
  );
}
