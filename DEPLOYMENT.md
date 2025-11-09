# Deployment Guide

## Option 1: Render.com (Recommended)

1. Create account at https://render.com
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: peer-counselling-training
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Add environment variable:
   - Key: `GOOGLE_API_KEY`
   - Value: `AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw`
6. Click "Create Web Service"

## Option 2: Railway.app

1. Go to https://railway.app
2. Click "Start a New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Railway auto-detects Python
5. Add environment variable in Settings:
   - `GOOGLE_API_KEY=AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw`
6. Deploy automatically starts

## Option 3: PythonAnywhere

1. Sign up at https://www.pythonanywhere.com
2. Go to "Web" tab → "Add a new web app"
3. Choose "Flask" and Python 3.8+
4. Upload your files or clone from Git
5. Edit WSGI configuration file to point to your app
6. Set environment variable in virtualenv
7. Reload web app

## Option 4: Fly.io

1. Install flyctl: `curl -L https://fly.io/install.sh | sh`
2. Login: `fly auth login`
3. Initialize: `fly launch`
4. Set secret: `fly secrets set GOOGLE_API_KEY=AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw`
5. Deploy: `fly deploy`

## Required Files for Deployment

### Procfile (for Heroku/Render)
```
web: gunicorn app:app
```

### runtime.txt (optional, specify Python version)
```
python-3.8.20
```

### .gitignore (already included)
```
.env
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
venv/
env/
```

## Production Checklist

- [ ] Install gunicorn: `pip install gunicorn`
- [ ] Update requirements.txt with gunicorn
- [ ] Set `GOOGLE_API_KEY` in environment variables (not in .env)
- [ ] Change Flask debug mode to False: `app.run(debug=False)`
- [ ] Implement database for persistent storage (PostgreSQL recommended)
- [ ] Add user authentication if multi-user
- [ ] Enable HTTPS/SSL
- [ ] Set up monitoring and logging
- [ ] Add rate limiting to prevent API abuse
- [ ] Configure CORS if needed for frontend separation

## Database Setup (For Production)

Replace in-memory storage with SQLite/PostgreSQL:

```python
# Install: pip install flask-sqlalchemy

from flask_sqlalchemy import SQLAlchemy

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
db = SQLAlchemy(app)

class Session(db.Model):
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(200))
    created = db.Column(db.String(50))
    settings = db.Column(db.JSON)
    
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.String(50), db.ForeignKey('session.id'))
    role = db.Column(db.String(20))
    content = db.Column(db.Text)
    timestamp = db.Column(db.String(50))
    rating = db.Column(db.Integer)
```

## Monitoring

Set up logging for production:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s: %(message)s'
)
```

## Cost Estimation

- **Hosting**: Free tier on Render/Railway/PythonAnywhere
- **API Costs**: Google Gemini 2.0 Flash is free up to quota
- **Storage**: Free tier databases on most platforms

## Support

For issues, check:
1. Environment variables are set correctly
2. Port is not hardcoded (use `PORT` env var)
3. Requirements are installed
4. Python version matches runtime.txt
