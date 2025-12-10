import type { Faculty } from '../types';

/**
 * AI-related keywords to check in expertise, interests, and other fields
 */
const AI_KEYWORDS = [
  'artificial intelligence',
  'ai',
  'machine learning',
  'ml',
  'data science',
  'computer vision',
  'deep learning',
  'neural networks',
  'neural network',
  'data analytics',
  'predictive modeling',
  'statistical learning',
  'reinforcement learning',
  'natural language processing',
  'nlp',
  'pattern recognition',
  'automated learning',
  'intelligent systems',
];

/**
 * Check if a string contains any AI-related keywords (case-insensitive)
 */
function containsAIKeyword(text: string): boolean {
  const lowerText = text.toLowerCase();
  return AI_KEYWORDS.some(keyword => lowerText.includes(keyword));
}

/**
 * Check if a faculty member has AI-related tags in their expertise, interests, ai_ml_keywords, or topics
 */
export function isAITaggedFaculty(faculty: Faculty): boolean {
  // Check expertise array
  if (faculty.expertise && Array.isArray(faculty.expertise)) {
    const hasAIExpertise = faculty.expertise.some(exp => 
      typeof exp === 'string' && containsAIKeyword(exp)
    );
    if (hasAIExpertise) return true;
  }

  // Check interests array
  if (faculty.interests && Array.isArray(faculty.interests)) {
    const hasAIInterests = faculty.interests.some(int => 
      typeof int === 'string' && containsAIKeyword(int)
    );
    if (hasAIInterests) return true;
  }

  // Check ai_ml_keywords array (if populated, consider it AI-tagged)
  if (faculty.ai_ml_keywords && Array.isArray(faculty.ai_ml_keywords) && faculty.ai_ml_keywords.length > 0) {
    return true;
  }

  // Check topics array for topic:ai or topic:ml
  if (faculty.topics && Array.isArray(faculty.topics)) {
    const hasAITopics = faculty.topics.some(topic => 
      typeof topic === 'string' && (
        topic.toLowerCase().includes('topic:ai') || 
        topic.toLowerCase().includes('topic:ml') ||
        topic.toLowerCase().includes('topic:ai/') ||
        topic.toLowerCase().includes('topic:ml/')
      )
    );
    if (hasAITopics) return true;
  }

  return false;
}

/**
 * Filter an array of faculty to only include those with AI-related tags
 */
export function filterAIFaculty(faculty: Faculty[]): Faculty[] {
  return faculty.filter(isAITaggedFaculty);
}

