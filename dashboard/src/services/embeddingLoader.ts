/**
 * Service for loading and managing profile embeddings for semantic search.
 */

export interface ProfileEmbedding {
  university_name: string;
  profile_file: string;
  embedding: number[];
  chunks: ChunkEmbedding[];
  chunk_count: number;
}

export interface ChunkEmbedding {
  section: string;
  text: string;
  embedding: number[];
}

export interface EmbeddingsData {
  [universityId: string]: ProfileEmbedding;
}

let embeddingsCache: EmbeddingsData | null = null;
let loadingPromise: Promise<EmbeddingsData> | null = null;

const EMBEDDINGS_PATH = '/DB/validated/profile_embeddings.json';

/**
 * Load embeddings from JSON file.
 * Uses caching to avoid reloading on subsequent calls.
 */
export async function loadEmbeddings(): Promise<EmbeddingsData> {
  // Return cached data if available
  if (embeddingsCache) {
    return embeddingsCache;
  }

  // Return existing loading promise if already loading
  if (loadingPromise) {
    return loadingPromise;
  }

  // Start loading
  loadingPromise = (async () => {
    try {
      const response = await fetch(EMBEDDINGS_PATH);
      if (!response.ok) {
        throw new Error(`Failed to load embeddings: ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      embeddingsCache = data as EmbeddingsData;
      return embeddingsCache;
    } catch (error) {
      console.error('Error loading embeddings:', error);
      throw error;
    } finally {
      loadingPromise = null;
    }
  })();

  return loadingPromise;
}

/**
 * Get embedding for a specific university.
 * Returns null if not found.
 */
export async function getUniversityEmbedding(
  universityId: string
): Promise<ProfileEmbedding | null> {
  const embeddings = await loadEmbeddings();
  return embeddings[universityId] || null;
}

/**
 * Get all university IDs that have embeddings.
 */
export async function getEmbeddedUniversityIds(): Promise<string[]> {
  const embeddings = await loadEmbeddings();
  return Object.keys(embeddings);
}

/**
 * Clear the embeddings cache (useful for testing or reloading).
 */
export function clearEmbeddingsCache(): void {
  embeddingsCache = null;
  loadingPromise = null;
}

/**
 * Check if embeddings are loaded.
 */
export function areEmbeddingsLoaded(): boolean {
  return embeddingsCache !== null;
}

