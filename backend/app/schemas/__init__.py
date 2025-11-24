"""
CVForge Schemas Package
"""

from app.schemas.auth import (
    UserRegisterRequest,
    UserLoginRequest,
    RefreshTokenRequest,
    TokenResponse,
    UserResponse,
    AuthResponse,
    MessageResponse,
)
from app.schemas.cv_session import (
    CVSessionCreateRequest,
    CVSessionUpdateRequest,
    ChatMessageRequest,
    CVSessionResponse,
    CVSessionListResponse,
    ChatResponse,
    ChatMessageResponse,
    CVDataResponse,
)

__all__ = [
    # Auth schemas
    "UserRegisterRequest",
    "UserLoginRequest",
    "RefreshTokenRequest",
    "TokenResponse",
    "UserResponse",
    "AuthResponse",
    "MessageResponse",
    # CV Session schemas
    "CVSessionCreateRequest",
    "CVSessionUpdateRequest",
    "ChatMessageRequest",
    "CVSessionResponse",
    "CVSessionListResponse",
    "ChatResponse",
    "ChatMessageResponse",
    "CVDataResponse",
]
