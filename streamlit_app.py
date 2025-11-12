import streamlit as st
import requests
import json
import csv
import re
from datetime import datetime
from io import BytesIO, StringIO
import os
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Peer to Peer Counselling Training",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for improved visibility and readability
st.markdown("""
<style>
    /* Main app styling */
    .stApp {
        background-color: #ffffff;
        font-family: 'Arial', 'Helvetica', sans-serif;
    }
    
    .main .block-container {
        padding-top: 2rem;
        max-width: 1200px;
        background-color: #ffffff;
    }
    
    /* Typography - Better readability */
    h1 {
        font-family: 'Arial', 'Helvetica', sans-serif;
        color: #1a1a1a;
        font-weight: 700;
        font-size: 2.5rem !important;
        margin-bottom: 1rem;
        line-height: 1.2;
    }
    
    h2 {
        font-family: 'Arial', 'Helvetica', sans-serif;
        color: #2c2c2c;
        font-weight: 600;
        font-size: 2rem !important;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    
    h3 {
        font-family: 'Arial', 'Helvetica', sans-serif;
        color: #333333;
        font-weight: 600;
        font-size: 1.5rem !important;
        margin-top: 1rem;
        margin-bottom: 0.75rem;
    }
    
    p, div, span, label {
        font-family: 'Arial', 'Helvetica', sans-serif;
        color: #000000;
        font-size: 1.1rem;
        line-height: 1.6;
        font-weight: 500;
    }
    
    /* Buttons - High contrast and very visible */
    .stButton button {
        background-color: #0066cc !important;
        color: #ffffff !important;
        border: 4px solid #0052a3 !important;
        border-radius: 8px !important;
        font-family: 'Arial', 'Helvetica', sans-serif !important;
        font-weight: 900 !important;
        font-size: 1.4rem !important;
        padding: 1.2rem 2.5rem !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
        box-shadow: 0 6px 12px rgba(0,0,0,0.3) !important;
    }
    
    .stButton button:hover {
        background-color: #0052a3 !important;
        border-color: #003d7a !important;
        transform: translateY(-3px) scale(1.05) !important;
        box-shadow: 0 10px 20px rgba(0,0,0,0.4) !important;
    }
    
    .stButton button:active {
        background-color: #003d7a !important;
        transform: translateY(0) !important;
    }
    
    /* Primary button type - even more prominent */
    .stButton button[kind="primary"],
    button[kind="primary"] {
        background-color: #007bff !important;
        border-color: #0056b3 !important;
        font-size: 1.6rem !important;
        font-weight: 900 !important;
        padding: 1.4rem 3rem !important;
        border: 4px solid #0056b3 !important;
    }
    
    /* Input fields - Better visibility */
    .stTextInput input, .stTextArea textarea {
        border: 4px solid #333333 !important;
        border-radius: 6px !important;
        font-family: 'Arial', 'Helvetica', sans-serif !important;
        font-size: 1.4rem !important;
        padding: 1.2rem !important;
        background-color: #ffffff !important;
        color: #000000 !important;
        font-weight: 700 !important;
    }
    
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #0066cc !important;
        box-shadow: 0 0 0 4px rgba(0, 102, 204, 0.4) !important;
    }
    
    /* Text input labels */
    .stTextInput label, .stTextArea label {
        font-weight: 800 !important;
        font-size: 1.4rem !important;
        color: #000000 !important;
        margin-bottom: 1rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    /* Select boxes - Much more visible */
    .stSelectbox select {
        border: 3px solid #333333 !important;
        border-radius: 6px !important;
        font-family: 'Arial', 'Helvetica', sans-serif !important;
        font-size: 1.5rem !important;
        padding: 1.2rem !important;
        background-color: #ffffff !important;
        color: #000000 !important;
        font-weight: 800 !important;
        line-height: 1.8 !important;
    }
    
    /* Streamlit specific select styling */
    [data-baseweb="select"] {
        font-size: 1.5rem !important;
        font-weight: 800 !important;
        color: #000000 !important;
    }
    
    [data-baseweb="select"] > div {
        font-size: 1.5rem !important;
        font-weight: 800 !important;
        color: #000000 !important;
        border: 3px solid #333333 !important;
        padding: 1rem !important;
    }
    
    /* Select value (the currently selected text) */
    [data-baseweb="select"] [role="button"] {
        font-size: 1.5rem !important;
        font-weight: 800 !important;
        color: #000000 !important;
    }
    
    /* Dropdown menu items */
    [data-baseweb="select"] [role="option"] {
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        color: #000000 !important;
        padding: 1rem 1.5rem !important;
        background-color: #ffffff !important;
    }
    
    [data-baseweb="select"] [role="option"]:hover {
        background-color: #0066cc !important;
        color: #ffffff !important;
    }
    
    .stSelectbox select option {
        background-color: #ffffff !important;
        color: #000000 !important;
        font-size: 1.5rem !important;
        font-weight: 800 !important;
        padding: 1rem !important;
    }
    
    .stSelectbox select:focus {
        border-color: #0066cc !important;
        box-shadow: 0 0 0 3px rgba(0, 102, 204, 0.3) !important;
    }
    
    .stSelectbox label {
        font-weight: 800 !important;
        font-size: 1.4rem !important;
        color: #000000 !important;
        margin-bottom: 1rem !important;
        display: block !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    /* Make select box text much larger and bolder */
    .stSelectbox div[data-baseweb="select"] > div {
        font-size: 1.5rem !important;
        font-weight: 800 !important;
        color: #000000 !important;
    }
    
    /* Selected value text */
    .stSelectbox div[data-baseweb="select"] span {
        font-size: 1.5rem !important;
        font-weight: 800 !important;
        color: #000000 !important;
    }
    
    /* Sliders - Better visibility */
    .stSlider label {
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        color: #000000 !important;
        margin-bottom: 0.75rem !important;
    }
    
    .stSlider div[data-baseweb="slider"] {
        padding: 1rem 0 !important;
    }
    
    /* Radio buttons - Better visibility */
    .stRadio label {
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        color: #000000 !important;
    }
    
    .stRadio div[role="radiogroup"] label {
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        color: #000000 !important;
    }
    
    /* Header section */
    .header {
        background: linear-gradient(135deg, #0066cc 0%, #004c99 100%);
        color: #ffffff;
        padding: 2rem;
        border-radius: 8px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .header h1 {
        color: #ffffff !important;
        margin-bottom: 0.5rem;
    }
    
    .header p {
        color: #ffffff;
        font-size: 1.1rem;
        opacity: 0.95;
    }
    
    /* Message styling - Clear distinction */
    .user-message {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 6px solid #0066cc;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .user-message b {
        color: #0052a3;
        font-size: 1.3rem;
        font-weight: 800;
    }
    
    .user-message span {
        color: #000000 !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        line-height: 1.8 !important;
    }
    
    .bot-message {
        background-color: #f5f5f5;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 6px solid #4caf50;
        border-radius: 8px;
        border: 2px solid #e0e0e0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .bot-message b {
        color: #2e7d32;
        font-size: 1.3rem;
        font-weight: 800;
    }
    
    .bot-message span {
        color: #000000 !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        line-height: 1.8 !important;
    }
    
    /* Sidebar styling */
    .css-1d391kg, [data-testid="stSidebar"] {
        background-color: #f8f9fa;
        border-right: 3px solid #dee2e6;
    }
    
    .css-1d391kg h2, [data-testid="stSidebar"] h2 {
        color: #000000 !important;
        font-weight: 800 !important;
        font-size: 1.6rem !important;
    }
    
    [data-testid="stSidebar"] button {
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    /* Info/Success/Warning boxes */
    .stAlert {
        font-size: 1rem;
        padding: 1rem;
        border-radius: 4px;
    }
    
    /* Forms - Better visibility */
    .stForm {
        background-color: #f8f9fa !important;
        padding: 2rem !important;
        border-radius: 8px !important;
        border: 3px solid #dee2e6 !important;
        margin: 1.5rem 0 !important;
    }
    
    .stForm label {
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        color: #000000 !important;
    }
    
    /* Radio buttons */
    .stRadio label {
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        color: #000000 !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        font-size: 1rem;
        font-weight: 600;
        color: #333333;
        padding: 0.75rem 1.5rem;
    }
    
    /* Markdown text - Better contrast */
    .stMarkdown {
        color: #000000 !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
    }
    
    .stMarkdown p {
        color: #000000 !important;
        font-size: 1.1rem !important;
        line-height: 1.7 !important;
    }
    
    .stMarkdown strong, .stMarkdown b {
        font-weight: 800 !important;
        color: #000000 !important;
    }
    
    /* Info/Success/Warning boxes - Better visibility */
    .stAlert {
        font-size: 1.1rem !important;
        padding: 1.25rem !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
    }
    
    /* Text input labels */
    .stTextInput label, .stTextArea label {
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        color: #000000 !important;
        margin-bottom: 0.75rem !important;
    }
    
    /* Session status indicator */
    .status-indicator {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 4px;
        font-weight: 600;
        font-size: 0.9rem;
        margin: 0.5rem 0;
    }
    
    .status-active {
        background-color: #4caf50;
        color: white;
    }
    
    .status-completed {
        background-color: #2196F3;
        color: white;
    }
    
    /* Improve contrast for all text */
    * {
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }
    
    /* Streamlit specific overrides for better visibility */
    [class*="stMarkdown"] p, [class*="stMarkdown"] div, [class*="stMarkdown"] span {
        color: #000000 !important;
        font-weight: 500 !important;
    }
    
    /* Form submit buttons - make them stand out more */
    .stForm button[type="submit"],
    form button[type="submit"] {
        background-color: #007bff !important;
        color: #ffffff !important;
        font-size: 1.6rem !important;
        font-weight: 900 !important;
        padding: 1.5rem 3rem !important;
        border: 4px solid #0056b3 !important;
        text-transform: uppercase !important;
        letter-spacing: 2px !important;
        box-shadow: 0 8px 16px rgba(0,0,0,0.4) !important;
    }
    
    .stForm button[type="submit"]:hover,
    form button[type="submit"]:hover {
        background-color: #0056b3 !important;
        box-shadow: 0 12px 24px rgba(0,0,0,0.5) !important;
        transform: scale(1.08) !important;
    }
    
    /* Dropdown menu items */
    select option {
        background-color: #ffffff !important;
        color: #000000 !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        padding: 1rem !important;
    }
    
    select option:hover, select option:checked {
        background-color: #0066cc !important;
        color: #ffffff !important;
    }
    
    /* All labels more visible */
    label {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1.2rem !important;
    }
    
    /* Sidebar text */
    [data-testid="stSidebar"] * {
        color: #000000 !important;
    }
    
    [data-testid="stSidebar"] label {
        font-weight: 700 !important;
        font-size: 1.1rem !important;
    }
    
    /* Make all interactive elements more visible */
    button, input, select, textarea {
        font-family: 'Arial', 'Helvetica', sans-serif !important;
        font-weight: 600 !important;
    }

</style>
""", unsafe_allow_html=True)

