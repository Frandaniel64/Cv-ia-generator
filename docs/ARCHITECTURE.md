# CVForge: Documento de Arquitectura de Software

## 📋 Tabla de Contenidos

1. [Visión General](#visión-general)
2. [Arquitectura del Sistema](#arquitectura-del-sistema)
3. [Stack Tecnológico](#stack-tecnológico)
4. [Diseño de Base de Datos](#diseño-de-base-de-datos)
5. [Arquitectura de Agentes IA](#arquitectura-de-agentes-ia)
6. [Diseño de API](#diseño-de-api)
7. [Arquitectura Frontend](#arquitectura-frontend)
8. [Flujo de Datos](#flujo-de-datos)
9. [Seguridad](#seguridad)
10. [Deployment](#deployment)
11. [Roadmap MVP](#roadmap-mvp)

---

## 1. Visión General

### 1.1 Objetivo del Proyecto

CVForge es una plataforma SaaS que elimina la fricción de escribir un CV transformando el proceso en una conversación inteligente con IA. En lugar de formularios tediosos, el sistema actúa como un reclutador experto que entrevista al usuario.

### 1.2 Flujo Core

```
┌─────────────────────────────────────────────────────────────┐
│  1. INPUT INICIAL                                           │
│  Usuario define: Puesto específico + Job Description       │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  2. FASE DE ENTREVISTA (Agente IA)                         │
│  Sistema genera preguntas dinámicas para extraer           │
│  logros, habilidades y métricas                            │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  3. FASE DE ESTRUCTURACIÓN (ETL)                           │
│  IA convierte conversación no estructurada                 │
│  en JSON estructurado (Schema Resume)                      │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  4. FASE DE RENDERIZADO                                     │
│  Genera PDF ATS-friendly + sugerencias LinkedIn           │
└─────────────────────────────────────────────────────────────┘
```

### 1.3 Diferenciadores Clave

- ✅ **Métricas Forzadas**: La IA insiste en cuantificar logros
- ✅ **ATS Check**: Análisis automático de compatibilidad con ATS
- ✅ **Live Preview**: Ver el CV construirse en tiempo real
- ✅ **LinkedIn Optimizer**: Sugerencias para perfil profesional

---

## 2. Arquitectura del Sistema

### 2.1 Diagrama de Alto Nivel

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENTE (Browser)                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         Next.js 14 (React + TypeScript)              │  │
│  │  - App Router                                        │  │
│  │  - Tailwind CSS + Shadcn/UI                         │  │
│  │  - Zustand (State)                                   │  │
│  │  - React Query (Data Fetching)                       │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↓ HTTPS/REST
┌─────────────────────────────────────────────────────────────┐
│                    API GATEWAY                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              FastAPI (Python 3.11+)                  │  │
│  │  - CORS Middleware                                   │  │
│  │  - JWT Authentication                                │  │
│  │  - Rate Limiting                                     │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│              CAPA DE ORQUESTACIÓN DE IA                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           LangChain Orchestrator                     │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │ Interview  │  │  Extractor │  │  Redactor  │    │  │
│  │  │   Agent    │  │   Agent    │  │   Agent    │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘    │  │
│  │  ┌────────────┐                                     │  │
│  │  │    ATS     │                                     │  │
│  │  │  Analyzer  │                                     │  │
│  │  └────────────┘                                     │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                  SERVICIOS EXTERNOS                         │
│  ┌──────────────────┐         ┌──────────────────┐         │
│  │  Anthropic API   │         │   OpenAI API     │         │
│  │ (Claude 3.5)     │         │    (GPT-4o)      │         │
│  └──────────────────┘         └──────────────────┘         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    CAPA DE DATOS                            │
│  ┌──────────────────┐  ┌──────────────────┐               │
│  │   PostgreSQL     │  │      Redis       │               │
│  │  (Primary DB)    │  │  (Cache/Queue)   │               │
│  └──────────────────┘  └──────────────────┘               │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Componentes Principales

| Componente | Responsabilidad | Tecnología |
|------------|----------------|------------|
| **Frontend** | UI/UX, State Management | Next.js 14, TypeScript, Tailwind |
| **API Gateway** | Routing, Auth, Validation | FastAPI, Pydantic |
| **Agent Orchestrator** | Coordinar agentes IA | LangChain |
| **Interview Agent** | Generar preguntas | Claude 3.5 Sonnet |
| **Extractor Agent** | Parsear conversación → JSON | Claude 3.5 Sonnet |
| **Redactor Agent** | Pulir contenido | Claude 3.5 Sonnet |
| **ATS Analyzer** | Analizar compatibilidad ATS | Claude 3.5 Sonnet |
| **Database** | Persistencia | PostgreSQL 15+ |
| **Cache/Queue** | Sesiones, Tasks | Redis 7 |
| **PDF Generator** | Renderizar CV | React-PDF |

---

## 3. Stack Tecnológico

### 3.1 Backend

```python
# Core Framework
FastAPI 0.104+          # Framework web moderno y rápido
Uvicorn                 # ASGI server
Pydantic V2             # Validación de datos

# Database
PostgreSQL 15+          # Base de datos relacional
SQLAlchemy 2.0          # ORM
Alembic                 # Migraciones

# Authentication
FastAPI-Users           # Sistema de autenticación
Python-JOSE             # JWT tokens
Passlib + Bcrypt        # Password hashing

# AI & LLM
LangChain 0.1+          # Orquestación de agentes
Anthropic 0.8+          # Claude API
OpenAI 1.3+             # GPT-4 API (fallback)

# Task Queue
Celery 5.3+             # Tareas asíncronas
Redis 5.0+              # Message broker

# Testing
Pytest 7.4+             # Framework de testing
Pytest-asyncio          # Tests asíncronos
```

### 3.2 Frontend

```json
{
  "framework": "Next.js 14",
  "language": "TypeScript 5+",
  "styling": "Tailwind CSS 3.3+",
  "components": "Shadcn/UI",
  "state": "Zustand 4.4+",
  "data-fetching": "React Query 5+",
  "http-client": "Axios 1.6+",
  "pdf": "React-PDF 3.1+",
  "validation": "Zod 3.22+"
}
```

### 3.3 Infrastructure

```yaml
Database: PostgreSQL 15 (Docker)
Cache: Redis 7 (Docker)
Container Orchestration: Docker Compose
CI/CD: GitHub Actions
Hosting Backend: Railway / Render / Fly.io
Hosting Frontend: Vercel
Monitoring: Sentry + PostHog
```

---

## 4. Diseño de Base de Datos

### 4.1 Esquema Relacional

```sql
-- Tabla de Usuarios
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    subscription_tier VARCHAR(20) DEFAULT 'free', -- 'free', 'pro', 'enterprise'
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Sesiones de CV
CREATE TABLE cv_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    target_role VARCHAR(255) NOT NULL,
    job_description TEXT,
    status VARCHAR(20) DEFAULT 'interviewing', -- 'interviewing', 'generating', 'completed', 'archived'
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);

-- Tabla de Logs de Chat
CREATE TABLE chat_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID REFERENCES cv_sessions(id) ON DELETE CASCADE,
    role VARCHAR(20) NOT NULL, -- 'system', 'user', 'assistant'
    content TEXT NOT NULL,
    metadata JSONB, -- Token counts, model used, etc.
    created_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Datos del Resume
CREATE TABLE resume_data (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID REFERENCES cv_sessions(id) ON DELETE CASCADE,
    structure_json JSONB NOT NULL, -- CV completo estructurado
    linkedin_advice TEXT,
    ats_score INTEGER, -- 0-100
    ats_feedback JSONB,
    version INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Índices para performance
CREATE INDEX idx_cv_sessions_user_id ON cv_sessions(user_id);
CREATE INDEX idx_cv_sessions_status ON cv_sessions(status);
CREATE INDEX idx_chat_logs_session_id ON chat_logs(session_id);
CREATE INDEX idx_chat_logs_created_at ON chat_logs(created_at);
CREATE INDEX idx_resume_data_session_id ON resume_data(session_id);
```

### 4.2 Esquema JSON del CV (JSONB)

```typescript
interface CVSchema {
  version: string;
  personalInfo: {
    fullName: string;
    email: string;
    phone?: string;
    location?: string;
    linkedin?: string;
    portfolio?: string;
    github?: string;
  };
  professionalSummary: string;
  experience: Array<{
    id: string;
    company: string;
    position: string;
    location?: string;
    startDate: string; // YYYY-MM
    endDate?: string; // YYYY-MM or "Present"
    achievements: Array<{
      text: string;
      metrics?: string[];
    }>;
  }>;
  education: Array<{
    id: string;
    institution: string;
    degree: string;
    field?: string;
    graduationDate?: string;
    gpa?: string;
    honors?: string[];
  }>;
  skills: {
    technical: string[];
    soft: string[];
    languages?: Array<{
      name: string;
      proficiency: string;
    }>;
    certifications?: Array<{
      name: string;
      issuer: string;
      date?: string;
    }>;
  };
  projects?: Array<{
    id: string;
    name: string;
    description: string;
    technologies: string[];
    link?: string;
  }>;
  metadata: {
    targetRole: string;
    industry?: string;
    aiGeneratedSections: string[];
    lastUpdated: string;
  };
}
```

---

## 5. Arquitectura de Agentes IA

### 5.1 Agente 1: Interview Conductor

**Propósito**: Conducir la entrevista y extraer información profesional

**Características**:
- Personalidad: Curioso, profesional, alentador
- Temperatura: 0.8 (más creativo)
- Estrategia: Una pregunta a la vez
- Insiste en métricas cuantificables

**Flujo**:
```
1. Analizar job description → Extraer keywords
2. Generar pregunta de apertura
3. Loop:
   - Recibir respuesta del usuario
   - Detectar si es vaga → Pedir especificidad
   - Detectar logros → Profundizar en métricas
   - Determinar si hay suficiente info → Siguiente tema
4. Transición entre etapas (experiencia → skills → educación)
```

### 5.2 Agente 2: Data Extractor

**Propósito**: Parsear conversación y actualizar JSON del CV

**Características**:
- Personalidad: Silencioso, preciso
- Temperatura: 0.1 (muy determinista)
- Estrategia: Delta updates (solo campos cambiados)
- NUNCA inventa información

**Flujo**:
```
1. Recibir últimos 3-5 mensajes del chat
2. Comparar con estado actual del CV
3. Extraer:
   - Títulos de trabajo, empresas, fechas
   - Logros con métricas
   - Habilidades técnicas
   - Educación
4. Retornar solo campos modificados (delta)
5. Backend hace merge con CV existente
```

### 5.3 Agente 3: Content Redactor

**Propósito**: Pulir contenido para hacerlo profesional y ATS-friendly

**Características**:
- Personalidad: Escritor profesional
- Temperatura: 0.5 (balance creatividad/consistencia)
- Framework: STAR (Situation, Task, Action, Result)
- Optimiza para keywords del job description

**Flujo**:
```
1. Recibir texto crudo del usuario
2. Identificar verbo de acción apropiado
3. Estructurar en formato STAR
4. Incluir métricas cuantificables
5. Optimizar para ATS (keywords, longitud)
6. Retornar bullet point pulido
```

### 5.4 Agente 4: ATS Analyzer

**Propósito**: Analizar CV y dar score de compatibilidad con ATS

**Características**:
- Personalidad: Crítico, analítico
- Temperatura: 0.2 (muy consistente)
- Criterios: Keywords, formato, estructura, métricas, longitud

**Flujo**:
```
1. Recibir CV completo + Job Description
2. Analizar:
   - Keyword match (30 pts)
   - Formato simple/parseable (25 pts)
   - Estructura clara (20 pts)
   - Logros cuantificados (15 pts)
   - Longitud 1-2 páginas (10 pts)
3. Generar feedback específico y accionable
4. Retornar score + recomendaciones
```

### 5.5 Orquestador de Agentes

```python
class AgentOrchestrator:
    def __init__(self):
        self.interview_agent = InterviewConductorAgent()
        self.extractor_agent = DataExtractorAgent()
        self.redactor_agent = ContentRedactorAgent()
        self.ats_agent = ATSAnalyzerAgent()
    
    async def process_user_message(
        self,
        user_message: str,
        session_data: dict,
        chat_history: list,
        cv_data: dict
    ) -> dict:
        # 1. Extraer datos de la conversación
        cv_delta = await self.extractor_agent.extract(
            recent_messages=chat_history[-3:] + [user_message],
            current_cv=cv_data
        )
        
        # 2. Actualizar CV
        if cv_delta:
            cv_data = merge_cv_data(cv_data, cv_delta)
        
        # 3. Generar siguiente pregunta
        next_question = await self.interview_agent.generate_followup(
            user_message=user_message,
            chat_history=chat_history,
            cv_data=cv_data,
            target_role=session_data["target_role"]
        )
        
        return {
            "assistant_message": next_question,
            "cv_delta": cv_delta,
            "updated_cv": cv_data
        }
```

---

## 6. Diseño de API

### 6.1 Endpoints Principales

```
Authentication:
POST   /api/v1/auth/register          # Crear cuenta
POST   /api/v1/auth/login             # Login (JWT)
GET    /api/v1/auth/me                # Usuario actual

CV Sessions:
POST   /api/v1/sessions               # Crear sesión
GET    /api/v1/sessions               # Listar sesiones
GET    /api/v1/sessions/{id}          # Obtener sesión
PATCH  /api/v1/sessions/{id}          # Actualizar sesión
DELETE /api/v1/sessions/{id}          # Archivar sesión

Chat:
POST   /api/v1/sessions/{id}/chat     # Enviar mensaje
GET    /api/v1/sessions/{id}/chat     # Historial (SSE)

CV Management:
GET    /api/v1/sessions/{id}/cv       # Obtener CV actual
PATCH  /api/v1/sessions/{id}/cv       # Editar manualmente
POST   /api/v1/sessions/{id}/finalize # Pulir y finalizar
GET    /api/v1/sessions/{id}/ats      # Análisis ATS

Export:
GET    /api/v1/sessions/{id}/export/pdf      # Descargar PDF
GET    /api/v1/sessions/{id}/linkedin        # Consejos LinkedIn
```

### 6.2 Ejemplo de Contrato API

**POST /api/v1/sessions/{id}/chat**

Request:
```json
{
  "message": "Lideré un equipo de 5 desarrolladores en un proyecto React"
}
```

Response (Server-Sent Event):
```json
{
  "type": "message",
  "data": {
    "role": "assistant",
    "content": "¡Excelente! ¿Cuál fue el resultado de ese proyecto? ¿Lo entregaron a tiempo? ¿Hubo mejoras medibles?",
    "timestamp": "2025-11-23T19:00:00Z"
  }
}

{
  "type": "cv_update",
  "data": {
    "experience": [{
      "position": "Team Lead",
      "achievements": [{
        "text": "Lideré un equipo de 5 desarrolladores en un proyecto React",
        "metrics": ["5 desarrolladores"]
      }]
    }]
  }
}
```

---

## 7. Arquitectura Frontend

### 7.1 Estructura de Páginas (App Router)

```
app/
├── layout.tsx                    # Layout raíz
├── page.tsx                      # Landing page
├── (auth)/
│   ├── login/page.tsx           # Login
│   └── register/page.tsx        # Registro
├── dashboard/page.tsx           # Lista de sesiones
└── session/[id]/
    ├── page.tsx                 # Chat principal
    ├── preview/page.tsx         # Vista previa CV
    └── export/page.tsx          # Exportar + LinkedIn
```

### 7.2 Componentes Clave

```typescript
// Chat Interface
<ChatInterface
  sessionId={string}
  onCVUpdate={(delta) => void}
/>

// Live CV Preview
<LivePreview
  cvData={CVSchema}
  highlightRecent={boolean}
/>

// ATS Score Card
<ATSScoreCard
  score={number}
  feedback={{
    strengths: string[],
    improvements: string[]
  }}
/>

// PDF Document (react-pdf/renderer)
<PDFDocument
  cvData={CVSchema}
  template={'modern' | 'classic' | 'minimal'}
/>
```

### 7.3 State Management (Zustand)

```typescript
interface CVStore {
  currentSession: CVSession | null;
  cvData: CVSchema;
  chatHistory: ChatMessage[];
  isGenerating: boolean;
  
  updateCV: (delta: Partial<CVSchema>) => void;
  addMessage: (message: ChatMessage) => void;
  setSession: (session: CVSession) => void;
  reset: () => void;
}
```

---

## 8. Flujo de Datos

### 8.1 Flujo Completo de Creación de CV

```
┌─────────────┐
│   Usuario   │
└──────┬──────┘
       │ 1. "Quiero crear un CV para Senior Developer"
       ↓
┌─────────────────────────────────────────────────┐
│              Frontend (Next.js)                 │
│  POST /api/v1/sessions                         │
│  { target_role: "Senior Developer" }           │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│           Backend (FastAPI)                     │
│  1. Crear CVSession en DB                      │
│  2. Llamar Interview Agent                     │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│        Interview Agent (Claude)                 │
│  Genera pregunta de apertura                   │
│  "Cuéntame sobre tu rol actual..."             │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│              Frontend                           │
│  Muestra pregunta al usuario                   │
└──────┬──────────────────────────────────────────┘
       │
       │ 2. Usuario responde: "Soy Senior Dev en Acme..."
       ↓
┌─────────────────────────────────────────────────┐
│  POST /api/v1/sessions/{id}/chat               │
│  { message: "Soy Senior Dev en Acme..." }      │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│           Agent Orchestrator                    │
│  ┌─────────────────────────────────────┐       │
│  │ 1. Extractor Agent                  │       │
│  │    → Parsea respuesta               │       │
│  │    → Actualiza CV JSON              │       │
│  │    → Retorna delta                  │       │
│  └─────────────────────────────────────┘       │
│  ┌─────────────────────────────────────┐       │
│  │ 2. Interview Agent                  │       │
│  │    → Genera siguiente pregunta      │       │
│  └─────────────────────────────────────┘       │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│           PostgreSQL                            │
│  1. Guardar mensaje en chat_logs              │
│  2. Actualizar resume_data (JSONB)            │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│           Frontend (SSE)                        │
│  1. Recibe nueva pregunta                     │
│  2. Recibe CV delta                            │
│  3. Actualiza Zustand store                   │
│  4. Re-renderiza LivePreview                  │
└─────────────────────────────────────────────────┘

... (Loop continúa hasta que usuario dice "terminé")

       │ 3. Usuario: "Ya terminé"
       ↓
┌─────────────────────────────────────────────────┐
│  POST /api/v1/sessions/{id}/finalize           │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│           Redactor Agent                        │
│  Pule todos los logros                         │
│  Genera professional summary                   │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│           ATS Analyzer Agent                    │
│  Analiza CV vs Job Description                 │
│  Retorna score + feedback                      │
└──────┬──────────────────────────────────────────┘
       │
       ↓
┌─────────────────────────────────────────────────┐
│           Frontend                              │
│  Muestra CV final + ATS score                  │
│  Botón "Descargar PDF"                         │
└─────────────────────────────────────────────────┘
```

---

## 9. Seguridad

### 9.1 Autenticación y Autorización

```python
# JWT Tokens
- Access Token: 30 minutos
- Refresh Token: 7 días
- Algoritmo: HS256
- Secret Key: Variable de entorno

# Password Hashing
- Algoritmo: Bcrypt
- Rounds: 12

# Protected Routes
- Todos los endpoints (excepto /auth/*) requieren JWT
- Validación en middleware de FastAPI
```

### 9.2 Protección de Datos

- **Encryption at Rest**: PostgreSQL con encriptación
- **Encryption in Transit**: TLS 1.3 para todas las comunicaciones
- **PII Handling**: Datos del usuario nunca se envían a IA sin consentimiento
- **Data Retention**: CVs se auto-eliminan después de 90 días (configurable)

### 9.3 Rate Limiting

```python
# Redis-based rate limiting
- 100 requests/minuto por usuario
- 10 requests/minuto para endpoints de IA
- 1000 tokens máximo por sesión de CV
```

### 9.4 Input Validation

```python
# Pydantic schemas para todos los inputs
# Sanitización de inputs antes de enviar a LLM
# Validación de longitud de mensajes (max 2000 caracteres)
```

---

## 10. Deployment

### 10.1 Arquitectura de Producción

```
┌─────────────────────────────────────────────────┐
│         Vercel Edge Network                     │
│  ┌──────────────────────────────────────┐      │
│  │     Next.js Frontend                 │      │
│  │  - Static Generation                 │      │
│  │  - Edge Functions                    │      │
│  └──────────────────────────────────────┘      │
└──────────────┬──────────────────────────────────┘
               │ HTTPS
               ↓
┌─────────────────────────────────────────────────┐
│         Railway / Render                        │
│  ┌──────────────────────────────────────┐      │
│  │     FastAPI Backend                  │      │
│  │  - Gunicorn + Uvicorn Workers        │      │
│  │  - Auto-scaling                      │      │
│  └──────────────────────────────────────┘      │
│  ┌──────────────────────────────────────┐      │
│  │     Celery Workers                   │      │
│  └──────────────────────────────────────┘      │
└──────────────┬──────────────────────────────────┘
               │
               ↓
┌─────────────────────────────────────────────────┐
│         Managed Services                        │
│  ┌──────────────┐  ┌──────────────┐           │
│  │  PostgreSQL  │  │    Redis     │           │
│  │  (Railway)   │  │  (Railway)   │           │
│  └──────────────┘  └──────────────┘           │
└─────────────────────────────────────────────────┘
```

### 10.2 CI/CD Pipeline

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  test:
    - Run pytest (backend)
    - Run eslint (frontend)
    - Run type checks
  
  build:
    - Build Docker images
    - Push to registry
  
  deploy:
    - Deploy backend to Railway
    - Deploy frontend to Vercel
    - Run migrations
```

### 10.3 Monitoring

```python
# Sentry - Error Tracking
- Frontend errors
- Backend exceptions
- Performance monitoring

# PostHog - Product Analytics
- User behavior
- Feature usage
- Conversion funnels

# Grafana + Prometheus
- Infrastructure metrics
- API response times
- Database performance
```

---

## 11. Roadmap MVP

### Semana 1-2: Foundation ✅
- [x] Setup proyecto (Docker, estructura)
- [x] Autenticación básica (JWT)
- [x] Modelos de base de datos
- [x] Deploy staging

### Semana 3: Chat Interface
- [ ] Frontend: Componente de chat
- [ ] Backend: Endpoint de chat con SSE
- [ ] Interview Agent básico
- [ ] Persistencia de mensajes

### Semana 4: AI Extraction
- [ ] Extractor Agent completo
- [ ] Live preview del CV
- [ ] Delta updates en tiempo real
- [ ] Manejo de errores de IA

### Semana 5: PDF Generation
- [ ] 3 templates de CV (react-pdf)
- [ ] Endpoint de export
- [ ] Selector de templates
- [ ] Download functionality

### Semana 6: Polish & ATS
- [ ] Redactor Agent
- [ ] ATS Analyzer
- [ ] LinkedIn Advisor
- [ ] Flow de revisión final

### Semana 7-8: Testing & Launch
- [ ] Tests end-to-end
- [ ] Optimización de performance
- [ ] SEO
- [ ] Beta testing
- [ ] Deploy a producción

---

## 12. Métricas de Éxito

### MVP Launch Criteria
- [ ] Usuario puede completar un CV en < 15 minutos
- [ ] ATS score promedio > 80/100
- [ ] 90% de usuarios califican 4/5 estrellas o más
- [ ] Zero vulnerabilidades críticas de seguridad
- [ ] API uptime > 99.5%

### 3 Meses Post-Launch
- [ ] 1,000 usuarios registrados
- [ ] 500 CVs completados
- [ ] 100 suscriptores pagos ($10/mes)
- [ ] Duración promedio de sesión: 12-18 minutos
- [ ] NPS score > 50

---

## 13. Estimación de Costos

### Costos Mensuales (1000 usuarios)

| Servicio | Uso | Costo |
|----------|-----|-------|
| **Anthropic API** | ~500k tokens/usuario | $750 |
| **Vercel Pro** | Hosting + bandwidth | $20 |
| **Railway Starter** | Backend + DB + Redis | $20 |
| **Sentry** | 10k events/mes | $26 |
| **PostHog** | 1M events/mes | $0 (free tier) |
| **Total** | | **~$816/mes** |

**Revenue Target**: $10/usuario/mes → $10,000/mes  
**Breakeven**: ~82 usuarios pagos

---

## Conclusión

CVForge representa un cambio de paradigma en la creación de CVs al aprovechar IA conversacional para eliminar fricción. La arquitectura está diseñada para:

1. **Escalabilidad**: API stateless, workers async, caching
2. **Mantenibilidad**: Separación clara de responsabilidades, schemas tipados
3. **Eficiencia de Costos**: Renderizado de PDF en cliente, uso optimizado de LLM
4. **Experiencia de Usuario**: Feedback en tiempo real, UI hermosa, insights accionables

El roadmap MVP es agresivo pero alcanzable con un equipo enfocado. La clave del éxito es **perfeccionar la experiencia conversacional** — si los usuarios sienten que están hablando con un reclutador útil (no un chatbot), el producto se venderá solo.

---

**Versión del Documento**: 1.0  
**Última Actualización**: 2025-11-23  
**Autor**: CVForge Architecture Team  
**Estado**: Listo para Implementación
