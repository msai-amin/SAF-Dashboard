import { useState, useMemo, useEffect } from 'react';
import { useDataStore } from '../store/dataStore';
import { search, type SearchMode } from '../services/searchService';
import type { EntityType } from '../types';

export function useSearch() {
  const { data } = useDataStore();
  const [query, setQuery] = useState('');
  const [entityTypes, setEntityTypes] = useState<EntityType[] | undefined>();
  const [searchMode, setSearchMode] = useState<SearchMode>('keyword');
  const [results, setResults] = useState<any[]>([]);
  const [isSearching, setIsSearching] = useState(false);

  useEffect(() => {
    if (!data || !query.trim()) {
      setResults([]);
      return;
    }

    setIsSearching(true);
    search(data, query, { mode: searchMode, entityTypes })
      .then((searchResults) => {
        setResults(searchResults);
        setIsSearching(false);
      })
      .catch((error) => {
        console.error('Search error:', error);
        setResults([]);
        setIsSearching(false);
      });
  }, [data, query, entityTypes, searchMode]);

  return {
    query,
    setQuery,
    entityTypes,
    setEntityTypes,
    searchMode,
    setSearchMode,
    results,
    isSearching,
  };
}

