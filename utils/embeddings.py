import numpy as np
import re

class EmbeddingGenerator:
    def __init__(self):
        # Simple embedding using text features - no external dependencies!
        pass
    
    def generate_embeddings(self, texts):
        """Generate embeddings for a list of texts"""
        if isinstance(texts, str):
            texts = [texts]
        return [self._simple_embed(text) for text in texts]
    
    def generate_single_embedding(self, text):
        """Generate embedding for a single text"""
        return self._simple_embed(text)
    
    def _simple_embed(self, text):
        """Create a simple embedding vector from text"""
        # Clean and tokenize
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', '', text)
        words = text.split()
        
        if not words:
            return np.zeros(128, dtype=np.float32)
        
        # Create TF-IDF style vector
        vector = np.zeros(128, dtype=np.float32)
        for word in words:
            # Hash word to get consistent position
            pos = abs(hash(word)) % 128
            vector[pos] += 1
        
        # Normalize
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = vector / norm
        
        return vector
    
    def compute_similarity(self, embedding1, embedding2):
        """Compute cosine similarity between two embeddings"""
        dot = np.dot(embedding1, embedding2)
        norm1 = np.linalg.norm(embedding1)
        norm2 = np.linalg.norm(embedding2)
        if norm1 == 0 or norm2 == 0:
            return 0
        return dot / (norm1 * norm2)

# Singleton instance
embedding_generator = EmbeddingGenerator()