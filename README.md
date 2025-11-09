# Peer to Peer Counselling Training

**By Only Human Team**: Htut Ko Ko, Shuvum Shresta, Alston Anthony Alvares, Biki Nath Newa

A full-stack AI-powered counselling training platform using Google Gemini 2.0 Flash API. This application helps train peer counselors by simulating psychiatric sessions with customizable AI models.

## 🌟 Features

### Core Functionality
- **Multi-Session Management**: Create, switch, and delete multiple counselling sessions
- **Session History**: All sessions saved with full conversation history in sidebar
- **Dual Empathy Models**: 
  - **Cognitive Empathy**: Logical, analytical, evidence-based approach
  - **Emotional Empathy**: Warm, feeling-focused, emotionally supportive approach
- **Tone Switching**: Choose between Formal, Casual, or Questionnaire styles mid-session
- **Demographic Customization**: Adjust responses based on gender (Male/Female/Non-binary/Neutral) and age groups (Adolescent/Young Adult/Adult/Senior)
- **Short Responses**: AI gives 1-2 sentence responses, mimicking real counselling conversation flow
- **Rating System**: Rate each psychiatrist response with 1-5 stars for evaluation
- **Export to HTML**: Download session transcripts with statistics (can be printed to PDF)
- **📱 Fully Responsive**: Works perfectly on desktop, tablet, and mobile devices

### UI/UX
- Left sidebar with session list showing message counts
- Real-time typing indicator
- Color-coded messages (user in blue, bot in white)
- Responsive controls for all settings
- Professional gradient design
- **Mobile Features**:
  - Hamburger menu for sidebar (☰)
  - Touch-optimized interface
  - Adaptive layouts for all screen sizes
  - Landscape mode support

## 🚀 Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Key
The API key is already set in `.env` file:
```
GOOGLE_API_KEY=AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw
```

### 3. Run Application
```bash
python app.py
```

### 4. Access Application

**Desktop/Laptop**: http://localhost:5001

**Mobile (same network)**:
1. Find your IP address: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)
2. On mobile browser: `http://YOUR_IP:5001`

**Responsive Testing**: Use browser DevTools (F12) → Toggle device toolbar (Ctrl+Shift+M)

## 📖 User Guide

### Starting a Session
1. **Desktop**: Click "**+ New Session**" button in sidebar
2. **Mobile**: Tap hamburger menu (☰) → Tap "**+ New Session**"
3. Enter a session name
4. Configure settings (Empathy model, Tone, Gender, Age)
5. Start chatting!

### Mobile Navigation
- **Open Menu**: Tap ☰ button in top-left
- **Close Menu**: Tap outside sidebar or select a session
- **Switch Session**: Tap any session in the list
- **Delete Session**: Tap × next to session name

### Switching Settings
You can change empathy model, tone, gender, or age at any time during the session. The AI will adapt its responses accordingly.

### Rating Responses
- Click/tap stars below any psychiatrist response to rate it (1-5 stars)
- Ratings are saved and included in statistics

### Exporting Sessions
- Click/tap "**📄 Export PDF**" button in top controls
- Downloads an HTML file with full transcript and statistics
- Open HTML file and use browser's Print → Save as PDF to get PDF

### Managing Sessions
- Click/tap any session in sidebar to load it
- Click/tap **×** next to session name to delete it
- All conversations are preserved until deleted

## 🔧 Technical Details

### Backend (Flask)
- **Framework**: Flask (Python 3.8+)
- **API**: Google Generative Language API v1
- **Model**: gemini-2.0-flash
- **Storage**: In-memory (use database for production)
- **Token Optimization**: Maintains last 10 message pairs per session

### Frontend
- Pure HTML/CSS/JavaScript (no frameworks)
- Async fetch API for real-time communication
- Dynamic UI updates without page reload

### API Endpoints
- `GET /` - Main application
- `GET /sessions` - List all sessions
- `POST /session/create` - Create new session
- `GET /session/<id>` - Get session details
- `DELETE /session/<id>` - Delete session
- `POST /session/<id>/settings` - Update session settings
- `POST /chat/<id>` - Send message and get response
- `POST /message/<id>/<msg_id>/rate` - Rate a message
- `GET /session/<id>/export` - Export session as HTML

## 🎯 Use Cases

1. **Peer Counselor Training**: Practice counselling conversations with AI
2. **Response Evaluation**: Compare cognitive vs emotional empathy approaches
3. **Communication Styles**: Study impact of formal/casual/questionnaire tones
4. **Demographic Awareness**: Learn to adapt counselling to different age groups and genders
5. **Self-Assessment**: Rate and review your interactions

## 📊 Export Features

Each exported session includes:
- Session metadata (name, date, settings)
- Full conversation transcript with timestamps
- Ratings for each response
- Statistics:
  - Total messages
  - Patient/Psychiatrist message counts
  - Number of rated responses
  - Average rating

## 🌐 Deployment

### For Free Hosting (Render, Railway, PythonAnywhere, etc.)

1. **Add Production Server**:
   ```bash
   pip install gunicorn
   ```
   
2. **Update requirements.txt**:
   ```
   flask
   python-dotenv
   requests
   gunicorn
   ```

3. **Create Procfile**:
   ```
   web: gunicorn app:app
   ```

4. **Environment Variables**:
   Set `GOOGLE_API_KEY` in hosting platform's environment settings

5. **For Production**: Replace in-memory storage with database (PostgreSQL/MySQL)

### Recommended Free Hosts
- **Render.com**: Easy deployment, free tier available
- **Railway.app**: Simple setup, generous free tier
- **PythonAnywhere**: Python-specific hosting
- **Fly.io**: Global edge deployment

## ⚠️ Important Notes

- This is a **training tool**, not for actual therapy
- Current version uses in-memory storage (sessions lost on restart)
- For production, implement database storage (SQLite/PostgreSQL)
- API key is exposed in .env - use environment variables in production
- Responses are AI-generated, always verify with professional counselors

## 🔐 Security

- Add `.env` to `.gitignore` (already done)
- Use environment variables for API keys in production
- Implement user authentication for multi-user deployment
- Add HTTPS/SSL for production deployment

## 📝 Development Notes

**Python Version**: 3.8+ (tested on 3.8.20)  
**Token Efficiency**: System prompts optimized for minimal token usage  
**Response Time**: ~2-3 seconds per response  
**Max Context**: Last 10 message pairs (adjustable)

## 🤝 Team

**Only Human**
- Htut Ko Ko
- Shuvum Shresta
- Alston Anthony Alvares
- Biki Nath Newa

## 📄 License

Educational project for HCI coursework.
