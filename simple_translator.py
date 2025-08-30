from transformers import pipeline

def create_translator():
    """Create a simple translator using pre-trained models"""
    try:
        # Initialize translators for available language pairs
        translators = {
            'hi-en': pipeline("translation", model="Helsinki-NLP/opus-mt-hi-en", device=-1),
            'en-hi': pipeline("translation", model="Helsinki-NLP/opus-mt-en-hi", device=-1)
        }
        print("Translators initialized successfully!")
        return translators
    except Exception as e:
        print(f"Error creating translators: {e}")
        return {}

def translate_text(translators, text, src_lang, tgt_lang):
    """Translate text between supported languages"""
    lang_pair = f"{src_lang}-{tgt_lang}"
    
    if lang_pair not in translators:
        if src_lang == "hi" and tgt_lang == "or":
            # Hindi to Odia via English
            if 'hi-en' in translators:
                en_result = translators['hi-en'](text)
                english_text = en_result[0]['translation_text']
                return f"Via English: {english_text} (Hindi->Odia not directly available)"
        elif src_lang == "en" and tgt_lang == "or":
            return "English to Odia translation not available in base models"
        else:
            return f"Translation pair {lang_pair} not available"
    
    try:
        result = translators[lang_pair](text)
        return result[0]['translation_text']
    except Exception as e:
        return f"Translation error: {e}"

if __name__ == "__main__":
    print("Simple Multilingual Translator")
    print("===============================")
    
    # Create translators
    translators = create_translator()
    
    if not translators:
        print("Could not initialize translators. Exiting.")
        exit(1)
    
    # Test cases
    test_cases = [
        ("भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।", "hi", "en", "Hindi to English"),
        ("India should be a global leader in technology.", "en", "hi", "English to Hindi"),
        ("भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।", "hi", "or", "Hindi to Odia (via English)"),
        ("India should be a global leader in technology.", "en", "or", "English to Odia"),
    ]
    
    for text, src, tgt, description in test_cases:
        print(f"\n{description}:")
        print(f"Input: {text}")
        result = translate_text(translators, text, src, tgt)
        print(f"Output: {result}")
        print("-" * 60)
