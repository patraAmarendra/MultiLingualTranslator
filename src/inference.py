from transformers import pipeline
import os

class Translator:
    def __init__(self, model_path="./models/fine_tuned_model"):
        """
        Initialize translator with fallback to reliable pipeline models
        """
        self.model_path = model_path
        self.pipelines = {}
        
        print("Initializing MultiLingual Translator...")
        
        # Note: Skipping fine-tuned model due to loading issues
        # If you want to use the fine-tuned model, ensure it was saved properly
        print("Using pre-trained pipeline models for reliable translation")
        
        self._initialize_pipelines()

    def _initialize_pipelines(self):
        """Initialize translation pipelines for available language pairs"""
        try:
            print("Loading Hindi-English translator...")
            self.pipelines['hi-en'] = pipeline("translation", 
                                               model="Helsinki-NLP/opus-mt-hi-en", 
                                               device=-1)  # Use CPU
            
            print("Loading English-Hindi translator...")
            self.pipelines['en-hi'] = pipeline("translation", 
                                               model="Helsinki-NLP/opus-mt-en-hi", 
                                               device=-1)  # Use CPU
            
            print("Translation pipelines initialized successfully!")
            
        except Exception as e:
            print(f"Error initializing pipelines: {e}")
            raise

    def translate(self, text: str, src_lang: str, tgt_lang: str, context: str = "casual") -> str:
        """
        Translate text between supported languages
        
        Args:
            text: Text to translate
            src_lang: Source language code (hi, en)
            tgt_lang: Target language code (hi, en, or)
            context: Translation context (casual, formal) - currently not used
            
        Returns:
            Translated text or error message
        """
        try:
            lang_pair = f"{src_lang}-{tgt_lang}"
            
            # Direct translation if available
            if lang_pair in self.pipelines:
                result = self.pipelines[lang_pair](text)
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['translation_text']
                return str(result)
            
            # Handle special cases
            elif src_lang == "hi" and tgt_lang == "or":
                # Hindi to Odia via English (since direct Hi-Or model not available)
                if 'hi-en' in self.pipelines:
                    en_result = self.pipelines['hi-en'](text)
                    english_text = en_result[0]['translation_text']
                    return f"[Via English]: {english_text}"
                    # Note: For true Odia output, you'd need a specialized model or 
                    # a second translation step from English to Odia
            
            elif src_lang == "en" and tgt_lang == "or":
                return "Direct English to Odia translation not available in base models"
            
            else:
                return f"Translation not supported for {src_lang} -> {tgt_lang}"
                
        except Exception as e:
            print(f"Translation error: {e}")
if __name__ == "__main__":
    print("=== MultiLingual Translator ===")
    translator = Translator()
    
    # Test the problematic case from previous context
    print("\nTesting Hindi to Odia translation:")
    hindi_text = "भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।"
    result = translator.translate(hindi_text, "hi", "or", "formal")
    print(f"Hindi: {hindi_text}")
    print(f"Result: {result}")
    print()
    
    # Test other cases
    print("Testing English to Hindi:")
    result = translator.translate("India should be a global leader in technology.", "en", "hi", "casual")
    print(f"English: India should be a global leader in technology.")
    print(f"Hindi: {result}")
    print()
    
    print("Testing Hindi to English:")
    result = translator.translate(hindi_text, "hi", "en", "formal")
    print(f"Hindi: {hindi_text}")
    print(f"English: {result}")
    print()
    
    print("Testing English to Odia:")
    result = translator.translate("India should be a global leader in technology.", "en", "or", "formal")
    print(f"English: India should be a global leader in technology.")
    print(f"Result: {result}")
    print()
