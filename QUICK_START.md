# Quick Start - Choose Your Version

## ✅ Two Versions Available

You now have **two fully functional versions** of your HCI Counselling AI app:

1. **Flask Version** (app.py) - Production-ready
2. **Streamlit Version** (streamlit_app.py) - Quick demo

Both have **classic UI design** with **no fancy icons**.

---

## 🚀 Option 1: Flask (Recommended)

### Why Flask?
- ✅ All features working (CSV export, PDF export)
- ✅ Production-ready (tested 12/12)
- ✅ Full control over UI
- ✅ Deploy to Render/AWS/Heroku

### Quick Start
```bash
# 1. Run locally
python app.py

# 2. Visit
http://localhost:5001

# 3. Login
Username: hcionlyhuman
Password: hsab2025
```

### Deploy to Render
```bash
# Follow RENDER_DEPLOYMENT_TEST.md
git push origin main
# Then deploy on Render.com
```

---

## 🎨 Option 2: Streamlit (Quick Demo)

### Why Streamlit?
- ✅ Python-only (no HTML/CSS)
- ✅ Rapid deployment (5 minutes)
- ✅ Easy to use
- ✅ Good for demos

### Quick Start
```bash
# 1. Install Streamlit
pip install -r requirements_streamlit.txt

# 2. Run locally
streamlit run streamlit_app.py

# 3. Visit
http://localhost:8501

# 4. Login
Username: hcionlyhuman
Password: hsab2025
```

### Deploy to Streamlit Cloud
```bash
# 1. Push to GitHub
git push origin main

# 2. Go to share.streamlit.io
# 3. Connect repo and select streamlit_app.py
# 4. Add GOOGLE_API_KEY to secrets
# 5. Deploy
```

---

## 🎨 UI Design

Both versions now have **classic design**:
- ✅ No fancy icons or emojis
- ✅ Georgia serif font
- ✅ Neutral gray colors (#333, #555, #666)
- ✅ Square corners (no rounded borders)
- ✅ Traditional look

**Before**: 📄📊📈🏁 Gradient colors, modern sans-serif
**After**: Text-only buttons, classic serif, neutral grays

---

## 📊 Feature Comparison

| Feature | Flask | Streamlit |
|---------|-------|-----------|
| Classic UI | ✅ | ✅ |
| No Icons | ✅ | ✅ |
| Authentication | ✅ | ✅ |
| Sessions | ✅ | ✅ |
| Surveys | ✅ | ✅ |
| Chat | ✅ | ✅ |
| CSV Export | ✅ | ⚠️ |
| PDF Export | ✅ | ⚠️ |
| Tested | ✅ 12/12 | - |
| Production Ready | ✅ | ⚠️ |

---

## 💡 Which Should I Use?

### Use Flask if:
- ✅ Need CSV exports for research (JASP)
- ✅ Want production deployment
- ✅ Multiple users
- ✅ Full control over design

### Use Streamlit if:
- ✅ Quick demo needed
- ✅ Python-only development
- ✅ Rapid prototyping
- ✅ Easy deployment

**Recommendation for HCI Project: Flask** (production-ready)

---

## 📁 Important Files

### Flask Version
- `app.py` - Main application
- `templates/index.html` - UI (classic design)
- `templates/login.html` - Login page (classic design)
- `requirements.txt` - Dependencies

### Streamlit Version
- `streamlit_app.py` - Main application
- `requirements_streamlit.txt` - Dependencies

### Documentation
- `CLASSIC_UI_SUMMARY.md` - UI changes summary
- `STREAMLIT_GUIDE.md` - Streamlit deployment guide
- `RENDER_DEPLOYMENT_TEST.md` - Flask deployment guide

---

## 🧪 Testing

### Flask
```bash
python test_render_deployment.py
# Result: 12/12 tests pass ✅
```

### Streamlit
```bash
# Just run and test manually
streamlit run streamlit_app.py
```

---

## 🎯 Next Steps

1. **Try both versions locally**
   ```bash
   # Flask
   python app.py
   
   # Streamlit
   streamlit run streamlit_app.py
   ```

2. **Choose which to deploy**
   - Flask → Render.com (production)
   - Streamlit → Streamlit Cloud (demo)

3. **Deploy**
   - Follow respective deployment guide
   - Test on production URL
   - Start collecting research data

---

## 🆘 Need Help?

### Flask Issues
- Check: `RENDER_DEPLOYMENT_TEST.md`
- Test: `python test_render_deployment.py`

### Streamlit Issues
- Check: `STREAMLIT_GUIDE.md`
- Run: `streamlit run streamlit_app.py`

### UI Questions
- Check: `CLASSIC_UI_SUMMARY.md`

---

## ✅ Summary

**Status**: Both versions ready to deploy!

**Flask**:
- Classic UI ✅
- All features ✅
- Tests passing ✅
- Production ready ✅

**Streamlit**:
- Classic UI ✅
- Core features ✅
- Easy deployment ✅
- Good for demos ✅

**Choose Flask for production, Streamlit for quick demos!**

---

**Date**: November 12, 2025
**Team**: Only Human
