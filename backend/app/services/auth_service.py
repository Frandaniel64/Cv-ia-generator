"""
CVForge Authentication Service
Business logic for user authentication and authorization
"""

from typing import Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status

from app.models.user import User, SubscriptionTier
from app.schemas.auth import (
    UserRegisterRequest,
    UserLoginRequest,
    UserResponse,
    TokenResponse,
    AuthResponse,
)
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_token_type,
)
from app.core.config import settings


class AuthService:
    """Service class for authentication operations"""
    
    @staticmethod
    def register_user(db: Session, user_data: UserRegisterRequest) -> AuthResponse:
        """
        Register a new user and return authentication response
        
        Args:
            db: Database session
            user_data: User registration data
            
        Returns:
            AuthResponse with user data and tokens
            
        Raises:
            HTTPException: If email already exists or registration fails
        """
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create new user
        try:
            hashed_password = get_password_hash(user_data.password)
            new_user = User(
                email=user_data.email,
                password_hash=hashed_password,
                full_name=user_data.full_name,
                subscription_tier=SubscriptionTier.FREE,
            )
            
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to create user. Email may already exist."
            )
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create user: {str(e)}"
            )
        
        # Generate tokens
        tokens = AuthService._generate_tokens(new_user)
        
        # Create response
        user_response = UserResponse.model_validate(new_user)
        return AuthResponse(user=user_response, tokens=tokens)
    
    @staticmethod
    def login_user(db: Session, login_data: UserLoginRequest) -> AuthResponse:
        """
        Authenticate user and return tokens
        
        Args:
            db: Database session
            login_data: User login credentials
            
        Returns:
            AuthResponse with user data and tokens
            
        Raises:
            HTTPException: If credentials are invalid
        """
        # Find user by email
        user = db.query(User).filter(User.email == login_data.email).first()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify password
        if not verify_password(login_data.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Generate tokens
        tokens = AuthService._generate_tokens(user)
        
        # Create response
        user_response = UserResponse.model_validate(user)
        return AuthResponse(user=user_response, tokens=tokens)
    
    @staticmethod
    def refresh_access_token(db: Session, refresh_token: str) -> TokenResponse:
        """
        Generate new access token from refresh token
        
        Args:
            db: Database session
            refresh_token: Valid refresh token
            
        Returns:
            New TokenResponse with fresh access token
            
        Raises:
            HTTPException: If refresh token is invalid
        """
        # Decode and validate refresh token
        payload = decode_token(refresh_token)
        
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify token type
        if not verify_token_type(payload, "refresh"):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Get user ID from token
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify user still exists
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Generate new tokens
        return AuthService._generate_tokens(user)
    
    @staticmethod
    def get_current_user(db: Session, token: str) -> User:
        """
        Get current user from access token
        
        Args:
            db: Database session
            token: JWT access token
            
        Returns:
            User object
            
        Raises:
            HTTPException: If token is invalid or user not found
        """
        # Decode token
        payload = decode_token(token)
        
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify token type
        if not verify_token_type(payload, "access"):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Get user ID
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Get user from database
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        return user
    
    @staticmethod
    def _generate_tokens(user: User) -> TokenResponse:
        """
        Generate access and refresh tokens for a user
        
        Args:
            user: User object
            
        Returns:
            TokenResponse with both tokens
        """
        # Create token data
        token_data = {
            "sub": str(user.id),
            "email": user.email,
        }
        
        # Generate tokens
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,  # Convert to seconds
        )
