from transformers import MarianTokenizer, MarianMTModel, pipeline
import os

# Language code mappings for different models
INDICTRANS_LANG_MAP = {
    "en": "eng_Latn",
    "hi": "hin_Deva",
    "or": "ori_Orya",
    "od": "ori_Orya"
}

HELSINKI_LANG_MAP = {
    "en": "eng",
    "hi": "hin", 
    "or": "ori",
    "od": "ori"
}

class IndicTranslator:
    def __init__(self, model_path="./models/fine_tuned_model"):
        self.model_path = model_path
        self.model = None
        self.tokenizer = None
        self.pipelines = {}
        
        # Try to load fine-tuned model first
        if os.path.exists(model_path):
            try:
                print(f"Loading fine-tuned model from {model_path}")
                self.tokenizer = MarianTokenizer.from_pretrained(model_path)
                self.model = MarianMTModel.from_pretrained(model_path)
                print("Fine-tuned model loaded successfully!")
                return
            except Exception as e:
                print(f"Could not load fine-tuned model: {e}")
        
        # Fallback to pre-trained IndicTrans2 models
        print("Using pre-trained IndicTrans2 models...")
        self._initialize_indictrans_pipelines()

    def _initialize_indictrans_pipelines(self):
        """Initialize IndicTrans2 pipelines"""
        try:
            # English to Indian languages
            print("Loading IndicTrans2 English→Indic pipeline...")
            self.pipelines['en-indic'] = pipeline(
                "translation", 
                model="ai4bharat/indictrans2-en-indic-1B",
                device=-1  # Use CPU
            )
            
            # Indian languages to English  
            print("Loading IndicTrans2 Indic→English pipeline...")
            self.pipelines['indic-en'] = pipeline(
                "translation",
                model="ai4bharat/indictrans2-indic-en-1B", 
                device=-1  # Use CPU
            )
            
            print("IndicTrans2 pipelines loaded successfully!")
            
        except Exception as e:
            print(f"Error loading IndicTrans2: {e}")
            # Fallback to Helsinki models
            self._initialize_helsinki_pipelines()

    def _initialize_helsinki_pipelines(self):
        """Fallback to Helsinki models"""
        try:
            print("Falling back to Helsinki models...")
            self.pipelines['hi-en'] = pipeline("translation", model="Helsinki-NLP/opus-mt-hi-en", device=-1)
            self.pipelines['en-hi'] = pipeline("translation", model="Helsinki-NLP/opus-mt-en-hi", device=-1)
            print("Helsinki pipelines loaded!")
        except Exception as e:
            print(f"Error loading Helsinki models: {e}")

    def translate(self, text: str, src_lang: str, tgt_lang: str, context: str = "casual") -> str:
        if self.model is not None:
            return self._translate_with_fine_tuned_model(text, src_lang, tgt_lang)
        else:
            return self._translate_with_pipelines(text, src_lang, tgt_lang)

    def _translate_with_fine_tuned_model(self, text: str, src_lang: str, tgt_lang: str) -> str:
        """Use fine-tuned model for translation"""
        try:
            # Format input based on model type
            config_path = os.path.join(self.model_path, "config.json")
            if os.path.exists(config_path):
                # Determine if it's IndicTrans2 or Helsinki model based on vocab size
                if "indictrans" in str(self.model.config).lower():
                    target_code = INDICTRANS_LANG_MAP.get(tgt_lang, "ori_Orya")
                else:
                    target_code = HELSINKI_LANG_MAP.get(tgt_lang, "ori")
            else:
                target_code = HELSINKI_LANG_MAP.get(tgt_lang, "ori")
            
            input_text = f">>{target_code}<< {text}"
            print(f"Fine-tuned input: {input_text}")
            
            inputs = self.tokenizer([input_text], return_tensors="pt", max_length=256, truncation=True, padding=True)
            
            outputs = self.model.generate(
                **inputs,
                max_length=256,
                num_beams=4,
                early_stopping=True,
                do_sample=False
            )
            
            translation = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Remove input text from output if present
            if input_text in translation:
                translation = translation.replace(input_text, "").strip()
            
            return translation if translation else "Translation failed"
            
        except Exception as e:
            print(f"Fine-tuned model error: {e}")
            return f"Error: {e}"

    def _translate_with_pipelines(self, text: str, src_lang: str, tgt_lang: str) -> str:
        """Use pipeline models for translation"""
        try:
            # For IndicTrans2 models
            if 'en-indic' in self.pipelines and src_lang == "en" and tgt_lang in ["hi", "or", "od"]:
                # English to Indian language
                # IndicTrans2 expects language codes in the input
                if tgt_lang in ["or", "od"]:
                    input_text = f"<2ori> {text}"
                elif tgt_lang == "hi":
                    input_text = f"<2hin> {text}"
                else:
                    input_text = text
                
                result = self.pipelines['en-indic'](input_text)
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['translation_text']
                return str(result)
                
            elif 'indic-en' in self.pipelines and src_lang in ["hi", "or", "od"] and tgt_lang == "en":
                # Indian language to English
                result = self.pipelines['indic-en'](text)
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['translation_text']
                return str(result)
            
            # For Helsinki models (fallback)
            elif f"{src_lang}-{tgt_lang}" in self.pipelines:
                result = self.pipelines[f"{src_lang}-{tgt_lang}"](text)
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['translation_text']
                return str(result)
            
            # Multi-step translation
            elif src_lang == "hi" and tgt_lang in ["or", "od"]:
                # Hindi → English → Odia (not direct, so just Hindi → English)
                if 'indic-en' in self.pipelines:
                    en_result = self.pipelines['indic-en'](text)
                    english_text = en_result[0]['translation_text'] if isinstance(en_result, list) else str(en_result)
                    return f"[Via English]: {english_text}"
                elif 'hi-en' in self.pipelines:
                    en_result = self.pipelines['hi-en'](text)
                    english_text = en_result[0]['translation_text'] if isinstance(en_result, list) else str(en_result)
                    return f"[Via English]: {english_text}"
            
            return f"Translation not available for {src_lang} → {tgt_lang}"
            
        except Exception as e:
            print(f"Pipeline translation error: {e}")
            return f"Error: Could not translate '{text}'"

if __name__ == "__main__":
    print("=== IndicTrans2 MultiLingual Translator ===")
    translator = IndicTranslator()
    
    # Test cases
    test_cases = [
        ("भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।", "hi", "or", "Hindi to Odia"),
        ("India should be a global leader in technology.", "en", "hi", "English to Hindi"),
        ("India should be a global leader in technology.", "en", "or", "English to Odia"),
        ("भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।", "hi", "en", "Hindi to English"),
    ]
    
    for text, src, tgt, description in test_cases:
        print(f"\n{description}:")
        print(f"Input: {text}")
        result = translator.translate(text, src, tgt)
        print(f"Output: {result}")
        print("-" * 60)
