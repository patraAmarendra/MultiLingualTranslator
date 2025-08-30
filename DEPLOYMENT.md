# 🚀 Deployment Guide for English to Hindi/Odia Translator

## 📋 Overview

Your ML translation project needs to be split between frontend (static) and backend (API with models) for free deployment.

## 🎯 Deployment Strategy

### **Frontend → Netlify (Free)**

- Static HTML/CSS/JS hosting
- Perfect for your translation UI
- Free tier: Unlimited personal projects

### **Backend → Railway/Render (Free Tier)**

- Python API with ML models
- Free tiers available but limited

---

## 🌐 **Option 1: Netlify + Railway (Recommended)**

### **Step 1: Deploy Frontend to Netlify**

1. **Prepare Frontend:**

   ```bash
   # Copy production frontend
   cp frontend/index-production.html frontend/index.html
   ```

2. **Create Netlify Account:**

   - Go to [netlify.com](https://netlify.com)
   - Sign up with GitHub

3. **Deploy via Git:**

   - Push your code to GitHub
   - Connect Netlify to your GitHub repo
   - Set publish directory: `frontend`
   - Deploy!

4. **Environment Setup:**
   - In Netlify dashboard, go to Site Settings → Environment Variables
   - Add: `API_URL` = `https://your-backend.railway.app`

### **Step 2: Deploy Backend to Railway**

1. **Create Railway Account:**

   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Prepare Backend:**

   ```bash
   # Copy production requirements
   cp requirements-production.txt requirements.txt

   # Copy main production app
   cp main.py app.py
   ```

3. **Deploy:**

   - Create new project in Railway
   - Connect to your GitHub repo
   - Railway auto-detects Python and deploys
   - Get your deployed URL

4. **Update Frontend:**
   - In `frontend/index-production.html`, line 228:
   - Change: `production: 'https://your-backend-api.railway.app'`
   - To: `production: 'https://YOUR-ACTUAL-RAILWAY-URL.railway.app'`

---

## 🌐 **Option 2: Vercel + Render**

### **Frontend → Vercel**

1. Go to [vercel.com](https://vercel.com)
2. Import from GitHub
3. Set root directory: `frontend`

### **Backend → Render**

1. Go to [render.com](https://render.com)
2. Create Web Service from GitHub
3. Set build command: `pip install -r requirements-production.txt`
4. Set start command: `python main.py`

---

## 🌐 **Option 3: GitHub Pages + Hugging Face Spaces**

### **Frontend → GitHub Pages**

1. Push `frontend/` to `gh-pages` branch
2. Enable GitHub Pages in repo settings

### **Backend → Hugging Face Spaces**

1. Create Space at [huggingface.co/spaces](https://huggingface.co/spaces)
2. Upload your Python files
3. Use their free GPU/CPU

---

## ⚙️ **Files for Deployment**

Created for you:

- ✅ `netlify.toml` - Netlify configuration
- ✅ `Procfile` - Railway/Render process file
- ✅ `requirements-production.txt` - Lightweight dependencies
- ✅ `main.py` - Production API server
- ✅ `frontend/index-production.html` - Production-ready frontend

---

## 🔧 **Configuration Steps**

### **1. Update Frontend API URL:**

In `frontend/index-production.html`, line 228:

```javascript
production: "https://YOUR-BACKEND-URL-HERE.railway.app";
```

### **2. Backend CORS Setup:**

Your `main.py` already includes CORS for:

- `*.netlify.app` (Netlify domains)
- `*.vercel.app` (Vercel domains)
- `localhost` (development)

### **3. Environment Variables:**

Set in your hosting platform:

- `PORT` (automatically set by most platforms)
- `API_URL` (for frontend)

---

## 💡 **Free Tier Limitations**

### **Railway Free Tier:**

- ✅ 512MB RAM
- ✅ 1GB storage
- ✅ $5 monthly credit
- ❌ Sleep after 30min inactivity

### **Render Free Tier:**

- ✅ 512MB RAM
- ✅ Builds included
- ❌ Sleep after 15min inactivity
- ❌ Cold start delays

### **Netlify Free Tier:**

- ✅ 100GB bandwidth/month
- ✅ Unlimited sites
- ✅ Custom domains

---

## 🚀 **Quick Start Deployment**

1. **Push to GitHub:**

   ```bash
   git add .
   git commit -m "Prepare for deployment"
   git push origin main
   ```

2. **Deploy Backend (Railway):**

   - Sign up at [railway.app](https://railway.app)
   - Import from GitHub
   - Deploy automatically
   - Copy your app URL

3. **Update Frontend:**

   ```bash
   # Edit frontend/index-production.html line 228
   # Replace with your Railway URL
   ```

4. **Deploy Frontend (Netlify):**

   - Sign up at [netlify.com](https://netlify.com)
   - Drag & drop `frontend/` folder
   - Or connect to GitHub

5. **Test:**
   - Visit your Netlify URL
   - Try translating text
   - Check API status indicator

---

## 🔍 **Troubleshooting**

### **Common Issues:**

1. **"API Offline" Error:**

   - Check if backend URL is correct
   - Verify backend is deployed and running
   - Check CORS configuration

2. **"Translation Failed" Error:**

   - Model might be too large for free tier
   - Check backend logs
   - Try smaller input text

3. **Slow Response:**
   - Free tiers have CPU limitations
   - Consider upgrading for production use

---

## 📈 **Scaling Options**

### **For Production Use:**

- **Railway Pro:** $5/month - No sleep, faster CPU
- **Render Standard:** $7/month - No sleep, more RAM
- **Vercel Pro:** $20/month - More bandwidth
- **AWS/GCP:** More control, pay-per-use

### **Model Optimization:**

- Use smaller models for faster inference
- Implement model caching
- Add request queuing for high traffic

---

## ✅ **Next Steps**

1. Choose your deployment platforms
2. Update the API URL in frontend
3. Deploy and test
4. Share your live translation app!

Your project is now ready for free deployment! 🎉
