import streamlit as st
import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

# Import custom modules
from ui.styles import get_custom_css
from ui.components import (
    render_sidebar,
    render_center_panel,
    render_right_panel,
    render_top_nav,
    render_upload_modal
)
from services.document_processor import DocumentProcessor
from services.vector_search import VectorSearch
from services.llm_service import LLMService
from features.chat import ChatHandler
from features.mindmap import MindMapGenerator
from features.reports import ReportGenerator

# Page config
st.set_page_config(
    page_title="NotebookLM Clone",
    layout="wide",
    initial_sidebar_state="collapsed",
    page_icon="📚"
)

# Initialize session state
def init_session_state():
    if 'sources' not in st.session_state:
        st.session_state.sources = []
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'notebook_title' not in st.session_state:
        st.session_state.notebook_title = "Untitled notebook"
    if 'show_upload_modal' not in st.session_state:
        st.session_state.show_upload_modal = False
    if 'vector_search' not in st.session_state:
        st.session_state.vector_search = None
    if 'studio_items' not in st.session_state:
        st.session_state.studio_items = []

def main():
    # Initialize session state
    init_session_state()
    
    # Apply custom CSS
    st.markdown(get_custom_css(), unsafe_allow_html=True)
    
    # Initialize services
    doc_processor = DocumentProcessor()
    llm_service = LLMService()
    chat_handler = ChatHandler(llm_service)
    mindmap_generator = MindMapGenerator()
    report_generator = ReportGenerator(llm_service)
    
    # Top navigation
    render_top_nav()
    
    # Main layout - 3 columns
    col1, col2, col3 = st.columns([1, 2, 1])
    
    # Left sidebar (Sources)
    with col1:
        render_sidebar()
    
    # Center panel (Chat)
    with col2:
        render_center_panel(chat_handler, doc_processor)
    
    # Right sidebar (Studio)
    with col3:
        render_right_panel(mindmap_generator, report_generator)
    
    # Upload modal
    if st.session_state.show_upload_modal:
        render_upload_modal(doc_processor)

if __name__ == "__main__":
    main()
