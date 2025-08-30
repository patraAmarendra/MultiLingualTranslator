from transformers import MarianTokenizer, MarianMTModel, pipeline
import os

class EnglishToIndicTranslator:
    """
    Specialized translator for English → Hindi and English → Odia
    """
    def __init__(self, model_path="./models/fine_tuned_model", use_hub=True):
        self.model_path = model_path
        self.use_hub = use_hub
        self.model = None
        self.tokenizer = None
        self.pipelines = {}
        
        print("=== English → Hindi/Odia Translator ===")
        
        # Try loading from Hugging Face Hub first if enabled
        if use_hub:
            if self._load_from_hub():
                return
        
        # Try to load fine-tuned model from local path
        if os.path.exists(model_path):
            try:
                print(f"Loading fine-tuned model from {model_path}")
                self.tokenizer = MarianTokenizer.from_pretrained(model_path)
                self.model = MarianMTModel.from_pretrained(model_path)
                print("✅ Fine-tuned model loaded successfully!")
                return
            except Exception as e:
                print(f"❌ Could not load fine-tuned model: {e}")
        
        # Fallback to pre-trained models
        print("Using pre-trained models for English → Hindi/Odia translation...")
        self._initialize_pretrained_models()

    def _load_from_hub(self):
        """Try loading model from Hugging Face Hub"""
        try:
            # Check if deployment config exists
            config_path = "./models/deployment_config.json"
            if os.path.exists(config_path):
                import json
                with open(config_path, 'r') as f:
                    config = json.load(f)
                
                if 'huggingface_model' in config:
                    repo_id = config['huggingface_model']['repo_id']
                    print(f"🤗 Loading model from Hugging Face Hub: {repo_id}")
                    
                    self.tokenizer = MarianTokenizer.from_pretrained(repo_id)
                    self.model = MarianMTModel.from_pretrained(repo_id)
                    print("✅ Hugging Face model loaded successfully!")
                    return True
            
            # Try common model names if no config
            possible_models = [
                "Amarendra-2025/english-hindi-odia-translator",  # Your fine-tuned model
                "ai4bharat/indictrans2-en-indic-1B",  # Base model
            ]
            
            for model_name in possible_models:
                try:
                    print(f"🤗 Trying Hugging Face model: {model_name}")
                    self.tokenizer = MarianTokenizer.from_pretrained(model_name)
                    self.model = MarianMTModel.from_pretrained(model_name)
                    print(f"✅ Loaded model from Hub: {model_name}")
                    return True
                except:
                    continue
                    
        except Exception as e:
            print(f"❌ Hugging Face Hub loading failed: {e}")
        
        return False

    def _initialize_pretrained_models(self):
        """Initialize pre-trained models for English → Hindi/Odia"""
        try:
            # Try IndicTrans2 first (best for Indian languages)
            print("🔄 Loading IndicTrans2 English→Indic model...")
            self.pipelines['en-indic'] = pipeline(
                "translation", 
                model="ai4bharat/indictrans2-en-indic-1B",
                device=-1  # Use CPU
            )
            print("✅ IndicTrans2 English→Indic loaded!")
            
        except Exception as e:
            print(f"❌ IndicTrans2 failed: {e}")
            # Fallback to Helsinki models
            try:
                print("🔄 Loading Helsinki English→Hindi model...")
                self.pipelines['en-hi'] = pipeline(
                    "translation", 
                    model="Helsinki-NLP/opus-mt-en-hi", 
                    device=-1
                )
                print("✅ English→Hindi model loaded!")
                
                # Note: There's no direct English→Odia in Helsinki models
                print("⚠️  Direct English→Odia not available in Helsinki models")
                
            except Exception as e2:
                print(f"❌ All models failed: {e2}")

    def translate_to_hindi(self, text: str) -> str:
        """Translate English text to Hindi"""
        return self._translate(text, target_lang="hindi")
    
    def translate_to_odia(self, text: str) -> str:
        """Translate English text to Odia"""
        return self._translate(text, target_lang="odia")
    
    def translate(self, text: str, target_lang: str = "hindi") -> str:
        """
        Translate English text to specified target language
        
        Args:
            text: English text to translate
            target_lang: "hindi", "odia", "hi", or "or"
        """
        # Normalize target language
        if target_lang.lower() in ["hindi", "hi", "hin"]:
            return self._translate(text, "hindi")
        elif target_lang.lower() in ["odia", "or", "ori", "od"]:
            return self._translate(text, "odia")
        else:
            return f"❌ Unsupported target language: {target_lang}. Use 'hindi' or 'odia'"

    def _translate(self, text: str, target_lang: str) -> str:
        """Internal translation method"""
        try:
            # Use fine-tuned model if available
            if self.model is not None:
                return self._translate_with_fine_tuned_model(text, target_lang)
            else:
                return self._translate_with_pipelines(text, target_lang)
                
        except Exception as e:
            return f"❌ Translation error: {e}"

    def _translate_with_fine_tuned_model(self, text: str, target_lang: str) -> str:
        """Use fine-tuned model for translation with multi-line support"""
        try:
            # Clean and preprocess multi-line text
            if isinstance(text, str):
                # Handle multi-line text properly
                lines = text.split('\n')
                # Process each line separately if text has multiple meaningful lines
                if len(lines) > 1 and any(line.strip() for line in lines):
                    # For multi-line text, translate line by line and combine
                    translations = []
                    for line in lines:
                        line = line.strip()
                        if line:  # Skip empty lines
                            line_translation = self._translate_single_line(line, target_lang)
                            translations.append(line_translation)
                        else:
                            translations.append("")  # Preserve empty lines
                    return '\n'.join(translations)
                else:
                    # Single line or text with newlines that should be treated as one unit
                    cleaned_text = text.replace('\n', ' ').replace('\r', ' ')
                    cleaned_text = ' '.join(cleaned_text.split())
                    return self._translate_single_line(cleaned_text, target_lang)
            else:
                return self._translate_single_line(str(text), target_lang)
                
        except Exception as e:
            return f"❌ Fine-tuned model error: {e}"

    def _translate_single_line(self, text: str, target_lang: str) -> str:
        """Translate a single line of text"""
        try:
            # Ensure text is not empty
            if not text.strip():
                return ""
            
            # Determine input format based on model type
            if "indictrans" in str(self.model.config).lower():
                # IndicTrans2 format
                if target_lang == "hindi":
                    input_text = f"<2hin> {text.strip()}"
                else:  # odia
                    input_text = f"<2ori> {text.strip()}"
            else:
                # Helsinki/Marian format
                if target_lang == "hindi":
                    input_text = f">>hin<< {text.strip()}"
                else:  # odia
                    input_text = f">>ori<< {text.strip()}"
            
            # Use longer max_length for better handling of longer sentences
            max_length = min(512, len(text.split()) * 8)  # Dynamic length based on input
            max_length = max(max_length, 128)  # Minimum length
            
            inputs = self.tokenizer(
                [input_text], 
                return_tensors="pt", 
                max_length=max_length, 
                truncation=True, 
                padding=True
            )
            
            outputs = self.model.generate(
                **inputs,
                max_length=max_length,
                num_beams=4,
                early_stopping=True,
                do_sample=False,
                repetition_penalty=1.2,
                length_penalty=1.0,
                no_repeat_ngram_size=2  # Prevent repetition
            )
            
            translation = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Clean up output - remove input text if present
            if input_text in translation:
                translation = translation.replace(input_text, "").strip()
            
            # Additional cleanup for IndicTrans2 artifacts
            if translation.startswith("<2hin>") or translation.startswith("<2ori>"):
                translation = translation[6:].strip()
            
            return translation if translation else "❌ Translation failed"
            
        except Exception as e:
            return f"❌ Translation error: {e}"

    def _translate_with_pipelines(self, text: str, target_lang: str) -> str:
        """Use pipeline models for translation with multi-line support"""
        try:
            # Handle multi-line text
            if isinstance(text, str) and '\n' in text:
                lines = text.split('\n')
                if len(lines) > 1 and any(line.strip() for line in lines):
                    # Translate line by line for multi-line text
                    translations = []
                    for line in lines:
                        line = line.strip()
                        if line:
                            line_translation = self._translate_pipeline_single_line(line, target_lang)
                            translations.append(line_translation)
                        else:
                            translations.append("")
                    return '\n'.join(translations)
            
            # Single line text
            cleaned_text = text.replace('\n', ' ').replace('\r', ' ')
            cleaned_text = ' '.join(cleaned_text.split())
            return self._translate_pipeline_single_line(cleaned_text, target_lang)
                
        except Exception as e:
            return f"❌ Pipeline translation error: {e}"

    def _translate_pipeline_single_line(self, text: str, target_lang: str) -> str:
        """Translate single line using pipelines"""
        try:
            if not text.strip():
                return ""
            
            # Use IndicTrans2 if available
            if 'en-indic' in self.pipelines:
                if target_lang == "hindi":
                    input_text = f"<2hin> {text.strip()}"
                else:  # odia
                    input_text = f"<2ori> {text.strip()}"
                
                result = self.pipelines['en-indic'](input_text)
                if isinstance(result, list) and len(result) > 0:
                    translation = result[0]['translation_text']
                    # Clean up IndicTrans2 artifacts
                    if translation.startswith("<2hin>") or translation.startswith("<2ori>"):
                        translation = translation[6:].strip()
                    return translation
                return str(result)
            
            # Use Helsinki models as fallback
            elif target_lang == "hindi" and 'en-hi' in self.pipelines:
                result = self.pipelines['en-hi'](text.strip())
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['translation_text']
                return str(result)
            
            elif target_lang == "odia":
                return "❌ Direct English→Odia not available. Please train a custom model or use IndicTrans2."
            
            else:
                return f"❌ No model available for English → {target_lang}"
                
        except Exception as e:
            return f"❌ Pipeline error: {e}"

    def batch_translate(self, texts: list, target_lang: str = "hindi") -> list:
        """Translate multiple texts"""
        results = []
        for text in texts:
            result = self.translate(text, target_lang)
            results.append(result)
        return results

if __name__ == "__main__":
    # Initialize translator
    translator = EnglishToIndicTranslator()
    
    # Test translations
    test_texts = [
        "India should be a global leader in technology.",
        "Hello, how are you?",
        "The weather is very nice today.",
        "I love learning new languages.",
        "Technology is changing the world rapidly."
    ]
    
    print("\n" + "="*60)
    print("🇬🇧 → 🇮🇳 ENGLISH TO HINDI TRANSLATION")
    print("="*60)
    
    for text in test_texts:
        hindi_result = translator.translate_to_hindi(text)
        print(f"English: {text}")
        print(f"Hindi:   {hindi_result}")
        print("-" * 40)
    
    print("\n" + "="*60)
    print("🇬🇧 → 🇮🇳 ENGLISH TO ODIA TRANSLATION")
    print("="*60)
    
    for text in test_texts:
        odia_result = translator.translate_to_odia(text)
        print(f"English: {text}")
        print(f"Odia:    {odia_result}")
        print("-" * 40)