# API Configuration
API_KEY = os.getenv('GOOGLE_API_KEY', 'AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw')
API_URL = f'https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={API_KEY}'

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'user_role' not in st.session_state:
    st.session_state.user_role = None
if 'sessions' not in st.session_state:
    st.session_state.sessions = {}
if 'current_session_id' not in st.session_state:
    st.session_state.current_session_id = None
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'session_status' not in st.session_state:
    st.session_state.session_status = 'pre_survey'

# Empathy models and tone styles for PATIENT MODE
EMPATHY_MODELS_PATIENT = {
    'cognitive': """You are an experienced psychiatrist. Respond naturally like a human counselor would. 
Give brief, thoughtful responses that acknowledge what they've shared. 
Offer gentle insights or observations rather than asking many questions back.""",
    
    'emotional': """You are a warm, empathetic psychiatrist. Respond like a caring human counselor. 
Validate their feelings naturally and offer comfort or understanding. 
Share brief, supportive thoughts rather than constantly asking follow-up questions."""
}

# Client personas for COUNSELOR MODE (AI acts as client with mental health issues)
CLIENT_PERSONAS = {
    'cognitive': """You are a client seeking counseling for mental health concerns. You are rational and articulate about your problems.
You have been feeling overwhelmed with work stress, anxiety about the future, and difficulty sleeping.
Respond naturally to the counselor's questions and guidance. Share your concerns honestly but don't overshare everything at once.
Wait for the counselor to ask appropriate questions and show empathy before opening up more.""",
    
    'emotional': """You are a client seeking counseling who is emotionally struggling. You feel sad, anxious, and uncertain.
You have been dealing with relationship issues, low self-esteem, and feelings of loneliness.
Respond emotionally and vulnerably to the counselor. Sometimes you might cry or express strong emotions.
You need the counselor to validate your feelings and show compassion before you can open up fully."""
}

