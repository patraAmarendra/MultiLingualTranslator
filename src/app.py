from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

# Import our specialized English → Hindi/Odia translator
try:
    from english_to_indic import EnglishToIndicTranslator
except ImportError:
    # Fallback to general inference if english_to_indic is not available
    from inference import Translator as EnglishToIndicTranslator

app = FastAPI(
    title="English to Hindi/Odia Translator API",
    description="API for translating English text to Hindi and Odia using IndicTrans2",
    version="1.0.0"
)

# Add CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize translator
print("🚀 Initializing English → Hindi/Odia Translator...")
translator = EnglishToIndicTranslator()
print("✅ Translator ready!")

class TranslationRequest(BaseModel):
    text: str
    target_lang: str  # "hindi", "odia", "hi", or "or"
    context: Optional[str] = "casual"

class TranslationResponse(BaseModel):
    original_text: str
    translated_text: str
    source_lang: str
    target_lang: str
    model_used: str

@app.get("/")
def root():
    """Root endpoint with API information"""
    return {
        "message": "English to Hindi/Odia Translator API",
        "version": "1.0.0",
        "supported_translations": [
            "English → Hindi",
            "English → Odia"
        ],
        "endpoints": [
            "/translate - POST: Translate text",
            "/translate/hindi - POST: Translate to Hindi", 
            "/translate/odia - POST: Translate to Odia",
            "/health - GET: Health check"
        ]
    }

@app.post("/translate", response_model=TranslationResponse)
def translate(req: TranslationRequest):
    """
    Translate English text to Hindi or Odia
    
    Args:
        text: English text to translate
        target_lang: Target language ("hindi", "odia", "hi", or "or")
        context: Translation context (optional)
    """
    try:
        if not req.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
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
            model_used="IndicTrans2" if "indictrans" in str(type(translator)).lower() else "Pipeline"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

@app.post("/translate/hindi")
def translate_to_hindi(req: dict):
    """Simplified endpoint for English → Hindi translation"""
    try:
        text = req.get("text", "").strip()
        if not text:
            raise HTTPException(status_code=400, detail="Text is required")
        
        result = translator.translate_to_hindi(text)
        return {
            "english": text,
            "hindi": result,
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/translate/odia") 
def translate_to_odia(req: dict):
    """Simplified endpoint for English → Odia translation"""
    try:
        text = req.get("text", "").strip()
        if not text:
            raise HTTPException(status_code=400, detail="Text is required")
        
        result = translator.translate_to_odia(text)
        return {
            "english": text,
            "odia": result,
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "translator_ready": translator is not None,
        "supported_languages": ["English → Hindi", "English → Odia"]
    }

# Batch translation endpoint
@app.post("/translate/batch")
def batch_translate(req: dict):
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
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # Run the API server
    print("🚀 Starting English → Hindi/Odia Translation API...")
    print("📍 API will be available at: http://localhost:8000")
    print("📖 API docs will be available at: http://localhost:8000/docs")
    print("🔍 Health check: http://localhost:8000/health")
    
    try:
        import uvicorn
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except ImportError:
        print("❌ uvicorn not installed. Install with: pip install uvicorn")
        print("🔧 Or run manually with: uvicorn app:app --reload --host 0.0.0.0 --port 8000")
