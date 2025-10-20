# PowerShell setup script - ejecutar desde deploy/
Write-Output "Copiando .env.example a .env (edítalo con tus claves)..."
Copy-Item .env.example .env -Force

Write-Output "Levantando servicios con Docker Compose..."
docker compose up --build -d

Write-Output "Listo. Visita http://localhost:8000"
