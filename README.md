# CVForge - AI CV Generator

Plataforma SaaS que transforma la creación de CVs en una conversación inteligente con IA.

> **Estado:** proyecto en pausa (MVP en desarrollo). Se levanta en local con Docker: backend FastAPI con autenticación, sesiones de CV e integración con Anthropic/OpenAI, y frontend en Next.js.

## 🚀 Quick Start

### Prerequisitos
- Docker Desktop instalado
- API keys de Anthropic y/o OpenAI

### Setup en 3 pasos

```bash
# 1. Clonar el repositorio
git clone <tu-repo>
cd Cv-ia-generator

# 2. Configurar variables de entorno
cp .env.example .env
# Edita .env y agrega tus API keys

# 3. Levantar todo con Docker
docker compose up --build
```

### Acceder a la aplicación

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/docs
- **PostgreSQL**: localhost:5432 (user: cvforge, pass: cvforge123)
- **Redis**: localhost:6379

## 📚 Documentación

- **[📐 Arquitectura Completa](./docs/ARCHITECTURE.md)** - Documento técnico completo del sistema
- [🚀 Guía de Inicio Rápido](./docs/GETTING_STARTED.md) - Cómo empezar en 5 minutos
- [🔄 Flujo de funcionamiento](./docs/FLUJO_FUNCIONAMIENTO.md) · [💬 Implementación del chat](./docs/CHAT_IMPLEMENTATION.md) · [🛠️ Solución de problemas](./docs/TROUBLESHOOTING.md)
- Guía de Docker (próximamente)
- Guía de Desarrollo (próximamente)
- Implementación de Agentes IA (próximamente)

## 🛠️ Stack Tecnológico

### Backend
- **FastAPI** - Framework web moderno y rápido
- **PostgreSQL** - Base de datos relacional
- **Redis** - Cache y message broker
- **LangChain** - Orquestación de agentes IA
- **Anthropic Claude** - Modelo de lenguaje principal
- **SQLAlchemy** - ORM
- **Alembic** - Migraciones de BD

### Frontend
- **Next.js 14** - Framework React con App Router
- **TypeScript** - Tipado estático
- **Tailwind CSS** - Estilos utility-first
- **Shadcn/UI** - Componentes accesibles
- **Zustand** - State management
- **React Query** - Data fetching
- **React PDF** - Generación de PDFs

## 📁 Estructura del Proyecto

```
cvforge/
├── backend/          # FastAPI application
│   ├── app/
│   │   ├── api/      # API endpoints
│   │   ├── agents/   # AI agents
│   │   ├── models/   # Database models
│   │   └── core/     # Configuration
│   └── tests/
├── frontend/         # Next.js application
│   ├── app/          # Pages (App Router)
│   ├── components/   # React components
│   ├── lib/          # Utilities
│   └── stores/       # Zustand stores
└── docs/             # Documentation
```

## 🎯 Características Principales

- ✅ **Conversación Inteligente**: Chat con IA que actúa como reclutador experto
- ✅ **Extracción Automática**: Convierte conversación en CV estructurado
- ✅ **Vista Previa en Tiempo Real**: Ve tu CV construirse mientras chateas
- ✅ **Optimización ATS**: Análisis y score de compatibilidad con ATS
- ✅ **Generación de PDF**: Exporta en formato profesional
- ✅ **LinkedIn Optimizer**: Sugerencias para perfil de LinkedIn

## 🔧 Comandos Útiles

```bash
# Ver logs
docker compose logs -f

# Reiniciar servicios
docker compose restart

# Detener todo
docker compose down

# Limpiar todo (⚠️ borra datos)
docker compose down -v

# Acceder al backend
docker compose exec backend bash

# Ejecutar migraciones
docker compose exec backend alembic upgrade head

# Acceder a PostgreSQL
docker compose exec postgres psql -U cvforge -d cvforge_dev
```

## 📝 Licencia

MIT

## 👥 Contribuir

Las contribuciones son bienvenidas. Por favor abre un issue primero para discutir los cambios que te gustaría hacer.
