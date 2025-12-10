import { TextField, InputAdornment, Box, ToggleButtonGroup, ToggleButton, Tooltip } from '@mui/material';
import { Search as SearchIcon, AutoAwesome, Search as KeywordIcon } from '@mui/icons-material';
import { useSearch } from '../../hooks/useSearch';

export function SearchBar() {
  const { query, setQuery, searchMode, setSearchMode } = useSearch();

  const handleModeChange = (
    event: React.MouseEvent<HTMLElement>,
    newMode: 'keyword' | 'semantic' | null,
  ) => {
    if (newMode !== null) {
      setSearchMode(newMode);
    }
  };

  return (
    <Box sx={{ mb: 3 }}>
      <Box sx={{ display: 'flex', gap: 2, alignItems: 'center', mb: 1 }}>
        <TextField
          fullWidth
          placeholder={
            searchMode === 'semantic'
              ? "Search by meaning (e.g., 'universities with strong remote sensing programs')..."
              : "Search universities, faculty, courses, programs..."
          }
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchIcon />
              </InputAdornment>
            ),
          }}
          sx={{
            '& .MuiOutlinedInput-root': {
              backgroundColor: 'white',
            },
          }}
        />
        <ToggleButtonGroup
          value={searchMode}
          exclusive
          onChange={handleModeChange}
          aria-label="search mode"
          size="small"
        >
          <Tooltip title="Keyword search - matches exact words">
            <ToggleButton value="keyword" aria-label="keyword search">
              <KeywordIcon sx={{ mr: 0.5 }} fontSize="small" />
              Keyword
            </ToggleButton>
          </Tooltip>
          <Tooltip title="Semantic search - understands meaning and context">
            <ToggleButton value="semantic" aria-label="semantic search">
              <AutoAwesome sx={{ mr: 0.5 }} fontSize="small" />
              Semantic
            </ToggleButton>
          </Tooltip>
        </ToggleButtonGroup>
      </Box>
    </Box>
  );
}

