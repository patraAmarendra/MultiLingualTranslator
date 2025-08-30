#!/usr/bin/env python3
"""
Upload your fine-tuned model to Hugging Face Hub
"""

import os
from huggingface_hub import HfApi, login, create_repo
from pathlib import Path
import json

def upload_model_to_hub():
    """Upload fine-tuned model to Hugging Face Hub"""
    
    # Configuration
    model_path = "./models/fine_tuned_model"
    model_name = "english-hindi-odia-translator"  # You can change this
    username = "Amarendra-2025"  # Replace with your Hugging Face username
    
    print("🤗 Hugging Face Model Upload")
    print("=" * 50)
    
    # Check if model exists
    if not os.path.exists(model_path):
        print(f"❌ Model not found at {model_path}")
        print("Please train your model first using: python src/train.py")
        return
    
    print(f"📁 Model found at: {model_path}")
    
    # Step 1: Login to Hugging Face
    print("\n🔑 Step 1: Login to Hugging Face")
    print("Go to: https://huggingface.co/settings/tokens")
    print("Create a new token with 'Write' permissions")
    
    token = input("Enter your Hugging Face token: ").strip()
    
    try:
        login(token=token)
        print("✅ Successfully logged in to Hugging Face!")
    except Exception as e:
        print(f"❌ Login failed: {e}")
        return
    
    # Step 2: Create repository
    repo_id = f"{username}/{model_name}"
    print(f"\n📦 Step 2: Creating repository: {repo_id}")
    
    try:
        api = HfApi()
        create_repo(
            repo_id=repo_id,
            token=token,
            repo_type="model",
            exist_ok=True
        )
        print(f"✅ Repository created: https://huggingface.co/{repo_id}")
    except Exception as e:
        print(f"⚠️  Repository might already exist: {e}")
    
    # Step 3: Create model card
    print("\n📝 Step 3: Creating model card")
    model_card = create_model_card()
    
    with open(os.path.join(model_path, "README.md"), "w", encoding="utf-8") as f:
        f.write(model_card)
    
    # Step 4: Upload model files
    print("\n⬆️  Step 4: Uploading model files")
    
    try:
        api.upload_folder(
            folder_path=model_path,
            repo_id=repo_id,
            token=token,
            commit_message="Upload English→Hindi/Odia fine-tuned model"
        )
        
        print("✅ Model uploaded successfully!")
        print(f"🌍 Your model is now available at: https://huggingface.co/{repo_id}")
        
        # Update local config
        update_deployment_config(repo_id)
        
    except Exception as e:
        print(f"❌ Upload failed: {e}")

def create_model_card():
    """Create a model card for Hugging Face"""
    return """---
language:
- en
- hi
- or
library_name: transformers
license: apache-2.0
tags:
- translation
- english
- hindi
- odia
- indictrans2
- multilingual
datasets:
- custom
metrics:
- bleu
model-index:
- name: English to Hindi/Odia Translator
  results:
  - task:
      type: translation
      name: Translation
    dataset:
      name: English-Odia Custom Dataset
      type: custom
    metrics:
    - type: bleu
      value: TBD
---

# English to Hindi/Odia Translator

Fine-tuned IndicTrans2 model for English → Hindi and English → Odia translation.

## Model Description

This model is based on [ai4bharat/indictrans2-en-indic-1B](https://huggingface.co/ai4bharat/indictrans2-en-indic-1B) and fine-tuned on a custom English-Odia dataset.

## Supported Languages

- **Source:** English (en)
- **Targets:** Hindi (hi), Odia (or)

## Usage

```python
from transformers import MarianTokenizer, MarianMTModel

# Load model and tokenizer
model_name = "YOUR_HF_USERNAME/english-hindi-odia-translator"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)

# Translate to Hindi
text = "Hello, how are you?"
inputs = tokenizer(f"<2hin> {text}", return_tensors="pt")
outputs = model.generate(**inputs)
translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(translation)

# Translate to Odia
inputs = tokenizer(f"<2ori> {text}", return_tensors="pt")
outputs = model.generate(**inputs)
translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(translation)
```

## Training Data

- **Dataset:** Custom English-Odia parallel corpus
- **Size:** 354 sentence pairs
- **Domain:** General conversation and technology

## Training Details

- **Base Model:** ai4bharat/indictrans2-en-indic-1B
- **Training Framework:** Transformers
- **Training Time:** ~3 epochs
- **Hardware:** CPU/GPU

## Performance

The model provides improved translation quality for English→Odia compared to the base model, especially for domain-specific content.

## Limitations

- Limited training data size
- May struggle with very long sentences
- Performance may vary for specialized domains

## License

Apache 2.0

## Citation

If you use this model, please cite:

```bibtex
@misc{english-hindi-odia-translator,
  title={English to Hindi/Odia Translator},
  author={Your Name},
  year={2025},
  url={https://huggingface.co/YOUR_HF_USERNAME/english-hindi-odia-translator}
}
```
"""

def update_deployment_config(repo_id):
    """Update deployment configuration with Hugging Face model"""
    config = {
        "huggingface_model": {
            "repo_id": repo_id,
            "model_type": "fine_tuned",
            "usage": "from_pretrained",
            "deployment_ready": True
        },
        "fallback_model": "ai4bharat/indictrans2-en-indic-1B",
        "updated": "2025-08-30"
    }
    
    with open("./models/deployment_config.json", "w") as f:
        json.dump(config, f, indent=2)
    
    print(f"\n✅ Updated deployment config with model: {repo_id}")

if __name__ == "__main__":
    print("🚀 Before uploading, make sure you have:")
    print("1. Trained your model (python src/train.py)")
    print("2. Hugging Face account created")
    print("3. Write access token from HuggingFace")
    print("\nProceed? (y/n): ", end="")
    
    if input().lower() == 'y':
        upload_model_to_hub()
    else:
        print("Upload cancelled.")
