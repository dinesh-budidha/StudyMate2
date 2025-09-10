import PyMuPDF as fitz
import io
import re
from typing import Dict, Optional

class DocumentProcessor:
    """Handle document processing and text extraction"""
    
    def __init__(self):
        self.supported_types = ['pdf', 'txt', 'md', 'mp3', 'mp4']
    
    def process_document(self, uploaded_file) -> Optional[Dict]:
        """Process uploaded document and extract text"""
        try:
            file_type = uploaded_file.type.lower()
            
            if 'pdf' in file_type:
                return self._process_pdf(uploaded_file)
            elif any(t in file_type for t in ['text', 'plain']):
                return self._process_text(uploaded_file)
            elif 'markdown' in file_type:
                return self._process_markdown(uploaded_file)
            else:
                return {
                    'content': f"File type {file_type} not yet supported",
                    'pages': 1,
                    'metadata': {}
                }
        except Exception as e:
            st.error(f"Error processing document: {str(e)}")
            return None
    
    def _process_pdf(self, uploaded_file) -> Dict:
        """Extract text from PDF using PyMuPDF"""
        content = ""
        metadata = {}
        
        # Read file bytes
        file_bytes = uploaded_file.read()
        
        # Open PDF with PyMuPDF
        pdf_doc = fitz.open(stream=file_bytes, filetype="pdf")
        
        # Extract metadata
        metadata = pdf_doc.metadata
        page_count = pdf_doc.page_count
        
        # Extract text from each page
        for page_num in range(page_count):
            page = pdf_doc[page_num]
            page_text = page.get_text()
            
            if page_text.strip():
                content += f"\n\n--- Page {page_num + 1} ---\n\n"
                content += page_text
        
        pdf_doc.close()
        
        # Clean up text
        content = self._clean_text(content)
        
        return {
            'content': content,
            'pages': page_count,
            'metadata': metadata
        }
    
    def _process_text(self, uploaded_file) -> Dict:
        """Process plain text file"""
        content = uploaded_file.read().decode('utf-8')
        content = self._clean_text(content)
        
        return {
            'content': content,
            'pages': 1,
            'metadata': {'type': 'text'}
        }
    
    def _process_markdown(self, uploaded_file) -> Dict:
        """Process Markdown file"""
        content = uploaded_file.read().decode('utf-8')
        content = self._clean_text(content)
        
        return {
            'content': content,
            'pages': 1,
            'metadata': {'type': 'markdown'}
        }
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize extracted text"""
        # Remove excessive whitespace
        text = re.sub(r'\n\s*\n', '\n\n', text)
        text = re.sub(r' +', ' ', text)
        
        # Remove control characters
        text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', text)
        
        return text.strip()