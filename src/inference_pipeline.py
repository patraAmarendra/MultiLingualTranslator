from transformers import pipeline, MarianTokenizer, MarianMTModel
import os

LANG_CODE_MAP = {
    "en": "eng",
    "hi": "hin",
    "or": "ori"
}

class Translator:
    def __init__(self, model_path="./models/fine_tuned_model"):
        self.model_path = model_path
        self.use_pipeline = True
        self.fine_tuned_model = None
        self.fine_tuned_tokenizer = None
        self.pipelines = {}
        
        # Try to load fine-tuned model (but don't fail if it doesn't work)
        if os.path.exists(model_path):
            try:
                print(f"Attempting to load fine-tuned model from {model_path}")
                # Skip fine-tuned model for now since it's hanging
                # self.fine_tuned_tokenizer = MarianTokenizer.from_pretrained(model_path)
                # self.fine_tuned_model = MarianMTModel.from_pretrained(model_path)
                # self.use_pipeline = False
                print("Skipping fine-tuned model, using pipeline approach")
            except Exception as e:
                print(f"Could not load fine-tuned model: {e}")
                print("Falling back to pipeline approach with base models")
        
        # Initialize pipelines for different language pairs
        if self.use_pipeline:
            self._initialize_pipelines()

    def _initialize_pipelines(self):
        """Initialize translation pipelines for different language pairs"""
        try:
            # Hindi to English
            print("Loading Hindi-English pipeline...")
            self.pipelines['hi-en'] = pipeline("translation", model="Helsinki-NLP/opus-mt-hi-en", device=-1)
            print("Hindi-English pipeline initialized")
            
            # English to Hindi  
            print("Loading English-Hindi pipeline...")
            self.pipelines['en-hi'] = pipeline("translation", model="Helsinki-NLP/opus-mt-en-hi", device=-1)
            print("English-Hindi pipeline initialized")
            
        except Exception as e:
            print(f"Error initializing pipelines: {e}")

    def translate(self, text: str, src_lang: str, tgt_lang: str, context: str = "casual") -> str:
        return self._translate_with_pipeline(text, src_lang, tgt_lang)

    def _translate_with_pipeline(self, text: str, src_lang: str, tgt_lang: str) -> str:
        """Translate using Hugging Face pipelines"""
        try:
            lang_pair = f"{src_lang}-{tgt_lang}"
            
            if lang_pair in self.pipelines:
                result = self.pipelines[lang_pair](text)
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['translation_text']
                else:
                    return str(result)
            else:
                # For unsupported language pairs, try multi-step translation
                if src_lang == "hi" and tgt_lang == "or":
                    # Hindi -> English (Odia not available in these models)
                    if 'hi-en' in self.pipelines:
                        en_result = self.pipelines['hi-en'](text)
                        if isinstance(en_result, list) and len(en_result) > 0:
                            english_text = en_result[0]['translation_text']
                            return f"[Via English]: {english_text} (Direct Hindi->Odia not available)"
                
                elif src_lang == "en" and tgt_lang == "or":
                    # English -> Odia not directly available
                    return f"English to Odia translation not available in base models"
                
                return f"Translation not available for {src_lang} -> {tgt_lang}"
                
        except Exception as e:
            print(f"Pipeline translation error: {e}")
            return f"Error: Could not translate '{text}'"

if __name__ == "__main__":
    print("=== MultiLingual Translator (Pipeline Version) ===")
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
    print(f"Result: {result}")
    print()
    
    print("Testing Hindi to English:")
    result = translator.translate(hindi_text, "hi", "en", "formal")
    print(f"Result: {result}")
    print()
    
    print("Testing English to Odia:")
    result = translator.translate("India should be a global leader in technology.", "en", "or", "formal")
    print(f"Result: {result}")
    print()
