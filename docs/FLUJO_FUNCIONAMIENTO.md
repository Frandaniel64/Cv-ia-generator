# 🔄 Flujo de Funcionamiento - CVForge

## 📋 Resumen Ejecutivo

**CVForge** es una plataforma que genera CVs profesionales mediante conversación con IA. El usuario chatea con un "reclutador virtual" que va construyendo su CV en tiempo real.

---

## 🏗️ Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                    USUARIO (Navegador)                       │
│                    http://localhost:3000                     │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              FRONTEND - Next.js 14 (TypeScript)              │
│  ┌──────────┬──────────┬──────────┬──────────┬──────────┐  │
│  │  Home    │  Login   │Dashboard │   Chat   │ Preview  │  │
│  │  Page    │  /Auth   │  /CVs    │Interface │   CV     │  │
│  └──────────┴──────────┴──────────┴──────────┴──────────┘  │
│              Tailwind CSS + shadcn/ui Components             │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/REST API
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              BACKEND - FastAPI (Python)                      │
│              http://localhost:8000                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  API Endpoints:                                       │  │
│  │  • POST /api/v1/auth/register                        │  │
│  │  • POST /api/v1/auth/login                           │  │
│  │  • GET  /api/v1/sessions (listar CVs)               │  │
│  │  • POST /api/v1/sessions (crear nuevo CV)           │  │
│  │  • POST /api/v1/chat/message (enviar mensaje)       │  │
│  │  • GET  /api/v1/export/{session_id}/pdf             │  │
│  └──────────────────────────────────────────────────────┘  │
└────┬────────────────────┬────────────────────┬──────────────┘
     │                    │                    │
     ▼                    ▼                    ▼
┌──────────┐      ┌──────────────┐    ┌─────────────────┐
│PostgreSQL│      │    Redis     │    │  Celery Worker  │
│  :5432   │      │    :6379     │    │  (Background)   │
│          │      │              │    │                 │
│ • users  │      │ • Cache      │    │ • AI Tasks      │
│ • cvs    │      │ • Sessions   │    │ • PDF Export    │
│ • chats  │      │ • Task Queue │    │ • Emails        │
└──────────┘      └──────────────┘    └────────┬────────┘
                                               │
                                               ▼
                                    ┌──────────────────┐
                                    │   AI Services    │
                                    │                  │
                                    │ • Anthropic      │
                                    │   Claude         │
                                    │ • OpenAI GPT     │
                                    └──────────────────┘
```

---

## 🎯 Flujo Completo: De Usuario a CV Generado

### **FASE 1: Autenticación** 🔐

```
1. Usuario visita http://localhost:3000
2. Click en "Sign In" o "Get Started"
3. Frontend → POST /api/v1/auth/register
   {
     "email": "user@example.com",
     "password": "***",
     "name": "Juan Pérez"
   }
4. Backend:
   - Hashea la contraseña (bcrypt)
   - Guarda usuario en PostgreSQL
   - Genera JWT token
5. Backend → Frontend: { "token": "eyJ...", "user": {...} }
6. Frontend guarda token en localStorage
7. Redirección a /dashboard
```

### **FASE 2: Crear Nueva Sesión de CV** 📝

```
1. Usuario en Dashboard → Click "New CV"
2. Frontend → POST /api/v1/sessions
   Headers: { Authorization: "Bearer eyJ..." }
   Body: { "title": "CV para Google" }
3. Backend:
   - Valida JWT token
   - Crea registro en tabla cv_sessions
   - Inicializa estructura vacía del CV
4. Backend → Frontend: 
   {
     "session_id": "uuid-123",
     "title": "CV para Google",
     "status": "draft",
     "cv_data": {}
   }
5. Frontend redirecciona a /chat/{session_id}
```

### **FASE 3: Conversación con IA** 💬

**Esta es la parte CORE de CVForge**

```
┌─────────────────────────────────────────────────────────────┐
│  PANTALLA DIVIDIDA EN 2:                                    │
│  ┌──────────────────┬──────────────────────────────────┐   │
│  │  CHAT (izq)      │  CV PREVIEW (derecha)            │   │
│  │                  │                                   │   │
│  │  AI: "¡Hola!     │  ┌─────────────────────────────┐ │   │
│  │  Soy tu          │  │  JUAN PÉREZ                 │ │   │
│  │  reclutador.     │  │  ─────────────────────────  │ │   │
│  │  ¿Cuál es tu     │  │                             │ │   │
│  │  nombre?"        │  │  [Secciones se llenan       │ │   │
│  │                  │  │   en tiempo real]           │ │   │
│  │  User: "Juan     │  │                             │ │   │
│  │  Pérez"          │  │  EXPERIENCIA:               │ │   │
│  │                  │  │  • ...                      │ │   │
│  │  AI: "Perfecto   │  │                             │ │   │
│  │  Juan. ¿Cuál     │  │  EDUCACIÓN:                 │ │   │
│  │  es tu puesto    │  │  • ...                      │ │   │
│  │  actual?"        │  │                             │ │   │
│  └──────────────────┴──────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

