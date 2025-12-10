/**
 * Semantic search service using cosine similarity on profile embeddings.
 */

import { loadEmbeddings, getUniversityEmbedding, type ProfileEmbedding, type ChunkEmbedding } from './embeddingLoader';
import type { University } from '../types';

export interface SemanticSearchResult {
  universityId: string;
  universityName: string;
  similarity: number;
  matchedChunk?: {
    section: string;
    text: string;
    similarity: number;
  };
}

/**
 * Calculate cosine similarity between two vectors.
 */
function cosineSimilarity(a: number[], b: number[]): number {
  if (a.length !== b.length) {
    throw new Error('Vectors must have the same length');
  }

  let dotProduct = 0;
  let normA = 0;
  let normB = 0;

  for (let i = 0; i < a.length; i++) {
    dotProduct += a[i] * b[i];
    normA += a[i] * a[i];
    normB += b[i] * b[i];
  }

  const denominator = Math.sqrt(normA) * Math.sqrt(normB);
  if (denominator === 0) {
    return 0;
  }

  return dotProduct / denominator;
}

// Lazy load the embedding model
let embeddingModel: any = null;
let modelLoadingPromise: Promise<any> | null = null;

/**
 * Load the embedding model (lazy loading).
 */
async function loadEmbeddingModel(): Promise<any> {
  if (embeddingModel) {
    return embeddingModel;
  }

  if (modelLoadingPromise) {
    return modelLoadingPromise;
  }

  modelLoadingPromise = (async () => {
    try {
      // Dynamic import to avoid loading if not needed
      const { pipeline } = await import('@xenova/transformers');
      const model = await pipeline('feature-extraction', 'Xenova/all-MiniLM-L6-v2', {
        // Add error handling for model loading
        progress_callback: undefined,
      });
      embeddingModel = model;
      return model;
    } catch (error: any) {
      // Check if it's a network/loading error (HTML response instead of JSON)
      if (error?.message?.includes('JSON') || error?.message?.includes('<!doctype')) {
        console.warn('Embedding model files not available. Semantic search will be disabled.');
        throw new Error('Semantic search model unavailable');
      }
      console.error('Error loading embedding model:', error);
      throw new Error('Failed to load embedding model. Make sure @xenova/transformers is installed.');
    } finally {
      modelLoadingPromise = null;
    }
  })();

  return modelLoadingPromise;
}

/**
 * Generate embedding for a query string using browser-based model.
 */
async function generateQueryEmbedding(query: string): Promise<number[]> {
  try {
    const model = await loadEmbeddingModel();
    
    // Generate embedding for the query
    const output = await model(query, {
      pooling: 'mean',
      normalize: true,
    });
    
    // Convert tensor to array
    const embedding = Array.from(output.data);
    return embedding;
  } catch (error) {
    // If model loading fails, throw a more specific error
    console.warn('Semantic search model unavailable, falling back to keyword search:', error);
    throw new Error('Semantic search unavailable');
  }
}

/**
 * Search profiles semantically using a query embedding.
 * 
 * @param queryEmbedding - The embedding vector for the search query
 * @param topK - Number of top results to return (default: 10)
 * @param universities - Optional list of universities to filter by
 * @returns Array of search results sorted by similarity
 */
export async function searchProfilesByEmbedding(
  queryEmbedding: number[],
  topK: number = 10,
  universities?: University[]
): Promise<SemanticSearchResult[]> {
  const embeddings = await loadEmbeddings();
  const results: SemanticSearchResult[] = [];

  // Filter by universities if provided
  const universityIds = universities
    ? new Set(universities.map(u => u.id))
    : null;

  // Search through all profiles
  for (const [universityId, profileEmbedding] of Object.entries(embeddings)) {
    // Skip if filtering by universities and this one isn't in the list
    if (universityIds && !universityIds.has(universityId)) {
      continue;
    }

    // Calculate similarity with full profile embedding
    const similarity = cosineSimilarity(queryEmbedding, profileEmbedding.embedding);

    // Also check chunk-level matches for better granularity
    let bestChunk: { section: string; text: string; similarity: number } | undefined;
    for (const chunk of profileEmbedding.chunks) {
      const chunkSimilarity = cosineSimilarity(queryEmbedding, chunk.embedding);
      if (!bestChunk || chunkSimilarity > bestChunk.similarity) {
        bestChunk = {
          section: chunk.section,
          text: chunk.text,
          similarity: chunkSimilarity,
        };
      }
    }

    // Use the better of profile-level or chunk-level similarity
    const finalSimilarity = bestChunk && bestChunk.similarity > similarity
      ? bestChunk.similarity
      : similarity;

    results.push({
      universityId,
      universityName: profileEmbedding.university_name,
      similarity: finalSimilarity,
      matchedChunk: bestChunk && bestChunk.similarity > similarity ? bestChunk : undefined,
    });
  }

  // Sort by similarity (descending) and return top K
  results.sort((a, b) => b.similarity - a.similarity);
  return results.slice(0, topK);
}

/**
 * Search profiles semantically using a text query.
 * This function will generate an embedding for the query and then search.
 * 
 * For now, this is a placeholder that will need proper query embedding generation.
 * 
 * @param query - The search query text
 * @param topK - Number of top results to return (default: 10)
 * @param universities - Optional list of universities to filter by
 * @returns Array of search results sorted by similarity
 */
export async function searchProfilesSemantically(
  query: string,
  topK: number = 10,
  universities?: University[]
): Promise<SemanticSearchResult[]> {
  // Generate query embedding
  const queryEmbedding = await generateQueryEmbedding(query);
  
  // Search using the embedding
  return searchProfilesByEmbedding(queryEmbedding, topK, universities);
}

/**
 * Find similar profiles to a given university profile.
 * 
 * @param universityId - The ID of the university to find similar profiles for
 * @param topK - Number of similar profiles to return (default: 5)
 * @returns Array of similar profiles sorted by similarity
 */
export async function findSimilarProfiles(
  universityId: string,
  topK: number = 5
): Promise<SemanticSearchResult[]> {
  const profileEmbedding = await getUniversityEmbedding(universityId);
  if (!profileEmbedding) {
    return [];
  }

  // Search using the profile's own embedding
  const results = await searchProfilesByEmbedding(
    profileEmbedding.embedding,
    topK + 1 // +1 because the source profile will be included
  );

  // Filter out the source profile itself
  return results.filter(r => r.universityId !== universityId).slice(0, topK);
}

