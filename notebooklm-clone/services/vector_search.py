import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import pickle
from typing import List, Tuple, Dict
import streamlit as st

class VectorSearch:
    """FAISS-based semantic search for document chunks"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.chunks = []
        self.chunk_metadata = []
        self.dimension = 384  # all-MiniLM-L6-v2 dimension
    
    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """Split text into overlapping chunks"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if len(chunk.strip()) > 50:  # Minimum chunk size
                chunks.append(chunk)
        
        return chunks
    
    def build_index(self, documents: List[Dict]):
        """Build FAISS index from documents"""
        all_chunks = []
        chunk_metadata = []
        
        # Process each document
        for doc_idx, doc in enumerate(documents):
            content = doc['content']
            doc_title = doc['title']
            
            # Split into chunks
            chunks = self.chunk_text(content)
            
            for chunk_idx, chunk in enumerate(chunks):
                all_chunks.append(chunk)
                chunk_metadata.append({
                    'doc_idx': doc_idx,
                    'doc_title': doc_title,
                    'chunk_idx': chunk_idx,
                    'content': chunk
                })
        
        if not all_chunks:
            return False
        
        # Generate embeddings
        with st.spinner("Generating embeddings..."):
            embeddings = self.model.encode(all_chunks, show_progress_bar=False)
        
        # Build FAISS index
        self.index = faiss.IndexFlatIP(self.dimension)  # Inner product for cosine similarity
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(embeddings)
        self.index.add(embeddings.astype('float32'))
        
        # Store chunks and metadata
        self.chunks = all_chunks
        self.chunk_metadata = chunk_metadata
        
        return True
    
    def search(self, query: str, k: int = 5) -> List[Tuple[str, float, Dict]]:
        """Search for relevant chunks"""
        if self.index is None:
            return []
        
        # Encode query
        query_embedding = self.model.encode([query])
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = self.index.search(query_embedding.astype('float32'), k)
        
        # Prepare results
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.chunk_metadata):
                chunk_data = self.chunk_metadata[idx]
                results.append((
                    chunk_data['content'],
                    float(score),
                    chunk_data
                ))
        
        return results