def get_custom_css():
    return """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .main > div {
        padding: 0 !important;
    }
    
    .stApp {
        background-color: #0f0f0f;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom Container */
    .notebook-container {
        background: #0f0f0f;
        color: #e3e3e3;
        min-height: 100vh;
        font-family: 'Inter', sans-serif;
    }
    
    /* Top Navigation */
    .top-nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 12px 20px;
        background: #1a1a1a;
        border-bottom: 1px solid #2a2a2a;
        margin-bottom: 0;
    }
    
    .notebook-title {
        font-size: 16px;
        font-weight: 500;
        color: #e3e3e3;
        background: transparent;
        border: none;
        outline: none;
        padding: 6px 12px;
        border-radius: 6px;
        transition: background 0.2s;
    }
    
    .notebook-title:hover {
        background: #2a2a2a;
    }
    
    .nav-buttons {
        display: flex;
        gap: 8px;
        align-items: center;
    }
    
    /* Sidebar Styles */
    .sidebar-panel {
        background: #1a1a1a;
        border-right: 1px solid #2a2a2a;
        height: calc(100vh - 60px);
        padding: 20px 16px;
        overflow-y: auto;
    }
    
    .sidebar-title {
        font-size: 14px;
        font-weight: 600;
        color: #e3e3e3;
        margin-bottom: 16px;
    }
    
    .sidebar-buttons {
        display: flex;
        gap: 8px;
        margin-bottom: 20px;
    }
    
    .btn-add {
        background: #2563eb;
        color: white;
        border: none;
        padding: 8px 16px;
        border-radius: 6px;
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: background 0.2s;
        display: flex;
        align-items: center;
        gap: 6px;
    }
    
    .btn-add:hover {
        background: #1d4ed8;
    }
    
    .btn-discover {
        background: transparent;
        color: #9ca3af;
        border: 1px solid #374151;
        padding: 8px 16px;
        border-radius: 6px;
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.2s;
        display: flex;
        align-items: center;
        gap: 6px;
    }
    
    .btn-discover:hover {
        background: #374151;
        color: #e3e3e3;
    }
    
    .empty-sources {
        text-align: center;
        padding: 40px 20px;
        color: #6b7280;
    }
    
    .empty-sources h3 {
        font-size: 14px;
        font-weight: 500;
        margin-bottom: 8px;
        color: #9ca3af;
    }
    
    .empty-sources p {
        font-size: 12px;
        line-height: 1.5;
        margin: 0;
    }
    
    /* Source Cards */
    .source-card {
        background: #262626;
        border: 1px solid #374151;
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 8px;
        cursor: pointer;
        transition: all 0.2s;
    }
    
    .source-card:hover {
        background: #2a2a2a;
        border-color: #4b5563;
    }
    
    .source-title {
        font-size: 14px;
        font-weight: 500;
        color: #e3e3e3;
        margin-bottom: 4px;
    }
    
    .source-meta {
        font-size: 12px;
        color: #9ca3af;
    }
    
    /* Center Panel */
    .center-panel {
        background: #0f0f0f;
        height: calc(100vh - 60px);
        display: flex;
        flex-direction: column;
        border-right: 1px solid #2a2a2a;
    }
    
    .chat-container {
        flex: 1;
        overflow-y: auto;
        padding: 20px;
    }
    
    .empty-chat {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 100%;
        text-align: center;
        padding: 40px;
    }
    
    .empty-chat h2 {
        font-size: 18px;
        font-weight: 500;
        color: #9ca3af;
        margin-bottom: 16px;
    }
    
    .btn-upload {
        background: #2563eb;
        color: white;
        border: none;
        padding: 10px 20px;
        border-radius: 6px;
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: background 0.2s;
    }
    
    .btn-upload:hover {
        background: #1d4ed8;
    }
    
    /* Chat Messages */
    .chat-message {
        margin-bottom: 24px;
        display: flex;
        gap: 12px;
    }
    
    .chat-message.user {
        flex-direction: row-reverse;
    }
    
    .message-content {
        max-width: 70%;
        padding: 12px 16px;
        border-radius: 16px;
        font-size: 14px;
        line-height: 1.5;
    }
    
    .user .message-content {
        background: #2563eb;
        color: white;
    }
    
    .assistant .message-content {
        background: #262626;
        color: #e3e3e3;
        border: 1px solid #374151;
    }
    
    /* Chat Input */
    .chat-input-container {
        padding: 16px 20px;
        border-top: 1px solid #2a2a2a;
        background: #1a1a1a;
    }
    
    .chat-input {
        display: flex;
        gap: 8px;
        align-items: flex-end;
    }
    
    .chat-input input {
        flex: 1;
        background: #262626;
        border: 1px solid #374151;
        border-radius: 20px;
        padding: 12px 16px;
        color: #e3e3e3;
        font-size: 14px;
        outline: none;
        transition: border-color 0.2s;
    }
    
    .chat-input input:focus {
        border-color: #2563eb;
    }
    
    .chat-input input::placeholder {
        color: #6b7280;
    }
    
    .btn-send {
        background: #2563eb;
        border: none;
        padding: 12px;
        border-radius: 50%;
        color: white;
        cursor: pointer;
        transition: background 0.2s;
        display: flex;
        align-items: center;
        justify-content: center;
        width: 44px;
        height: 44px;
    }
    
    .btn-send:hover {
        background: #1d4ed8;
    }
    
    .btn-send:disabled {
        background: #374151;
        cursor: not-allowed;
    }
    
    /* Right Panel (Studio) */
    .studio-panel {
        background: #1a1a1a;
        height: calc(100vh - 60px);
        padding: 20px 16px;
        overflow-y: auto;
    }
    
    .studio-title {
        font-size: 14px;
        font-weight: 600;
        color: #e3e3e3;
        margin-bottom: 16px;
    }
    
    .studio-card {
        background: #262626;
        border: 1px solid #374151;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
        cursor: pointer;
        transition: all 0.2s;
    }
    
    .studio-card:hover {
        background: #2a2a2a;
        border-color: #4b5563;
    }
    
    .studio-card-title {
        font-size: 14px;
        font-weight: 500;
        color: #e3e3e3;
        margin-bottom: 4px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .studio-card-desc {
        font-size: 12px;
        color: #9ca3af;
        line-height: 1.4;
    }
    
    .empty-studio {
        text-align: center;
        padding: 40px 20px;
        color: #6b7280;
    }
    
    .empty-studio h3 {
        font-size: 14px;
        font-weight: 500;
        margin-bottom: 8px;
        color: #9ca3af;
    }
    
    .empty-studio p {
        font-size: 12px;
        line-height: 1.5;
        margin-bottom: 20px;
    }
    
    .btn-add-note {
        background: transparent;
        color: #9ca3af;
        border: 1px solid #374151;
        padding: 8px 12px;
        border-radius: 6px;
        font-size: 12px;
        cursor: pointer;
        transition: all 0.2s;
    }
    
    .btn-add-note:hover {
        background: #374151;
        color: #e3e3e3;
    }
    
    /* Modal Styles */
    .modal-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.7);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 1000;
    }
    
    .modal-content {
        background: #1a1a1a;
        border: 1px solid #374151;
        border-radius: 12px;
        width: 90%;
        max-width: 600px;
        max-height: 80vh;
        overflow-y: auto;
        position: relative;
    }
    
    .modal-header {
        padding: 20px 24px 16px;
        border-bottom: 1px solid #2a2a2a;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    
    .modal-title {
        font-size: 18px;
        font-weight: 600;
        color: #e3e3e3;
    }
    
    .modal-close {
        background: transparent;
        border: none;
        color: #9ca3af;
        font-size: 20px;
        cursor: pointer;
        padding: 4px;
        border-radius: 4px;
        transition: background 0.2s;
    }
    
    .modal-close:hover {
        background: #374151;
        color: #e3e3e3;
    }
    
    .modal-body {
        padding: 24px;
    }
    
    /* Upload Area */
    .upload-area {
        border: 2px dashed #374151;
        border-radius: 8px;
        padding: 40px 20px;
        text-align: center;
        margin-bottom: 24px;
        background: #262626;
        cursor: pointer;
        transition: all 0.2s;
    }
    
    .upload-area:hover {
        border-color: #2563eb;
        background: #1e293b;
    }
    
    .upload-area.dragover {
        border-color: #2563eb;
        background: #1e293b;
    }
    
    .upload-icon {
        font-size: 32px;
        color: #6b7280;
        margin-bottom: 12px;
    }
    
    .upload-text {
        font-size: 16px;
        font-weight: 500;
        color: #e3e3e3;
        margin-bottom: 8px;
    }
    
    .upload-subtext {
        font-size: 14px;
        color: #9ca3af;
        margin-bottom: 16px;
    }
    
    .upload-formats {
        font-size: 12px;
        color: #6b7280;
    }
    
    /* Source Options */
    .source-options {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 12px;
        margin-bottom: 24px;
    }
    
    .source-option {
        background: #262626;
        border: 1px solid #374151;
        border-radius: 8px;
        padding: 12px 16px;
        cursor: pointer;
        transition: all 0.2s;
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 8px;
    }
    
    .source-option:hover {
        background: #2a2a2a;
        border-color: #2563eb;
    }
    
    .source-option-icon {
        font-size: 20px;
        color: #9ca3af;
    }
    
    .source-option-text {
        font-size: 13px;
        color: #e3e3e3;
        font-weight: 500;
    }
    
    /* Source Limit */
    .source-limit {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 16px 0;
        border-top: 1px solid #2a2a2a;
        font-size: 12px;
        color: #9ca3af;
    }
    
    .limit-bar {
        flex: 1;
        height: 4px;
        background: #374151;
        border-radius: 2px;
        margin: 0 12px;
        overflow: hidden;
    }
    
    .limit-progress {
        height: 100%;
        background: #2563eb;
        border-radius: 2px;
        transition: width 0.3s;
    }
    
    /* Utility Classes */
    .flex {
        display: flex;
    }
    
    .items-center {
        align-items: center;
    }
    
    .justify-between {
        justify-content: space-between;
    }
    
    .gap-2 {
        gap: 8px;
    }
    
    .text-sm {
        font-size: 14px;
    }
    
    .text-xs {
        font-size: 12px;
    }
    
    .font-medium {
        font-weight: 500;
    }
    
    .font-semibold {
        font-weight: 600;
    }
    
    .text-gray-400 {
        color: #9ca3af;
    }
    
    .text-gray-300 {
        color: #d1d5db;
    }
    
    .mb-4 {
        margin-bottom: 16px;
    }
    
    .p-4 {
        padding: 16px;
    }
    
    .rounded {
        border-radius: 8px;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 0;
        }
        
        .modal-content {
            width: 95%;
            margin: 20px;
        }
        
        .source-options {
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        }
    }
    
    /* Loading Spinner */
    .spinner {
        border: 2px solid #374151;
        border-top: 2px solid #2563eb;
        border-radius: 50%;
        width: 16px;
        height: 16px;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 6px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1a1a1a;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #374151;
        border-radius: 3px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #4b5563;
    }
    </style>
    """