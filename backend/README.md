# CVForge Backend

Backend API for CVForge - AI-powered CV generation platform built with FastAPI.

## 🚀 Features

- ✅ **User Authentication** - JWT-based authentication with access and refresh tokens
- ✅ **User Management** - Registration, login, profile management
- ✅ **PostgreSQL Database** - Robust data persistence with SQLAlchemy ORM
- ✅ **Redis Caching** - Fast session and cache management
- 🔄 **AI Integration** - Claude and GPT integration (coming soon)
- 🔄 **CV Generation** - Interactive CV creation with AI (coming soon)
- 🔄 **Export Functionality** - PDF/DOCX export (coming soon)

## 📋 Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis 7+
- Docker & Docker Compose (recommended)

## 🛠️ Setup

### Option 1: Docker (Recommended)

```bash
# From project root
docker-compose up backend
```

### Option 2: Local Development

1. **Create virtual environment:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables:**
```bash
cp ../.env.example ../.env
# Edit .env with your configuration
```

4. **Initialize database:**
```bash
python scripts/init_db.py
```

5. **Create test user (optional):**
```bash
python scripts/create_test_user.py
```

6. **Run the server:**
```bash
python -m app.main
# Or with uvicorn directly:
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📚 API Documentation

Once the server is running, access:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **Authentication API Docs:** [docs/API_AUTH.md](docs/API_AUTH.md)

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication:

1. **Register** or **Login** to get tokens
2. Include access token in `Authorization: Bearer <token>` header
3. Refresh tokens when access token expires

See [Authentication API Documentation](docs/API_AUTH.md) for details.

## 🗂️ Project Structure

```
backend/
├── alembic/              # Database migrations
│   ├── versions/         # Migration scripts
│   └── env.py           # Alembic configuration
├── app/
│   ├── api/             # API endpoints
│   │   ├── v1/          # API version 1
│   │   │   └── auth.py  # Authentication endpoints
│   │   └── dependencies.py  # Dependency injection
│   ├── core/            # Core functionality
│   │   ├── config.py    # Configuration settings
│   │   ├── database.py  # Database setup
│   │   └── security.py  # Security utilities
│   ├── models/          # SQLAlchemy models
│   │   ├── user.py      # User model
│   │   └── cv_session.py # CV session model
│   ├── schemas/         # Pydantic schemas
│   │   └── auth.py      # Authentication schemas
│   ├── services/        # Business logic
│   │   └── auth_service.py  # Authentication service
│   └── main.py          # FastAPI application
├── scripts/             # Utility scripts
│   ├── init_db.py       # Initialize database
│   └── create_test_user.py  # Create test user
├── docs/                # Documentation
│   └── API_AUTH.md      # Authentication API docs
├── requirements.txt     # Python dependencies
├── alembic.ini         # Alembic configuration
└── Dockerfile          # Docker configuration
```

## 🧪 Testing

### Quick Test with cURL

**Register a new user:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123",
    "full_name": "Test User"
  }'
```

**Login:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123"
  }'
```

**Get current user:**
```bash
curl -X GET http://localhost:8000/api/v1/auth/me \
  -H "Authorization: Bearer <your_access_token>"
```

### Test User Credentials

If you ran `create_test_user.py`:
- **Email:** test@cvforge.com
- **Password:** TestPass123

## 🗄️ Database Migrations

Using Alembic for database migrations:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1

# View migration history
alembic history
```

## 🔧 Configuration

Key environment variables (`.env`):

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/cvforge

# Redis
REDIS_URL=redis://localhost:6379/0

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# AI Services
ANTHROPIC_API_KEY=your-anthropic-key
OPENAI_API_KEY=your-openai-key

# Application
ENVIRONMENT=development
LOG_LEVEL=INFO
CORS_ORIGINS=http://localhost:3000
```

## 📦 Dependencies

Main dependencies:
- **FastAPI** - Modern web framework
- **SQLAlchemy** - ORM for database
- **Alembic** - Database migrations
- **Pydantic** - Data validation
- **python-jose** - JWT tokens
- **passlib** - Password hashing
- **LangChain** - AI integration
- **Celery** - Task queue
- **Redis** - Caching

See [requirements.txt](requirements.txt) for complete list.

## 🐛 Troubleshooting

### Database Connection Issues
```bash
# Check if PostgreSQL is running
docker-compose ps

# View logs
docker-compose logs backend
```

### Import Errors
```bash
# Make sure you're in the backend directory
cd backend

# Reinstall dependencies
pip install -r requirements.txt
```

### Migration Issues
```bash
# Reset database (WARNING: deletes all data)
python scripts/init_db.py
```

## 🚀 Next Steps

- [ ] Implement CV session management
- [ ] Add AI chat integration
- [ ] Implement PDF/DOCX export
- [ ] Add rate limiting
- [ ] Implement email verification
- [ ] Add password reset functionality
- [ ] Implement subscription management

## 📝 License

MIT License - see LICENSE file for details

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

**Happy Coding! 🎉**
