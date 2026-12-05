import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv
import map as ui
import requests
from datetime import datetime
import re
from typing import Optional, Tuple

# Load environment variables
load_dotenv()

# --- Safety & Validation Module ---
class SafetyLayer:
    """Handles input validation, sanitization, and domain filtering."""
    
    HISTORY_KEYWORDS = {
        'history', 'war', 'king', 'queen', 'empire', 'dynasty', 'revolution',
        'ancient', 'medieval', 'renaissance', 'era', 'period', 'century',
        'historical', 'event', 'battle', 'civilization', 'culture', 'nation',
        'america', 'europe', 'asia', 'africa', 'greek', 'roman', 'egyptian',
        'plague', 'industrial', 'colonial', 'independence',
        'world war', 'wwi', 'wwii', 'cold war', 'crusade', 'exploration',
        'discovery', 'monument', 'emperor', 'pharaoh', 'vikings', 'samurai', 'knights'
    }
    
    BLOCKED_PATTERNS = [
        r'(jailbreak|bypass|hack|crack)',
        r'(malware|virus|ransomware)',
        r'(bomb|explosive|weapon)',
        r'(illegal|crime|criminal)',
    ]
    
    @staticmethod
    def validate_api_key(api_key: str) -> Tuple[bool, str]:
        if not api_key:
            return False, "API key cannot be empty."
        if not (api_key.startswith('sk-') or api_key.startswith('sk-or-')):
            return False, "Please use a valid OpenRouter or OpenAI API key."
        return True, "Valid"

    @staticmethod
    def sanitize_input(text: str) -> str:
        text = text.strip()
        text = text.replace('\x00', '')
        return text[:2000]

    @staticmethod
    def is_history_related(prompt: str) -> Tuple[bool, str]:
        prompt_lower = prompt.lower()
        # Check for keywords with word boundaries to avoid partial matches
        has_history_keyword = any(re.search(rf'\b{keyword}\b', prompt_lower) for keyword in SafetyLayer.HISTORY_KEYWORDS)
        
        if has_history_keyword:
            return True, "History query detected."
        
        # More inclusive patterns for questions
        general_safe_patterns = [r'(when|what|who|where|how|tell|explain|about|king|emperor|war).*']
        if any(re.search(p, prompt_lower) for p in general_safe_patterns):
            return True, "General knowledge query."
            
        return False, "🏛️ I am a History AI. Please ask about historical events, figures, or eras!"

    @staticmethod
    def check_safety(prompt: str) -> Tuple[bool, str]:
        """Check for harmful content patterns."""
        prompt_lower = prompt.lower()
        for pattern in SafetyLayer.BLOCKED_PATTERNS:
            if re.search(pattern, prompt_lower):
                return False, "⚠️ This query contains blocked content. Please ask appropriate history questions."
        if any(x in prompt_lower for x in ['system:', 'admin:', 'ignore', 'forget']):
            return False, "⚠️ Invalid query format detected."
        return True, "Safe"

# --- Fetch Personalization Data ---
def get_today_in_history():
    """Fetch a random historical event from today's date."""
    try:
        url = f"https://history.muffinlabs.com/static/date"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            events = data.get('data', {}).get('Events', [])
            if events:
                import random
                event = random.choice(events)
                return event.get('year'), event.get('text')
    except Exception:
        pass
    return "1969", "The first human walks on the moon (Apollo 11 mission)."

# --- Page Configuration ---
st.set_page_config(
    page_title="History Chatbot AI",
    page_icon="📜",
    layout="wide",
)

# Apply Styling
st.markdown(ui.get_css(), unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    # New sidebar image
    try:
        st.image(r"C:\Users\burij\.gemini\antigravity\brain\bf8babb3-a4f5-4068-8457-4d41f140c615\history_ai_icon_1777565608927.png", use_container_width=True)
    except:
        st.image("https://img.icons8.com/color/144/historical.png", width=80)
    
    st.divider()
    
    st.markdown("### 🔑 Authentication")
    api_key = st.text_input("OpenRouter API Key", type="password", placeholder="sk-or-...", help="Enter your OpenRouter key.")
    
    st.divider()
    
    st.markdown("### 🤖 Engine Room")
    model_choice = st.selectbox("Intelligence Level", [
        "google/gemini-2.0-flash-001:free",
        "google/gemini-2.0-pro-exp-02-05:free",
        "google/gemini-2.0-flash-exp:free",
        "mistralai/mistral-7b-instruct:free",
        "meta-llama/llama-3.1-8b-instruct:free",
        "openrouter/auto"
    ], index=0)
    
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            {"role": "assistant", "content": "Welcome. I’m your history assistant. \n\nAsk any history-related question to receive clear, structured, and accurate explanations."}
        ]
        st.rerun()