**Flujo técnico del chat:**

```
1. Usuario escribe: "Soy desarrollador Full Stack con 5 años de experiencia"

2. Frontend → POST /api/v1/chat/message
   {
     "session_id": "uuid-123",
     "message": "Soy desarrollador Full Stack con 5 años de experiencia",
     "timestamp": "2024-01-20T10:30:00Z"
   }

3. Backend recibe el mensaje:
   a) Guarda mensaje en PostgreSQL (tabla: chat_messages)
   b) Obtiene historial completo de la conversación
   c) Construye prompt para la IA:
      ```
      System: Eres un reclutador experto. Extrae información 
              para un CV profesional. Formato JSON.
      
      Historial:
      - AI: "¿Cuál es tu nombre?"
      - User: "Juan Pérez"
      - AI: "¿Cuál es tu puesto actual?"
      - User: "Soy desarrollador Full Stack con 5 años..."
      
      Extrae: nombre, puesto, años de experiencia, skills
      ```

4. Backend → Celery Task (Asíncrono)
   - Evita bloquear la API
   - Tarea: "generate_cv_section"
   - Cola: Redis

5. Celery Worker procesa:
   a) Toma tarea de Redis
   b) Llama a Anthropic Claude API:
      ```python
      response = anthropic.messages.create(
          model="claude-3-sonnet-20240229",
          messages=[{"role": "user", "content": prompt}]
      )
      ```
   c) Claude responde (JSON):
      ```json
      {
        "extracted_data": {
          "name": "Juan Pérez",
          "current_position": "Desarrollador Full Stack",
          "years_experience": 5,
          "skills": ["JavaScript", "Python", "React", "Node.js"]
        },
        "next_question": "¿En qué empresa trabajas actualmente?",
        "cv_section": "experience"
      }
      ```
   d) Worker actualiza PostgreSQL:
      - Tabla cv_data: agrega/actualiza sección
      - Tabla chat_messages: guarda respuesta de IA

6. Backend → Frontend (WebSocket o Polling):
   {
     "ai_response": "¿En qué empresa trabajas actualmente?",
     "cv_update": {
       "section": "experience",
       "data": {
         "position": "Desarrollador Full Stack",
         "years": 5
       }
     }
   }

7. Frontend actualiza AMBOS lados:
   - Chat: Muestra pregunta de IA
   - Preview: Actualiza sección de experiencia en tiempo real
```

### **FASE 4: Refinamiento y Optimización ATS** 🎯

```
1. Usuario termina la conversación
2. Frontend → POST /api/v1/analyze/ats
   { "session_id": "uuid-123" }

3. Backend → Celery Task: "analyze_ats_score"
4. Worker:
   - Analiza el CV completo
   - Compara con mejores prácticas ATS
   - Genera score (0-100)
   - Sugiere mejoras

5. Backend → Frontend:
   {
     "ats_score": 85,
     "suggestions": [
       "Agrega más keywords técnicas",
       "Cuantifica tus logros (ej: 'Aumenté ventas 30%')"
     ]
   }

6. Usuario puede:
   - Aceptar sugerencias automáticas
   - Continuar conversación para mejorar
```

### **FASE 5: Exportación** 📄

```
1. Usuario → Click "Download PDF"
2. Frontend → GET /api/v1/export/{session_id}/pdf

3. Backend → Celery Task: "generate_pdf"
4. Worker:
   - Obtiene cv_data de PostgreSQL
   - Usa librería (ReportLab/WeasyPrint)
   - Genera PDF profesional
   - Guarda en storage temporal

5. Backend → Frontend: 
   - Stream del archivo PDF
   - Headers: Content-Type: application/pdf

6. Navegador descarga: "Juan_Perez_CV.pdf"
```

---

## 🔄 Estado Actual del Proyecto

### ✅ **Implementado:**
- ✅ Infraestructura Docker completa
- ✅ PostgreSQL configurado
- ✅ Redis funcionando
- ✅ Backend FastAPI base
- ✅ Frontend Next.js con página principal
- ✅ Tailwind CSS configurado

