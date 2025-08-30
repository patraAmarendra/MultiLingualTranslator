# 🎨 Render Deployment Guide

## Step 1: Push to GitHub (if not already done)

```bash
# Initialize git repository
git init
git add .
git commit -m "Initial commit - Hindi/Odia translator"

# Push to GitHub
git remote add origin https://github.com/yourusername/MultiLingualTranslator.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy on Render

1. Go to [render.com](https://render.com)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:

### Basic Settings:

- **Name**: `hindi-odia-translator`
- **Environment**: `Python 3`
- **Region**: Choose closest to your users
- **Branch**: `main`

### Build & Deploy:

- **Build Command**: `pip install -r requirements-production.txt`
- **Start Command**: `python main.py`

### Environment Variables:

- **PORT**: `10000` (auto-set by Render)
- **PYTHON_VERSION**: `3.10.0`

## Step 3: Deploy

Click "Create Web Service" - Render will:

- Clone your repository
- Install dependencies
- Start your FastAPI server
- Provide HTTPS URL

## ✅ Render Features:

- Free tier available
- Automatic SSL certificates
- GitHub integration
- Easy scaling
- Built-in monitoring

## 🔗 After Deployment:

1. Render provides URL like: `https://hindi-odia-translator.onrender.com`
2. Test: `https://hindi-odia-translator.onrender.com/health`
3. Update frontend with this URL

## 💰 Pricing:

- Free tier: 750 hours/month
- Paid plans start at $7/month
