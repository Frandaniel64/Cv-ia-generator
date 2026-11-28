# ⚠️ Solución a Problemas de Espacio en Disco

Si estás teniendo problemas de espacio en disco al levantar Docker, aquí hay soluciones:

## Opción 1: Limpiar Docker

```powershell
# Detener todos los contenedores
docker compose down

# Limpiar imágenes, contenedores y volúmenes no usados
docker system prune -a --volumes

# Esto liberará varios GB de espacio
```

Luego intenta de nuevo:
```powershell
docker compose up --build
```

## Opción 2: Levantar Solo lo Esencial

En lugar de levantar todos los servicios, levanta solo los necesarios:

```powershell
# Solo PostgreSQL, Redis y Backend
docker compose up postgres redis backend
```

O incluso más simple:

```powershell
# Solo la base de datos
docker compose up postgres
```

## Opción 3: Desarrollo Sin Docker (RECOMENDADO si tienes poco espacio)

### Backend:

```powershell
cd backend

# Crear entorno virtual
python -m venv venv
.\venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Levantar solo PostgreSQL con Docker
docker compose up -d postgres

# Editar .env para apuntar a localhost:
# DATABASE_URL=postgresql://cvforge:cvforge123@localhost:5432/cvforge_dev

# Correr backend
python app/main.py
```

El backend estará en: http://localhost:8000

### Frontend:

```powershell
cd frontend

# Instalar dependencias (versión mínima)
npm install

# Crear .env.local
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Correr frontend
npm run dev
```

El frontend estará en: http://localhost:3000

## Opción 4: Usar Solo el Backend

Si solo quieres probar la API:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic-settings python-jose passlib bcrypt

# Levantar PostgreSQL
docker compose up -d postgres

# Correr backend
python app/main.py
```

Visita: http://localhost:8000/docs

## Verificar Espacio en Disco

```powershell
# Ver espacio disponible
Get-PSDrive C

# Ver tamaño de Docker
docker system df
```

## Liberar Más Espacio

```powershell
# Limpiar caché de npm
npm cache clean --force

# Limpiar caché de pip
pip cache purge

# Limpiar archivos temporales de Windows
cleanmgr
```

## Si Nada Funciona

Puedes desarrollar el backend solo con estas dependencias mínimas:

```powershell
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic-settings
```

Y usar Postman o curl para probar la API en lugar del frontend.

---

**Nota**: El proyecto completo con Docker requiere aproximadamente 2-3 GB de espacio libre.
