# 🎨 RENDER DEPLOYMENT - STEP BY STEP

## 1. Push to GitHub

```bash
# Create GitHub repository first at github.com
# Then add remote and push:

git remote add origin https://github.com/YOUR_USERNAME/MultiLingualTranslator.git
git branch -M main
git push -u origin main
```

## 2. Deploy on Render

1. Go to [render.com](https://render.com)
2. Sign up/login with GitHub
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Select "MultiLingualTranslator" repo

## 3. Configure Service

- **Name**: `hindi-odia-translator`
- **Environment**: `Python 3`
- **Build Command**: `pip install -r requirements-production.txt`
- **Start Command**: `python main.py`

## 4. Deploy

Click "Create Web Service"

## 5. Get Your URL

Render provides: `https://hindi-odia-translator.onrender.com`

## 6. Test Your API

```bash
# Test endpoints
curl https://hindi-odia-translator.onrender.com/health
```

## ✅ Render Benefits:

- Free tier: 750 hours/month
- Automatic SSL
- GitHub integration
- Easy scaling
- No credit card required for free tier
