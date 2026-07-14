# Guía de Deploy en la Nube

## Opción 1: Render (Recomendado - Gratuito con límites)

### Pasos:
1. Conecta tu repositorio GitHub a Render
2. Crea un nuevo Web Service
3. Configura:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app_backend:app --host 0.0.0.0 --port $PORT`
   - **Environment**: Python 3.10
   - **Plan**: Starter (Gratuito)

### Limitaciones Render:
- Memoria: 512 MB (poco para vLLM)
- Inactividad: Sleep después de 15 min inactivo
- CPU: Compartida

---

## Opción 2: Railway (Mejor para vLLM)

### Pasos:
1. Conecta tu repo a Railway.app
2. Crea un nuevo Service desde Dockerfile
3. Configura variables:
   ```
   PORT=8000
   CUDA_VISIBLE_DEVICES=0
   ```
4. Deploy

### Características Railway:
- GPU disponible (pago)
- Mejor rendimiento
- Planes generosos de free tier

---

## Opción 3: Google Cloud Run (Mejor opción)

### Pasos:
```bash
# 1. Autentica con Google Cloud
gcloud auth login

# 2. Configura proyecto
gcloud config set project YOUR_PROJECT_ID

# 3. Build y deploy
gcloud run deploy vllm-app \
    --source . \
    --platform managed \
    --region us-central1 \
    --memory 2Gi \
    --timeout 3600 \
    --set-env-vars="VLLM_USE_PRECOMPILED=1"
```

### Características Google Cloud Run:
- Free tier: 2M requests/mes
- Escalado automático
- Paga solo por uso
- GPU disponible

---

## Opción 4: Hugging Face Spaces (GRATUITO sin GPU)

### Pasos:
1. Crea Space en huggingface.co/spaces
2. Sube archivos:
   - `app_backend.py` → `app.py`
   - `index.html`
   - `requirements.txt`
3. Configura como Gradio o Docker
4. ¡Listo!

### Limitaciones Hugging Face Spaces:
- Sin GPU (muy lento)
- 48 GB de RAM (CPU)
- Ideal solo para demostración

---

## Setup Local (Para probar antes de deploy)

```bash
# 1. Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar servidor
python app_backend.py

# 4. Abrir en navegador
open http://localhost:8000
```

---

## Modelos Gratuitos Recomendados

| Modelo | Tamaño | Velocidad | Calidad |
|--------|--------|-----------|---------|
| Mistral-7B | 7B | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Llama-2-7B | 7B | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Phi-2 | 2.7B | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Neural-Chat-7B | 7B | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## Cambiar de Modelo

En `app_backend.py`, línea 20:

```python
# Cambiar esta línea
llm = LLM(model="mistralai/Mistral-7B-Instruct-v0.1")

# A cualquiera de estos:
llm = LLM(model="meta-llama/Llama-2-7b-chat-hf")
llm = LLM(model="microsoft/phi-2")
llm = LLM(model="Intel/neural-chat-7b-v3-1")
```

---

## Monitoreo y Logs

### Render
- Panel > Logs

### Railway  
- Dashboard > Logs

### Google Cloud Run
```bash
gcloud run logs read vllm-app --region us-central1
```

---

## Troubleshooting

**Problema: "Out of Memory"**
- Usar modelo más pequeño (Phi-2, TinyLlama)
- Reducir `max_tokens`
- Aumentar plan (pago)

**Problema: "CUDA not available"**
- Usar CPU-only (lento pero funciona)
- Cambiar a plataforma con GPU

**Problema: "Timeout"**
- Aumentar timeout en deployment
- Reducir tokens generados
- Usar modelo más pequeño
