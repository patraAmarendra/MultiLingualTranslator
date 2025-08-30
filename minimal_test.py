#!/usr/bin/env python3
# Minimal inference script for multilingual translation

print("Starting minimal inference test...")

# Try basic import
try:
    import sys
    print("Python version:", sys.version)
    
    import torch
    print("PyTorch version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())
    
    print("Importing transformers...")
    from transformers import pipeline
    print("Transformers imported successfully")
    
    # Use a simple pipeline approach instead of loading the model directly
    print("Creating translation pipeline...")
    
    # For Hindi to English translation
    translator_hi_en = pipeline("translation", model="Helsinki-NLP/opus-mt-hi-en", device=-1)  # Use CPU
    print("Hindi-English pipeline created")
    
    # Test translation
    hindi_text = "भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।"
    print(f"Translating: {hindi_text}")
    
    result = translator_hi_en(hindi_text)
    print(f"Translation result: {result}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("Test completed")
