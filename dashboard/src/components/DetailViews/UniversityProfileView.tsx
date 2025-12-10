import { Box, Typography, CircularProgress, Alert, Paper, TextField, InputAdornment, Chip } from '@mui/material';
import { Search as SearchIcon, HighlightOff } from '@mui/icons-material';
import { useEffect, useState, useMemo } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { loadUniversityProfile } from '../../services/dataLoader';
import type { University } from '../../types';

interface UniversityProfileViewProps {
  university: University;
}

export function UniversityProfileView({ university }: UniversityProfileViewProps) {
  const [profileContent, setProfileContent] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchMode, setSearchMode] = useState<'keyword' | 'semantic'>('keyword');

  // Simple keyword search highlighting - must be called before any early returns
  const displayContent = useMemo(() => {
    if (!profileContent || !searchQuery.trim()) {
      return profileContent;
    }

    if (searchMode === 'keyword') {
      // Escape special regex characters
      const escapedQuery = searchQuery.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const regex = new RegExp(`(${escapedQuery})`, 'gi');
      
      // Split content and wrap matches
      const parts = profileContent.split(regex);
      return parts.map((part, index) => {
        if (regex.test(part)) {
          return `==HIGHLIGHT_START==${part}==HIGHLIGHT_END==`;
        }
        return part;
      }).join('');
    }

    return profileContent;
  }, [profileContent, searchQuery, searchMode]);

  useEffect(() => {
    let cancelled = false;

    async function fetchProfile() {
      setLoading(true);
      setError(null);
      
      try {
        const content = await loadUniversityProfile(university.id, university.name);
        if (!cancelled) {
          setProfileContent(content);
        }
      } catch (err) {
        if (!cancelled) {
          setError(err instanceof Error ? err.message : 'Failed to load profile');
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    fetchProfile();

    return () => {
      cancelled = true;
    };
  }, [university.id, university.name]);

  if (loading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: 200 }}>
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Alert severity="error" sx={{ m: 2 }}>
        {error}
      </Alert>
    );
  }

  if (!profileContent) {
    return (
      <Paper sx={{ p: 3, m: 2 }}>
        <Typography variant="body1" color="text.secondary" align="center">
          AI Readiness Profile not available for {university.name}
        </Typography>
      </Paper>
    );
  }

  return (
    <Box>
      {/* Search Bar */}
      <Paper sx={{ p: 2, mb: 2 }}>
        <Box sx={{ display: 'flex', gap: 2, alignItems: 'center' }}>
          <TextField
            fullWidth
            size="small"
            placeholder="Search within this profile..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            InputProps={{
              startAdornment: (
                <InputAdornment position="start">
                  <SearchIcon fontSize="small" />
                </InputAdornment>
              ),
              endAdornment: searchQuery ? (
                <InputAdornment position="end">
                  <Box
                    component="button"
                    onClick={() => setSearchQuery('')}
                    sx={{
                      border: 'none',
                      background: 'transparent',
                      cursor: 'pointer',
                      display: 'flex',
                      alignItems: 'center',
                      padding: 0,
                    }}
                  >
                    <HighlightOff fontSize="small" color="action" />
                  </Box>
                </InputAdornment>
              ) : null,
            }}
          />
          <Chip
            label={searchMode === 'keyword' ? 'Keyword' : 'Semantic'}
            size="small"
            onClick={() => setSearchMode(searchMode === 'keyword' ? 'semantic' : 'keyword')}
            color={searchMode === 'semantic' ? 'primary' : 'default'}
            sx={{ cursor: 'pointer' }}
          />
        </Box>
      </Paper>

      <Box
        sx={{
          '& .markdown-body': {
          fontFamily: 'inherit',
          fontSize: '0.95rem',
          lineHeight: 1.6,
          color: 'text.primary',
          '& h1, & h2, & h3, & h4, & h5, & h6': {
            marginTop: 2,
            marginBottom: 1,
            fontWeight: 600,
            color: 'primary.main',
          },
          '& h1': {
            fontSize: '2rem',
            borderBottom: '2px solid',
            borderColor: 'divider',
            paddingBottom: 1,
          },
          '& h2': {
            fontSize: '1.75rem',
            borderBottom: '1px solid',
            borderColor: 'divider',
            paddingBottom: 0.5,
            marginTop: 3,
          },
          '& h3': {
            fontSize: '1.5rem',
            marginTop: 2,
          },
          '& h4': {
            fontSize: '1.25rem',
          },
          '& p': {
            marginBottom: 1.5,
          },
          '& ul, & ol': {
            marginBottom: 1.5,
            paddingLeft: 3,
          },
          '& li': {
            marginBottom: 0.5,
          },
          '& table': {
            borderCollapse: 'collapse',
            width: '100%',
            marginBottom: 2,
            marginTop: 1,
            '& th, & td': {
              border: '1px solid',
              borderColor: 'divider',
              padding: 1,
              textAlign: 'left',
            },
            '& th': {
              backgroundColor: 'action.hover',
              fontWeight: 600,
            },
            '& tr:nth-of-type(even)': {
              backgroundColor: 'action.hover',
            },
          },
          '& code': {
            backgroundColor: 'action.hover',
            padding: '0.2em 0.4em',
            borderRadius: '3px',
            fontSize: '0.9em',
            fontFamily: 'monospace',
          },
          '& pre': {
            backgroundColor: 'action.hover',
            padding: 1,
            borderRadius: 1,
            overflow: 'auto',
            '& code': {
              backgroundColor: 'transparent',
              padding: 0,
            },
          },
          '& blockquote': {
            borderLeft: '4px solid',
            borderColor: 'primary.main',
            paddingLeft: 2,
            marginLeft: 0,
            fontStyle: 'italic',
            color: 'text.secondary',
          },
          '& strong': {
            fontWeight: 600,
          },
          '& em': {
            fontStyle: 'italic',
          },
          '& a': {
            color: 'primary.main',
            textDecoration: 'none',
            '&:hover': {
              textDecoration: 'underline',
            },
          },
        },
      }}
    >
      <Paper sx={{ p: 3 }}>
        <ReactMarkdown
          remarkPlugins={[remarkGfm]}
          className="markdown-body"
          components={{
            // Custom renderer to highlight search matches
            text: ({ node, ...props }) => {
              const text = String(props.children);
              if (searchQuery.trim() && searchMode === 'keyword') {
                const escapedQuery = searchQuery.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
                const regex = new RegExp(`(${escapedQuery})`, 'gi');
                const parts = text.split(regex);
                return (
                  <>
                    {parts.map((part, i) =>
                      regex.test(part) ? (
                        <mark key={i} style={{ backgroundColor: '#ffeb3b', padding: '2px 0', borderRadius: '2px' }}>
                          {part}
                        </mark>
                      ) : (
                        <span key={i}>{part}</span>
                      )
                    )}
                  </>
                );
              }
              return <>{text}</>;
            },
          }}
        >
          {displayContent || profileContent}
        </ReactMarkdown>
      </Paper>
      </Box>
    </Box>
  );
}

