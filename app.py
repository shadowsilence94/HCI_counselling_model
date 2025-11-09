from flask import Flask, render_template, request, jsonify, send_file, make_response, session as flask_session, redirect, url_for
import requests
import os
import json
from datetime import datetime
from dotenv import load_dotenv
from io import BytesIO, StringIO
from functools import wraps

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'hci-only-human-secret-key-2025')

API_KEY = os.getenv('GOOGLE_API_KEY')
API_URL = f'https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={API_KEY}'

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
- Give natural human reactions: "That sounds really difficult" or "I can understand why you'd feel that way"
- Occasionally offer brief insights or gentle observations
- Vary your responses - sometimes validate, sometimes reflect, sometimes offer perspective
- Sound like a real person, not an AI asking endless questions
If crisis detected, recommend immediate professional help."""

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
        'settings': {
            'empathy': 'cognitive',
            'tone': 'formal',
            'gender': 'neutral',
            'age': 'adult'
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
        
        # Build conversation history
        history = []
        for msg in session['messages'][-10:]:
            history.append(f"{'Patient' if msg['role'] == 'user' else 'Psychiatrist'}: {msg['content']}")
        
        system_prompt = generate_system_prompt(
            settings['empathy'],
            settings['tone'],
            settings['gender'],
            settings['age']
        )
        
        prompt = f"{system_prompt}\n\n" + "\n".join(history) + f"\nPatient: {user_message}\nPsychiatrist:"
        
        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }]
        }
        
        response = requests.post(API_URL, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        bot_response = result['candidates'][0]['content']['parts'][0]['text'].strip()
        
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

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    app.run(debug=os.getenv('DEBUG', 'False') == 'True', host='0.0.0.0', port=port)