### 🚧 **Por Implementar:**
- ⏳ Modelos de base de datos (SQLAlchemy)
- ⏳ Sistema de autenticación (JWT)
- ⏳ Endpoints de API
- ⏳ Integración con Anthropic/OpenAI
- ⏳ Componentes de chat
- ⏳ Preview de CV en tiempo real
- ⏳ Generación de PDF
- ⏳ Celery tasks

---

## 🚀 Próximos Pasos Sugeridos

### **Opción 1: Desarrollo Incremental (Recomendado)**
```
1. Crear modelos de base de datos
2. Implementar autenticación básica
3. Crear endpoint de chat simple
4. Integrar IA (Claude/GPT)
5. Construir interfaz de chat
6. Agregar preview de CV
7. Implementar exportación PDF
```

### **Opción 2: Prototipo Rápido**
```
1. Chat básico sin autenticación
2. Integración directa con IA (sin Celery)
3. Preview simple del CV
4. Exportación básica
```

---

## 📊 Tecnologías y Versiones

| Componente | Tecnología | Puerto | Estado |
|------------|------------|--------|--------|
| Frontend | Next.js 14.0.4 | 3000 | ✅ Running |
| Backend | FastAPI 0.109.0 | 8000 | ✅ Running |
| Database | PostgreSQL 15 | 5432 | ✅ Running |
| Cache | Redis 7 | 6379 | ✅ Running |
| Worker | Celery 5.3.6 | - | ⚠️ Pendiente config |
| IA | Anthropic Claude | API | ⏳ Por integrar |

---

## 💡 Ejemplo de Conversación Completa

```
AI: ¡Hola! Soy tu asistente de CV. ¿Cómo te llamas?
User: Juan Pérez

AI: Encantado, Juan. ¿Cuál es tu profesión actual?
User: Soy desarrollador Full Stack

AI: Excelente. ¿Cuántos años de experiencia tienes?
User: 5 años

AI: ¿Qué tecnologías dominas?
User: React, Node.js, Python, PostgreSQL, Docker

AI: Perfecto. ¿En qué empresa trabajas actualmente?
User: TechCorp SA

AI: ¿Cuál es tu logro más importante en TechCorp?
User: Reduje el tiempo de carga de la app en 60% optimizando queries

AI: ¡Impresionante! ¿Tienes título universitario?
User: Sí, Ingeniería en Sistemas de la UBA

[... continúa hasta completar todas las secciones ...]

AI: Perfecto, Juan. Tu CV está listo. 
    Score ATS: 92/100 ✅
    ¿Quieres descargarlo en PDF?
```

---

## 🎨 Vista Previa del CV Generado

```
┌─────────────────────────────────────────────┐
│  JUAN PÉREZ                                 │
│  Desarrollador Full Stack                   │
│  juan.perez@email.com | +54 11 1234-5678   │
├─────────────────────────────────────────────┤
│  RESUMEN PROFESIONAL                        │
│  Desarrollador Full Stack con 5 años de     │
│  experiencia en React, Node.js y Python...  │
├─────────────────────────────────────────────┤
│  EXPERIENCIA LABORAL                        │
│  ───────────────────────────────────────    │
│  Desarrollador Full Stack | TechCorp SA     │
│  2019 - Presente                            │
│  • Reduje tiempo de carga 60% optimizando   │
│    queries PostgreSQL                       │
│  • Implementé arquitectura microservicios   │
│  • Lideré equipo de 3 desarrolladores       │
├─────────────────────────────────────────────┤
│  EDUCACIÓN                                  │
│  ───────────────────────────────────────    │
│  Ingeniería en Sistemas                     │
│  Universidad de Buenos Aires | 2014-2019    │
├─────────────────────────────────────────────┤
│  HABILIDADES TÉCNICAS                       │
│  ───────────────────────────────────────    │
│  Frontend: React, Next.js, TypeScript       │
│  Backend: Node.js, Python, FastAPI          │
│  Databases: PostgreSQL, Redis, MongoDB      │
│  DevOps: Docker, AWS, CI/CD                 │
└─────────────────────────────────────────────┘
```

---

## 🔧 Comandos Útiles

```bash
# Ver logs del frontend
docker logs cvforge-frontend -f

# Ver logs del backend
docker logs cvforge-backend -f

# Reiniciar un servicio
docker compose restart frontend

# Ver estado de todos los servicios
docker compose ps

# Acceder a la base de datos
docker exec -it cvforge-postgres psql -U cvforge -d cvforge_dev

# Ver cola de Redis
docker exec -it cvforge-redis redis-cli
```

---

## 📞 Endpoints Disponibles Actualmente

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

¿Quieres que empiece a implementar alguna de estas funcionalidades?
