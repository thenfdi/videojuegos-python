# Guía de despliegue en Render

## Pasos realizados

### 1. Preparación del proyecto
Creación de cuenta en Render y subida del código a repositorio GitHub.

### 2. Crear base de datos PostgreSQL
- Nuevo PostgreSQL en Render.
- Configurar nombre, región y plan (Free).
- Copiar "External Database URL".

### 3. Configurar el Web Service
- Nuevo Web Service conectado a GitHub.
- Runtime: Python 3
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### 4. Variables de entorno
- Key: `DATABASE_URL`
- Value: URL externa de PostgreSQL copiada anteriormente.

### 5. Deploy
Crear Web Service y esperar despliegue.

## Solución de problemas comunes

- **Puerto**: Usar `$PORT` y host `0.0.0.0`.
- **Tablas**: Se crean automáticamente al inicio mediante `Base.metadata.create_all()` en `main.py`.
- **Timeout**: Se soluciona con `pool_pre_ping=True` en `create_engine`.