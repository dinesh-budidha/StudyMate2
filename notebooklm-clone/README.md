# 📚 NotebookLM Clone

A full-featured clone of Google’s NotebookLM built with **Python + Streamlit**.  
This app allows you to upload PDFs, text files, and more, then ask questions, generate study guides, mind maps, and audio overviews.  

## 🚀 Features
- Conversational Q&A from academic PDFs  
- Accurate text extraction with PyMuPDF  
- Semantic search with FAISS  
- LLM-powered answers (IBM Watsonx / HuggingFace)  
- Mind map generation with PyVis  
- Report generation (study guide, notes, summary)  
- Audio overview generation (coming soon)  
- Dark UI replicating NotebookLM  

## 📂 Project Structure
```
app.py
ui/
  ├── components.py
  └── styles.py
services/
  ├── document_processor.py
  ├── vector_search.py
  ├── llm_service.py
features/
  ├── chat.py
  ├── mindmap.py
  └── reports.py
```

## ⚡ Setup
```bash
git clone https://github.com/yourusername/notebooklm-clone.git
cd notebooklm-clone
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
