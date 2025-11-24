# CVForge - Scripts de Desarrollo

## Levantar el Proyecto

```powershell
# 1. Crear archivo .env (solo la primera vez)
Copy-Item .env.example .env

# 2. Editar .env y agregar tus API keys
# Abre .env y reemplaza:
# - ANTHROPIC_API_KEY con tu key real
# - SECRET_KEY con una key segura (genera con: openssl rand -hex 32)

# 3. Levantar todos los servicios
docker compose up --build

# O en modo detached (segundo plano):
docker compose up -d --build
```

## Ver Logs

```powershell
# Todos los servicios
docker compose logs -f

# Solo backend
docker compose logs -f backend

# Solo frontend
docker compose logs -f frontend

# Solo base de datos
docker compose logs -f postgres
```

## Detener el Proyecto

```powershell
# Detener sin borrar datos
docker compose down

# Detener y borrar volúmenes (⚠️ borra la base de datos)
docker compose down -v
```

## Reiniciar un Servicio

```powershell
# Reiniciar backend
docker compose restart backend

# Reiniciar frontend
docker compose restart frontend
```

## Ejecutar Comandos en Contenedores

```powershell
# Acceder al shell del backend
docker compose exec backend bash

# Ejecutar comando Python en el backend
docker compose exec backend python -c "print('Hello')"

# Acceder a PostgreSQL
docker compose exec postgres psql -U cvforge -d cvforge_dev

# Instalar paquete en el frontend
docker compose exec frontend npm install <paquete>
```

## Crear Migraciones de Base de Datos

```powershell
# Acceder al backend
docker compose exec backend bash

# Dentro del contenedor:
alembic revision --autogenerate -m "Initial schema"
alembic upgrade head
```

## Troubleshooting

### Error: "Port already in use"

Si el puerto 3000, 8000, 5432 o 6379 está ocupado:

```powershell
# Ver qué está usando el puerto
netstat -ano | findstr :3000

# Matar el proceso (reemplaza PID con el número que aparece)
taskkill /PID <PID> /F
```

### Frontend no se actualiza

```powershell
# Borrar caché de Next.js
docker compose exec frontend rm -rf .next
docker compose restart frontend
```

### Backend no encuentra módulos

```powershell
# Reconstruir imagen
docker compose up -d --build backend
```

### Limpiar todo y empezar de cero

```powershell
# Detener todo
docker compose down -v

# Borrar imágenes
docker compose down --rmi all

# Reconstruir desde cero
docker compose up --build
```

## Verificar que Todo Funciona

```powershell
# 1. Ver estado de los contenedores
docker compose ps

# Deberías ver:
# - cvforge-postgres    (healthy)
# - cvforge-redis       (healthy)
# - cvforge-backend     (healthy)
# - cvforge-frontend    (running)
# - cvforge-celery-worker (running)

# 2. Probar el backend
# Visita: http://localhost:8000/docs

# 3. Probar el frontend
# Visita: http://localhost:3000

# 4. Verificar logs
docker compose logs -f
```

## Desarrollo Local (Sin Docker)

Si prefieres desarrollar sin Docker:

### Backend

```powershell
cd backend

# Crear entorno virtual
python -m venv venv
.\venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar .env (apuntar a localhost)
# DATABASE_URL=postgresql://cvforge:cvforge123@localhost:5432/cvforge_dev
# REDIS_URL=redis://localhost:6379/0

# Levantar solo PostgreSQL y Redis con Docker
docker compose up -d postgres redis

# Correr backend
python app/main.py
```

### Frontend

```powershell
cd frontend

# Instalar dependencias
npm install

# Configurar variables de entorno
# Crear .env.local con:
# NEXT_PUBLIC_API_URL=http://localhost:8000

# Correr frontend
npm run dev
```

## Comandos Útiles de Docker

```powershell
# Ver imágenes
docker images

# Ver contenedores corriendo
docker ps

# Ver todos los contenedores (incluso detenidos)
docker ps -a

# Ver uso de recursos
docker stats

# Limpiar recursos no usados
docker system prune -a
```

## Próximos Pasos Después de Levantar

1. **Verificar que todo funciona** visitando http://localhost:3000
2. **Crear las migraciones** de base de datos
3. **Implementar los endpoints** faltantes de la API
4. **Crear los componentes** de UI del chat
5. **Implementar los agentes** de IA

---

**¿Necesitas ayuda?** Revisa `GETTING_STARTED.md` o `docs/ARCHITECTURE.md`
