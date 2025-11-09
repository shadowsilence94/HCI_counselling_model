# 🔐 Authentication & Survey System Guide

## Overview

The platform now includes secure authentication and comprehensive pre/post-session surveys for tracking client progress and maintaining privacy.

---

## 🔑 Authentication

### Login Credentials

**Username**: `hcionlyhuman`  
**Password**: `hsab2025`

### Security Features

- ✅ Session-based authentication
- ✅ Protected API endpoints
- ✅ Automatic logout functionality
- ✅ Credential validation
- ✅ Privacy-focused design for Only Human team

### How It Works

1. **Access the Platform**: Navigate to http://localhost:5001
2. **Login Page**: Automatically shown if not authenticated
3. **Enter Credentials**: Use the team credentials above
4. **Secure Session**: All actions are authenticated
5. **Logout**: Click logout button when done

---

## 📋 Pre-Session Survey

### Purpose

Captures the client's emotional baseline **before** counseling begins.

### When It Appears

- Automatically shown when creating a new session
- Must be completed before chatting starts
- Cannot skip or bypass

### Survey Questions

1. **Mood Rating** (1-5 scale)
   - 😢 1 = Very Sad
   - 😐 3 = Neutral
   - 😊 5 = Very Happy

2. **Anxiety Level** (0-10 scale)
   - 0 = No anxiety
   - 10 = Extreme anxiety

3. **Stress Level** (0-10 scale)
   - 0 = No stress
   - 10 = Extreme stress

4. **Motivation Level** (0-10 scale)
   - 0 = No motivation
   - 10 = Highly motivated

5. **Main Concerns** (Text)
   - What brings you here today?
   - Free-form text input

### Data Captured

- Timestamp of survey completion
- All numeric ratings
- Concerns text
- Linked to session ID

---

## 📝 Post-Session Survey

### Purpose

Evaluates session effectiveness and tracks emotional progress **after** counseling.

### When It Appears

- Triggered by clicking "🏁 End Session" button
- Shown after conversation is complete
- Required to mark session as completed

### Survey Questions

1. **Mood After Session** (1-5 scale)
   - Same scale as pre-survey
   - Allows comparison

2. **Anxiety Level After** (0-10 scale)
   - Current anxiety level
   - Compare with pre-survey

3. **Stress Level After** (0-10 scale)
   - Current stress level
   - Compare with pre-survey

4. **Session Helpfulness** (0-10 scale)
   - How helpful was the session?
   - 10 = Extremely helpful

5. **Overall Satisfaction** (0-10 scale)
   - Overall satisfaction rating
   - 10 = Very satisfied

6. **Would Recommend** (Yes/No)
   - Would you recommend this to others?
   - Binary choice

7. **Additional Feedback** (Text - Optional)
   - Free-form feedback
   - Optional field

### Data Captured

- Timestamp of survey completion
- All numeric ratings
- Recommendation choice
- Feedback text
- Session status updated to "completed"

---

## 📊 Session Flow

```
1. Login
   ↓
2. Create Session
   ↓
3. Pre-Survey (Required)
   ↓
4. Counseling Chat (Active)
   ↓
5. End Session Button
   ↓
6. Post-Survey (Required)
   ↓
7. Session Completed
   ↓
8. Export Full Report
```

---

## 📈 Progress Tracking

### Emotional Progress Analysis

The system automatically calculates:

1. **Mood Change**
   - Post-survey mood - Pre-survey mood
   - Shows improvement/decrease

2. **Anxiety Reduction**
   - Pre-survey anxiety - Post-survey anxiety
   - Positive = reduced anxiety

3. **Stress Reduction**
   - Pre-survey stress - Post-survey stress
   - Positive = reduced stress

### Example Output

```
📊 Emotional Progress Analysis
Mood Change: +2 📈 Improved
Anxiety Reduction: 3 ✅ Reduced
Stress Reduction: 3 ✅ Reduced
```

---

## �� Enhanced Export Report

### What's Included

The export now contains **complete** session data:

#### 1. Session Information
- Session name, date, ID
- Session status
- Empathy model & settings
- Demographics

#### 2. Pre-Session Survey
- Complete survey responses
- Timestamp
- Visual mood indicators (emojis)
- All numeric ratings
- Concerns text

