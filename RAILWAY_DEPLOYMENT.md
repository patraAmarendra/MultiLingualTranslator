# 🚂 Railway Deployment Guide

## Step 1: Install Railway CLI

```bash
# Install Railway CLI
npm install -g @railway/cli

# Or using curl (alternative)
curl -fsSL https://railway.app/install.sh | sh
```

## Step 2: Login to Railway

```bash
railway login
```

This will open your browser to authenticate with Railway.

## Step 3: Initialize Railway Project

```bash
# In your project directory
railway init

# Select "Empty Project"
# Name it something like "hindi-odia-translator"
```

## Step 4: Configure Environment

```bash
# Set production requirements
railway env set REQUIREMENTS_FILE=requirements-production.txt

# Optional: Set Python version
railway env set PYTHON_VERSION=3.10
```

## Step 5: Deploy!

```bash
# Deploy your project
railway up

# Or link to existing project
railway link
railway up
```

## ✅ Railway automatically:

- Detects your Python project
- Installs dependencies from requirements-production.txt
- Uses your Procfile configuration
- Provides HTTPS domain
- Handles scaling

## 🔗 After Deployment:

1. Railway will provide a URL like: `https://your-app-name.up.railway.app`
2. Test your API: `https://your-app-name.up.railway.app/health`
3. Update your frontend with this URL

## 💰 Pricing:

- Free tier: $5 credit monthly
- Pay-as-you-go: ~$0.000463/GB-hour
- Perfect for ML model hosting!
