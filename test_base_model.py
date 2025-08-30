from transformers import MarianTokenizer, MarianMTModel

# Use the original base model instead of our fine-tuned one
base_model_name = "Helsinki-NLP/opus-mt-mul-en"

LANG_CODE_MAP = {
    "en": "eng",
    "hi": "hin", 
    "or": "ori"
}

class Translator:
    def __init__(self, use_base_model=True):
        if use_base_model:
            print("Loading base model from Hugging Face...")
            model_path = base_model_name
        else:
            print("Loading fine-tuned model...")
            model_path = "./models/fine_tuned_model"
            
        try:
            self.tokenizer = MarianTokenizer.from_pretrained(model_path)
            self.model = MarianMTModel.from_pretrained(model_path)
            print(f"Model loaded successfully from {model_path}")
        except Exception as e:
            print(f"Error loading model: {e}")
            raise

    def translate(self, text: str, src_lang: str, tgt_lang: str, context: str = "casual") -> str:
        try:
            # Format input to match training format
            tgt_code = LANG_CODE_MAP.get(tgt_lang, "ori")
            input_text = f">>{tgt_code}<< {text}"
            
            print(f"Input: {input_text}")
            
            inputs = self.tokenizer([input_text], return_tensors="pt", truncation=True, max_length=128)
            
            outputs = self.model.generate(
                **inputs,
                max_length=128,
                num_beams=4,
                early_stopping=True,
                do_sample=False
            )
            
            translation = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            return translation.strip()
            
        except Exception as e:
            print(f"Translation error: {e}")
            return f"Error: Could not translate '{text}'"

if __name__ == "__main__":
    # Test with base model first
    print("=== Testing with Base Model ===")
    translator = Translator(use_base_model=True)
    
    # Test cases
    test_cases = [
        ("भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।", "hi", "or"),
        ("India should be a global leader in technology.", "en", "hi"),
        ("India should be a global leader in technology.", "en", "or"),
    ]
    
    for text, src, tgt in test_cases:
        print(f"\nTranslating: {text}")
        print(f"From {src} to {tgt}")
        result = translator.translate(text, src, tgt)
        print(f"Result: {result}")
        print("-" * 50)
