"""
CVForge CV Session API Endpoints
/api/v1/sessions routes for CV session management and chat
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import uuid

from app.api.dependencies import get_db, get_current_user
from app.schemas.cv_session import (
    CVSessionCreateRequest,
    CVSessionUpdateRequest,
    ChatMessageRequest,
    CVSessionResponse,
    CVSessionListResponse,
    ChatResponse,
)
from app.schemas.auth import MessageResponse
from app.services.cv_session_service import CVSessionService
from app.models.user import User


router = APIRouter()


@router.post(
    "",
    response_model=CVSessionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create new CV session",
    description="Create a new CV session and start the interview process",
)
async def create_session(
    session_data: CVSessionCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> CVSessionResponse:
    """
    Create a new CV session
    
    - **target_role**: The job role you're targeting
    - **job_description**: Optional job description to tailor the CV
    
    Returns the created session with initial AI greeting
    """
    return CVSessionService.create_session(db, current_user, session_data)


@router.get(
    "",
    response_model=CVSessionListResponse,
    summary="List CV sessions",
    description="Get all CV sessions for the current user",
)
async def list_sessions(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> CVSessionListResponse:
    """
    List all CV sessions for the current user
    
    - **skip**: Number of records to skip (pagination)
    - **limit**: Maximum number of records to return
    
    Returns list of CV sessions ordered by most recent
    """
    sessions = CVSessionService.list_sessions(db, current_user, skip, limit)
    return CVSessionListResponse(
        sessions=sessions,
        total=len(sessions)
    )


@router.get(
    "/{session_id}",
    response_model=CVSessionResponse,
    summary="Get CV session",
    description="Get a specific CV session by ID",
)
async def get_session(
    session_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> CVSessionResponse:
    """
    Get a specific CV session
    
    - **session_id**: UUID of the CV session
    
    Returns the complete session including chat history and CV data
    """
    return CVSessionService.get_session(db, session_id, current_user)


@router.patch(
    "/{session_id}",
    response_model=CVSessionResponse,
    summary="Update CV session",
    description="Update CV session details",
)
async def update_session(
    session_id: uuid.UUID,
    update_data: CVSessionUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> CVSessionResponse:
    """
    Update a CV session
    
    - **session_id**: UUID of the CV session
    - **update_data**: Fields to update
    
    Returns the updated session
    """
    return CVSessionService.update_session(db, session_id, current_user, update_data)


@router.delete(
    "/{session_id}",
    response_model=MessageResponse,
    summary="Delete CV session",
    description="Delete a CV session permanently",
)
async def delete_session(
    session_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> MessageResponse:
    """
    Delete a CV session
    
    - **session_id**: UUID of the CV session
    
    Permanently deletes the session and all associated data
    """
    CVSessionService.delete_session(db, session_id, current_user)
    return MessageResponse(message="CV session deleted successfully")


@router.post(
    "/{session_id}/chat",
    response_model=ChatResponse,
    summary="Send chat message",
    description="Send a message in the CV session and get AI response",
)
async def send_message(
    session_id: uuid.UUID,
    message_data: ChatMessageRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> ChatResponse:
    """
    Send a message in the CV session
    
    - **session_id**: UUID of the CV session
    - **message**: Your message to the AI
    
    Returns AI response with updated CV data
    """
    return await CVSessionService.send_message(db, session_id, current_user, message_data)


@router.get(
    "/{session_id}/export/json",
    response_model=dict,
    summary="Export CV as JSON",
    description="Export the CV data as JSON",
)
async def export_json(
    session_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> dict:
    """
    Export CV as JSON
    
    - **session_id**: UUID of the CV session
    
    Returns the complete CV data in JSON format
    """
    session = CVSessionService.get_session(db, session_id, current_user)
    return session.cv_data.model_dump()
