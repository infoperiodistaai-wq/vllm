FROM nvidia/cuda:12.1.0-runtime-ubuntu22.04

WORKDIR /app

# Instalar dependencias
RUN apt-get update && apt-get install -y \
    python3.10 \
    python3-pip \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY requirements.txt .

# Instalar paquetes Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar aplicación
COPY app_backend.py .
COPY index.html .

# Exponer puerto
EXPOSE 8000

# Comando para ejecutar
CMD ["python3", "app_backend.py"]
