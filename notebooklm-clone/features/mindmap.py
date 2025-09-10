import networkx as nx
from pyvis.network import Network
import streamlit as st
import re
from typing import Dict, List
import tempfile
import os

class MindMapGenerator:
    """Generate mind maps from document content"""
    
    def __init__(self):
        self.graph = None
    
    def generate_mindmap(self, content: str) -> str:
        """Generate interactive mind map HTML"""
        # Extract key concepts and relationships
        concepts = self._extract_concepts(content)
        relationships = self._extract_relationships(content, concepts)
        
        # Create network graph
        net = Network(
            height="400px",
            width="100%",
            bgcolor="#0f0f0f",
            font_color="#e3e3e3",
            directed=False
        )
        
        # Add nodes (concepts)
        for i, concept in enumerate(concepts):
            size = min(30 + len(concept) * 2, 50)
            net.add_node(
                i,
                label=concept,
                size=size,
                color="#2563eb",
                font={"color": "#e3e3e3", "size": 14}
            )
        
        # Add edges (relationships)
        for rel in relationships:
            if rel['source'] < len(concepts) and rel['target'] < len(concepts):
                net.add_edge(
                    rel['source'],
                    rel['target'],
                    color="#374151",
                    width=2
                )
        
        # Set physics
        net.set_options("""
        var options = {
          "physics": {
            "enabled": true,
            "stabilization": {"iterations": 100}
          }
        }
        """)
        
        # Generate HTML
        with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as tmp_file:
            net.save_graph(tmp_file.name)
            
            with open(tmp_file.name, 'r') as f:
                html_content = f.read()
            
            os.unlink(tmp_file.name)
        
        return html_content
    
    def _extract_concepts(self, content: str, max_concepts: int = 10) -> List[str]:
        """Extract key concepts from content"""
        # Simple concept extraction (can be enhanced with NLP)
        sentences = re.split(r'[.!?]', content)
        concepts = []
        
        # Look for capitalized words and phrases (potential concepts)
        for sentence in sentences[:50]:  # Limit processing
            words = sentence.split()
            for i, word in enumerate(words):
                if (word[0].isupper() if word else False) and len(word) > 3:
                    # Check if it's a multi-word concept
                    concept = word
                    if i < len(words) - 1 and words[i + 1][0].isupper() if words[i + 1] else False:
                        concept += " " + words[i + 1]
                    
                    if concept not in concepts and len(concept) > 4:
                        concepts.append(concept)
                        if len(concepts) >= max_concepts:
                            break
            
            if len(concepts) >= max_concepts:
                break
        
        # If no concepts found, use first words of sentences
        if not concepts:
            for sentence in sentences[:5]:
                words = sentence.strip().split()
                if words:
                    concepts.append(words[0])
        
        return concepts[:max_concepts]
    
    def _extract_relationships(self, content: str, concepts: List[str]) -> List[Dict]:
        """Extract relationships between concepts"""
        relationships = []
        
        # Simple co-occurrence based relationships
        sentences = re.split(r'[.!?]', content)
        
        for sentence in sentences:
            sentence_concepts = []
            for i, concept in enumerate(concepts):
                if concept.lower() in sentence.lower():
                    sentence_concepts.append(i)
            
            # Create relationships between concepts in the same sentence
            for i in range(len(sentence_concepts)):
                for j in range(i + 1, len(sentence_concepts)):
                    relationships.append({
                        'source': sentence_concepts[i],
                        'target': sentence_concepts[j]
                    })
        
        return relationships