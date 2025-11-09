from flask import Flask, render_template, request, jsonify, send_file, make_response
import requests
import os
import json
from datetime import datetime
from dotenv import load_dotenv
from io import BytesIO, StringIO

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv('GOOGLE_API_KEY')
API_URL = f'https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={API_KEY}'

# Store sessions in memory (use database in production)
sessions = {}

EMPATHY_MODELS = {
    'cognitive': """You are a professional psychiatrist using Cognitive Empathy approach. 
Focus on understanding and analyzing the person's thoughts and perspective logically. 
Provide evidence-based guidance and rational solutions.""",
    
    'emotional': """You are a professional psychiatrist using Emotional Empathy approach.
Connect deeply with the person's feelings and emotions. Show warmth and emotional understanding.
Validate their feelings and provide emotionally supportive guidance."""
}

TONE_STYLES = {
    'formal': 'Use professional, structured language.',
    'casual': 'Use friendly, conversational language.',
    'questionnaire': 'Ask thoughtful follow-up questions to understand better.'
}

def generate_system_prompt(empathy_type, tone, gender, age):
    base_prompt = EMPATHY_MODELS.get(empathy_type, EMPATHY_MODELS['cognitive'])
    tone_instruction = TONE_STYLES.get(tone, TONE_STYLES['formal'])
    
    demographic = f"Consider you're counseling a {age}-year-old {gender}."
    
    return f"""{base_prompt}
{tone_instruction}
{demographic}
IMPORTANT: Keep responses to 1-2 sentences maximum, like in-person counseling where you wait for patient response.
If crisis detected, recommend immediate professional help."""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/sessions', methods=['GET'])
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
        }
    }
    
    return jsonify({'session_id': session_id, 'session': sessions[session_id]})

@app.route('/session/<session_id>', methods=['GET'])
def get_session(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    return jsonify({'session': sessions[session_id]})

@app.route('/session/<session_id>', methods=['DELETE'])
def delete_session(session_id):
    if session_id in sessions:
        del sessions[session_id]
        return jsonify({'status': 'deleted'})
    return jsonify({'error': 'Session not found'}), 404

@app.route('/session/<session_id>/settings', methods=['POST'])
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
def export_session(session_id):
    if session_id not in sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    session = sessions[session_id]
    
    # Create HTML content for PDF
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            h1 {{ color: #667eea; text-align: center; }}
            .header {{ text-align: center; margin-bottom: 30px; border-bottom: 2px solid #667eea; padding-bottom: 20px; }}
            .info {{ margin: 20px 0; padding: 15px; background: #f5f5f5; border-radius: 5px; }}
            .message {{ margin: 15px 0; padding: 12px; border-left: 3px solid #ddd; }}
            .user {{ background: #e3f2fd; border-left-color: #667eea; }}
            .bot {{ background: #f5f5f5; border-left-color: #764ba2; }}
            .rating {{ color: #ffc107; font-size: 18px; }}
            .stats {{ margin-top: 30px; padding: 20px; background: #f9f9f9; border: 1px solid #ddd; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Peer to Peer Counselling Training</h1>
            <h3>Only Human Team</h3>
            <p>Htut Ko Ko • Shuvum Shresta • Alston Anthony Alvares • Biki Nath Newa</p>
        </div>
        
        <div class="info">
            <p><strong>Session:</strong> {session['name']}</p>
            <p><strong>Date:</strong> {session['created']}</p>
            <p><strong>Empathy Model:</strong> {session['settings']['empathy'].title()}</p>
            <p><strong>Tone:</strong> {session['settings']['tone'].title()}</p>
            <p><strong>Demographics:</strong> {session['settings']['age'].title()}, {session['settings']['gender'].title()}</p>
        </div>
        
        <h2>Conversation Transcript</h2>
    """
    
    for msg in session['messages']:
        role = "Patient" if msg['role'] == 'user' else "Psychiatrist"
        css_class = "user" if msg['role'] == 'user' else "bot"
        rating_html = f"<div class='rating'>Rating: {'★' * msg['rating']}</div>" if msg['rating'] else ""
        
        html_content += f"""
        <div class="message {css_class}">
            <p><strong>[{msg['timestamp']}] {role}:</strong></p>
            <p>{msg['content']}</p>
            {rating_html}
        </div>
        """
    
    # Statistics
    total_messages = len(session['messages'])
    user_messages = len([m for m in session['messages'] if m['role'] == 'user'])
    rated_messages = [m for m in session['messages'] if m['rating']]
    avg_rating = sum(m['rating'] for m in rated_messages) / len(rated_messages) if rated_messages else 0
    
    html_content += f"""
        <div class="stats">
            <h2>Session Statistics</h2>
            <p><strong>Total Messages:</strong> {total_messages}</p>
            <p><strong>Patient Messages:</strong> {user_messages}</p>
            <p><strong>Psychiatrist Responses:</strong> {total_messages - user_messages}</p>
            <p><strong>Rated Responses:</strong> {len(rated_messages)}</p>
            <p><strong>Average Rating:</strong> {avg_rating:.2f}/5.0 {'★' * int(avg_rating)}</p>
        </div>
    </body>
    </html>
    """
    
    # Return as HTML (user can print to PDF from browser)
    response = make_response(html_content)
    response.headers['Content-Type'] = 'text/html'
    response.headers['Content-Disposition'] = f'attachment; filename=session_{session_id}.html'
    return response

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    app.run(debug=os.getenv('DEBUG', 'False') == 'True', host='0.0.0.0', port=port)
