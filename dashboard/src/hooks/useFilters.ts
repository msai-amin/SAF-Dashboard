import { useState, useMemo } from 'react';
import { useDataStore } from '../store/dataStore';

export interface Filters {
  region?: string;
  state?: string;
  control?: 'Public' | 'Private' | 'Tribal';
  isSafAccredited?: boolean;
  isLandGrant?: boolean;
  aiRelated?: boolean;
  expertise?: string[];
}

export function useFilters() {
  const { data } = useDataStore();
  const [filters, setFilters] = useState<Filters>({});

  const filteredUniversities = useMemo(() => {
    if (!data) return [];

    return data.universities.filter((univ) => {
      if (filters.region && univ.region !== filters.region) return false;
      if (filters.state && univ.state !== filters.state) return false;
      if (filters.control && univ.control !== filters.control) return false;
      if (filters.isSafAccredited !== undefined) {
        const isAccredited = univ.is_saf_accredited === 'TRUE';
        if (isAccredited !== filters.isSafAccredited) return false;
      }
      if (filters.isLandGrant !== undefined) {
        const isLandGrant = univ.is_land_grant === 'TRUE';
        if (isLandGrant !== filters.isLandGrant) return false;
      }
      return true;
    });
  }, [data, filters]);

  const availableRegions = useMemo(() => {
    if (!data) return [];
    return Array.from(new Set(data.universities.map((u) => u.region))).sort();
  }, [data]);

  const availableStates = useMemo(() => {
    if (!data) return [];
    return Array.from(new Set(data.universities.map((u) => u.state))).sort();
  }, [data]);

  return {
    filters,
    setFilters,
    filteredUniversities,
    availableRegions,
    availableStates,
  };
}

