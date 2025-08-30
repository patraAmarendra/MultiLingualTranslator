#!/usr/bin/env python3
"""
Quick test for Hugging Face model access
"""

print("🤗 Testing Hugging Face Model Access")
print("=" * 50)

try:
    # Test 1: Check transformers
    import transformers
    print(f"✅ Transformers version: {transformers.__version__}")
    
    # Test 2: Check if model exists on Hub
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
    
    model_name = "Amarendra-2025/english-hindi-odia-translator"
    print(f"📥 Trying to access model: {model_name}")
    
    # Just check if we can load the tokenizer (faster)
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    print("✅ Tokenizer loaded successfully!")
    
    # Quick translation test
    test_text = "Hello world"
    inputs = tokenizer(f"<2hin> {test_text}", return_tensors="pt", max_length=128, truncation=True)
    print(f"✅ Tokenizer processed input: {test_text}")
    
    print("\n🎉 Your Hugging Face model is accessible!")
    print(f"🔗 Model URL: https://huggingface.co/{model_name}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\n🔍 Let's check what's available:")
    
    try:
        import transformers
        print(f"  ✅ Transformers: {transformers.__version__}")
    except:
        print("  ❌ Transformers not available")
    
    try:
        import torch
        print(f"  ✅ PyTorch: {torch.__version__}")
    except:
        print("  ❌ PyTorch not available")