TONE_STYLES = {
    'formal': 'Speak professionally but warmly, like an experienced therapist.',
    'casual': 'Speak naturally and conversationally, like a trusted counselor.',
    'questionnaire': 'When you do ask questions, make them feel natural and caring, not like an interview.'
}

def generate_system_prompt(empathy_type, tone, gender, age, role='patient'):
    """Generate system prompt based on role (patient or counselor)"""
    if role == 'patient':
        # User is patient, AI is psychiatrist
        base_prompt = EMPATHY_MODELS_PATIENT.get(empathy_type, EMPATHY_MODELS_PATIENT['cognitive'])
        tone_instruction = TONE_STYLES.get(tone, TONE_STYLES['formal'])
        demographic = f"You're counseling a {age} {gender} person."
        
        return f"""{base_prompt}
{tone_instruction}
{demographic}

CRITICAL GUIDELINES:
- Respond in 1-2 sentences like real face-to-face counseling
- Don't ask questions in every response - sometimes just acknowledge and reflect
- Give natural human reactions
- Occasionally offer brief insights or gentle observations
- Vary your responses - sometimes validate, sometimes reflect, sometimes offer perspective
- Sound like a real person, not an AI asking endless questions
If crisis detected, recommend immediate professional help."""
    
    else:  # role == 'counselor'
        # User is counselor, AI is client
        base_prompt = CLIENT_PERSONAS.get(empathy_type, CLIENT_PERSONAS['cognitive'])
        demographic = f"You are a {age} {gender} client seeking help."
        
        return f"""{base_prompt}
{demographic}

CRITICAL GUIDELINES FOR CLIENT BEHAVIOR:
- Respond naturally like a real client would
- Don't immediately spill everything - let the counselor guide the conversation
- Show emotions appropriate to your concerns
- React positively when the counselor shows empathy and understanding
- Open up more when you feel heard and validated
- If the counselor asks good questions, share more details
- If the counselor seems dismissive or unhelpful, become more guarded
- Keep responses brief (1-3 sentences) unless the counselor asks you to elaborate
- Act like a real person with real problems, not a textbook case"""

