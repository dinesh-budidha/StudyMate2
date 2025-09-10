import streamlit as st
import time

def render_top_nav():
    """Render the top navigation bar"""
    st.markdown("""
    <div class="top-nav">
        <div>
            <input type="text" class="notebook-title" value="Untitled notebook" 
                   placeholder="Untitled notebook" />
        </div>
        <div class="nav-buttons">
            <button class="btn-discover">Share</button>
            <button class="btn-discover">⚙️</button>
            <div style="width: 32px; height: 32px; background: #374151; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: #9ca3af;">
                👤
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar():
    """Render the left sidebar (Sources panel)"""
    st.markdown('<div class="sidebar-panel">', unsafe_allow_html=True)
    
    # Title
    st.markdown('<div class="sidebar-title">Sources</div>', unsafe_allow_html=True)
    
    # Buttons
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("➕ Add", key="add_source", help="Add sources"):
            st.session_state.show_upload_modal = True
    
    with col2:
        if st.button("🔍 Discover", key="discover", help="Discover sources"):
            st.info("Discover feature coming soon!")
    
    # Sources list
    if len(st.session_state.sources) == 0:
        st.markdown("""
        <div class="empty-sources">
            <h3>Saved sources will appear here</h3>
            <p>Add PDFs, websites, text, videos, or audio files to get started with your research.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        for i, source in enumerate(st.session_state.sources):
            with st.container():
                st.markdown(f"""
                <div class="source-card">
                    <div class="source-title">{source['title']}</div>
                    <div class="source-meta">{source['type']} • {source.get('pages', 'N/A')} pages</div>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_center_panel(chat_handler, doc_processor):
    """Render the center chat panel"""
    st.markdown('<div class="center-panel">', unsafe_allow_html=True)
    
    if len(st.session_state.sources) == 0:
        # Empty state
        st.markdown("""
        <div class="empty-chat">
            <h2>Add a source to get started</h2>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("📁 Upload a source", key="upload_center", use_container_width=True):
                st.session_state.show_upload_modal = True
    else:
        # Chat interface
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        
        # Display chat history
        for message in st.session_state.chat_history:
            role = message["role"]
            content = message["content"]
            
            if role == "user":
                st.markdown(f"""
                <div class="chat-message user">
                    <div class="message-content">{content}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="chat-message assistant">
                    <div class="message-content">{content}</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Chat input
        with st.container():
            user_input = st.text_input(
                "Ask a question about your documents...",
                key="chat_input",
                placeholder="Ask a question about your documents...",
                label_visibility="collapsed"
            )
            
            col1, col2 = st.columns([6, 1])
            with col2:
                send_clicked = st.button("➤", key="send_message")
            
            if send_clicked and user_input:
                # Add user message
                st.session_state.chat_history.append({
                    "role": "user", 
                    "content": user_input
                })
                
                # Generate response
                with st.spinner("Thinking..."):
                    response = chat_handler.generate_response(user_input, st.session_state.sources)
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": response
                    })
                
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_right_panel(mindmap_generator, report_generator):
    """Render the right studio panel"""
    st.markdown('<div class="studio-panel">', unsafe_allow_html=True)
    
    # Title
    st.markdown('<div class="studio-title">Studio</div>', unsafe_allow_html=True)
    
    if len(st.session_state.sources) == 0:
        st.markdown("""
        <div class="empty-studio">
            <h3>Studio output will be saved here</h3>
            <p>After adding sources, click to add Audio Overview, Study Guide, Mind Map, and more!</p>
            <button class="btn-add-note">+ Add Note</button>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Studio cards
        studio_options = [
            {
                "title": "🎧 Audio Overview",
                "desc": "Generate an audio summary of your sources",
                "key": "audio_overview"
            },
            {
                "title": "🎥 Video Overview", 
                "desc": "Create a video summary of your content",
                "key": "video_overview"
            },
            {
                "title": "🧠 Mind Map",
                "desc": "Visualize connections in your documents",
                "key": "mind_map"
            },
            {
                "title": "📝 Study Guide",
                "desc": "Generate comprehensive study materials",
                "key": "study_guide"
            },
            {
                "title": "📄 Notes",
                "desc": "Create structured notes from sources",
                "key": "notes"
            },
            {
                "title": "📊 Summary",
                "desc": "Get key insights and takeaways",
                "key": "summary"
            }
        ]
        
        for option in studio_options:
            if st.button(f"{option['title']}", key=option['key'], help=option['desc']):
                handle_studio_action(option['key'], mindmap_generator, report_generator)
        
        # Display generated items
        for item in st.session_state.studio_items:
            st.markdown(f"""
            <div class="studio-card">
                <div class="studio-card-title">{item['title']}</div>
                <div class="studio-card-desc">{item['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            if item['type'] == 'mindmap':
                st.components.v1.html(item['content'], height=400)
            elif item['type'] == 'audio':
                st.audio(item['content'])
            else:
                st.markdown(item['content'])
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_upload_modal(doc_processor):
    """Render the upload modal"""
    st.markdown("""
    <div class="modal-overlay">
        <div class="modal-content">
            <div class="modal-header">
                <div class="modal-title">Add sources</div>
                <button class="modal-close">×</button>
            </div>
            <div class="modal-body">
                <div class="upload-area">
                    <div class="upload-icon">📄</div>
                    <div class="upload-text">Drop files here or click to browse</div>
                    <div class="upload-subtext">Select files from your computer</div>
                    <div class="upload-formats">Supported: PDF, TXT, MD, MP3, MP4</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # File uploader
    uploaded_files = st.file_uploader(
        "Choose files",
        type=['pdf', 'txt', 'md', 'mp3', 'mp4'],
        accept_multiple_files=True,
        key="file_uploader"
    )
    
    if uploaded_files:
        for uploaded_file in uploaded_files:
            if uploaded_file not in [s['file'] for s in st.session_state.sources]:
                # Process the document
                with st.spinner(f"Processing {uploaded_file.name}..."):
                    processed_doc = doc_processor.process_document(uploaded_file)
                    if processed_doc:
                        st.session_state.sources.append({
                            'title': uploaded_file.name,
                            'type': uploaded_file.type,
                            'file': uploaded_file,
                            'content': processed_doc['content'],
                            'pages': processed_doc.get('pages', 'N/A')
                        })
                        st.success(f"Added {uploaded_file.name}")
        
        st.session_state.show_upload_modal = False
        st.rerun()
    
    # Close modal
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Close", key="close_modal"):
            st.session_state.show_upload_modal = False
            st.rerun()

def handle_studio_action(action_key, mindmap_generator, report_generator):
    """Handle studio panel actions"""
    sources_content = "\n\n".join([source['content'] for source in st.session_state.sources])
    
    if action_key == "mind_map":
        with st.spinner("Generating mind map..."):
            mindmap_html = mindmap_generator.generate_mindmap(sources_content)
            st.session_state.studio_items.append({
                'title': '🧠 Mind Map',
                'desc': 'Visual representation of your documents',
                'type': 'mindmap',
                'content': mindmap_html
            })
    
    elif action_key == "audio_overview":
        with st.spinner("Generating audio overview..."):
            # Placeholder for audio generation
            st.session_state.studio_items.append({
                'title': '🎧 Audio Overview',
                'desc': 'Audio summary generated',
                'type': 'text',
                'content': 'Audio overview feature coming soon!'
            })
    
    elif action_key in ["study_guide", "notes", "summary"]:
        with st.spinner(f"Generating {action_key.replace('_', ' ')}..."):
            report = report_generator.generate_report(sources_content, action_key)
            st.session_state.studio_items.append({
                'title': f"📝 {action_key.replace('_', ' ').title()}",
                'desc': f"{action_key.replace('_', ' ').title()} generated from your sources",
                'type': 'text',
                'content': report
            })