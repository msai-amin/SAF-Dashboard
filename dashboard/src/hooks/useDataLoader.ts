import { useEffect } from 'react';
import { useDataStore } from '../store/dataStore';
import { loadAllData } from '../services/dataLoader';
import { processData } from '../services/dataProcessor';

export function useDataLoader() {
  const { setData, setLoading, setError, loading, data, error } = useDataStore();

  useEffect(() => {
    if (data) return; // Already loaded

    const loadData = async () => {
      setLoading(true);
      try {
        console.log('Loading data...');
        const rawData = await loadAllData();
        console.log('Data loaded, processing...', {
          universities: rawData.universities.length,
          departments: rawData.departments.length,
          programs: rawData.programs.length,
          courses: rawData.courses.length,
          faculty: rawData.faculty.length,
          researchCenters: rawData.researchCenters.length,
          relationships: rawData.relationships.length,
        });
        const processed = processData(
          rawData.universities,
          rawData.departments,
          rawData.programs,
          rawData.courses,
          rawData.faculty,
          rawData.researchCenters,
          rawData.relationships
        );
        console.log('Data processed successfully');
        setData(processed);
      } catch (err) {
        console.error('Error loading data:', err);
        setError(err instanceof Error ? err.message : 'Failed to load data');
      }
    };

    loadData();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return { loading, data, error };
}

