"""
Railway-optimized FastAPI app for English to Hindi/Odia translation
Includes all functionality from src/app.py with deployment optimizations
"""
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import sys

app = FastAPI(
    title="English to Hindi/Odia Translator API",
    description="API for translating English text to Hindi and Odia using IndicTrans2",
    version="1.0.0"
)

# CORS for production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Railway handles security
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# Enhanced translator class for Railway with all app.py features
class EnhancedTranslator:
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.ready = False
        self.model_name = None
        
    def initialize(self):
        """Initialize the translator with Hub model and fallback"""
        try:
            from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
            
            # Try user's Hub model first
            model_name = "Amarendra-2025/english-hindi-odia-translator"
            print(f"🤗 Loading model: {model_name}")
            
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
            self.model_name = model_name
            self.ready = True
            print("✅ Hub model loaded successfully!")
            
        except Exception as e:
            print(f"❌ Hub model loading failed: {e}")
            # Fallback to base model
            try:
                model_name = "ai4bharat/indictrans2-en-indic-1B"
                print(f"🔄 Trying fallback model: {model_name}")
                self.tokenizer = AutoTokenizer.from_pretrained(model_name)
                self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
                self.model_name = model_name
                self.ready = True
                print("✅ Fallback model loaded!")
            except Exception as e2:
                print(f"❌ Fallback failed: {e2}")
                self.ready = False
    
    def translate(self, text, target_lang="hindi"):
        """Translate text to target language"""
        if not self.ready:
            return f"Model not ready. Input: {text}"
            
        try:
            # Normalize target language
            target_lang = target_lang.lower()
            if target_lang in ["hindi", "hi", "hin"]:
                lang_code = "<2hin>"
                target_lang = "hindi"
            elif target_lang in ["odia", "or", "ori"]:
                lang_code = "<2ori>"
                target_lang = "odia"
            else:
                lang_code = "<2hin>"  # Default to Hindi
                target_lang = "hindi"
            
            # Prepare input
            input_text = f"{lang_code} {text}"
            
            # Tokenize
            inputs = self.tokenizer(
                input_text, 
                return_tensors="pt", 
                max_length=256, 
                truncation=True,
                padding=True
            )
            
            # Generate
            outputs = self.model.generate(
                **inputs,
                max_length=256,
                num_beams=4,
                early_stopping=True,
                do_sample=False,
                repetition_penalty=1.2
            )
            
            # Decode
            result = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Clean output
            if result.startswith(input_text):
                result = result[len(input_text):].strip()
            if result.startswith(lang_code):
                result = result[len(lang_code):].strip()
                
            return result if result else f"Translation of: {text}"
            
        except Exception as e:
            print(f"Translation error: {e}")
            return f"Translation failed for: {text}"
    
    def translate_to_hindi(self, text):
        """Dedicated Hindi translation method"""
        return self.translate(text, "hindi")
    
    def translate_to_odia(self, text):
        """Dedicated Odia translation method"""
        return self.translate(text, "odia")
    
    def batch_translate(self, texts, target_lang="hindi"):
        """Translate multiple texts"""
        if not self.ready:
            return [f"Model not ready: {text}" for text in texts]
        
        results = []
        for text in texts:
            result = self.translate(text, target_lang)
            results.append(result)
        return results

# Global translator
translator = EnhancedTranslator()

@app.on_event("startup")
async def startup():
    """Initialize translator on startup"""
    print("🚀 Initializing English → Hindi/Odia Translator...")
    translator.initialize()
    if translator.ready:
        print("✅ Translator ready!")
    else:
        print("❌ Translator failed to initialize")

# Request/Response models
class TranslationRequest(BaseModel):
    text: str
    target_lang: Optional[str] = "hindi"
    context: Optional[str] = "casual"

class TranslationResponse(BaseModel):
    original_text: str
    translated_text: str
    source_lang: str
    target_lang: str
    model_used: str

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "English to Hindi/Odia Translator API",
        "version": "1.0.0",
        "model": translator.model_name if translator.ready else "Not loaded",
        "supported_translations": [
            "English → Hindi",
            "English → Odia"
        ],
        "endpoints": [
            "/translate - POST: Translate text",
            "/translate/hindi - POST: Translate to Hindi", 
            "/translate/odia - POST: Translate to Odia",
            "/translate/batch - POST: Batch translation",
            "/health - GET: Health check",
            "/docs - GET: API documentation"
        ]
    }

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy" if translator.ready else "service_unavailable",
        "model_ready": translator.ready,
        "model_name": translator.model_name,
        "supported_languages": ["English → Hindi", "English → Odia"],
        "service": "English to Hindi/Odia Translator"
    }

@app.post("/translate", response_model=TranslationResponse)
async def translate_general(req: TranslationRequest):
    """
    General translation endpoint with full response
    """
    try:
        if not req.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        if not translator.ready:
            raise HTTPException(status_code=503, detail="Translation service not ready")
        
        # Normalize target language
        target_lang = req.target_lang.lower()
        if target_lang not in ["hindi", "odia", "hi", "or", "hin", "ori"]:
            raise HTTPException(
                status_code=400, 
                detail="Supported target languages: 'hindi', 'odia', 'hi', 'or'"
            )
        
        # Perform translation
        result = translator.translate(req.text, target_lang)
        
        # Determine actual target language for response
        if target_lang in ["hindi", "hi", "hin"]:
            target_display = "Hindi"
        else:
            target_display = "Odia"
        
        return TranslationResponse(
            original_text=req.text,
            translated_text=result,
            source_lang="English",
            target_lang=target_display,
            model_used=translator.model_name or "Unknown"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

@app.post("/translate/hindi")
async def translate_hindi(request: dict):
    """Simplified endpoint for English → Hindi translation"""
    try:
        text = request.get("text", "").strip()
        if not text:
            raise HTTPException(status_code=400, detail="Text is required")
        
        if not translator.ready:
            raise HTTPException(status_code=503, detail="Translation service not ready")
        
        result = translator.translate_to_hindi(text)
        return {
            "english": text,
            "hindi": result,
            "status": "success"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/translate/odia")
async def translate_odia(request: dict):
    """Simplified endpoint for English → Odia translation"""
    try:
        text = request.get("text", "").strip()
        if not text:
            raise HTTPException(status_code=400, detail="Text is required")
        
        if not translator.ready:
            raise HTTPException(status_code=503, detail="Translation service not ready")
        
        result = translator.translate_to_odia(text)
        return {
            "english": text,
            "odia": result,
            "status": "success"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/translate/batch")
async def batch_translate(req: dict):
    """
    Translate multiple texts at once
    
    Body: {
        "texts": ["text1", "text2", ...],
        "target_lang": "hindi" or "odia"
    }
    """
    try:
        texts = req.get("texts", [])
        target_lang = req.get("target_lang", "hindi").lower()
        
        if not texts:
            raise HTTPException(status_code=400, detail="Texts list is required")
        
        if not translator.ready:
            raise HTTPException(status_code=503, detail="Translation service not ready")
        
        if target_lang not in ["hindi", "odia", "hi", "or"]:
            raise HTTPException(status_code=400, detail="Invalid target language")
        
        results = translator.batch_translate(texts, target_lang)
        
        return {
            "translations": [
                {
                    "original": text,
                    "translated": result,
                    "target_lang": target_lang
                } 
                for text, result in zip(texts, results)
            ],
            "count": len(results),
            "status": "success"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    print(f"🚀 Starting English → Hindi/Odia Translation API on port {port}")
    print("📖 API docs will be available at: /docs")
    print("🔍 Health check: /health")
    uvicorn.run(app, host="0.0.0.0", port=port)