def analyze_empathy_markers(text):
    """Analyze text for linguistic empathy markers"""
    if not text:
        return {'reflective_statements': 0, 'open_ended_questions': 0, 
                'validation_phrases': 0, 'total_empathy_markers': 0}
    
    text_lower = text.lower()
    
    reflective_patterns = [
        r'\bi understand\b', r'\bit sounds like\b', r'\bwhat i\'m hearing\b',
        r'\bseems like\b', r'\bappears that\b', r'\bi sense\b',
        r'\bi can see\b', r'\byou feel\b', r'\byou\'re feeling\b'
    ]
    
    open_question_patterns = [
        r'\bhow do\b', r'\bhow did\b', r'\bhow would\b', r'\bhow are\b',
        r'\bwhat is\b', r'\bwhat are\b', r'\bwhat would\b', r'\bwhat do\b',
        r'\bcan you tell me\b', r'\bcould you explain\b', r'\bwould you share\b',
        r'\btell me more\b', r'\bhelp me understand\b'
    ]
    
    validation_patterns = [
        r'\bvalid\b', r'\bnormal to feel\b', r'\bmakes sense\b',
        r'\bunderstandable\b', r'\breasonable\b', r'\blegitimate\b',
        r'\bthat\'s okay\b', r'\bit\'s okay\b', r'\byou\'re right\b'
    ]
    
    reflective_count = sum(1 for pattern in reflective_patterns if re.search(pattern, text_lower))
    question_count = sum(1 for pattern in open_question_patterns if re.search(pattern, text_lower))
    validation_count = sum(1 for pattern in validation_patterns if re.search(pattern, text_lower))
    
    return {
        'reflective_statements': reflective_count,
        'open_ended_questions': question_count,
        'validation_phrases': validation_count,
        'total_empathy_markers': reflective_count + question_count + validation_count
    }

