#!/usr/bin/env python3
"""
Download and use model from Hugging Face Hub
"""

import os
import sys
sys.path.append('src')

from huggingface_hub import hf_hub_download, snapshot_download
from transformers import MarianTokenizer, MarianMTModel
import json

class HuggingFaceModelManager:
    """Manage models from Hugging Face Hub"""
    
    def __init__(self):
        self.local_model_path = "./models/fine_tuned_model"
        self.config_path = "./models/deployment_config.json"
        self.fallback_model = "ai4bharat/indictrans2-en-indic-1B"
        
    def load_deployment_config(self):
        """Load deployment configuration"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {}
    
    def download_from_hub(self, repo_id, force_download=False):
        """Download model from Hugging Face Hub"""
        print(f"📥 Downloading model from: {repo_id}")
        
        try:
            # Download entire model repository
            snapshot_download(
                repo_id=repo_id,
                local_dir=self.local_model_path,
                force_download=force_download
            )
            print(f"✅ Model downloaded to: {self.local_model_path}")
            return True
            
        except Exception as e:
            print(f"❌ Download failed: {e}")
            return False
    
    def load_model_from_hub(self, repo_id=None):
        """Load model directly from Hub or local cache"""
        
        # Check deployment config
        config = self.load_deployment_config()
        if not repo_id and 'huggingface_model' in config:
            repo_id = config['huggingface_model']['repo_id']
        
        if not repo_id:
            print("❌ No Hugging Face model specified")
            return None, None
        
        print(f"🤗 Loading model from Hub: {repo_id}")
        
        try:
            # Load directly from Hub (cached automatically)
            tokenizer = MarianTokenizer.from_pretrained(repo_id)
            model = MarianMTModel.from_pretrained(repo_id)
            
            print("✅ Model loaded successfully from Hugging Face Hub!")
            return model, tokenizer
            
        except Exception as e:
            print(f"❌ Failed to load from Hub: {e}")
            print(f"🔄 Trying fallback model: {self.fallback_model}")
            
            try:
                tokenizer = MarianTokenizer.from_pretrained(self.fallback_model)
                model = MarianMTModel.from_pretrained(self.fallback_model)
                print("✅ Fallback model loaded!")
                return model, tokenizer
            except Exception as e2:
                print(f"❌ Fallback also failed: {e2}")
                return None, None
    
    def test_model(self, model, tokenizer):
        """Test the loaded model"""
        test_texts = [
            "Hello, how are you?",
            "India is a beautiful country.",
            "Good morning, have a nice day!"
        ]
        
        print("\n🧪 Testing Model:")
        print("=" * 50)
        
        for text in test_texts:
            print(f"\nEnglish: {text}")
            
            # Test Hindi
            hindi_input = f"<2hin> {text}"
            inputs = tokenizer([hindi_input], return_tensors="pt")
            outputs = model.generate(**inputs, max_length=256, num_beams=4)
            hindi_translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Clean output
            hindi_translation = hindi_translation.replace(hindi_input, "").strip()
            print(f"Hindi:   {hindi_translation}")
            
            # Test Odia
            odia_input = f"<2ori> {text}"
            inputs = tokenizer([odia_input], return_tensors="pt")
            outputs = model.generate(**inputs, max_length=256, num_beams=4)
            odia_translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Clean output
            odia_translation = odia_translation.replace(odia_input, "").strip()
            print(f"Odia:    {odia_translation}")
            
            print("-" * 30)

def main():
    """Main function to demonstrate Hub usage"""
    manager = HuggingFaceModelManager()
    
    print("🤗 Hugging Face Model Manager")
    print("=" * 50)
    
    # Option 1: Load model directly from Hub
    print("\n1. Loading model from Hugging Face Hub...")
    model, tokenizer = manager.load_model_from_hub()
    
    if model and tokenizer:
        # Test the model
        manager.test_model(model, tokenizer)
    
    # Option 2: Download model to local directory
    print("\n2. Download model for offline use? (y/n): ", end="")
    if input().lower() == 'y':
        config = manager.load_deployment_config()
        if 'huggingface_model' in config:
            repo_id = config['huggingface_model']['repo_id']
            success = manager.download_from_hub(repo_id)
            if success:
                print("✅ Model downloaded for offline use!")
        else:
            repo_id = input("Enter Hugging Face model repo (username/model-name): ")
            success = manager.download_from_hub(repo_id)

if __name__ == "__main__":
    main()
