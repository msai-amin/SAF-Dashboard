import { Box, Typography, Paper, List, ListItem, ListItemText, Chip, Divider, LinearProgress, CircularProgress } from '@mui/material';
import { SearchBar } from '../components/Search/SearchBar';
import { FilterPanel } from '../components/Search/FilterPanel';
import { useSearch } from '../hooks/useSearch';
import { useNavigate } from 'react-router-dom';

export function SearchPage() {
  const { query, results, isSearching, searchMode } = useSearch();
  const navigate = useNavigate();

  const getTypeColor = (type: string) => {
    switch (type) {
      case 'university':
        return 'primary';
      case 'department':
        return 'success';
      case 'faculty':
        return 'info';
      case 'course':
        return 'warning';
      case 'program':
        return 'secondary';
      case 'researchCenter':
        return 'error';
      default:
        return 'default';
    }
  };

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 2 }}>
        Search
      </Typography>
      <SearchBar />
      <Box sx={{ display: 'flex', gap: 3, mt: 3 }}>
        <Box sx={{ flex: '0 0 300px' }}>
          <FilterPanel />
        </Box>
        <Box sx={{ flex: 1 }}>
          <Paper>
            <Box sx={{ p: 2 }}>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 1 }}>
                <Typography variant="h6">
                  {isSearching ? 'Searching...' : `${results.length} result${results.length !== 1 ? 's' : ''} found`}
                  {query && !isSearching && ` for "${query}"`}
                </Typography>
                {searchMode === 'semantic' && (
                  <Chip
                    label="Semantic Search"
                    size="small"
                    color="primary"
                    icon={<Box component="span" sx={{ fontSize: '0.875rem' }}>✨</Box>}
                  />
                )}
              </Box>
              {isSearching && <LinearProgress sx={{ mt: 1 }} />}
            </Box>
            <Divider />
            {isSearching ? (
              <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', p: 4 }}>
                <CircularProgress />
              </Box>
            ) : (
              <List>
                {results.length === 0 ? (
                  <ListItem>
                    <ListItemText 
                      primary="No results found. Try a different search term." 
                      secondary={searchMode === 'semantic' ? "Semantic search understands meaning - try describing what you're looking for." : null}
                    />
                  </ListItem>
                ) : (
                  results.map((result, index) => (
                    <Box key={result.id}>
                      <ListItem
                        onClick={() => {
                          // Navigate to detail view based on type
                          if (result.type === 'university') {
                            navigate(`/university/${result.id}`);
                          } else {
                            navigate(`/${result.type}/${result.id}`);
                          }
                        }}
                        sx={{ cursor: 'pointer', '&:hover': { backgroundColor: 'action.hover' } }}
                      >
                        <ListItemText
                          primary={
                            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, flexWrap: 'wrap' }}>
                              <Chip
                                label={result.type}
                                size="small"
                                color={getTypeColor(result.type) as any}
                              />
                              {result.title}
                              {result.similarity !== undefined && (
                                <Chip
                                  label={`${Math.round(result.similarity * 100)}% match`}
                                  size="small"
                                  variant="outlined"
                                  sx={{ ml: 'auto' }}
                                />
                              )}
                            </Box>
                          }
                          secondary={
                            <>
                              {result.subtitle}
                              {result.matchedChunk && (
                                <Typography variant="caption" color="text.secondary" component="span" sx={{ mt: 0.5, display: 'block' }}>
                                  Matched section: {result.matchedChunk.section}
                                </Typography>
                              )}
                            </>
                          }
                        />
                      </ListItem>
                      {index < results.length - 1 && <Divider />}
                    </Box>
                  ))
                )}
              </List>
            )}
          </Paper>
        </Box>
      </Box>
    </Box>
  );
}

