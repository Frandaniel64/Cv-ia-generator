"""
CVForge - AI CV Generator Backend
Main FastAPI Application
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

# Create FastAPI app
app = FastAPI(
    title="CVForge API",
    version="1.0.0",
    description="AI-powered CV generation platform",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
from app.api.v1 import auth
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
# Additional routers will be added later:
# from app.api.v1 import sessions, chat, export
# app.include_router(sessions.router, prefix="/api/v1/sessions", tags=["CV Sessions"])
# app.include_router(chat.router, prefix="/api/v1", tags=["Chat"])
# app.include_router(export.router, prefix="/api/v1", tags=["Export"])


@app.get("/")
async def root():
    """Root endpoint - API status"""
    return {
        "message": "CVForge API is running",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
async def health_check():
    """Health check endpoint for Docker"""
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True if settings.ENVIRONMENT == "development" else False,
        log_level=settings.LOG_LEVEL.lower(),
    )
