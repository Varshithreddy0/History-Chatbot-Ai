# History Chatbot - AI Project (INT428)

A professional, interactive AI-powered chatbot designed to teach World and Indian History. Built using Python, Streamlit, and OpenRouter API.

## 🚀 Features
- **History Specialist:** Custom system prompt ensures the AI stays on topic.
- **Interactive UI:** Clean, premium interface with a "History" theme.
- **Chat History:** Remembers the context of the current conversation.
- **World & Indian History:** Expert knowledge on events, dates, and historical figures.
- **Safety Logic:** Gracefully declines non-history related queries.

---

## 🛠️ Setup Instructions

### 1. Prerequisites
Ensure you have Python installed on your system. You can download it from [python.org](https://www.python.org/).

### 2. Install Dependencies
Open your terminal or command prompt in the project folder and run:
```bash
pip install -r requirements.txt
```

### 3. Obtain a Free API Key
This project uses **OpenRouter**, which provides access to free AI models.
1. Go to [OpenRouter.ai](https://openrouter.ai/).
2. Sign up/Login.
3. Go to **Keys** in the sidebar.
4. Click **Create Key**.
5. Copy the key (keep it safe).

### 4. Run the Application
In your terminal, run:
```bash
streamlit run app.py
```
The application will open in your default web browser.

---

## 📜 How to Use
1. Paste your **OpenRouter API Key** into the sidebar field.
2. Type your history question in the chat box (e.g., "Tell me about the Mughal Empire" or "Who was Napoleon?").
3. Use the **Clear Conversation** button in the sidebar to start over.

---

## 🤖 API Integration Details
- **Provider:** OpenRouter
- **Model:** `google/gemini-2.0-flash-lite-preview-02-05:free` (Free tier)
- **Library:** `openai` (Python library used as a client for OpenRouter's OpenAI-compatible endpoint).
- **Logic:** The `system_prompt` in `app.py` enforces the persona of a history expert and filters out non-history questions.

---

## 👨‍💻 Project Developer Information
- **Subject:** Artificial Intelligence Essentials (INT428)
- **Project Title:** History Chatbot
- **Technology Stack:** Python, Streamlit, OpenRouter API
