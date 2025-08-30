# 🚂 RAILWAY DEPLOYMENT - STEP BY STEP

## 1. Wait for Railway CLI Installation

```bash
# Check if installed
railway --version

# If not installed, install again
npm install -g @railway/cli
```

## 2. Login to Railway

```bash
railway login
```

This opens your browser - sign up/login with GitHub.

## 3. Create New Project

```bash
railway init
```

- Choose "Empty Project"
- Name: "hindi-odia-translator"

## 4. Deploy

```bash
railway up
```

## 5. Get Your URL

Railway will provide a URL like:
`https://hindi-odia-translator-production.up.railway.app`

## 6. Test Your API

```bash
# Test health endpoint
curl https://your-railway-url.railway.app/health

# Test translation
curl -X POST "https://your-railway-url.railway.app/translate/hindi" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world"}'
```

## ✅ Railway Benefits:

- Automatic HTTPS
- Environment detection
- Scaling included
- GitHub integration
- $5 free credit monthly
