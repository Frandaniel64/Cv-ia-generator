# CVForge - Guía de Inicio Rápido

## ✅ Archivos Creados

Se han creado **30+ archivos** en tu proyecto:

### Raíz del Proyecto
- ✅ `docker-compose.yml` - Configuración completa de Docker
- ✅ `.env.example` - Template de variables de entorno
- ✅ `.dockerignore` - Optimización de builds
- ✅ `.gitignore` - Archivos a ignorar en Git
- ✅ `README.md` - Documentación principal

### Backend (FastAPI)
```
backend/
├── Dockerfile
├── requirements.txt
└── app/
    ├── __init__.py
    ├── main.py                    # Aplicación principal
    ├── core/
    │   ├── __init__.py
    │   ├── config.py              # Configuración
    │   └── database.py            # SQLAlchemy setup
    └── models/
        ├── __init__.py
        ├── user.py                # Modelo User
        └── cv_session.py          # Modelo CVSession
```

### Frontend (Next.js)
```
frontend/
├── Dockerfile
├── package.json
├── tsconfig.json
├── next.config.js
├── tailwind.config.ts
├── postcss.config.js
├── app/
│   ├── layout.tsx                # Layout principal
│   ├── page.tsx                  # Landing page
│   └── globals.css               # Estilos globales
├── types/
│   └── cv.ts                     # TypeScript types
├── stores/
│   └── cv-store.ts               # Zustand store
└── lib/
    └── api-client.ts             # Axios client
```

---

## 🚀 Cómo Empezar

### Paso 1: Configurar Variables de Entorno

```bash
# Copiar el template
cp .env.example .env

# Editar .env y agregar tus API keys
# Necesitas:
# - ANTHROPIC_API_KEY (obtener en https://console.anthropic.com/)
# - OPENAI_API_KEY (opcional, obtener en https://platform.openai.com/)
# - SECRET_KEY (generar con: openssl rand -hex 32)
```

### Paso 2: Levantar el Proyecto con Docker

```bash
# Construir y levantar todos los servicios
docker compose up --build

# O en modo detached (segundo plano)
docker compose up -d --build
```

**Esto levantará:**
- ✅ PostgreSQL en puerto 5432
- ✅ Redis en puerto 6379
- ✅ Backend (FastAPI) en puerto 8000
- ✅ Frontend (Next.js) en puerto 3000
- ✅ Celery Worker para tareas asíncronas

### Paso 3: Acceder a la Aplicación

- **Frontend**: http://localhost:3000
- **Backend API Docs**: http://localhost:8000/docs
- **Backend Health**: http://localhost:8000/health

---

## 📊 Verificar que Todo Funciona

### 1. Verificar Backend

```bash
# Ver logs del backend
docker compose logs -f backend

# Debería mostrar:
# INFO:     Application startup complete.
# INFO:     Uvicorn running on http://0.0.0.0:8000
```

Visita: http://localhost:8000/docs

Deberías ver la documentación interactiva de Swagger.

### 2. Verificar Frontend

```bash
# Ver logs del frontend
docker compose logs -f frontend

# Debería mostrar:
# ▲ Next.js 14.0.4
# - Local:        http://localhost:3000
```

Visita: http://localhost:3000

Deberías ver la landing page de CVForge.

### 3. Verificar Base de Datos

```bash
# Acceder a PostgreSQL
docker compose exec postgres psql -U cvforge -d cvforge_dev

# Dentro de psql, verificar:
\dt    # Listar tablas (aún no hay, necesitas crear migraciones)
\q     # Salir
```

---

## 🔧 Comandos Útiles

### Ver Logs
```bash
# Todos los servicios
docker compose logs -f

# Solo backend
docker compose logs -f backend

# Solo frontend
docker compose logs -f frontend
```

### Reiniciar Servicios
```bash
# Reiniciar todo
docker compose restart

# Reiniciar solo backend
docker compose restart backend
```

### Detener Todo
```bash
# Detener sin borrar datos
docker compose down

# Detener y borrar volúmenes (⚠️ borra la base de datos)
docker compose down -v
```

### Ejecutar Comandos en Contenedores
```bash
# Acceder al shell del backend
docker compose exec backend bash

# Ejecutar comando en el backend
docker compose exec backend python -c "print('Hello')"

# Instalar dependencias en el frontend
docker compose exec frontend npm install <paquete>
```

---

## 📝 Próximos Pasos

### 1. Crear Migraciones de Base de Datos

```bash
# Acceder al backend
docker compose exec backend bash

# Inicializar Alembic
alembic init alembic

# Crear primera migración
alembic revision --autogenerate -m "Initial schema"

# Aplicar migración
alembic upgrade head
```

### 2. Implementar Endpoints Faltantes

Necesitas crear:
- `backend/app/api/v1/auth.py` - Autenticación (registro, login)
- `backend/app/api/v1/sessions.py` - CRUD de sesiones
- `backend/app/api/v1/chat.py` - Chat con IA
- `backend/app/api/v1/export.py` - Exportar PDF

### 3. Implementar Agentes de IA

Copiar el código de los agentes desde la documentación:
- `backend/app/agents/base.py`
- `backend/app/agents/interview_conductor.py`
- `backend/app/agents/data_extractor.py`
- `backend/app/agents/content_redactor.py`
- `backend/app/agents/ats_analyzer.py`

### 4. Crear Componentes de UI

Necesitas crear:
- `frontend/app/(auth)/login/page.tsx` - Página de login
- `frontend/app/(auth)/register/page.tsx` - Página de registro
- `frontend/app/dashboard/page.tsx` - Dashboard
- `frontend/app/session/[id]/page.tsx` - Chat interface
- `frontend/components/chat/ChatInterface.tsx` - UI del chat
- `frontend/components/cv/LivePreview.tsx` - Vista previa del CV

---

## 🐛 Troubleshooting

### Error: "Port already in use"

Si algún puerto está ocupado, puedes cambiar el puerto externo en `docker-compose.yml`:

```yaml
ports:
  - "3001:3000"  # Cambia 3000 a 3001 externamente
```

### Error: "Cannot connect to database"

1. Verifica que PostgreSQL esté corriendo:
   ```bash
   docker compose ps postgres
   ```

2. Espera a que el healthcheck pase:
   ```bash
   docker compose logs postgres
   ```

### Frontend no se actualiza

```bash
# Borra la caché de Next.js
docker compose exec frontend rm -rf .next
docker compose restart frontend
```

### Backend no encuentra módulos

```bash
# Reconstruye la imagen
docker compose up -d --build backend
```

---

## 📚 Documentación Adicional

Consulta los demás archivos de `docs/` para más información:
- Arquitectura completa del sistema
- Guías de desarrollo
- Implementación de agentes de IA
- Biblioteca de prompts

---

## ✨ Estado Actual

### ✅ Completado
- Estructura del proyecto
- Configuración de Docker
- Backend base (FastAPI, modelos, config)
- Frontend base (Next.js, tipos, store, API client)
- Landing page funcional

### 🔨 Por Hacer
- Migraciones de base de datos
- Endpoints de API completos
- Agentes de IA
- Componentes de UI (chat, CV preview)
- Autenticación completa
- Generación de PDF

---

## 🎯 Siguiente Acción Recomendada

1. **Configurar .env** con tus API keys
2. **Levantar Docker**: `docker compose up --build`
3. **Verificar** que todo funciona visitando http://localhost:3000
4. **Crear migraciones** de base de datos
5. **Implementar autenticación** (endpoints ya documentados)

---

**¡El proyecto está listo para desarrollar! 🚀**

Si tienes algún problema, revisa los logs con `docker compose logs -f`
