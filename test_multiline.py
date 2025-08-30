#!/usr/bin/env python3
"""
Test script for multi-line translation functionality
"""

import sys
import os
sys.path.append('src')

from english_to_indic import EnglishToIndicTranslator

def test_multiline_translation():
    print("=== Multi-line Translation Test ===\n")
    
    # Initialize translator
    translator = EnglishToIndicTranslator()
    
    # Test cases with various multi-line scenarios
    test_cases = [
        {
            "name": "Single Line",
            "text": "Hello, how are you today?"
        },
        {
            "name": "Two Lines",
            "text": "Good morning!\nHow are you doing today?"
        },
        {
            "name": "Multiple Lines with Empty Lines",
            "text": "Welcome to India.\n\nIt is a beautiful country.\n\nWe hope you enjoy your stay."
        },
        {
            "name": "Paragraph with Line Breaks",
            "text": "India is a diverse country.\nIt has many languages and cultures.\nTechnology is growing rapidly here.\nPeople are very friendly and welcoming."
        },
        {
            "name": "Mixed Content",
            "text": "Introduction:\n\nIndia should be a global leader in technology.\nThe government is investing heavily in digital infrastructure.\n\nConclusion:\nThis will benefit everyone."
        }
    ]
    
    # Test Hindi translations
    print("🇮🇳 HINDI TRANSLATIONS:")
    print("=" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test_case['name']}")
        print("-" * 40)
        print("English:")
        print(f'"""{test_case["text"]}"""')
        print("\nHindi Translation:")
        
        try:
            hindi_result = translator.translate_to_hindi(test_case["text"])
            print(f'"""{hindi_result}"""')
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("=" * 40)
    
    # Test Odia translations
    print("\n\n🇮🇳 ODIA TRANSLATIONS:")
    print("=" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test_case['name']}")
        print("-" * 40)
        print("English:")
        print(f'"""{test_case["text"]}"""')
        print("\nOdia Translation:")
        
        try:
            odia_result = translator.translate_to_odia(test_case["text"])
            print(f'"""{odia_result}"""')
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("=" * 40)

def test_api_endpoints():
    """Test multi-line translation through API simulation"""
    print("\n\n=== API Endpoint Simulation ===")
    
    translator = EnglishToIndicTranslator()
    
    # Simulate API request with multi-line text
    multiline_text = """Hello and welcome to India.

This is a beautiful country with rich culture.
We have many different languages and traditions.

Thank you for visiting us.
Have a wonderful stay!"""
    
    print("Testing API-style multi-line translation:")
    print("Input text:")
    print(f'"""{multiline_text}"""')
    
    print("\nHindi API Response:")
    hindi_result = translator.translate(multiline_text, "hindi")
    print(f'"""{hindi_result}"""')
    
    print("\nOdia API Response:")
    odia_result = translator.translate(multiline_text, "odia")
    print(f'"""{odia_result}"""')

if __name__ == "__main__":
    test_multiline_translation()
    test_api_endpoints()
    print("\n✅ Multi-line translation testing completed!")
