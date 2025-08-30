#!/usr/bin/env python3
"""
Test script for Amarendra-2025/english-hindi-odia-translator model
"""

import sys
import os
sys.path.append('src')

def test_huggingface_model():
    """Test the deployed Hugging Face model"""
    
    print("🤗 Testing Amarendra-2025/english-hindi-odia-translator")
    print("=" * 60)
    
    try:
        from transformers import MarianTokenizer, MarianMTModel
        
        model_name = "Amarendra-2025/english-hindi-odia-translator"
        print(f"📥 Loading model: {model_name}")
        
        # Load model and tokenizer
        tokenizer = MarianTokenizer.from_pretrained(model_name)
        model = MarianMTModel.from_pretrained(model_name)
        
        print("✅ Model loaded successfully from Hugging Face!")
        
        # Test cases
        test_texts = [
            "Hello, how are you?",
            "Good morning, have a nice day!",
            "India should be a global leader in technology.",
            "Thank you very much for your help.",
            "Welcome to India. This is a beautiful country."
        ]
        
        print("\n🇮🇳 Testing Hindi Translations:")
        print("=" * 40)
        
        for text in test_texts:
            # Hindi translation
            hindi_input = f"<2hin> {text}"
            inputs = tokenizer([hindi_input], return_tensors="pt", max_length=256, truncation=True, padding=True)
            
            outputs = model.generate(
                **inputs,
                max_length=256,
                num_beams=4,
                early_stopping=True,
                do_sample=False,
                repetition_penalty=1.2
            )
            
            hindi_translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Clean output
            hindi_translation = hindi_translation.replace(hindi_input, "").strip()
            if hindi_translation.startswith("<2hin>"):
                hindi_translation = hindi_translation[6:].strip()
            
            print(f"English: {text}")
            print(f"Hindi:   {hindi_translation}")
            print("-" * 40)
        
        print("\n🇮🇳 Testing Odia Translations:")
        print("=" * 40)
        
        for text in test_texts:
            # Odia translation
            odia_input = f"<2ori> {text}"
            inputs = tokenizer([odia_input], return_tensors="pt", max_length=256, truncation=True, padding=True)
            
            outputs = model.generate(
                **inputs,
                max_length=256,
                num_beams=4,
                early_stopping=True,
                do_sample=False,
                repetition_penalty=1.2
            )
            
            odia_translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Clean output
            odia_translation = odia_translation.replace(odia_input, "").strip()
            if odia_translation.startswith("<2ori>"):
                odia_translation = odia_translation[6:].strip()
            
            print(f"English: {text}")
            print(f"Odia:    {odia_translation}")
            print("-" * 40)
        
        print("\n✅ Hugging Face model test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error testing Hugging Face model: {e}")
        return False

def test_integrated_translator():
    """Test the integrated translator with Hub support"""
    
    print("\n🔧 Testing Integrated Translator:")
    print("=" * 40)
    
    try:
        from english_to_indic import EnglishToIndicTranslator
        
        # Initialize with Hub support
        translator = EnglishToIndicTranslator(use_hub=True)
        
        test_texts = [
            "Hello, how are you?",
            "Good morning!",
            "India is beautiful."
        ]
        
        for text in test_texts:
            print(f"\nEnglish: {text}")
            
            # Test Hindi
            hindi_result = translator.translate_to_hindi(text)
            print(f"Hindi:   {hindi_result}")
            
            # Test Odia
            odia_result = translator.translate_to_odia(text)
            print(f"Odia:    {odia_result}")
            
            print("-" * 30)
        
        print("✅ Integrated translator test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Error testing integrated translator: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Starting Hugging Face Model Tests")
    print("=" * 60)
    
    # Test 1: Direct Hugging Face model
    success1 = test_huggingface_model()
    
    # Test 2: Integrated translator
    success2 = test_integrated_translator()
    
    print("\n📊 Test Results:")
    print("=" * 30)
    print(f"Direct HF Model: {'✅ PASS' if success1 else '❌ FAIL'}")
    print(f"Integrated Translator: {'✅ PASS' if success2 else '❌ FAIL'}")
    
    if success1 and success2:
        print("\n🎉 All tests passed! Your model is ready for deployment!")
    else:
        print("\n⚠️  Some tests failed. Check the error messages above.")