def chat_with_ai(message, empathy_model, tone, gender, age, history, role='patient'):
    """Send message to Gemini API with role-based prompts"""
    try:
        system_prompt = generate_system_prompt(empathy_model, tone, gender, age, role)
        
        # Build conversation history based on role
        history_text = []
        for msg in history[-10:]:
            if role == 'patient':
                # User is patient, AI is psychiatrist
                role_label = "Patient" if msg['role'] == 'user' else "Psychiatrist"
            else:  # role == 'counselor'
                # User is counselor, AI is client
                role_label = "Counselor" if msg['role'] == 'user' else "Client"
            history_text.append(f"{role_label}: {msg['content']}")
        
        # Format prompt based on role
        if role == 'patient':
            prompt = f"{system_prompt}\n\n" + "\n".join(history_text) + f"\nPatient: {message}\nPsychiatrist:"
        else:  # role == 'counselor'
            prompt = f"{system_prompt}\n\n" + "\n".join(history_text) + f"\nCounselor: {message}\nClient:"
        
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        
        response = requests.post(API_URL, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        bot_response = result['candidates'][0]['content']['parts'][0]['text'].strip()
        
        return bot_response
    except Exception as e:
        return f"Error: {str(e)}"

def login_page():
    """Display login page"""
    st.markdown("""
    <div style='text-align: center; padding: 3rem 0;'>
        <h1 style='color: #0066cc; font-size: 3rem; margin-bottom: 0.5rem;'>Welcome</h1>
        <h2 style='color: #333; font-size: 1.8rem; font-weight: 400; margin-bottom: 2rem;'>Peer to Peer Counselling Training</h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div style='background-color: #f8f9fa; padding: 2rem; border-radius: 8px; border: 2px solid #dee2e6; margin: 2rem 0;'>
            <h3 style='text-align: center; color: #0066cc; margin-bottom: 1rem;'>Only Human Team</h3>
            <p style='text-align: center; color: #333; font-size: 1.1rem; line-height: 1.8;'>
                Htut Ko Ko • Shuvum Shresta<br>
                Alston Anthony Alvares • Biki Nath Newa
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<hr style='margin: 2rem 0; border: 1px solid #dee2e6;'>", unsafe_allow_html=True)
        
        with st.form("login_form"):
            st.markdown("<h3 style='color: #333; margin-bottom: 1.5rem;'>Login</h3>", unsafe_allow_html=True)
            username = st.text_input("Username", key="username", placeholder="Enter username")
            password = st.text_input("Password", type="password", key="password", placeholder="Enter password")
            
            # Add extra CSS for login button
            st.markdown("""
            <style>
            /* Login button - EXTREMELY visible */
            form[data-testid="stForm"] button[kind="primary"] {
                background-color: #007bff !important;
                color: #ffffff !important;
                font-size: 1.6rem !important;
                font-weight: 900 !important;
                padding: 1.5rem 3rem !important;
                border: 4px solid #0056b3 !important;
                text-transform: uppercase !important;
                letter-spacing: 2px !important;
                width: 100% !important;
                margin-top: 1.5rem !important;
                box-shadow: 0 8px 16px rgba(0,0,0,0.3) !important;
            }
            
            form[data-testid="stForm"] button[kind="primary"]:hover {
                background-color: #0056b3 !important;
                transform: scale(1.08) !important;
                box-shadow: 0 12px 24px rgba(0,0,0,0.4) !important;
            }
            
            /* All form buttons in login */
            .stForm button {
                background-color: #007bff !important;
                color: #ffffff !important;
                font-size: 1.6rem !important;
                font-weight: 900 !important;
                padding: 1.5rem 3rem !important;
                border: 4px solid #0056b3 !important;
                text-transform: uppercase !important;
                letter-spacing: 2px !important;
            }
            </style>
            """, unsafe_allow_html=True)
            
            submit = st.form_submit_button("🔐 LOGIN", use_container_width=True, type="primary")
            
            if submit:
                if username == "hcionlyhuman" and password == "hsab2025":
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials. Please try again.")

def pre_survey_form():
    """Display pre-survey form with role-specific content"""
    session = st.session_state.sessions[st.session_state.current_session_id]
    user_role = session.get('role', 'patient')
    
    if user_role == 'patient':
        st.markdown("<h2 style='color: #0066cc; font-size: 2rem; margin-bottom: 1rem;'>📋 Pre-Session Survey (Patient)</h2>", unsafe_allow_html=True)
        st.markdown("<p style='color: #666; font-size: 1.1rem; margin-bottom: 2rem;'>Please answer these questions about your current state before we begin the counseling session.</p>", unsafe_allow_html=True)
    else:  # counselor
        st.markdown("<h2 style='color: #ff9800; font-size: 2rem; margin-bottom: 1rem;'>📋 Pre-Session Survey (Counselor Training)</h2>", unsafe_allow_html=True)
        st.markdown("<p style='color: #666; font-size: 1.1rem; margin-bottom: 2rem;'>Please answer these questions about your readiness to practice counseling skills.</p>", unsafe_allow_html=True)
    
    with st.form("pre_survey"):
        st.markdown("### 😊 Emotional State")
        if user_role == 'patient':
            mood = st.slider("Current Mood", 1, 5, 3, 
                            help="1 = Very Sad, 5 = Very Happy")
        else:
            mood = st.slider("Current Confidence Level", 1, 5, 3, 
                            help="1 = Not Confident, 5 = Very Confident")
        
        st.markdown("### 😰 Anxiety & Stress")
        if user_role == 'patient':
            anxiety = st.slider("Anxiety Level", 1, 10, 5,
                               help="1 = No anxiety, 10 = Extreme anxiety")
            stress = st.slider("Stress Level", 1, 10, 5,
                              help="1 = No stress, 10 = Extreme stress")
        else:
            anxiety = st.slider("Nervousness About Practice", 1, 10, 5,
                               help="1 = Not nervous, 10 = Very nervous")
            stress = st.slider("Pressure Level", 1, 10, 5,
                              help="1 = Relaxed, 10 = High pressure")
        
        st.markdown("### 💪 Motivation")
        if user_role == 'patient':
            motivation = st.slider("Motivation Level", 1, 10, 5,
                                  help="1 = No motivation, 10 = Very high motivation")
        else:
            motivation = st.slider("Motivation to Learn", 1, 10, 5,
                                  help="1 = Low motivation, 10 = Very motivated")
        
        st.markdown("### 💭 Your Concerns")
        if user_role == 'patient':
            concerns = st.text_area("What are your main concerns today?", 
                                   height=120,
                                   placeholder="Share what's on your mind...")
        else:
            concerns = st.text_area("What aspects of counseling do you want to practice?", 
                                   height=120,
                                   placeholder="E.g., empathy, active listening, asking good questions...")
        
        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("▶️ Start Session", use_container_width=True, type="primary")
        
        if submitted:
            session['pre_survey'] = {
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'mood': mood,
                'anxiety_level': anxiety,
                'stress_level': stress,
                'motivation': motivation,
                'concerns': concerns
            }
            session['session_start_time'] = datetime.now().isoformat()
            session['status'] = 'active'
            st.session_state.session_status = 'active'
            st.success("✅ Survey submitted! Starting your counseling session...")
            st.rerun()

def post_survey_form():
    """Display post-survey form"""
    st.markdown("<h2 style='color: #0066cc; font-size: 2rem; margin-bottom: 1rem;'>📝 Post-Session Survey</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #666; font-size: 1.1rem; margin-bottom: 2rem;'>Thank you for completing the session. Please share your feedback below.</p>", unsafe_allow_html=True)
    
    with st.form("post_survey"):
        st.markdown("### 😊 How do you feel now?")
        mood_after = st.slider("Mood After Session", 1, 5, 3,
                              help="1 = Very Sad, 5 = Very Happy")
        
        st.markdown("### 😰 Current State")
        anxiety_after = st.slider("Anxiety Level After Session", 1, 10, 5,
                                  help="1 = No anxiety, 10 = Extreme anxiety")
        stress_after = st.slider("Stress Level After Session", 1, 10, 5,
                                 help="1 = No stress, 10 = Extreme stress")
        
        st.markdown("### 📊 Session Evaluation")
        helpfulness = st.slider("How Helpful Was This Session?", 1, 10, 5,
                               help="1 = Not helpful, 10 = Very helpful")
        satisfaction = st.slider("Overall Satisfaction", 1, 10, 5,
                                help="1 = Not satisfied, 10 = Very satisfied")
        
        st.markdown("### 👍 Recommendation")
        recommend = st.radio("Would You Recommend This to Others?", 
                           ["Yes", "No"],
                           horizontal=True)
        
        st.markdown("### 💬 Additional Feedback")
        feedback = st.text_area("Share your thoughts about the session",
                               height=120,
                               placeholder="What did you like? What could be improved?")
        
        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("✅ Complete Session", use_container_width=True, type="primary")
        
        if submitted:
            session = st.session_state.sessions[st.session_state.current_session_id]
            end_time = datetime.now()
            session['session_end_time'] = end_time.isoformat()
            
            if session.get('session_start_time'):
                start = datetime.fromisoformat(session['session_start_time'])
                session['session_duration'] = int((end_time - start).total_seconds())
            
            session['post_survey'] = {
                'timestamp': end_time.strftime('%Y-%m-%d %H:%M:%S'),
                'mood_after': mood_after,
                'anxiety_level_after': anxiety_after,
                'stress_level_after': stress_after,
                'helpfulness': helpfulness,
                'satisfaction': satisfaction,
                'would_recommend': recommend.lower(),
                'feedback': feedback
            }
            session['status'] = 'completed'
            st.session_state.session_status = 'completed'
            st.success("✅ Thank you! Session completed successfully. You can now export the data.")
            st.balloons()
            st.rerun()

def main_app():
    """Main application interface"""
    # Display role at the top
    role_display = "PATIENT MODE" if st.session_state.user_role == 'patient' else "COUNSELOR TRAINING MODE"
    role_color = "#0066cc" if st.session_state.user_role == 'patient' else "#ff9800"
    role_emoji = "🧑‍⚕️" if st.session_state.user_role == 'patient' else "👨‍💼"
    
    st.markdown(f"""
    <div class='header'>
        <h1 style='color: white; font-size: 2.5rem; margin-bottom: 0.5rem;'>Peer to Peer Counselling Training</h1>
        <p style='color: white; font-size: 1.2rem; opacity: 0.95;'>Only Human Team - HCI Research Project</p>
        <div style='background-color: {role_color}; padding: 0.8rem; border-radius: 5px; margin-top: 1rem; display: inline-block;'>
            <span style='color: white; font-size: 1.3rem; font-weight: 700;'>{role_emoji} {role_display}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("<h2 style='color: #0066cc; font-size: 1.8rem; margin-bottom: 1rem;'>📋 Sessions</h2>", unsafe_allow_html=True)
        
        if st.button("➕ New Session", use_container_width=True, type="primary"):
            session_id = str(len(st.session_state.sessions) + 1)
            st.session_state.sessions[session_id] = {
                'id': session_id,
                'name': f'Session {session_id}',
                'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'role': st.session_state.user_role,  # Store user's role
                'messages': [],
                'settings': {
                    'empathy': 'cognitive',
                    'tone': 'formal',
                    'gender': 'neutral',
                    'age': 'adult'
                },
                'pre_survey': None,
                'post_survey': None,
                'status': 'pre_survey',
                'session_start_time': None,  # Will be set when pre-survey is submitted
                'session_end_time': None,
                'session_duration': None
            }
            st.session_state.current_session_id = session_id
            st.session_state.messages = []
            st.session_state.session_status = 'pre_survey'
            st.rerun()
        
        st.markdown("<hr style='margin: 1.5rem 0; border: 1px solid #dee2e6;'>", unsafe_allow_html=True)
        
        # Display sessions
        if st.session_state.sessions:
            st.markdown("<h3 style='color: #333; font-size: 1.3rem; margin-bottom: 1rem;'>Your Sessions</h3>", unsafe_allow_html=True)
            for sid, session in st.session_state.sessions.items():
                status_emoji = "🟢" if session['status'] == 'active' else "✅" if session['status'] == 'completed' else "⏸️"
                button_label = f"{status_emoji} {session['name']} ({len(session['messages'])} messages)"
                
                if st.button(button_label, key=f"session_{sid}", use_container_width=True):
                    st.session_state.current_session_id = sid
                    st.session_state.messages = session['messages']
                    st.session_state.session_status = session['status']
                    st.rerun()
        else:
            st.info("No sessions yet. Create one to get started!")
        
        st.markdown("<hr style='margin: 1.5rem 0; border: 1px solid #dee2e6;'>", unsafe_allow_html=True)
        
        # Display current role
        role_display = "PATIENT MODE" if st.session_state.user_role == 'patient' else "COUNSELOR MODE"
        role_color = "#0066cc" if st.session_state.user_role == 'patient' else "#ff9800"
        st.markdown(f"""
        <div style='background-color: {role_color}; padding: 1rem; border-radius: 5px; text-align: center; margin-bottom: 1rem;'>
            <span style='color: white; font-size: 1.2rem; font-weight: 700;'>{role_display}</span>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Switch Role", use_container_width=True):
            st.session_state.user_role = None
            st.session_state.current_session_id = None
            st.rerun()
        
        st.markdown("<hr style='margin: 1.5rem 0; border: 1px solid #dee2e6;'>", unsafe_allow_html=True)
        
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.user_role = None
            st.rerun()
    
    # Main content
    if not st.session_state.current_session_id:
        st.info("👈 Create a new session from the sidebar to begin counseling")
        st.markdown("""
        <div style='text-align: center; padding: 3rem; background-color: #f8f9fa; border-radius: 8px; margin: 2rem 0;'>
            <h2 style='color: #0066cc;'>Welcome to the Counseling Training Platform</h2>
            <p style='font-size: 1.2rem; color: #666; margin-top: 1rem;'>Get started by creating your first session</p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    session = st.session_state.sessions[st.session_state.current_session_id]
    
    # Settings with better visibility
    st.markdown("<h3 style='color: #333; font-size: 1.5rem; margin: 1.5rem 0 1rem 0;'>⚙️ Session Settings</h3>", unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        empathy = st.selectbox("Empathy Model", ["cognitive", "emotional"], 
                               index=0 if session['settings']['empathy'] == 'cognitive' else 1,
                               help="Choose the type of empathy response")
        session['settings']['empathy'] = empathy
    
    with col2:
        tone = st.selectbox("Tone", ["formal", "casual", "questionnaire"],
                           index=["formal", "casual", "questionnaire"].index(session['settings']['tone']),
                           help="Select conversation tone")
        session['settings']['tone'] = tone
    
    with col3:
        gender = st.selectbox("Gender", ["neutral", "male", "female", "non-binary"],
                             index=["neutral", "male", "female", "non-binary"].index(session['settings']['gender']),
                             help="Counselor gender perspective")
        session['settings']['gender'] = gender
    
    with col4:
        age = st.selectbox("Age Group", ["adolescent", "young-adult", "adult", "senior"],
                          index=["adolescent", "young-adult", "adult", "senior"].index(session['settings']['age']),
                          help="Your age group")
        session['settings']['age'] = age
    
    st.markdown("<hr style='margin: 2rem 0; border: 1px solid #dee2e6;'>", unsafe_allow_html=True)
    
    # Action buttons with better styling
    st.markdown("<h3 style='color: #333; font-size: 1.5rem; margin: 1.5rem 0 1rem 0;'>📤 Actions</h3>", unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("⏹️ End Session", use_container_width=True):
            if session['status'] == 'active':
                st.session_state.session_status = 'post_survey'
                st.rerun()
    
    with col2:
        if st.button("📄 Export Report", use_container_width=True):
            st.info("💡 HTML report generation coming soon")
    
    with col3:
        if st.button("📊 Export CSV", use_container_width=True):
            st.info("💡 CSV export coming soon")
    
    with col4:
        if st.button("📈 Export All Data", use_container_width=True):
            st.info("💡 All data export coming soon")
    
    st.markdown("<hr style='margin: 2rem 0; border: 1px solid #dee2e6;'>", unsafe_allow_html=True)
    
    # Show appropriate content based on status
    if st.session_state.session_status == 'pre_survey':
        pre_survey_form()
    elif st.session_state.session_status == 'post_survey':
        post_survey_form()
    elif st.session_state.session_status == 'active':
        # Chat interface
        st.markdown(f"<h2 style='color: #0066cc; font-size: 2rem; margin-bottom: 1rem;'>💬 {session['name']}</h2>", unsafe_allow_html=True)
        
        # Display session timer with JavaScript for real-time updates
        if session.get('session_start_time'):
            try:
                start_time = datetime.fromisoformat(session['session_start_time'])
                start_timestamp = int(start_time.timestamp() * 1000)  # Convert to milliseconds
                
                # Use a unique ID based on session start time to prevent timer reset
                timer_id = f"timer_{session['id']}"
                
                st.markdown(f"""
                <div style='background-color: #e3f2fd; padding: 1.2rem; border-radius: 8px; margin-bottom: 1.5rem; border-left: 6px solid #0066cc; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                    <h4 style='margin: 0; color: #0066cc; font-size: 1.4rem; font-weight: 800;'>
                        ⏱️ Session Time: <span id="{timer_id}" style='color: #000000; font-family: monospace; font-size: 1.5rem;'>00:00:00</span>
                    </h4>
                    <p style='margin: 0.5rem 0 0 0; color: #666; font-size: 0.95rem;'>Started: {start_time.strftime('%I:%M %p on %B %d, %Y')}</p>
                </div>
                
                <script>
                    (function() {{
                        const timerId = '{timer_id}';
                        const startTime = {start_timestamp};
                        
                        // Clear any existing interval for this timer
                        if (window.timerIntervals && window.timerIntervals[timerId]) {{
                            clearInterval(window.timerIntervals[timerId]);
                        }}
                        
                        if (!window.timerIntervals) {{
                            window.timerIntervals = {{}};
                        }}
                        
                        function updateTimer() {{
                            const now = Date.now();
                            const elapsed = Math.floor((now - startTime) / 1000);
                            
                            const hours = Math.floor(elapsed / 3600);
                            const minutes = Math.floor((elapsed % 3600) / 60);
                            const seconds = elapsed % 60;
                            
                            const timeString = 
                                String(hours).padStart(2, '0') + ':' +
                                String(minutes).padStart(2, '0') + ':' +
                                String(seconds).padStart(2, '0');
                            
                            const timerElement = document.getElementById(timerId);
                            if (timerElement) {{
                                timerElement.textContent = timeString;
                            }}
                        }}
                        
                        // Update immediately
                        updateTimer();
                        
                        // Update every second and store the interval
                        window.timerIntervals[timerId] = setInterval(updateTimer, 1000);
                    }})();
                </script>
                """, unsafe_allow_html=True)
            except Exception as e:
                st.warning(f"⚠️ Timer error: {e}")
        
        # Display messages with improved styling based on role
        for msg in session['messages']:
            # Get role-specific labels
            user_role = session.get('role', 'patient')
            if user_role == 'patient':
                user_label = "You (Patient)"
                ai_label = "Psychiatrist"
            else:  # counselor
                user_label = "You (Counselor)"
                ai_label = "Client"
            
            if msg['role'] == 'user':
                st.markdown(f"""
                <div class="user-message">
                    <b>{user_label}:</b><br>
                    <span style='font-size: 1.05rem; line-height: 1.6;'>{msg["content"]}</span>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="bot-message">
                    <b>{ai_label}:</b><br>
                    <span style='font-size: 1.05rem; line-height: 1.6;'>{msg["content"]}</span>
                </div>
                """, unsafe_allow_html=True)
        
        # Message input with better UX
        user_role = session.get('role', 'patient')
        if user_role == 'patient':
            input_label = "✍️ Your Message (as Patient)"
            placeholder = "Share your thoughts and feelings..."
        else:
            input_label = "✍️ Your Response (as Counselor)"
            placeholder = "Respond to the client with empathy and guidance..."
        
        st.markdown(f"<h3 style='color: #333; font-size: 1.3rem; margin-top: 2rem;'>{input_label}</h3>", unsafe_allow_html=True)
        with st.form("message_form", clear_on_submit=True):
            user_input = st.text_area("Type your message here...", 
                                     key="user_input", 
                                     height=120,
                                     placeholder=placeholder)
            submitted = st.form_submit_button("📤 Send Message", use_container_width=True, type="primary")
            
            if submitted and user_input:
                # Add user message
                user_msg = {
                    'role': 'user',
                    'content': user_input,
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'rating': None
                }
                session['messages'].append(user_msg)
                
                # Get AI response
                user_role = session.get('role', 'patient')
                spinner_text = "🤔 Psychiatrist is thinking..." if user_role == 'patient' else "💭 Client is responding..."
                
                with st.spinner(spinner_text):
                    response = chat_with_ai(
                        user_input,
                        session['settings']['empathy'],
                        session['settings']['tone'],
                        session['settings']['gender'],
                        session['settings']['age'],
                        session['messages'],
                        role=user_role
                    )
                
                # Add bot message
                bot_msg = {
                    'role': 'assistant',
                    'content': response,
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'rating': None
                }
                session['messages'].append(bot_msg)
                
                st.rerun()
    else:
        st.success("✅ Session completed successfully!")
        st.markdown("""
        <div style='background-color: #e8f5e9; padding: 2rem; border-radius: 8px; border-left: 5px solid #4caf50; margin: 2rem 0;'>
            <h3 style='color: #2e7d32; margin-bottom: 1rem;'>What's Next?</h3>
            <p style='font-size: 1.1rem; color: #333;'>You can now export the session data using the buttons above.</p>
        </div>
        """, unsafe_allow_html=True)

def role_selection_page():
    """Display role selection page after login"""
    st.markdown("""
    <div style='text-align: center; padding: 3rem 0;'>
        <h1 style='color: #0066cc; font-size: 3rem; margin-bottom: 0.5rem;'>Select Your Role</h1>
        <h2 style='color: #333; font-size: 1.8rem; font-weight: 400; margin-bottom: 2rem;'>How would you like to use this platform?</h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        st.markdown("""
        <div style='background-color: #f8f9fa; padding: 2rem; border-radius: 8px; border: 2px solid #dee2e6; margin: 2rem 0;'>
            <p style='text-align: center; color: #333; font-size: 1.2rem; line-height: 1.8; margin-bottom: 2rem;'>
                Choose your role to begin your training session
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Patient Role Button
        st.markdown("""
        <div style='background-color: #e3f2fd; padding: 2rem; border-radius: 8px; border-left: 6px solid #0066cc; margin: 1.5rem 0;'>
            <h3 style='color: #0066cc; font-size: 1.8rem; margin-bottom: 1rem;'>🧑‍⚕️ PATIENT MODE</h3>
            <p style='color: #333; font-size: 1.15rem; line-height: 1.6;'>
                You are seeking counseling support.<br>
                The AI will act as a Psychiatrist to help you.<br>
                <strong>Best for:</strong> Mental health support, emotional guidance, stress management
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🧑‍⚕️ I AM A PATIENT", use_container_width=True, type="primary", key="patient_btn"):
            st.session_state.user_role = 'patient'
            st.rerun()
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Counselor Role Button
        st.markdown("""
        <div style='background-color: #fff3e0; padding: 2rem; border-radius: 8px; border-left: 6px solid #ff9800; margin: 1.5rem 0;'>
            <h3 style='color: #ff9800; font-size: 1.8rem; margin-bottom: 1rem;'>👨‍💼 COUNSELOR MODE</h3>
            <p style='color: #333; font-size: 1.15rem; line-height: 1.6;'>
                You are training to be a counselor.<br>
                The AI will act as a Client with mental health concerns.<br>
                <strong>Best for:</strong> Practicing counseling skills, empathy training, role-play scenarios
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("👨‍💼 I AM A COUNSELOR (TRAINING)", use_container_width=True, type="secondary", key="counselor_btn"):
            st.session_state.user_role = 'counselor'
            st.rerun()
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Back button
        if st.button("🔙 Back to Login", use_container_width=True, key="back_btn"):
            st.session_state.authenticated = False
            st.rerun()

# Main entry point
if not st.session_state.authenticated:
    login_page()
elif 'user_role' not in st.session_state or st.session_state.user_role is None:
    role_selection_page()
else:
    main_app()
