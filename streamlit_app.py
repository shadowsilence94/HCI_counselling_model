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

# Custom CSS for classic design
st.markdown("""
<style>
    /* Classic styling */
    .stApp {
        background-color: #f4f4f4;
    }
    
    .main .block-container {
        padding-top: 2rem;
        max-width: 1200px;
    }
    
    h1, h2, h3 {
        font-family: Georgia, serif;
        color: #333;
        font-weight: normal;
    }
    
    .stButton button {
        background-color: #555;
        color: white;
        border: 1px solid #333;
        border-radius: 0;
        font-family: Georgia, serif;
        font-weight: normal;
    }
    
    .stButton button:hover {
        background-color: #666;
        border-color: #444;
    }
    
    .stTextInput input, .stTextArea textarea {
        border: 1px solid #999;
        border-radius: 0;
        font-family: Georgia, serif;
    }
    
    .stSelectbox select {
        border: 1px solid #999;
        border-radius: 0;
        font-family: Georgia, serif;
    }
    
    /* Header */
    .header {
        background-color: #2c2c2c;
        color: white;
        padding: 20px;
        border-bottom: 3px solid #444;
        margin-bottom: 20px;
    }
    
    /* Message styling */
    .user-message {
        background-color: #e8e8e8;
        padding: 15px;
        margin: 10px 0;
        border-left: 3px solid #555;
    }
    
    .bot-message {
        background-color: #fff;
        padding: 15px;
        margin: 10px 0;
        border-left: 3px solid #999;
        border: 1px solid #ddd;
    }
    
    .sidebar .block-container {
        background-color: #333;
    }
</style>
""", unsafe_allow_html=True)

# API Configuration
API_KEY = os.getenv('GOOGLE_API_KEY', 'AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw')
API_URL = f'https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={API_KEY}'

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'sessions' not in st.session_state:
    st.session_state.sessions = {}
if 'current_session_id' not in st.session_state:
    st.session_state.current_session_id = None
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'session_status' not in st.session_state:
    st.session_state.session_status = 'pre_survey'

# Empathy models and tone styles
EMPATHY_MODELS = {
    'cognitive': """You are an experienced psychiatrist. Respond naturally like a human counselor would. 
Give brief, thoughtful responses that acknowledge what they've shared. 
Offer gentle insights or observations rather than asking many questions back.""",
    
    'emotional': """You are a warm, empathetic psychiatrist. Respond like a caring human counselor. 
Validate their feelings naturally and offer comfort or understanding. 
Share brief, supportive thoughts rather than constantly asking follow-up questions."""
}

TONE_STYLES = {
    'formal': 'Speak professionally but warmly, like an experienced therapist.',
    'casual': 'Speak naturally and conversationally, like a trusted counselor.',
    'questionnaire': 'When you do ask questions, make them feel natural and caring, not like an interview.'
}

def generate_system_prompt(empathy_type, tone, gender, age):
    base_prompt = EMPATHY_MODELS.get(empathy_type, EMPATHY_MODELS['cognitive'])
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

