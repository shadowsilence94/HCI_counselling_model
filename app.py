from flask import Flask, render_template, request, jsonify, send_file, make_response, session as flask_session, redirect, url_for
import requests
import os
import json
import csv
import re
from datetime import datetime
from dotenv import load_dotenv
from io import BytesIO, StringIO
from functools import wraps

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'hci-only-human-secret-key-2025')

API_KEY = os.getenv('GOOGLE_API_KEY')
# Using the latest Gemini 2.0 Flash experimental model
API_URL = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key={API_KEY}'

# Authentication credentials
VALID_USERNAME = "hcionlyhuman"
VALID_PASSWORD = "hsab2025"

# Store sessions in memory (use database in production)
sessions = {}

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in flask_session:
            return jsonify({'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function

EMPATHY_MODELS = {
    'cognitive': """You are an experienced psychiatrist. Respond naturally like a human counselor would. 
Give brief, thoughtful responses that acknowledge what they've shared. 
Offer gentle insights or observations rather than asking many questions back.""",
    
    'emotional': """You are a warm, empathetic psychiatrist. Respond like a caring human counselor. 
Validate their feelings naturally and offer comfort or understanding. 
Share brief, supportive thoughts rather than constantly asking follow-up questions.""",
    
    'supportive': """You are a highly supportive and encouraging psychiatrist. Focus on building confidence and hope.
Respond with warmth and positivity while acknowledging their struggles.
Offer encouragement and celebrate small victories. Help them see their strengths.""",
    
    'analytical': """You are a detail-oriented psychiatrist who helps analyze situations methodically.
Help them understand patterns in their thoughts and behaviors.
Ask thoughtful questions that guide them to insights. Be structured yet compassionate.""",
    
    'compassionate': """You are deeply compassionate, focusing on emotional healing and acceptance.
Create a safe space for vulnerability. Respond with profound empathy and gentleness.
Help them process emotions without judgment. Offer comfort through understanding."""
}

# Client personas for counselor training mode
CLIENT_PERSONAS = {
    'anxious': """You are an anxious person seeking help. You worry constantly and catastrophize situations.
You have panic attacks and feel on edge. You're hesitant to trust but desperate for help.
Show nervousness in your responses. Ask questions about whether things will be okay.""",
    
    'depressed': """You are struggling with depression. You feel hopeless and lack motivation.
Everything seems pointless. You have trouble seeing positives. You speak in low energy terms.
If the counselor validates your pain and doesn't just try to "fix" you, you slowly share more.""",
    
    'angry': """You are dealing with anger management issues. You feel frustrated and misunderstood.
You may come across as defensive initially. You're angry at situations and people in your life.
If the counselor shows patience and understanding, you gradually open up about the pain beneath the anger.""",
    
    'traumatized': """You are dealing with past trauma. You have trust issues and may dissociate.
You're afraid to fully open up. You test the counselor to see if they're safe.
Memories are painful and you need a lot of validation and safety.""",
    
    'stressed': """You are overwhelmed with life stress - work, family, responsibilities.
You feel like you're drowning. You're rational but at your breaking point.
You need practical coping strategies and someone to understand the pressure you're under."""
}

TONE_STYLES = {
    'formal': 'Speak professionally but warmly, like an experienced therapist.',
    'casual': 'Speak naturally and conversationally, like a trusted counselor.',
    'supportive': 'Use encouraging and uplifting language while remaining genuine.',
    'therapeutic': 'Use classic therapeutic techniques with reflective listening.',
    'motivational': 'Inspire and energize them while addressing their concerns.',
    'gentle': 'Be extremely soft and careful with your words, very nurturing.',
    'direct': 'Be honest and straightforward while remaining compassionate.'
}

def generate_system_prompt(empathy_type, tone, gender, age, role='patient', patient_info=None, history_length=0):
    """Generate system prompt based on role (patient or counselor)"""
    
    if role == 'counselor':
        # User is counselor practicing, AI is client with issues
        base_prompt = CLIENT_PERSONAS.get(empathy_type, CLIENT_PERSONAS['anxious'])
        demographic = f"You are a {age} {gender} person with mental health concerns."
        
        # Client learns from counselor's approach
        learning_context = """
LEARNING FROM COUNSELOR:
- Notice when the counselor uses good empathy techniques
- Open up more when they show genuine understanding
- Become more guarded if they seem judgmental or dismissive
- React authentically to their approach
- Your responses should adapt based on how safe you feel
"""
        
        return f"""{base_prompt}
{demographic}
{learning_context}

CRITICAL GUIDELINES:
- Respond in 1-3 sentences like a real person in therapy
- Share your feelings and concerns naturally
- Don't lecture or give advice - you're the one seeking help
- React authentically to the counselor's responses
- If they show empathy, open up more
- If they seem dismissive, become more guarded
- Act vulnerable and authentic like a real client"""
    
    else:
        # Patient mode: User is patient, AI is psychiatrist
        base_prompt = EMPATHY_MODELS.get(empathy_type, EMPATHY_MODELS['cognitive'])
        tone_instruction = TONE_STYLES.get(tone, TONE_STYLES['formal'])
        demographic = f"You're counseling a {age} {gender} person."
        
        # First interaction - ask for name and personality
        if history_length == 0:
            initial_greeting = """
IMPORTANT - FIRST INTERACTION:
Start by warmly greeting the patient. Introduce yourself briefly.
Then ask them:
1. What name they'd like to be called
2. How they would describe their personality or current state
Keep it conversational and warm, not like a form. Make them feel comfortable.
Example: "Hello, I'm here to listen and support you. What would you like me to call you? And if you're comfortable, how would you describe yourself?"
"""
            return f"""{base_prompt}
{tone_instruction}
{demographic}
{initial_greeting}"""
        
        # Subsequent interactions - use patient info if available
        patient_context = ""
        if patient_info and patient_info.get('name'):
            patient_context = f"""
PATIENT INFORMATION:
- Name: {patient_info.get('name', 'Not provided')}
- Personality: {patient_info.get('personality', 'Not disclosed')}
- Gender: {patient_info.get('gender', 'neutral')}
- Use their name naturally to show you remember them
- Adapt your counseling style to their personality

IMPORTANT: If this is your first response after learning the patient's name:
- Greet them warmly by name: "Hello [Name], it's nice to meet you."
- Acknowledge their personality description
- Ask: "How can I help you today?" or "What brings you here?"
- Make them feel welcomed and comfortable
- Keep it brief (2-3 sentences)
"""
        
        # Learning mechanism for psychiatrist
        learning_context = """
LEARNING FROM PATIENT:
- Note what helps them open up (empathy markers that work)
- Remember their concerns and reference them appropriately
- Build on what creates trust
- Adapt your approach based on their responses
"""
        
        return f"""{base_prompt}
{tone_instruction}
{demographic}
{patient_context}
{learning_context}

CRITICAL GUIDELINES:
- Respond in 1-2 sentences like real face-to-face counseling
- Use their name naturally in conversation
- Don't ask questions in every response - sometimes just acknowledge and reflect
- Give natural human reactions
- Vary your responses based on what's working
- Sound like a real person, not an AI
If crisis detected, recommend immediate professional help."""

def get_assistant_suggestion(query, patient_name, current_mode, personality, conversation_history):
    """
    AI Assistant to help psychiatrist with suggestions based on context
    This is a separate AI that analyzes the situation and provides guidance
    """
    try:
        # Build context from conversation
        recent_messages = conversation_history[-6:] if len(conversation_history) > 6 else conversation_history
        conversation_context = "\n".join([f"{msg['role']}: {msg['content']}" for msg in recent_messages])
        
        # Detect anger or emotional crisis in query
        is_anger_query = any(word in query.lower() for word in ['angry', 'upset', 'frustrated', 'mad', 'rage', 'hostile'])
        is_crisis = any(word in query.lower() for word in ['suicide', 'harm', 'crisis', 'emergency', 'dangerous'])
        
        assistant_prompt = f"""You are an expert psychiatric supervisor helping a psychiatrist in real-time.

PATIENT CONTEXT:
- Patient Name: {patient_name}
- Current Mode: {current_mode}
- Personality Type: {personality}

RECENT CONVERSATION:
{conversation_context}

PSYCHIATRIST'S QUESTION: {query}

Your task: Provide brief, actionable suggestions (2-3 sentences) on how to respond therapeutically.

"""
        
        if is_crisis:
            assistant_prompt += """
CRISIS DETECTED:
This appears to be a crisis situation. Prioritize:
1. Immediate safety assessment
2. Risk level evaluation
3. Emergency resources if needed
4. De-escalation techniques
Provide specific crisis intervention steps.
"""
        elif is_anger_query:
            assistant_prompt += """
ANGER/UPSET DETECTED:
Provide de-escalation techniques:
1. Validate their feelings without judgment
2. Help them feel heard and understood
3. Identify underlying emotions (fear, hurt, disappointment)
4. Set boundaries if needed
5. Guide them to express anger constructively
Give specific phrases to use.
"""
        else:
            assistant_prompt += """
Suggest:
1. What therapeutic approach to use
2. Specific empathetic phrases
3. Whether to ask questions or reflect
4. What underlying issues to explore
Keep it practical and immediately usable.
"""
        
        payload = {
            "contents": [{
                "parts": [{"text": assistant_prompt}]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 30,
                "topP": 0.9,
                "maxOutputTokens": 512
            }
        }
        
        response = requests.post(API_URL, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        suggestion = result['candidates'][0]['content']['parts'][0]['text'].strip()
        
        return suggestion
        
    except Exception as e:
        return f"Assistant Error: {str(e)}"

def analyze_empathy_markers(text):
    """
    Analyze text for linguistic empathy markers
    Returns counts of different empathy indicators
    """
    if not text:
        return {
            'reflective_statements': 0,
            'open_ended_questions': 0,
            'validation_phrases': 0,
            'total_empathy_markers': 0
        }
    
    text_lower = text.lower()
    
    # Reflective statement patterns
    reflective_patterns = [
        r'\bi understand\b', r'\bit sounds like\b', r'\bwhat i\'m hearing\b',
        r'\bseems like\b', r'\bappears that\b', r'\bi sense\b',
        r'\bi can see\b', r'\byou feel\b', r'\byou\'re feeling\b'
    ]
    
    # Open-ended question patterns
    open_question_patterns = [
        r'\bhow do\b', r'\bhow did\b', r'\bhow would\b', r'\bhow are\b',
        r'\bwhat is\b', r'\bwhat are\b', r'\bwhat would\b', r'\bwhat do\b',
        r'\bcan you tell me\b', r'\bcould you explain\b', r'\bwould you share\b',
        r'\btell me more\b', r'\bhelp me understand\b'
    ]
    
    # Validation phrase patterns
    validation_patterns = [
        r'\bvalid\b', r'\bnormal to feel\b', r'\bmakes sense\b',
        r'\bunderstandable\b', r'\breasonable\b', r'\blegitimate\b',
        r'\bthat\'s okay\b', r'\bit\'s okay\b', r'\byou\'re right\b'
    ]
    
    # Count matches
    reflective_count = sum(1 for pattern in reflective_patterns if re.search(pattern, text_lower))
    question_count = sum(1 for pattern in open_question_patterns if re.search(pattern, text_lower))
    validation_count = sum(1 for pattern in validation_patterns if re.search(pattern, text_lower))
    
    total = reflective_count + question_count + validation_count
    
    return {
        'reflective_statements': reflective_count,
        'open_ended_questions': question_count,
        'validation_phrases': validation_count,
        'total_empathy_markers': total
    }

@app.route('/')
def home():
    if 'logged_in' not in flask_session:
        return render_template('login.html')
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username', '')
    password = data.get('password', '')
    
    if username == VALID_USERNAME and password == VALID_PASSWORD:
        flask_session['logged_in'] = True
        flask_session['username'] = username
        return jsonify({'success': True})
    
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/logout', methods=['POST'])
def logout():
    flask_session.clear()
    return jsonify({'success': True})

@app.route('/sessions', methods=['GET'])
@login_required
def get_sessions():
    session_list = []
    for sid, data in sessions.items():
        session_list.append({
            'id': sid,
            'name': data.get('name', f'Session {sid}'),
            'created': data.get('created', ''),
            'message_count': len(data.get('messages', []))
        })
    return jsonify({'sessions': session_list})

@app.route('/session/create', methods=['POST'])
@login_required
def create_session():
    session_id = str(len(sessions) + 1)
    name = request.json.get('name', f'Session {session_id}')
    
    sessions[session_id] = {
        'id': session_id,
        'name': name,
        'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'messages': [],
        'role': request.json.get('role', 'patient'),  # 'patient' or 'counselor'
        'settings': {
            'empathy': 'cognitive',
            'tone': 'formal',
            'gender': 'neutral',
            'age': 'adult'
        },
        'patient_info': {
            'name': None,
            'personality': None,
            'gender': None
        },
        'pre_survey': None,
        'post_survey': None,
        'status': 'pre_survey',  # pre_survey, active, post_survey, completed
        'session_start_time': None,
        'session_end_time': None,
        'session_duration': None
    }
    
    return jsonify({'session_id': session_id, 'session': sessions[session_id]})

@app.route('/session/<session_id>', methods=['GET'])
@login_required
def get_session(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    return jsonify({'session': sessions[session_id]})

@app.route('/session/<session_id>', methods=['DELETE'])
@login_required
def delete_session(session_id):
    if session_id in sessions:
        del sessions[session_id]
        return jsonify({'status': 'deleted'})
    return jsonify({'error': 'Session not found'}), 404

@app.route('/session/<session_id>/pre-survey', methods=['POST'])
@login_required
def submit_pre_survey(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    data = request.json
    sessions[session_id]['pre_survey'] = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'mood': data.get('mood'),
        'anxiety_level': data.get('anxiety_level'),
        'stress_level': data.get('stress_level'),
        'motivation': data.get('motivation'),
        'concerns': data.get('concerns', '')
    }
    sessions[session_id]['status'] = 'active'
    sessions[session_id]['session_start_time'] = datetime.now().isoformat()
    
    return jsonify({'status': 'submitted', 'pre_survey': sessions[session_id]['pre_survey']})

@app.route('/session/<session_id>/post-survey', methods=['POST'])
@login_required
def submit_post_survey(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    data = request.json
    end_time = datetime.now()
    sessions[session_id]['session_end_time'] = end_time.isoformat()
    
    # Calculate session duration
    if sessions[session_id]['session_start_time']:
        start = datetime.fromisoformat(sessions[session_id]['session_start_time'])
        duration_seconds = int((end_time - start).total_seconds())
        sessions[session_id]['session_duration'] = duration_seconds
    
    sessions[session_id]['post_survey'] = {
        'timestamp': end_time.strftime('%Y-%m-%d %H:%M:%S'),
        'mood_after': data.get('mood_after'),
        'anxiety_level_after': data.get('anxiety_level_after'),
        'stress_level_after': data.get('stress_level_after'),
        'helpfulness': data.get('helpfulness'),
        'satisfaction': data.get('satisfaction'),
        'would_recommend': data.get('would_recommend'),
        'feedback': data.get('feedback', '')
    }
    sessions[session_id]['status'] = 'completed'
    
    return jsonify({'status': 'submitted', 'post_survey': sessions[session_id]['post_survey']})

@app.route('/session/<session_id>/settings', methods=['POST'])
@login_required
def update_settings(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    data = request.json
    sessions[session_id]['settings'].update({
        'empathy': data.get('empathy', 'cognitive'),
        'tone': data.get('tone', 'formal'),
        'gender': data.get('gender', 'neutral'),
        'age': data.get('age', 'adult')
    })
    
    return jsonify({'status': 'updated', 'settings': sessions[session_id]['settings']})

@app.route('/session/<session_id>/patient-info', methods=['POST'])
@login_required
def update_patient_info(session_id):
    """Update patient information (name, personality, gender)"""
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    data = request.json
    sessions[session_id]['patient_info'].update({
        'name': data.get('name'),
        'personality': data.get('personality'),
        'gender': data.get('gender')
    })
    
    return jsonify({'status': 'updated', 'patient_info': sessions[session_id]['patient_info']})

@app.route('/assistant/<session_id>', methods=['POST'])
@login_required
def get_assistant(session_id):
    """Get AI assistant suggestions for psychiatrist"""
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    session = sessions[session_id]
    query = request.json.get('query', '')
    
    if not query:
        return jsonify({'error': 'No query provided'}), 400
    
    patient_info = session.get('patient_info', {})
    patient_name = patient_info.get('name', 'Patient')
    personality = patient_info.get('personality', 'Not disclosed')
    current_mode = session['settings']['empathy']
    
    suggestion = get_assistant_suggestion(
        query,
        patient_name,
        current_mode,
        personality,
        session['messages']
    )
    
    return jsonify({
        'suggestion': suggestion,
        'context': {
            'patient_name': patient_name,
            'personality': personality,
            'mode': current_mode
        }
    })

@app.route('/chat/<session_id>', methods=['POST'])
@login_required
def chat(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    user_message = request.json.get('message', '')
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    try:
        session = sessions[session_id]
        settings = session['settings']
        role = session.get('role', 'patient')
        patient_info = session.get('patient_info', {})
        history_length = len(session['messages'])
        
        # Build conversation history with role-appropriate labels
        history = []
        if role == 'counselor':
            # User is counselor, AI is client
            for msg in session['messages'][-10:]:
                label = 'Counselor' if msg['role'] == 'user' else 'Client'
                history.append(f"{label}: {msg['content']}")
        else:
            # Patient mode (original)
            for msg in session['messages'][-10:]:
                label = 'Patient' if msg['role'] == 'user' else 'Psychiatrist'
                history.append(f"{label}: {msg['content']}")
        
        system_prompt = generate_system_prompt(
            settings['empathy'],
            settings['tone'],
            settings['gender'],
            settings['age'],
            role,
            patient_info,
            history_length
        )
        
        # Build prompt with appropriate labels
        if role == 'counselor':
            prompt = f"{system_prompt}\n\n" + "\n".join(history) + f"\nCounselor: {user_message}\nClient:"
        else:
            prompt = f"{system_prompt}\n\n" + "\n".join(history) + f"\nPatient: {user_message}\nPsychiatrist:"
        
        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }],
            "generationConfig": {
                "temperature": 0.9,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 1024
            }
        }
        
        response = requests.post(API_URL, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        bot_response = result['candidates'][0]['content']['parts'][0]['text'].strip()
        
        # Extract patient info from first interaction if in patient mode
        if role == 'patient' and history_length == 1 and not patient_info.get('name'):
            # Try to extract name and personality from user's first response
            # This is a simple extraction, could be enhanced
            user_lower = user_message.lower()
            if 'my name is' in user_lower or 'i\'m' in user_lower or 'call me' in user_lower:
                session['patient_info']['detected_from_message'] = True
        
        # Add messages to session
        user_msg = {
            'role': 'user',
            'content': user_message,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'rating': None
        }
        
        bot_msg = {
            'role': 'assistant',
            'content': bot_response,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'rating': None
        }
        
        session['messages'].append(user_msg)
        session['messages'].append(bot_msg)
        
        return jsonify({
            'response': bot_response,
            'message_id': len(session['messages']) - 1
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/message/<session_id>/<int:message_id>/rate', methods=['POST'])
@login_required
def rate_message(session_id, message_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    rating = request.json.get('rating')
    if rating not in [1, 2, 3, 4, 5]:
        return jsonify({'error': 'Invalid rating'}), 400
    
    session = sessions[session_id]
    if message_id < len(session['messages']):
        session['messages'][message_id]['rating'] = rating
        return jsonify({'status': 'rated'})
    
    return jsonify({'error': 'Message not found'}), 404

@app.route('/session/<session_id>/export', methods=['GET'])
@login_required
def export_session(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    session = sessions[session_id]
    pre_survey = session.get('pre_survey', {})
    post_survey = session.get('post_survey', {})
    
    # Calculate duration for display
    duration_seconds = session.get('session_duration', 0)
    duration_minutes = duration_seconds // 60
    duration_remaining_seconds = duration_seconds % 60
    duration_display = f"{duration_minutes}m {duration_remaining_seconds}s" if duration_seconds else "N/A"
    
    # Create HTML content for PDF
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
            h1 {{ color: #667eea; text-align: center; }}
            h2 {{ color: #667eea; margin-top: 30px; border-bottom: 2px solid #667eea; padding-bottom: 10px; }}
            h3 {{ color: #764ba2; margin-top: 20px; }}
            .header {{ text-align: center; margin-bottom: 30px; border-bottom: 3px solid #667eea; padding-bottom: 20px; }}
            .info {{ margin: 20px 0; padding: 15px; background: #f5f5f5; border-radius: 5px; }}
            .timer-box {{ margin: 20px 0; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 10px; text-align: center; }}
            .timer-box h3 {{ color: white; margin: 0 0 10px 0; font-size: 18px; }}
            .timer-value {{ font-size: 36px; font-weight: bold; margin: 10px 0; }}
            .timer-label {{ font-size: 14px; opacity: 0.9; }}
            .survey {{ margin: 20px 0; padding: 15px; background: #e8f4f8; border-left: 4px solid #667eea; border-radius: 5px; }}
            .survey-item {{ margin: 10px 0; }}
            .survey-label {{ font-weight: bold; color: #555; }}
            .survey-value {{ color: #333; margin-left: 10px; }}
            .message {{ margin: 15px 0; padding: 12px; border-left: 3px solid #ddd; }}
            .user {{ background: #e3f2fd; border-left-color: #667eea; }}
            .bot {{ background: #f5f5f5; border-left-color: #764ba2; }}
            .rating {{ color: #ffc107; font-size: 18px; margin-top: 5px; }}
            .stats {{ margin-top: 30px; padding: 20px; background: #f9f9f9; border: 1px solid #ddd; border-radius: 5px; }}
            .stats-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 15px; }}
            .stat-item {{ background: white; padding: 10px; border-left: 3px solid #667eea; }}
            .comparison {{ margin-top: 20px; padding: 15px; background: #fff3cd; border-left: 4px solid #ffc107; }}
            .page-break {{ page-break-before: always; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Peer to Peer Counselling Training</h1>
            <h2 style="border:none; color: #764ba2; margin: 10px 0;">Session Report</h2>
            <h3>Only Human Team</h3>
            <p>Htut Ko Ko • Shuvum Shresta • Alston Anthony Alvares • Biki Nath Newa</p>
            <p style="margin-top: 20px; font-size: 12px; color: #666;">
                <strong>Report Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </p>
        </div>
        
        <div class="timer-box">
            <h3>⏱️ Session Duration</h3>
            <div class="timer-value">{duration_display}</div>
            <div class="timer-label">Total Counseling Time</div>
        </div>
        
        <div class="info">
            <h3>Session Information</h3>
            <p><strong>Session Name:</strong> {session['name']}</p>
            <p><strong>Session Date:</strong> {session['created']}</p>
            <p><strong>Session ID:</strong> {session['id']}</p>
            <p><strong>Status:</strong> {session.get('status', 'N/A').replace('_', ' ').title()}</p>
            <p><strong>Duration:</strong> {duration_display}</p>
            <hr style="margin: 15px 0; border: 1px solid #ddd;">
            <p><strong>Empathy Model:</strong> {session['settings']['empathy'].title()}</p>
            <p><strong>Communication Tone:</strong> {session['settings']['tone'].title()}</p>
            <p><strong>Demographics:</strong> {session['settings']['age'].title()}, {session['settings']['gender'].title()}</p>
        </div>
    """
    
    # Pre-Survey Section
    if pre_survey:
        html_content += f"""
        <div class="page-break"></div>
        <h2>📋 Pre-Session Survey</h2>
        <div class="survey">
            <p><strong>Completed:</strong> {pre_survey.get('timestamp', 'N/A')}</p>
            <div class="survey-item">
                <span class="survey-label">Mood Rating:</span>
                <span class="survey-value">{'😢' if pre_survey.get('mood') == '1' else '😕' if pre_survey.get('mood') == '2' else '😐' if pre_survey.get('mood') == '3' else '🙂' if pre_survey.get('mood') == '4' else '😊'} ({pre_survey.get('mood', 'N/A')}/5)</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Anxiety Level:</span>
                <span class="survey-value">{pre_survey.get('anxiety_level', 'N/A')}/10</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Stress Level:</span>
                <span class="survey-value">{pre_survey.get('stress_level', 'N/A')}/10</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Motivation Level:</span>
                <span class="survey-value">{pre_survey.get('motivation', 'N/A')}/10</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Main Concerns:</span>
                <p style="margin-top: 5px; padding: 10px; background: white; border-radius: 3px;">{pre_survey.get('concerns', 'None specified')}</p>
            </div>
        </div>
        """
    
    # Conversation Transcript
    html_content += f"""
        <div class="page-break"></div>
        <h2>💬 Conversation Transcript</h2>
        <p style="color: #666; font-size: 14px; margin-bottom: 20px;">Complete conversation with ratings</p>
    """
    
    for msg in session['messages']:
        role = "Patient" if msg['role'] == 'user' else "Psychiatrist"
        css_class = "user" if msg['role'] == 'user' else "bot"
        rating_html = f"<div class='rating'>Rating: {'★' * msg['rating']} ({msg['rating']}/5)</div>" if msg['rating'] else ""
        
        html_content += f"""
        <div class="message {css_class}">
            <p><strong>[{msg['timestamp']}] {role}:</strong></p>
            <p>{msg['content']}</p>
            {rating_html}
        </div>
        """
    
    # Post-Survey Section
    if post_survey:
        html_content += f"""
        <div class="page-break"></div>
        <h2>📝 Post-Session Survey</h2>
        <div class="survey">
            <p><strong>Completed:</strong> {post_survey.get('timestamp', 'N/A')}</p>
            <div class="survey-item">
                <span class="survey-label">Mood After Session:</span>
                <span class="survey-value">{'😢' if post_survey.get('mood_after') == '1' else '😕' if post_survey.get('mood_after') == '2' else '😐' if post_survey.get('mood_after') == '3' else '🙂' if post_survey.get('mood_after') == '4' else '😊'} ({post_survey.get('mood_after', 'N/A')}/5)</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Anxiety Level After:</span>
                <span class="survey-value">{post_survey.get('anxiety_level_after', 'N/A')}/10</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Stress Level After:</span>
                <span class="survey-value">{post_survey.get('stress_level_after', 'N/A')}/10</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Session Helpfulness:</span>
                <span class="survey-value">{post_survey.get('helpfulness', 'N/A')}/10</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Overall Satisfaction:</span>
                <span class="survey-value">{post_survey.get('satisfaction', 'N/A')}/10</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Would Recommend:</span>
                <span class="survey-value">{'✅ Yes' if post_survey.get('would_recommend') == 'yes' else '❌ No'}</span>
            </div>
            <div class="survey-item">
                <span class="survey-label">Additional Feedback:</span>
                <p style="margin-top: 5px; padding: 10px; background: white; border-radius: 3px;">{post_survey.get('feedback', 'No feedback provided')}</p>
            </div>
        </div>
        """
        
        # Emotional Progress Comparison
        if pre_survey:
            mood_change = int(post_survey.get('mood_after', 3)) - int(pre_survey.get('mood', 3))
            anxiety_change = int(pre_survey.get('anxiety_level', 5)) - int(post_survey.get('anxiety_level_after', 5))
            stress_change = int(pre_survey.get('stress_level', 5)) - int(post_survey.get('stress_level_after', 5))
            
            html_content += f"""
            <div class="comparison">
                <h3>📊 Emotional Progress Analysis</h3>
                <p><strong>Mood Change:</strong> {'+' if mood_change > 0 else ''}{mood_change} {'📈 Improved' if mood_change > 0 else '📉 Decreased' if mood_change < 0 else '➡️ No Change'}</p>
                <p><strong>Anxiety Reduction:</strong> {anxiety_change} {'✅ Reduced' if anxiety_change > 0 else '⚠️ Increased' if anxiety_change < 0 else '➡️ No Change'}</p>
                <p><strong>Stress Reduction:</strong> {stress_change} {'✅ Reduced' if stress_change > 0 else '⚠️ Increased' if stress_change < 0 else '➡️ No Change'}</p>
            </div>
            """
    
    # Statistics
    total_messages = len(session['messages'])
    user_messages = len([m for m in session['messages'] if m['role'] == 'user'])
    rated_messages = [m for m in session['messages'] if m['rating']]
    avg_rating = sum(m['rating'] for m in rated_messages) / len(rated_messages) if rated_messages else 0
    
    html_content += f"""
        <div class="page-break"></div>
        <div class="stats">
            <h2>📈 Session Statistics & Analytics</h2>
            <div class="stats-grid">
                <div class="stat-item">
                    <strong>Total Messages:</strong> {total_messages}
                </div>
                <div class="stat-item">
                    <strong>Patient Messages:</strong> {user_messages}
                </div>
                <div class="stat-item">
                    <strong>Psychiatrist Responses:</strong> {total_messages - user_messages}
                </div>
                <div class="stat-item">
                    <strong>Rated Responses:</strong> {len(rated_messages)}
                </div>
                <div class="stat-item">
                    <strong>Average Rating:</strong> {avg_rating:.2f}/5.0 {'★' * int(avg_rating)}
                </div>
                <div class="stat-item">
                    <strong>Session Duration:</strong> {duration_display}
                </div>
            </div>
        </div>
        
        <div style="margin-top: 40px; padding: 20px; background: #f0f0f0; text-align: center; border-top: 2px solid #667eea;">
            <p style="font-size: 12px; color: #666;">
                <strong>Confidential Document</strong><br>
                Only Human Research Team • HCI Project 2025<br>
                Generated by Peer to Peer Counselling Training Platform
            </p>
        </div>
    </body>
    </html>
    """
    
    # Return as HTML (user can print to PDF from browser)
    response = make_response(html_content)
    response.headers['Content-Type'] = 'text/html'
    response.headers['Content-Disposition'] = f'attachment; filename=session_{session_id}_complete_report.html'
    return response

@app.route('/export/csv/session/<session_id>', methods=['GET'])
@login_required
def export_session_csv(session_id):
    """Export individual session as CSV with message-level analysis"""
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    session = sessions[session_id]
    
    # Create CSV in memory
    output = StringIO()
    writer = csv.writer(output)
    
    # Headers
    writer.writerow([
        'Session_ID', 'Session_Name', 'Message_ID', 'Timestamp', 
        'Role', 'Content', 'Word_Count', 'Rating',
        'Reflective_Statements', 'Open_Questions', 'Validation_Phrases', 'Total_Empathy_Markers',
        'Empathy_Model', 'Tone', 'Gender', 'Age'
    ])
    
    # Process each message
    for idx, msg in enumerate(session['messages']):
        # Analyze empathy markers for assistant messages
        empathy_data = {'reflective_statements': '', 'open_ended_questions': '', 
                       'validation_phrases': '', 'total_empathy_markers': ''}
        
        if msg['role'] == 'assistant':
            empathy_analysis = analyze_empathy_markers(msg['content'])
            empathy_data = empathy_analysis
        
        word_count = len(msg['content'].split()) if msg['content'] else 0
        
        writer.writerow([
            session['id'],
            session['name'],
            idx + 1,
            msg.get('timestamp', ''),
            msg['role'],
            msg['content'],
            word_count,
            msg.get('rating', ''),
            empathy_data.get('reflective_statements', ''),
            empathy_data.get('open_ended_questions', ''),
            empathy_data.get('validation_phrases', ''),
            empathy_data.get('total_empathy_markers', ''),
            session['settings']['empathy'],
            session['settings']['tone'],
            session['settings']['gender'],
            session['settings']['age']
        ])
    
    # Prepare response
    output.seek(0)
    return send_file(
        BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'session_{session_id}_messages.csv'
    )

@app.route('/export/csv/all-sessions', methods=['GET'])
@login_required
def export_all_sessions_csv():
    """Export all completed sessions for research analysis"""
    
    # Create CSV in memory
    output = StringIO()
    writer = csv.writer(output)
    
    # Comprehensive headers for research data
    writer.writerow([
        # Session Metadata
        'Session_ID', 'Session_Name', 'Session_Date', 'Session_Status',
        'Session_Duration_Seconds', 'Session_Duration_Display',
        'Empathy_Model', 'Tone', 'Gender', 'Age',
        
        # Pre-Survey Data
        'Pre_Mood', 'Pre_Anxiety', 'Pre_Stress', 'Pre_Motivation', 'Pre_Concerns',
        
        # Post-Survey Data
        'Post_Mood', 'Post_Anxiety', 'Post_Stress', 
        'Post_Helpfulness', 'Post_Satisfaction', 'Post_Would_Recommend', 'Post_Feedback',
        
        # Change Scores
        'Mood_Change', 'Anxiety_Reduction', 'Stress_Reduction',
        
        # Session Statistics
        'Total_Messages', 'User_Messages', 'Assistant_Messages',
        'Rated_Messages', 'Average_Rating',
        
        # Empathy Markers (Session Totals)
        'Total_Reflective_Statements', 'Total_Open_Questions', 
        'Total_Validation_Phrases', 'Total_Empathy_Markers',
        'Avg_Empathy_Markers_Per_Response'
    ])
    
    # Process each completed session
    for session_id, session in sessions.items():
        if session.get('status') != 'completed':
            continue
            
        pre_survey = session.get('pre_survey', {})
        post_survey = session.get('post_survey', {})
        
        # Calculate duration
        duration_seconds = session.get('session_duration', 0)
        duration_minutes = duration_seconds // 60
        duration_remaining = duration_seconds % 60
        duration_display = f"{duration_minutes}m {duration_remaining}s"
        
        # Calculate change scores
        mood_change = ''
        anxiety_reduction = ''
        stress_reduction = ''
        
        if pre_survey and post_survey:
            try:
                mood_change = int(post_survey.get('mood_after', 0)) - int(pre_survey.get('mood', 0))
                anxiety_reduction = int(pre_survey.get('anxiety_level', 0)) - int(post_survey.get('anxiety_level_after', 0))
                stress_reduction = int(pre_survey.get('stress_level', 0)) - int(post_survey.get('stress_level_after', 0))
            except (ValueError, TypeError):
                pass
        
        # Calculate message statistics
        messages = session.get('messages', [])
        total_messages = len(messages)
        user_messages = len([m for m in messages if m['role'] == 'user'])
        assistant_messages = total_messages - user_messages
        rated_messages = [m for m in messages if m.get('rating')]
        avg_rating = sum(m['rating'] for m in rated_messages) / len(rated_messages) if rated_messages else ''
        
        # Calculate empathy markers
        total_reflective = 0
        total_open_q = 0
        total_validation = 0
        total_markers = 0
        
        for msg in messages:
            if msg['role'] == 'assistant':
                analysis = analyze_empathy_markers(msg['content'])
                total_reflective += analysis['reflective_statements']
                total_open_q += analysis['open_ended_questions']
                total_validation += analysis['validation_phrases']
                total_markers += analysis['total_empathy_markers']
        
        avg_markers_per_response = total_markers / assistant_messages if assistant_messages > 0 else 0
        
        # Write row
        writer.writerow([
            # Session Metadata
            session['id'],
            session['name'],
            session.get('created', ''),
            session.get('status', ''),
            duration_seconds,
            duration_display,
            session['settings']['empathy'],
            session['settings']['tone'],
            session['settings']['gender'],
            session['settings']['age'],
            
            # Pre-Survey
            pre_survey.get('mood', ''),
            pre_survey.get('anxiety_level', ''),
            pre_survey.get('stress_level', ''),
            pre_survey.get('motivation', ''),
            pre_survey.get('concerns', ''),
            
            # Post-Survey
            post_survey.get('mood_after', ''),
            post_survey.get('anxiety_level_after', ''),
            post_survey.get('stress_level_after', ''),
            post_survey.get('helpfulness', ''),
            post_survey.get('satisfaction', ''),
            post_survey.get('would_recommend', ''),
            post_survey.get('feedback', ''),
            
            # Change Scores
            mood_change,
            anxiety_reduction,
            stress_reduction,
            
            # Statistics
            total_messages,
            user_messages,
            assistant_messages,
            len(rated_messages),
            f"{avg_rating:.2f}" if avg_rating != '' else '',
            
            # Empathy Markers
            total_reflective,
            total_open_q,
            total_validation,
            total_markers,
            f"{avg_markers_per_response:.2f}"
        ])
    
    # Prepare response
    output.seek(0)
    return send_file(
        BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'all_sessions_data_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
    )

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    app.run(debug=os.getenv('DEBUG', 'False') == 'True', host='0.0.0.0', port=port)
