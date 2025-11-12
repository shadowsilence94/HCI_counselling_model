# Streamlit Deployment Guide

## Classic UI Design Updates

### Changes Made to Flask Version
- Removed all fancy icons and emojis
- Changed to classic Georgia serif font
- Updated color scheme to neutral grays
- Removed rounded corners and gradients
- Classic bordered design
- Simple, professional appearance

### Before & After
**Before**: Modern gradient design with emojis (📄📊📈🏁🚪☰)
**After**: Classic design with text-only buttons

## Streamlit Version

A complete Streamlit implementation has been created as `streamlit_app.py`.

### Features
- Classic UI design (no fancy icons)
- Authentication system
- Session management
- Pre/Post surveys
- Chat with Gemini AI
- Empathy marker analysis
- Session settings (empathy model, tone, gender, age)

### Running Streamlit Locally

1. **Install Dependencies**
   ```bash
   pip install -r requirements_streamlit.txt
   ```

2. **Set Environment Variable**
   ```bash
   export GOOGLE_API_KEY="AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw"
   ```

3. **Run Application**
   ```bash
   streamlit run streamlit_app.py
   ```

4. **Access Application**
   - Open browser to: http://localhost:8501
   - Login with:
     - Username: `hcionlyhuman`
     - Password: `hsab2025`

### Deploying to Streamlit Cloud

1. **Push to GitHub**
   ```bash
   git add streamlit_app.py requirements_streamlit.txt
   git commit -m "Add Streamlit version with classic design"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to https://share.streamlit.io/
   - Click "New app"
   - Connect your GitHub repository
   - Set:
     - **Branch**: main
     - **Main file path**: streamlit_app.py
     - **Python version**: 3.8+

3. **Configure Secrets**
   - In Streamlit Cloud dashboard → Settings → Secrets
   - Add:
     ```toml
     GOOGLE_API_KEY = "AIzaSyB-teuLmY0TM4IXVebladMJGbEvZQnTakw"
     ```

4. **Deploy**
   - Click "Deploy"
   - Wait 2-3 minutes
   - Access your app at: `https://your-app.streamlit.app`

## Comparison: Flask vs Streamlit

### Flask Version (app.py)
**Pros:**
- Full control over UI/UX
- Custom HTML/CSS
- Better for complex authentication
- More deployment options
- RESTful API endpoints

**Cons:**
- More code to maintain
- Requires frontend knowledge
- More complex deployment

**Best For:** Production apps with custom requirements

### Streamlit Version (streamlit_app.py)
**Pros:**
- Rapid development
- Python-only (no HTML/CSS/JS)
- Easy deployment to Streamlit Cloud
- Built-in widgets
- Automatic UI updates

**Cons:**
- Less control over UI
- Session state can be tricky
- Limited customization
- Streamlit Cloud limitations

**Best For:** Prototypes, data science apps, internal tools

## UI Design Differences

### Flask Version (Classic)
- Georgia serif font
- Gray/neutral color scheme
- No rounded corners
- Text-only buttons
- Traditional form styling
- Border-based design

### Streamlit Version (Classic)
- Georgia serif font (via custom CSS)
- Similar gray color scheme
- Minimal Streamlit styling
- No icons in buttons
- Clean, simple interface

## Which Version to Use?

### Use Flask (app.py) if:
- ✅ Need full control over design
- ✅ Want RESTful API endpoints
- ✅ Deploying to Render/Heroku/AWS
- ✅ Need complex routing
- ✅ Want persistent database integration

### Use Streamlit (streamlit_app.py) if:
- ✅ Want quick deployment
- ✅ Python-only development
- ✅ Rapid prototyping
- ✅ Data science focused
- ✅ Internal tool/demo
- ✅ Easy Streamlit Cloud deployment

## Current Status

### Flask Version
- ✅ Classic UI applied
- ✅ All icons removed
- ✅ Georgia serif font
- ✅ Neutral colors
- ✅ CSV exports working
- ✅ Ready for Render deployment

### Streamlit Version
- ✅ Basic functionality implemented
- ✅ Classic design applied
- ✅ Authentication working
- ✅ Sessions working
- ✅ Chat working
- ⚠️ Export features to be added
- ✅ Ready for Streamlit Cloud

## Testing

### Flask Version
```bash
python app.py
# Visit http://localhost:5001
```

### Streamlit Version
```bash
streamlit run streamlit_app.py
# Visit http://localhost:8501
```

## Environment Variables

Both versions need:
- `GOOGLE_API_KEY` - Gemini API key

Flask also needs:
- `SECRET_KEY` - Flask session secret
- `DEBUG` - Debug mode (False for production)

## Maintenance

### Updating Flask Version
- Edit `app.py`
- Update templates in `templates/`
- Test with `python app.py`
- Deploy to Render

### Updating Streamlit Version  
- Edit `streamlit_app.py`
- Test with `streamlit run streamlit_app.py`
- Push to GitHub
- Streamlit Cloud auto-deploys

## Migration Notes

If moving from Flask to Streamlit:
1. Session data is in-memory (both versions)
2. Export features need to be implemented
3. Authentication is simpler in Streamlit
4. UI is less customizable
5. Deployment is easier

If moving from Streamlit to Flask:
1. Need to create HTML templates
2. More complex routing
3. More deployment options
4. Better for production use
5. Full UI control

## Recommendation

**For your HCI research project:**

1. **Use Flask** (app.py) if:
   - Need professional deployment (Render/AWS)
   - Want full control over UI
   - Need CSV exports working perfectly
   - Multiple users/concurrent sessions

2. **Use Streamlit** (streamlit_app.py) if:
   - Quick demo/prototype
   - Internal tool only
   - Simple deployment needed
   - Python-only team

**Current Recommendation**: Stick with **Flask** version - it's production-ready with all features working, classic UI applied, and tested thoroughly.

## Next Steps

### For Flask Deployment:
```bash
# Push to GitHub
git add .
git commit -m "Apply classic UI design"
git push origin main

# Deploy to Render (follow RENDER_DEPLOYMENT_TEST.md)
```

### For Streamlit Deployment:
```bash
# Push to GitHub
git add streamlit_app.py requirements_streamlit.txt
git commit -m "Add Streamlit version"
git push origin main

# Deploy to Streamlit Cloud (follow steps above)
```

---

**Date**: November 12, 2025
**Version**: Flask 1.2.1 (Classic UI), Streamlit 1.0.0
**Team**: Only Human
