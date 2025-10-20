AutoAdFlow — Paquete Final Integrado (ES)
=========================================
Contenido:
- core/: Código y despliegue (FastAPI, Celery, Docker)
- docs/: prompts, plan técnico resumen y guía de 7 pasos (ES)
- deploy/: docker-compose + .env.example
- extras/: PDFs originales y material subido

Instrucciones rápidas (ES):
1. Copia core/deploy/.env.example a core/deploy/.env y completa tus claves.
2. Desde core/deploy/ ejecuta: docker compose up --build -d
3. Accede a http://localhost:8000

Incluye los PDFs originales en la carpeta extras/.
