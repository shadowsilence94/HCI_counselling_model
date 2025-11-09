# Project Summary

## Peer to Peer Counselling Training Platform
**Only Human Team** - HCI Project

---

## 📋 Project Overview

A full-stack web application for training peer counselors using AI-powered psychiatric conversation simulation. Built with Flask backend and vanilla JavaScript frontend, leveraging Google's Gemini 2.0 Flash API for intelligent, context-aware responses.

---

## ✨ Key Features Implemented

### 1. **Multi-Session Management**
- Create unlimited counseling sessions
- Switch between sessions seamlessly
- Delete unwanted sessions
- Session history preserved in left sidebar
- Message count displayed per session

### 2. **Dual Empathy Models**
- **Cognitive Empathy**: Analytical, logical, evidence-based approach
- **Emotional Empathy**: Warm, feeling-focused, emotionally supportive
- Switch models mid-session to compare approaches

### 3. **Three Communication Tones**
- **Formal**: Professional, structured language
- **Casual**: Friendly, conversational style
- **Questionnaire**: Follow-up questions for deeper understanding
- Real-time switching during conversation

### 4. **Demographic Customization**
- **Gender**: Male, Female, Non-binary, Neutral
- **Age Groups**: Adolescent, Young Adult, Adult, Senior
- AI adapts responses based on demographics

### 5. **Response Rating System**
- 5-star rating for each psychiatrist response
- Ratings saved and tracked per message
- Average rating calculated in exports
- Visual feedback with star icons

### 6. **Export Functionality**
- Download session transcripts as HTML
- Includes full conversation with timestamps
- Session statistics and analytics
- Ratings displayed for each response
- Can be printed to PDF from browser

### 7. **Short, Natural Responses**
- AI limited to 1-2 sentence responses
- Mimics real counseling conversation flow
- Encourages back-and-forth dialogue
- Optimized for token efficiency

### 8. **Professional UI/UX**
- Left sidebar with session list
- Gradient header with team branding
- Color-coded message bubbles
- Real-time typing indicator
- Responsive controls bar
- Mobile-friendly design

---

## 🛠 Technical Stack

### Backend
- **Framework**: Flask (Python 3.8+)
- **API**: Google Generative Language API v1
- **Model**: gemini-2.0-flash
- **Authentication**: API key via environment variables
- **Storage**: In-memory (scalable to database)

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with gradients and animations
- **JavaScript**: Vanilla ES6+ with async/await
- **No frameworks**: Pure web technologies for simplicity

### Deployment Ready
- **Server**: Gunicorn WSGI
- **Configuration**: Procfile, runtime.txt
- **Environment**: Support for PORT and DEBUG variables
- **Hosting**: Compatible with Render, Railway, Heroku, etc.

---

## 📁 File Structure