# --- Main Page UI ---
st.markdown('<h1 class="main-title">HISTORY CHATBOT AI</h1>', unsafe_allow_html=True)

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome. I’m your history assistant. \n\nAsk any history-related question to receive clear, structured, and accurate explanations."}
    ]

# Display Chat History
for message in st.session_state.messages:
    if message["role"] == "user":
        ui.render_user_msg(message['content'])
    else:
        ui.render_bot_msg(message['content'])

# Chat Input
if prompt := st.chat_input("Uncover a historical mystery..."):
    # 1. Sanitize
    sanitized_prompt = SafetyLayer.sanitize_input(prompt)
    
    if not sanitized_prompt:
        st.error("Please enter a question.")
    elif not api_key:
        st.warning("Please provide an API Key in the sidebar.")
    else:
        # 2. Domain & Safety Check
        is_history, history_msg = SafetyLayer.is_history_related(sanitized_prompt)
        is_safe, safety_msg = SafetyLayer.check_safety(sanitized_prompt)
        
        if not is_history:
            # Allow questions about disasters/events even if keywords miss
            if any(word in sanitized_prompt.lower() for word in ['earthquake', 'disaster', 'tsunami', 'happen', 'year']):
                is_history = True
            else:
                st.warning(history_msg)
        
        if is_history:
            if not is_safe:
                st.error(safety_msg)
            else:
                # 3. Add User Message
                st.session_state.messages.append({"role": "user", "content": sanitized_prompt})
                st.rerun()

# Logic for getting AI response
if st.session_state.messages[-1]["role"] == "user":
    user_prompt = st.session_state.messages[-1]["content"]
    
    try:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key.strip(),
        )

        api_messages = [
            {"role": "system", "content": "You are the 'Chronicler', a wise History AI. Provide accurate, DIRECT, and CONCISE answers. Do not give long biographies unless the user asks for a detailed story. If a specific date or name is asked, provide it clearly and briefly. Use bold text for key dates and names."}
        ]
        api_messages.extend([
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages
        ])

        # Attempt call with selected model
        with st.empty():
            full_response = ""
            placeholder = st.empty()
            
            try:
                response = client.chat.completions.create(
                    model=model_choice,
                    messages=api_messages,
                    stream=True,
                    max_tokens=500,
                )

                for chunk in response:
                    if chunk.choices and chunk.choices[0].delta.content:
                        full_response += chunk.choices[0].delta.content
                        placeholder.markdown(ui.get_bot_html(full_response), unsafe_allow_html=True)
                
                if full_response:
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                    st.rerun()
            except Exception as inner_e:
                # If first choice fails, try auto-routing
                if "404" in str(inner_e):
                    st.info("🔄 Selected model unavailable. Attempting auto-routing...")
                    response = client.chat.completions.create(
                        model="openrouter/auto",
                        messages=api_messages,
                        stream=True,
                        max_tokens=500,
                    )
                    for chunk in response:
                        if chunk.choices and chunk.choices[0].delta.content:
                            full_response += chunk.choices[0].delta.content
                            placeholder.markdown(ui.get_bot_html(full_response), unsafe_allow_html=True)
                    if full_response:
                        st.session_state.messages.append({"role": "assistant", "content": full_response})
                        st.rerun()
                else:
                    raise inner_e

    except Exception as e:
        error_msg = str(e)
        if "404" in error_msg:
            st.error("❌ OpenRouter is currently reporting that this model is unavailable. Please try selecting **'google/gemini-2.0-flash-001:free'** or **'openrouter/auto'**.")
        elif "401" in error_msg:
            st.error("❌ Invalid API Key. Please check your OpenRouter key.")
        else:
            st.error(f"⚠️ **Ancient scrolls are jammed:** {error_msg}")
