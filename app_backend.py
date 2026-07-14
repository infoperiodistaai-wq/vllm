"""
Backend FastAPI para integrar vLLM en aplicación web
Deploy en nube: Render, Railway, Heroku, Google Cloud Run
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from vllm import LLM
import os

# Inicializar app
app = FastAPI()

# Permitir peticiones desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar modelo vLLM (gratuito: Mistral-7B)
print("🚀 Cargando modelo vLLM...")
llm = LLM(model="mistralai/Mistral-7B-Instruct-v0.1", trust_remote_code=True)

class ChatRequest(BaseModel):
    message: str
    max_tokens: int = 256

@app.get("/")
def root():
    return {"status": "ok", "message": "API vLLM activa"}

@app.post("/chat")
def chat(request: ChatRequest):
    """Procesar mensaje con vLLM"""
    try:
        prompt = f"[INST] {request.message} [/INST]"
        
        output = llm.generate(
            prompt,
            sampling_params={
                "temperature": 0.7,
                "top_p": 0.95,
                "max_tokens": request.max_tokens,
            }
        )
        
        response_text = output[0].outputs[0].text.strip()
        
        return {
            "status": "success",
            "response": response_text,
            "model": "Mistral-7B-Instruct"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": True}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
