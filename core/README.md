AutoAdFlow - Rebuilt MVP (local Docker Compose)
===============================================

Contenido:
- deploy/: docker compose + env example + setup script
- app/: FastAPI backend, Celery tasks, LLM wrapper, publisher adapter, cost control skeletons
- docs/: prompts and plan summary

Instrucciones rápidas:
1. Copia deploy/.env.example a deploy/.env y rellena las claves (OPENAI_API_KEY, STRIPE_*)
2. Abre una terminal en deploy/ y ejecuta: ./setup.ps1  (Windows PowerShell)
   o: docker compose up --build (Linux/Mac/WSL)
3. Accede a http://localhost:8000

Este paquete está diseñado para ser una reconstrucción funcional del sistema AutoAdFlow.
