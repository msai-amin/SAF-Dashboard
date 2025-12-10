import { create } from 'zustand';
import type { ProcessedData } from '../types';

interface DataState {
  data: ProcessedData | null;
  loading: boolean;
  error: string | null;
  setData: (data: ProcessedData) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
}

export const useDataStore = create<DataState>((set) => ({
  data: null,
  loading: false,
  error: null,
  setData: (data) => set({ data, loading: false, error: null }),
  setLoading: (loading) => set({ loading }),
  setError: (error) => set({ error, loading: false }),
}));

