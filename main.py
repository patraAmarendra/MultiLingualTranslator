"""
Production configuration for FastAPI app
"""
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import sys

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from english_to_indic import EnglishToIndicTranslator
except ImportError:
    print("Warning: Could not import EnglishToIndicTranslator. Using fallback.")
    EnglishToIndicTranslator = None

app = FastAPI(
    title="English to Hindi/Odia Translator API",
    description="Powered by IndicTrans2 AI Model",
    version="1.0.0"
)

# CORS configuration for production
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://*.netlify.app",  # Netlify domains
        "https://*.vercel.app",   # Vercel domains
        "http://localhost:3000",  # Local development
        "http://localhost:8000",  # Local API
        "*"  # Allow all for development (remove in production)
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# Initialize translator
translator = None

@app.on_event("startup")
async def startup_event():
    global translator
    try:
        if EnglishToIndicTranslator:
            # Try loading from Hugging Face Hub first
            translator = EnglishToIndicTranslator(use_hub=True)
            print("✅ Translator initialized successfully!")
            print("🤗 Using model: Amarendra-2025/english-hindi-odia-translator")
        else:
            print("❌ Translator not available")
    except Exception as e:
        print(f"❌ Failed to initialize translator: {e}")

class TranslationRequest(BaseModel):
    text: str

class TranslationResponse(BaseModel):
    hindi: str = None
    odia: str = None
    error: str = None

@app.get("/")
async def root():
    return HTMLResponse("""
    <html>
        <head><title>English to Hindi/Odia Translator API</title></head>
        <body>
            <h1>🌍 English to Hindi/Odia Translator API</h1>
            <p>Powered by IndicTrans2 AI Model</p>
            <h2>Available Endpoints:</h2>
            <ul>
                <li><code>GET /health</code> - API health check</li>
                <li><code>POST /translate/hindi</code> - Translate to Hindi</li>
                <li><code>POST /translate/odia</code> - Translate to Odia</li>
                <li><code>GET /docs</code> - API documentation</li>
            </ul>
            <p><a href="/docs">View API Documentation</a></p>
        </body>
    </html>
    """)

@app.get("/health")
async def health():
    return {
        "status": "healthy", 
        "translator_available": translator is not None,
        "message": "English to Hindi/Odia Translator API is running!"
    }

@app.post("/translate/hindi", response_model=TranslationResponse)
async def translate_to_hindi(request: TranslationRequest):
    if not translator:
        raise HTTPException(status_code=503, detail="Translator service not available")
    
    try:
        result = translator.translate_to_hindi(request.text)
        return TranslationResponse(hindi=result)
    except Exception as e:
        return TranslationResponse(error=f"Translation failed: {str(e)}")

@app.post("/translate/odia", response_model=TranslationResponse)
async def translate_to_odia(request: TranslationRequest):
    if not translator:
        raise HTTPException(status_code=503, detail="Translator service not available")
    
    try:
        result = translator.translate_to_odia(request.text)
        return TranslationResponse(odia=result)
    except Exception as e:
        return TranslationResponse(error=f"Translation failed: {str(e)}")

@app.post("/translate/batch")
async def batch_translate(request: dict):
    if not translator:
        raise HTTPException(status_code=503, detail="Translator service not available")
    
    texts = request.get("texts", [])
    target_lang = request.get("target_lang", "hindi")
    
    if not texts:
        raise HTTPException(status_code=400, detail="No texts provided")
    
    try:
        results = translator.batch_translate(texts, target_lang)
        return {"translations": results, "target_language": target_lang}
    except Exception as e:
        return {"error": f"Batch translation failed: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