def chat_with_ai(message, empathy_model, tone, gender, age, history):
    """Send message to Gemini API"""
    try:
        system_prompt = generate_system_prompt(empathy_model, tone, gender, age)
        
        # Build conversation history
        history_text = []
        for msg in history[-10:]:
            role = "Patient" if msg['role'] == 'user' else "Psychiatrist"
            history_text.append(f"{role}: {msg['content']}")
        
        prompt = f"{system_prompt}\n\n" + "\n".join(history_text) + f"\nPatient: {message}\nPsychiatrist:"
        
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
    st.markdown('<div class="header"><h1>Welcome</h1><p>Peer to Peer Counselling Training</p></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### Only Human Team")
        st.text("Htut Ko Ko • Shuvum Shresta")
        st.text("Alston Anthony Alvares • Biki Nath Newa")
        st.markdown("---")
        
        with st.form("login_form"):
            username = st.text_input("Username", key="username")
            password = st.text_input("Password", type="password", key="password")
            submit = st.form_submit_button("Login")
            
            if submit:
                if username == "hcionlyhuman" and password == "hsab2025":
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("Invalid credentials")

def pre_survey_form():
    """Display pre-survey form"""
    st.subheader("Pre-Session Survey")
    
    with st.form("pre_survey"):
        mood = st.slider("Current Mood (1=Very Sad, 5=Very Happy)", 1, 5, 3)
        anxiety = st.slider("Anxiety Level (1=None, 10=Extreme)", 1, 10, 5)
        stress = st.slider("Stress Level (1=None, 10=Extreme)", 1, 10, 5)
        motivation = st.slider("Motivation Level (1=None, 10=Very High)", 1, 10, 5)
        concerns = st.text_area("Main Concerns")
        
        submitted = st.form_submit_button("Start Session")
        
        if submitted:
            session = st.session_state.sessions[st.session_state.current_session_id]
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
            st.rerun()

def post_survey_form():
    """Display post-survey form"""
    st.subheader("Post-Session Survey")
    
    with st.form("post_survey"):
        mood_after = st.slider("Mood After Session (1=Very Sad, 5=Very Happy)", 1, 5, 3)
        anxiety_after = st.slider("Anxiety Level After (1=None, 10=Extreme)", 1, 10, 5)
        stress_after = st.slider("Stress Level After (1=None, 10=Extreme)", 1, 10, 5)
        helpfulness = st.slider("How Helpful Was This Session? (1-10)", 1, 10, 5)
        satisfaction = st.slider("Overall Satisfaction (1-10)", 1, 10, 5)
        recommend = st.radio("Would You Recommend This?", ["Yes", "No"])
        feedback = st.text_area("Additional Feedback")
        
        submitted = st.form_submit_button("Complete Session")
        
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
            st.success("Session completed! You can now export the data.")
            st.rerun()

def main_app():
    """Main application interface"""
    st.markdown('<div class="header"><h1>Peer to Peer Counselling Training</h1><p>Only Human Team</p></div>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("Sessions")
        
        if st.button("+ New Session"):
            session_id = str(len(st.session_state.sessions) + 1)
            st.session_state.sessions[session_id] = {
                'id': session_id,
                'name': f'Session {session_id}',
                'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'messages': [],
                'settings': {
                    'empathy': 'cognitive',
                    'tone': 'formal',
                    'gender': 'neutral',
                    'age': 'adult'
                },
                'pre_survey': None,
                'post_survey': None,
                'status': 'pre_survey'
            }
            st.session_state.current_session_id = session_id
            st.session_state.messages = []
            st.session_state.session_status = 'pre_survey'
            st.rerun()
        
        st.markdown("---")
        
        # Display sessions
        for sid, session in st.session_state.sessions.items():
            if st.button(f"{session['name']} ({len(session['messages'])} messages)", key=f"session_{sid}"):
                st.session_state.current_session_id = sid
                st.session_state.messages = session['messages']
                st.session_state.session_status = session['status']
                st.rerun()
        
        st.markdown("---")
        
        if st.button("Logout"):
            st.session_state.authenticated = False
            st.rerun()
    
    # Main content
    if not st.session_state.current_session_id:
        st.info("Create a new session to begin counseling")
        return
    
    session = st.session_state.sessions[st.session_state.current_session_id]
    
    # Settings
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        empathy = st.selectbox("Empathy Model", ["cognitive", "emotional"], 
                               index=0 if session['settings']['empathy'] == 'cognitive' else 1)
        session['settings']['empathy'] = empathy
    
    with col2:
        tone = st.selectbox("Tone", ["formal", "casual", "questionnaire"],
                           index=["formal", "casual", "questionnaire"].index(session['settings']['tone']))
        session['settings']['tone'] = tone
    
    with col3:
        gender = st.selectbox("Gender", ["neutral", "male", "female", "non-binary"],
                             index=["neutral", "male", "female", "non-binary"].index(session['settings']['gender']))
        session['settings']['gender'] = gender
    
    with col4:
        age = st.selectbox("Age Group", ["adolescent", "young-adult", "adult", "senior"],
                          index=["adolescent", "young-adult", "adult", "senior"].index(session['settings']['age']))
        session['settings']['age'] = age
    
    st.markdown("---")
    
    # Action buttons
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("End Session"):
            if session['status'] == 'active':
                st.session_state.session_status = 'post_survey'
                st.rerun()
    
    with col2:
        if st.button("Export Report"):
            st.info("HTML report generation coming soon")
    
    with col3:
        if st.button("Export CSV"):
            st.info("CSV export coming soon")
    
    with col4:
        if st.button("Export All Data"):
            st.info("All data export coming soon")
    
    st.markdown("---")
    
    # Show appropriate content based on status
    if st.session_state.session_status == 'pre_survey':
        pre_survey_form()
    elif st.session_state.session_status == 'post_survey':
        post_survey_form()
    elif st.session_state.session_status == 'active':
        # Chat interface
        st.subheader(f"Session: {session['name']}")
        
        # Display messages
        for msg in session['messages']:
            if msg['role'] == 'user':
                st.markdown(f'<div class="user-message"><b>You:</b><br>{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="bot-message"><b>Psychiatrist:</b><br>{msg["content"]}</div>', unsafe_allow_html=True)
        
        # Message input
        with st.form("message_form", clear_on_submit=True):
            user_input = st.text_area("Your message", key="user_input", height=100)
            submitted = st.form_submit_button("Send")
            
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
                with st.spinner("Thinking..."):
                    response = chat_with_ai(
                        user_input,
                        session['settings']['empathy'],
                        session['settings']['tone'],
                        session['settings']['gender'],
                        session['settings']['age'],
                        session['messages']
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
        st.success("Session completed!")
        st.write("You can now export the session data using the buttons above.")

# Main entry point
if not st.session_state.authenticated:
    login_page()
else:
    main_app()
