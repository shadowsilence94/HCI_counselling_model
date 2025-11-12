# API Endpoints Quick Reference

## Authentication
```
POST /login
Body: {"username": "hcionlyhuman", "password": "hsab2025"}
Response: {"success": true}

POST /logout
Response: {"success": true}
```

## Session Management
```
GET /sessions
Response: {"sessions": [...]}

POST /session/create
Body: {"name": "Session Name"}
Response: {"session_id": "1", "session": {...}}

GET /session/<session_id>
Response: {"session": {...}}

DELETE /session/<session_id>
Response: {"status": "deleted"}
```

## Settings
```
POST /session/<session_id>/settings
Body: {
  "empathy": "cognitive|emotional",
  "tone": "formal|casual|questionnaire",
  "gender": "male|female|non-binary|neutral",
  "age": "adolescent|young_adult|adult|senior"
}
Response: {"status": "updated", "settings": {...}}
```

## Surveys
```
POST /session/<session_id>/pre-survey
Body: {
  "mood": "1-5",
  "anxiety_level": "1-10",
  "stress_level": "1-10",
  "motivation": "1-10",
  "concerns": "text"
}

POST /session/<session_id>/post-survey
Body: {
  "mood_after": "1-5",
  "anxiety_level_after": "1-10",
  "stress_level_after": "1-10",
  "helpfulness": "1-10",
  "satisfaction": "1-10",
  "would_recommend": "yes|no",
  "feedback": "text"
}
```

## Chat
```
POST /chat/<session_id>
Body: {"message": "User message"}
Response: {"response": "AI response", "message_id": 0}

POST /message/<session_id>/<message_id>/rate
Body: {"rating": 1-5}
Response: {"status": "rated"}
```

## Exports - ✅ ALL WORKING

### HTML/PDF Export
```
GET /session/<session_id>/export
Content-Type: text/html
Downloads: session_{id}_complete_report.html
```

### CSV Session Export (NEW)
```
GET /export/csv/session/<session_id>
Content-Type: text/csv
Downloads: session_{id}_messages.csv

Includes:
- Message-level data
- Empathy markers analysis
- Ratings and timestamps
- Settings per message
```

### CSV All Sessions Export (NEW)
```
GET /export/csv/all-sessions
Content-Type: text/csv
Downloads: all_sessions_data_{timestamp}.csv

Includes:
- All completed sessions
- Pre/post survey responses
- Change scores (mood, anxiety, stress)
- Session statistics
- Empathy marker totals
- For JASP statistical analysis
```

## Testing Endpoints

### Local Testing
```bash
# Start server
python app.py

# Run tests
python test_render_deployment.py
```

### Render Testing
```bash
# Test deployed app
python test_render_deployment.py https://your-app.onrender.com
```

## CSV Export Headers

### Session CSV
```
Session_ID, Session_Name, Message_ID, Timestamp, Role, Content, 
Word_Count, Rating, Reflective_Statements, Open_Questions, 
Validation_Phrases, Total_Empathy_Markers, Empathy_Model, 
Tone, Gender, Age
```

### All Sessions CSV
```
Session_ID, Session_Name, Session_Date, Session_Status,
Session_Duration_Seconds, Session_Duration_Display,
Empathy_Model, Tone, Gender, Age,
Pre_Mood, Pre_Anxiety, Pre_Stress, Pre_Motivation, Pre_Concerns,
Post_Mood, Post_Anxiety, Post_Stress, Post_Helpfulness,
Post_Satisfaction, Post_Would_Recommend, Post_Feedback,
Mood_Change, Anxiety_Reduction, Stress_Reduction,
Total_Messages, User_Messages, Assistant_Messages,
Rated_Messages, Average_Rating,
Total_Reflective_Statements, Total_Open_Questions,
Total_Validation_Phrases, Total_Empathy_Markers,
Avg_Empathy_Markers_Per_Response
```

## Status Codes
- 200: Success
- 401: Authentication required
- 404: Session/resource not found
- 400: Invalid request
- 500: Server error

## Authentication
All endpoints except `/` and `/login` require authentication cookie.
Cookie obtained from successful login.