```
HCI/
├── app.py                 # Flask backend with all routes
├── templates/
│   └── index.html        # Complete frontend UI
├── requirements.txt       # Python dependencies
├── .env                  # API key configuration
├── .gitignore            # Git ignore patterns
├── Procfile              # Deployment configuration
├── runtime.txt           # Python version specification
├── README.md             # Full documentation
├── QUICKSTART.md         # User guide
└── DEPLOYMENT.md         # Hosting instructions
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Main application UI |
| GET | `/sessions` | List all sessions |
| POST | `/session/create` | Create new session |
| GET | `/session/<id>` | Get session details |
| DELETE | `/session/<id>` | Delete session |
| POST | `/session/<id>/settings` | Update session settings |
| POST | `/chat/<id>` | Send message, get AI response |
| POST | `/message/<id>/<msg_id>/rate` | Rate a response |
| GET | `/session/<id>/export` | Export session as HTML |

---

## 🎯 Use Cases

1. **Peer Counselor Training**: Practice conversations before real sessions
2. **Empathy Model Comparison**: Evaluate cognitive vs emotional approaches
3. **Communication Style Testing**: Study impact of formal/casual/questionnaire tones
4. **Demographic Adaptation**: Learn to adjust counseling for different groups
5. **Self-Assessment**: Rate and review your own counseling interactions
6. **Research**: Generate conversation data for analysis

---

## 💾 Data Model

### Session Object
```json
{
  "id": "1",
  "name": "Session Name",
  "created": "2025-11-09 11:30:08",
  "messages": [...],
  "settings": {
    "empathy": "cognitive|emotional",
    "tone": "formal|casual|questionnaire",
    "gender": "neutral|male|female|non-binary",
    "age": "adolescent|young-adult|adult|senior"
  }
}
```

### Message Object
```json
{
  "role": "user|assistant",
  "content": "Message text",
  "timestamp": "2025-11-09 11:30:15",
  "rating": 1-5 or null
}
```

---

## 📊 Performance

- **Response Time**: 2-3 seconds per message
- **Token Usage**: ~100-200 tokens per exchange
- **Context Window**: Last 10 message pairs
- **Concurrent Sessions**: Unlimited (memory permitting)
- **API Rate Limit**: Google's free tier limits apply

---

## 🔐 Security Considerations

- ✅ API key in .env (not committed)
- ✅ Environment variable support
- ✅ .gitignore configured
- ⚠️ No user authentication (add for production)
- ⚠️ In-memory storage (use database for production)
- ⚠️ No rate limiting (add for public deployment)

---

## 🚀 Deployment Options

### Free Hosting Platforms
1. **Render.com** - Recommended, easy setup
2. **Railway.app** - Auto-detects Python
3. **PythonAnywhere** - Python-specific
4. **Fly.io** - Global edge deployment

### Production Upgrades Needed
- [ ] Database (PostgreSQL/MySQL)
- [ ] User authentication
- [ ] Rate limiting
- [ ] HTTPS/SSL
- [ ] Monitoring/logging
- [ ] Error tracking (Sentry)

---

## 📈 Future Enhancements

### Potential Features
- Multi-user support with authentication
- Database persistence (PostgreSQL)
- Advanced analytics dashboard
- Session sharing and collaboration
- Voice input/output
- Multiple language support
- Integration with actual crisis resources
- PDF generation server-side
- Real-time collaboration
- Session templates and scenarios

### Technical Improvements
- WebSocket for real-time updates
- Redis for session caching
- Docker containerization
- CI/CD pipeline
- Automated testing
- API versioning
- Rate limiting per user
- Backup and restore functionality

---

## 👥 Team Credits

**Only Human**
- **Htut Ko Ko** - Project Lead
- **Shuvum Shresta** - Team Member
- **Alston Anthony Alvares** - Team Member
- **Biki Nath Newa** - Team Member

---

## 📝 Documentation

- **README.md** - Comprehensive project documentation
- **QUICKSTART.md** - User guide with practice scenarios
- **DEPLOYMENT.md** - Hosting and production setup
- **PROJECT_SUMMARY.md** - This file (overview)

---

## ✅ Project Status

**Status**: ✅ Complete and Functional

**Tested Features**:
- ✅ Session creation and management
- ✅ Empathy model switching
- ✅ Tone adjustment
- ✅ Demographic customization
- ✅ Message rating system
- ✅ HTML export with statistics
- ✅ Real-time AI responses
- ✅ Short response format
- ✅ Multi-session support
- ✅ Deployment readiness

**Ready For**:
- ✅ Local development
- ✅ Demonstration
- ✅ User testing
- ✅ Cloud deployment
- ✅ Academic evaluation

---

## 📞 Support

For questions or issues:
1. Check QUICKSTART.md for usage help
2. Review README.md for technical details
3. See DEPLOYMENT.md for hosting issues
4. Contact team members

---

**Last Updated**: November 9, 2025  
**Version**: 1.0.0  
**License**: Educational Use
