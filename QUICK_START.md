# ============================================
# INSTRUCCIONES RÁPIDAS PARA LEVANTAR CVFORGE
# ============================================

## PASO 1: Crear archivo .env

Crea un archivo llamado `.env` en la raíz del proyecto con este contenido:

```
# AI Service API Keys (REEMPLAZA CON TUS KEYS REALES)
ANTHROPIC_API_KEY=sk-ant-api03-XXXXXXXXXXXXXXXXXXXXXXXX
OPENAI_API_KEY=sk-XXXXXXXXXXXXXXXXXXXXXXXX

# Security (puedes dejarlo así para desarrollo)
SECRET_KEY=dev-secret-key-change-in-production-12345678

# Database (NO CAMBIAR - configuración de Docker)
DATABASE_URL=postgresql://cvforge:cvforge123@postgres:5432/cvforge_dev
REDIS_URL=redis://redis:6379/0

# Application Settings
ENVIRONMENT=development
LOG_LEVEL=DEBUG
CORS_ORIGINS=http://localhost:3000
```

## PASO 2: Levantar con Docker

```powershell
# Opción A: Ver logs en tiempo real
docker compose up --build

# Opción B: En segundo plano
docker compose up --build -d
```

## PASO 3: Verificar que está corriendo

```powershell
# Ver estado de contenedores
docker compose ps

# Ver logs
docker compose logs -f
```

## PASO 4: Acceder a la aplicación

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs

## SI DOCKER ESTÁ TARDANDO MUCHO:

1. **Cancela el build actual**:
   - Presiona Ctrl+C si está en primer plano
   - O ejecuta: `docker compose down`

2. **Limpia Docker**:
   ```powershell
   docker system prune -a
   ```

3. **Intenta de nuevo**:
   ```powershell
   docker compose up --build
   ```

## SI TIENES PROBLEMAS DE ESPACIO EN DISCO:

Levanta solo los servicios esenciales:

```powershell
# Solo base de datos, backend y frontend (sin Celery)
docker compose up postgres redis backend frontend
```

## ALTERNATIVA: Desarrollo sin Docker

### Backend:
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt

# Primero levanta solo PostgreSQL y Redis:
docker compose up -d postgres redis

# Luego corre el backend:
python app/main.py
```

### Frontend:
```powershell
cd frontend
npm install
npm run dev
```

## TROUBLESHOOTING COMÚN:

### Error: "Port already in use"
```powershell
# Ver qué usa el puerto 3000:
netstat -ano | findstr :3000

# Matar el proceso (reemplaza PID):
taskkill /PID <número> /F
```

### Error: "Cannot connect to Docker daemon"
- Asegúrate de que Docker Desktop esté corriendo

### Build muy lento
- Puede ser normal la primera vez (descarga imágenes)
- Espera 5-10 minutos
- Si sigue trabado, cancela y vuelve a intentar

## VERIFICAR QUE TODO FUNCIONA:

1. Backend health check:
   http://localhost:8000/health

2. Frontend:
   http://localhost:3000

3. Ver logs:
   ```powershell
   docker compose logs -f backend
   docker compose logs -f frontend
   ```

---

**¿Necesitas más ayuda?**
- Lee `GETTING_STARTED.md` para guía completa
- Lee `docs/ARCHITECTURE.md` para entender el sistema
- Lee `docs/SCRIPTS.md` para comandos útiles
