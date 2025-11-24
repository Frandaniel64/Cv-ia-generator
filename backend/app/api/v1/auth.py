"""
CVForge Authentication API Endpoints
/api/v1/auth routes for registration, login, and token management
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_current_user
from app.schemas.auth import (
    UserRegisterRequest,
    UserLoginRequest,
    RefreshTokenRequest,
    AuthResponse,
    TokenResponse,
    UserResponse,
    MessageResponse,
)
from app.services.auth_service import AuthService
from app.models.user import User


router = APIRouter()


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register new user",
    description="Create a new user account and receive authentication tokens",
)
async def register(
    user_data: UserRegisterRequest,
    db: Session = Depends(get_db)
) -> AuthResponse:
    """
    Register a new user account
    
    - **email**: Valid email address (must be unique)
    - **password**: Strong password (min 8 chars, 1 uppercase, 1 lowercase, 1 digit)
    - **full_name**: Optional full name
    
    Returns user data and authentication tokens
    """
    return AuthService.register_user(db, user_data)


@router.post(
    "/login",
    response_model=AuthResponse,
    summary="User login",
    description="Authenticate user and receive tokens",
)
async def login(
    login_data: UserLoginRequest,
    db: Session = Depends(get_db)
) -> AuthResponse:
    """
    Authenticate user with email and password
    
    - **email**: User's email address
    - **password**: User's password
    
    Returns user data and authentication tokens
    """
    return AuthService.login_user(db, login_data)


@router.post(
    "/refresh",
    response_model=TokenResponse,
    summary="Refresh access token",
    description="Get a new access token using a refresh token",
)
async def refresh_token(
    refresh_data: RefreshTokenRequest,
    db: Session = Depends(get_db)
) -> TokenResponse:
    """
    Refresh access token
    
    - **refresh_token**: Valid refresh token
    
    Returns new access and refresh tokens
    """
    return AuthService.refresh_access_token(db, refresh_data.refresh_token)


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user",
    description="Get current authenticated user's information",
)
async def get_me(
    current_user: User = Depends(get_current_user)
) -> UserResponse:
    """
    Get current user's profile information
    
    Requires valid access token in Authorization header
    """
    return UserResponse.model_validate(current_user)


@router.post(
    "/logout",
    response_model=MessageResponse,
    summary="Logout user",
    description="Logout current user (client should discard tokens)",
)
async def logout(
    current_user: User = Depends(get_current_user)
) -> MessageResponse:
    """
    Logout user
    
    Note: Since we're using stateless JWT tokens, the actual logout
    happens on the client side by discarding the tokens.
    This endpoint is here for API completeness and can be extended
    to implement token blacklisting if needed.
    """
    return MessageResponse(message="Successfully logged out")


@router.get(
    "/verify",
    response_model=MessageResponse,
    summary="Verify token",
    description="Verify if the current access token is valid",
)
async def verify_token(
    current_user: User = Depends(get_current_user)
) -> MessageResponse:
    """
    Verify if access token is valid
    
    Returns success message if token is valid, otherwise returns 401
    """
    return MessageResponse(message="Token is valid")
