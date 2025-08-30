# 🤗 Hugging Face Hub Integration Guide

## 📋 Overview

Hugging Face Hub is the best platform for sharing and deploying your fine-tuned translation models. This guide shows you how to upload, share, and use your English→Hindi/Odia model.

## 🚀 Benefits of Using Hugging Face Hub

✅ **Free Model Hosting** - No storage costs  
✅ **Global CDN** - Fast downloads worldwide  
✅ **Version Control** - Track model versions  
✅ **Easy Integration** - Direct loading in code  
✅ **Community Sharing** - Share with others  
✅ **Professional Deployment** - Production-ready

---

## 🛠️ Setup Instructions

### Step 1: Create Hugging Face Account

1. Go to [huggingface.co](https://huggingface.co)
2. Sign up for free account
3. Go to Settings → Access Tokens
4. Create token with **Write** permissions

### Step 2: Install Required Packages

```bash
# Install Hugging Face Hub
C:/Users/amare/Projects/MultiLingualTranslator/venv/Scripts/python.exe -m pip install huggingface_hub

# Update requirements
echo "huggingface_hub>=0.17.0" >> requirements.txt
```

### Step 3: Train Your Model (if not done)

```bash
# Train your fine-tuned model
C:/Users/amare/Projects/MultiLingualTranslator/venv/Scripts/python.exe src/train.py
```

---

## 📤 Upload Your Model to Hub

### Method 1: Using Upload Script (Recommended)

```bash
# Run the upload script
C:/Users/amare/Projects/MultiLingualTranslator/venv/Scripts/python.exe upload_to_hub.py
```

**What the script does:**

1. ✅ Login to Hugging Face with your token
2. ✅ Create model repository
3. ✅ Generate professional model card
4. ✅ Upload all model files
5. ✅ Update deployment configuration

### Method 2: Manual Upload

```python
from huggingface_hub import HfApi, login

# Login
login(token="your_token_here")

# Upload
api = HfApi()
api.upload_folder(
    folder_path="./models/fine_tuned_model",
    repo_id="your-username/english-hindi-odia-translator",
    commit_message="Upload fine-tuned model"
)
```

---

## 📥 Download and Use Models

### Method 1: Direct Loading (Production)

```python
from transformers import MarianTokenizer, MarianMTModel

# Load your uploaded model
model_name = "your-username/english-hindi-odia-translator"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)

# Use the model
text = "Hello, how are you?"
inputs = tokenizer(f"<2hin> {text}", return_tensors="pt")
outputs = model.generate(**inputs)
translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
```

### Method 2: Using Download Script

```bash
# Download and test model
C:/Users/amare/Projects/MultiLingualTranslator/venv/Scripts/python.exe download_from_hub.py
```

### Method 3: Integrated in Your App

Your translator already supports Hub loading:

```python
from src.english_to_indic import EnglishToIndicTranslator

# Will auto-load from Hub if configured
translator = EnglishToIndicTranslator(use_hub=True)
```

---

## 🔧 Configuration for Deployment

### Update Deployment Config

After uploading, create `models/deployment_config.json`:

```json
{
  "huggingface_model": {
    "repo_id": "your-username/english-hindi-odia-translator",
    "model_type": "fine_tuned",
    "usage": "from_pretrained",
    "deployment_ready": true
  },
  "fallback_model": "ai4bharat/indictrans2-en-indic-1B"
}
```

### Update Production Code

In `main.py` (production API):

```python
# Add environment variable support
import os
HF_MODEL_ID = os.environ.get("HF_MODEL_ID", "your-username/english-hindi-odia-translator")

# Use in translator initialization
translator = EnglishToIndicTranslator(use_hub=True)
```

---

## 🌐 Integration with Deployment Platforms

### Railway/Render Environment Variables

Set in your platform dashboard:

```bash
HF_MODEL_ID=your-username/english-hindi-odia-translator
HF_TOKEN=your_token_here  # Optional, for private models
```

### Netlify Frontend Update

In `frontend/index-production.html`:

```javascript
// Models are loaded automatically from Hub
// No frontend changes needed!
```

---

## 📊 Model Sharing & Visibility

### Public Model Benefits

✅ Community can discover and use  
✅ Appears in Hugging Face search  
✅ Gets model card with usage examples  
✅ Automatic documentation

### Private Model (Pro Feature)

✅ Only you can access  
✅ Requires authentication token  
✅ Good for proprietary models

---

## 🧪 Testing Your Hub Model

### Test Script

```python
# Test your uploaded model
from transformers import pipeline

# Create translation pipeline
translator = pipeline(
    "translation",
    model="your-username/english-hindi-odia-translator"
)

# Test translations
test_cases = [
    "<2hin> Hello, how are you?",
    "<2ori> Good morning!",
    "<2hin> India is beautiful."
]

for text in test_cases:
    result = translator(text)
    print(f"Input: {text}")
    print(f"Output: {result[0]['translation_text']}")
    print("-" * 30)
```

---

## 📈 Best Practices

### 1. Model Card Quality

- ✅ Clear description of capabilities
- ✅ Usage examples
- ✅ Training data information
- ✅ Performance metrics
- ✅ Limitations and biases

### 2. Versioning

```bash
# Tag versions for releases
git tag v1.0.0
git push origin v1.0.0

# Upload with version
api.upload_folder(
    folder_path="./models/fine_tuned_model",
    repo_id="your-username/english-hindi-odia-translator",
    revision="v1.0.0"
)
```

### 3. Model Size Optimization

```python
# Optimize for deployment
from transformers import MarianMTModel

model = MarianMTModel.from_pretrained("./models/fine_tuned_model")

# Convert to half precision (smaller size)
model.half()

# Save optimized version
model.save_pretrained("./models/optimized_model")
```

---

## 🔍 Monitoring and Analytics

### Model Downloads

- View download stats in Hugging Face dashboard
- Track usage with model API calls
- Monitor community feedback

### Performance Tracking

```python
# Add logging to track model performance
import logging

logger = logging.getLogger(__name__)

def translate_with_logging(text, target_lang):
    start_time = time.time()
    result = translator.translate(text, target_lang)
    end_time = time.time()

    logger.info(f"Translation took {end_time - start_time:.2f}s")
    logger.info(f"Input length: {len(text)} chars")
    logger.info(f"Output length: {len(result)} chars")

    return result
```

---

## 🎯 Example: Complete Workflow

```bash
# 1. Train model
python src/train.py

# 2. Upload to Hub
python upload_to_hub.py

# 3. Update deployment config
# Edit models/deployment_config.json

# 4. Deploy to production
# Push to Railway/Render

# 5. Test production deployment
curl -X POST "https://your-app.railway.app/translate/hindi" \
     -H "Content-Type: application/json" \
     -d '{"text": "Hello world"}'
```

Your model is now professionally deployed and shareable! 🎉

---

## 📞 Support

- **Hugging Face Docs:** [huggingface.co/docs](https://huggingface.co/docs)
- **Community Forum:** [discuss.huggingface.co](https://discuss.huggingface.co)
- **Model Issues:** Create issues in your model repo
