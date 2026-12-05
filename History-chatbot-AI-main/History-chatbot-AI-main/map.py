import streamlit as st

def get_css():
    """Returns the CSS for a premium, modern history-themed UI."""
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Playfair+Display:ital,wght@0,400;0,700;1,400&display=swap');

    :root {
        --primary: #d4af37; /* Metallic Gold */
        --secondary: #1e1e26;
        --bg: #0f0f12;
        --accent: #ff4d4d;
        --text: #e0e0e0;
        --glass: rgba(255, 255, 255, 0.05);
        --glass-border: rgba(255, 255, 255, 0.1);
    }

    .stApp {
        background: radial-gradient(circle at top right, #1a1a2e, #0f0f12);
        color: var(--text);
        font-family: 'Outfit', sans-serif;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(12, 12, 15, 0.95);
        border-right: 1px solid var(--glass-border);
        backdrop-filter: blur(10px);
    }

    /* Titles */
    .main-title {
        font-family: 'Playfair Display', serif;
        background: linear-gradient(to right, #d4af37, #f7e7ce, #d4af37);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-size: 3.5rem;
        font-weight: 800;
        margin-bottom: 10px;
        letter-spacing: -1px;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));
    }
    
    .sub-title {
        text-align: center;
        color: #888;
        font-size: 1.1rem;
        margin-bottom: 40px;
        font-weight: 300;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    /* Message Containers */
    .user-msg-container {
        display: flex;
        justify-content: flex-end;
        align-items: flex-start;
        margin-bottom: 24px;
        animation: fadeInRight 0.5s ease-out;
    }
    
    .bot-msg-container {
        display: flex;
        justify-content: flex-start;
        align-items: flex-start;
        margin-bottom: 24px;
        animation: fadeInLeft 0.5s ease-out;
    }

    /* Bubbles */
    .user-msg {
        background: linear-gradient(135deg, #2a2a35 0%, #1e1e26 100%);
        color: white;
        padding: 16px 20px;
        border-radius: 24px 24px 4px 24px;
        max-width: 80%;
        border: 1px solid var(--glass-border);
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        font-size: 1.05rem;
        line-height: 1.5;
    }
    
    .bot-msg {
        background: var(--glass);
        backdrop-filter: blur(12px);
        color: #f0f0f0;
        padding: 16px 20px;
        border-radius: 24px 24px 24px 4px;
        max-width: 85%;
        border: 1px solid var(--glass-border);
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        font-size: 1.05rem;
        line-height: 1.6;
    }

    /* Avatars */
    .avatar {
        width: 45px;
        height: 45px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
        font-size: 24px;
        background: var(--glass);
        border: 1px solid var(--glass-border);
        margin: 0 12px;
        flex-shrink: 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }

    /* Animations */
    @keyframes fadeInLeft {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    @keyframes fadeInRight {
        from { opacity: 0; transform: translateX(20px); }
        to { opacity: 1; transform: translateX(0); }
    }

    /* Today in History Card */
    .history-card {
        background: rgba(212, 175, 55, 0.05);
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 15px;
        padding: 15px;
        margin: 10px 0;
    }
    .history-card h4 {
        color: var(--primary);
        margin: 0 0 10px 0;
        font-family: 'Playfair Display', serif;
    }

    /* Input Styling */
    .stChatInputContainer {
        border-radius: 30px !important;
        border: 1px solid var(--glass-border) !important;
        background-color: rgba(30, 30, 40, 0.8) !important;
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
    }
    
    /* Buttons */
    .stButton>button {
        border-radius: 20px;
        background: transparent;
        border: 1px solid var(--primary);
        color: var(--primary);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: var(--primary);
        color: black;
        box-shadow: 0 0 15px rgba(212, 175, 55, 0.4);
    }
    </style>
    """

def render_user_msg(content):
    """Renders user message."""
    st.markdown(f"""
        <div class="user-msg-container">
            <div class="user-msg">{content}</div>
            <div class="avatar">👤</div>
        </div>
    """, unsafe_allow_html=True)

def render_bot_msg(content):
    """Renders bot message."""
    st.markdown(f"""
        <div class="bot-msg-container">
            <div class="avatar">🏛️</div>
            <div class="bot-msg">{content}</div>
        </div>
    """, unsafe_allow_html=True)

def get_bot_html(content):
    """Returns the HTML for a bot message bubble."""
    return f"""
        <div class="bot-msg-container">
            <div class="avatar">🏛️</div>
            <div class="bot-msg">{content}</div>
        </div>
    """
