Param(
    [switch]$SetupVenv = $false,   # Usa -SetupVenv para crear venv e instalar deps
    [string]$PyExe = "python"      # Cambia a "py" o ruta a python si hace falta
)

Write-Host "==> Preparando estructura de proyecto..." -ForegroundColor Cyan

# Asegurar carpetas
$dirs = @("core", "core/app")
foreach ($d in $dirs) {
    if (-not (Test-Path $d)) {
        New-Item -ItemType Directory -Path $d | Out-Null
        Write-Host "Creada carpeta: $d"
    }
}

# requirements.txt
$reqContent = @"
fastapi==0.115.0
uvicorn[standard]==0.30.0
pydantic==2.7.4
python-dotenv==1.0.1
stripe==10.3.0
"@
$reqContent | Set-Content requirements.txt -Encoding UTF8
Write-Host "Generado requirements.txt"

# .env
$envContent = @"
ENV=dev
BASE_URL=http://localhost:3000
CORS_ALLOWED_ORIGINS=http://localhost:3000
STRIPE_SECRET_KEY=sk_test_xxxxxxxxxxxxxxxxx
STRIPE_WEBHOOK_SECRET=whsec_xxxxxxxxxxxxxxxx
STRIPE_SUCCESS_PATH=/checkout/success
STRIPE_CANCEL_PATH=/checkout/cancel
"@
$envContent | Set-Content .env -Encoding UTF8
Write-Host "Generado .env (recuerda reemplazar las claves de Stripe)"

# __init__.py
"# paquete" | Set-Content core/__init__.py -Encoding UTF8
"# paquete" | Set-Content core/app/__init__.py -Encoding UTF8
Write-Host "Inicializados __init__.py"

if ($SetupVenv) {
    Write-Host "==> Configurando entorno virtual..." -ForegroundColor Cyan
    # Crear venv
    & $PyExe -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Error "No se pudo crear el venv. Verifica que $PyExe existe."
        exit 1
    }
    # Activar venv
    $activate = ".\.venv\Scripts\Activate.ps1"
    if (Test-Path $activate) {
        Write-Host "Activando venv..."
        . $activate
        # Actualizar pip y instalar
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        Write-Host "Dependencias instaladas."
    } else {
        Write-Error "No se encontró $activate"
    }
}

Write-Host "==> Listo. Archivo bootstrap.ps1 ejecutado con éxito." -ForegroundColor Green
Write-Host "Nota: reemplaza los xxxxxxxxx por tus claves reales de Stripe en .env."