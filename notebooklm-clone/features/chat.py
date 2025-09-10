from services.vector_search import VectorSearch
from services.llm_service import LLMService
from typing import List, Dict

class ChatHandler:
    """Handle chat interactions and Q&A"""
    
    def __init__(self, llm_service: LLMService):
        self.llm_service = llm_service
        self.vector_search = VectorSearch()
    
    def generate_response(self, query: str, sources: List[Dict]) -> str:
        """Generate response to user query"""
        if not sources:
            return "Please add some sources first to start asking questions."
        
        # Build or update vector index
        if st.session_state.vector_search is None:
            st.session_state.vector_search = VectorSearch()
            success = st.session_state.vector_search.build_index(sources)
            if not success:
                return "Sorry, I couldn't process your documents. Please try uploading them again."
        
        # Search for relevant chunks
        relevant_chunks = st.session_state.vector_search.search(query, k=3)
        
        if not relevant_chunks:
            return "I couldn't find relevant information in your documents to answer this question."
        
        # Prepare context from relevant chunks
        context = "\n\n".join([chunk[0] for chunk in relevant_chunks])
        
        # Generate response using LLM
        response = self.llm_service.generate_response(query, context)
        
        return response