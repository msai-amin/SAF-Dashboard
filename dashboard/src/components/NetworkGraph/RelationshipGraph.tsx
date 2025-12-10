import { useEffect, useRef, useState, useMemo, useCallback } from 'react';
import { Network } from 'vis-network';
import { DataSet } from 'vis-data';
import 'vis-network/styles/vis-network.min.css';
import { Box, IconButton, Tooltip } from '@mui/material';
import { ZoomIn, ZoomOut, FitScreen, Fullscreen } from '@mui/icons-material';
import { useDataStore } from '../../store/dataStore';
import type { GraphFilters, GraphNode, GraphEdge } from '../../utils/networkGraphUtils';
import {
  calculateNodeDegrees,
  buildGraphNodes,
  buildGraphEdges,
  getEntityById,
} from '../../utils/networkGraphUtils';

interface RelationshipGraphProps {
  filters: GraphFilters;
  onNodeSelect?: (nodeId: string) => void;
  selectedNodeId?: string;
  searchQuery?: string;
}

export function RelationshipGraph({
  filters,
  onNodeSelect,
  selectedNodeId,
  searchQuery = '',
}: RelationshipGraphProps) {
  const { data } = useDataStore();
  const networkRef = useRef<HTMLDivElement>(null);
  const networkInstanceRef = useRef<Network | null>(null);
  const [layout, setLayout] = useState<'force' | 'hierarchical' | 'circular'>('force');

  // Calculate node degrees
  const nodeDegrees = useMemo(() => {
    if (!data) return new Map<string, number>();
    return calculateNodeDegrees(data);
  }, [data]);

  // Build nodes and edges based on filters
  const { nodes, edges, nodeIds } = useMemo(() => {
    if (!data) return { nodes: [], edges: [], nodeIds: new Set<string>() };

    const graphNodes = buildGraphNodes(data, filters, nodeDegrees);
    const nodeIdSet = new Set(graphNodes.map(n => n.id));
    const graphEdges = buildGraphEdges(data, filters, nodeIdSet);

    // Highlight search matches
    if (searchQuery.trim()) {
      const queryLower = searchQuery.toLowerCase();
      graphNodes.forEach(node => {
        if (node.title.toLowerCase().includes(queryLower)) {
          node.value = (node.value || 10) * 1.5; // Make larger
          // @ts-ignore - vis-network supports this
          node.color = { background: '#ffeb3b', border: '#fbc02d' };
        }
      });
    }

    // Highlight selected node
    if (selectedNodeId) {
      graphNodes.forEach(node => {
        if (node.id === selectedNodeId) {
          // @ts-ignore
          node.color = { background: '#2196f3', border: '#1976d2' };
          node.value = (node.value || 10) * 2;
        }
      });
    }

    return { nodes: graphNodes, edges: graphEdges, nodeIds: nodeIdSet };
  }, [data, filters, nodeDegrees, searchQuery, selectedNodeId]);

  // Create network
  useEffect(() => {
    if (!data || !networkRef.current || nodes.length === 0) return;

    const nodeSet = new DataSet(nodes);
    const edgeSet = new DataSet(edges);
    
    // Debug: Log edge count
    if (edges.length > 0) {
      console.log(`Creating network with ${nodes.length} nodes and ${edges.length} edges`);
    }

    // Layout options
    const layoutOptions: any = {
      layout: {
        improvedLayout: false, // Disable improved layout to avoid warnings
      },
    };
    if (layout === 'hierarchical') {
      layoutOptions.layout.hierarchical = {
        enabled: true,
        direction: 'UD',
        sortMethod: 'directed',
        levelSeparation: 150,
        nodeSpacing: 200,
        treeSpacing: 200,
        blockShifting: true,
        edgeMinimization: true,
        parentCentralization: true,
      };
    } else if (layout === 'circular') {
      layoutOptions.layout.hierarchical = {
        enabled: false,
      };
    }

    const options: any = {
      nodes: {
        shape: 'dot',
        font: {
          size: filters.showLabels ? 12 : 0,
          color: '#333',
        },
        borderWidth: 2,
        shadow: true,
        scaling: {
          min: 8,
          max: 30,
        },
      },
      edges: {
        width: 3,
        arrows: {
          to: {
            enabled: true,
            scaleFactor: 0.8,
            type: 'arrow',
          },
        },
        smooth: {
          enabled: true,
          type: 'continuous',
          roundness: 0.5,
        },
        font: {
          size: 10,
          align: 'middle',
          color: '#333',
        },
        color: {
          color: '#848484',
          highlight: '#ff6b6b',
          opacity: 1.0,
        },
        selectionWidth: 4,
        shadow: {
          enabled: false,
        },
      },
      physics: {
        enabled: layout !== 'hierarchical',
        stabilization: {
          enabled: true,
          iterations: 200,
        },
        barnesHut: {
          gravitationalConstant: -2000,
          centralGravity: 0.1,
          springLength: 200,
          springConstant: 0.04,
          damping: 0.09,
        },
      },
      interaction: {
        hover: true,
        tooltipDelay: 100,
        zoomView: true,
        dragView: true,
      },
      groups: {
        university: {
          color: { background: '#1976d2', border: '#0d47a1' },
          shape: 'dot',
        },
        department: {
          color: { background: '#388e3c', border: '#1b5e20' },
          shape: 'dot',
        },
        program: {
          color: { background: '#f57c00', border: '#e65100' },
          shape: 'dot',
        },
        course: {
          color: { background: '#fbc02d', border: '#f9a825' },
          shape: 'dot',
        },
        faculty: {
          color: { background: '#7b1fa2', border: '#4a148c' },
          shape: 'dot',
        },
        researchCenter: {
          color: { background: '#c2185b', border: '#880e4f' },
          shape: 'dot',
        },
      },
      ...layoutOptions,
    };

    const network = new Network(networkRef.current, { nodes: nodeSet, edges: edgeSet }, options);
    networkInstanceRef.current = network;

    // Fit to screen after stabilization
    network.on('stabilizationEnd', () => {
      network.fit({ animation: true });
    });

    // Handle node selection
    network.on('click', (params) => {
      if (params.nodes.length > 0 && onNodeSelect) {
        onNodeSelect(params.nodes[0] as string);
      }
    });

    // Handle edge selection
    network.on('click', (params) => {
      if (params.edges.length > 0) {
        const edge = edges.find(e => e.from === params.edges[0]);
        if (edge) {
          console.log('Selected edge:', edge);
        }
      }
    });

    return () => {
      network.destroy();
    };
  }, [data, nodes, edges, layout, filters.showLabels, onNodeSelect]);

  const handleZoomIn = useCallback(() => {
    if (networkInstanceRef.current) {
      const scale = networkInstanceRef.current.getScale();
      networkInstanceRef.current.moveTo({ scale: scale * 1.2 });
    }
  }, []);

  const handleZoomOut = useCallback(() => {
    if (networkInstanceRef.current) {
      const scale = networkInstanceRef.current.getScale();
      networkInstanceRef.current.moveTo({ scale: scale * 0.8 });
    }
  }, []);

  const handleFit = useCallback(() => {
    if (networkInstanceRef.current) {
      networkInstanceRef.current.fit({ animation: true });
    }
  }, []);

  if (!data) return null;

  return (
    <Box sx={{ position: 'relative', width: '100%', height: '100%' }}>
      {/* Zoom Controls */}
      <Box
        sx={{
          position: 'absolute',
          top: 10,
          right: 10,
          zIndex: 1000,
          display: 'flex',
          flexDirection: 'column',
          gap: 1,
          backgroundColor: 'rgba(255, 255, 255, 0.9)',
          borderRadius: 1,
          p: 0.5,
        }}
      >
        <Tooltip title="Zoom In">
          <IconButton size="small" onClick={handleZoomIn}>
            <ZoomIn />
          </IconButton>
        </Tooltip>
        <Tooltip title="Zoom Out">
          <IconButton size="small" onClick={handleZoomOut}>
            <ZoomOut />
          </IconButton>
        </Tooltip>
        <Tooltip title="Fit to Screen">
          <IconButton size="small" onClick={handleFit}>
            <FitScreen />
          </IconButton>
        </Tooltip>
      </Box>

      {/* Layout Selector */}
      <Box
        sx={{
          position: 'absolute',
          top: 10,
          left: 10,
          zIndex: 1000,
          backgroundColor: 'rgba(255, 255, 255, 0.9)',
          borderRadius: 1,
          p: 1,
        }}
      >
        <select
          value={layout}
          onChange={(e) => setLayout(e.target.value as 'force' | 'hierarchical' | 'circular')}
          style={{ padding: '4px 8px', borderRadius: '4px', border: '1px solid #ccc' }}
        >
          <option value="force">Force-Directed</option>
          <option value="hierarchical">Hierarchical</option>
          <option value="circular">Circular</option>
        </select>
      </Box>

      {/* Graph Container */}
      <div ref={networkRef} style={{ width: '100%', height: '100%' }} />
    </Box>
  );
}