#### 3. Conversation Transcript
- All messages with timestamps
- Role labels (Patient/Psychiatrist)
- Star ratings for each response
- Color-coded formatting

#### 4. Post-Session Survey
- Complete survey responses
- Timestamp
- All numeric ratings
- Recommendation choice
- Feedback text

#### 5. Emotional Progress Analysis
- Mood change calculation
- Anxiety reduction
- Stress reduction
- Visual indicators

#### 6. Session Statistics
- Total messages
- Message breakdown
- Average ratings
- Session duration estimate

#### 7. Analytics Grid
- 2-column statistics layout
- Professional formatting
- Export metadata

### File Format

- **Format**: HTML
- **Filename**: `session_[ID]_complete_report.html`
- **Print to PDF**: Use browser's Print → Save as PDF
- **Styling**: Professional, print-ready layout

---

## 🎯 Use Cases

### For Researchers (Only Human Team)

1. **Track Client Progress**
   - Compare pre/post emotional states
   - Measure intervention effectiveness
   - Identify patterns

2. **Evaluate Counseling Approaches**
   - Compare cognitive vs emotional empathy
   - Analyze tone effectiveness
   - Demographic-specific insights

3. **Quality Assurance**
   - Review session transcripts
   - Check rating trends
   - Validate feedback

### For Training

1. **Practice Sessions**
   - Complete realistic workflow
   - Experience full counseling cycle
   - Learn documentation

2. **Self-Assessment**
   - Review own responses
   - Compare pre/post data
   - Improve techniques

---

## 🔒 Privacy & Security

### Data Protection

- ✅ Authentication required for all access
- ✅ Sessions isolated by login
- ✅ No data sharing between users
- ✅ In-memory storage (development)
- ⚠️ Use database for production

### Team Access

- Only "hcionlyhuman" account can access
- All team members use same credentials
- Full access to all sessions
- Export data for analysis

### Recommendations for Production

1. **Implement Database**
   - PostgreSQL/MySQL
   - Persistent storage
   - Backup capability

2. **Individual Accounts**
   - One account per team member
   - Role-based access
   - Audit logging

3. **Encryption**
   - Encrypted passwords
   - SSL/HTTPS
   - Secure API keys

---

## 🚀 Quick Start Guide

### First Time Use

```
1. Navigate to http://localhost:5001
2. Enter username: hcionlyhuman
3. Enter password: hsab2025
4. Click Login
5. Click "+ New Session"
6. Complete pre-survey
7. Start counseling
8. Click "End Session" when done
9. Complete post-survey
10. Export full report
```

### Button Locations

- **Login**: Login page
- **Logout**: Top-right controls bar
- **End Session**: Top-right controls (🏁 icon)
- **Export Report**: Top-right controls (📄 icon)

---

## 📊 Data Structure

### Pre-Survey Data
```json
{
  "timestamp": "2025-11-09 12:30:00",
  "mood": "2",
  "anxiety_level": "7",
  "stress_level": "8",
  "motivation": "4",
  "concerns": "Feeling anxious about work"
}
```

### Post-Survey Data
```json
{
  "timestamp": "2025-11-09 13:00:00",
  "mood_after": "4",
  "anxiety_level_after": "3",
  "stress_level_after": "4",
  "helpfulness": "8",
  "satisfaction": "9",
  "would_recommend": "yes",
  "feedback": "Very helpful session"
}
```

### Session Status Flow
- `pre_survey` → Survey not completed
- `active` → Chat enabled
- `completed` → Both surveys done

---

## ✅ Testing Checklist

- [ ] Login page loads
- [ ] Correct credentials allow access
- [ ] Wrong credentials show error
- [ ] Protected routes require auth
- [ ] Logout button works
- [ ] Pre-survey appears on new session
- [ ] Pre-survey must be completed first
- [ ] Chat disabled until survey done
- [ ] Post-survey appears on "End Session"
- [ ] Post-survey submission works
- [ ] Export includes all survey data
- [ ] Emotional progress calculated
- [ ] Statistics accurate
- [ ] PDF export works

---

**Last Updated**: November 9, 2025  
**Version**: 2.0.0 (with auth & surveys)
