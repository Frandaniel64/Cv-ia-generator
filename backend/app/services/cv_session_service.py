"""
CVForge CV Session Service
Business logic for CV session management
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from datetime import datetime
import uuid

from app.models.cv_session import CVSession, SessionStatus
from app.models.user import User
from app.schemas.cv_session import (
    CVSessionCreateRequest,
    CVSessionUpdateRequest,
    ChatMessageRequest,
    CVSessionResponse,
    ChatResponse,
    ChatMessageResponse,
    CVDataResponse,
)
from app.services.ai_service import AIService


class CVSessionService:
    """Service class for CV session operations"""
    
    @staticmethod
    def create_session(
        db: Session,
        user: User,
        session_data: CVSessionCreateRequest
    ) -> CVSessionResponse:
        """
        Create a new CV session
        
        Args:
            db: Database session
            user: Current user
            session_data: Session creation data
            
        Returns:
            Created CV session
        """
        try:
            # Create initial CV data structure
            initial_cv_data = {
                "personal_info": {},
                "experience": [],
                "education": [],
                "skills": [],
                "languages": [],
                "certifications": [],
                "projects": []
            }
            
            # Create initial chat message
            initial_message = AIService._create_initial_message(
                session_data.target_role,
                session_data.job_description
            )
            
            initial_chat = [
                {
                    "id": f"msg_{uuid.uuid4().hex[:8]}",
                    "role": "assistant",
                    "content": initial_message,
                    "timestamp": datetime.utcnow().isoformat()
                }
            ]
            
            # Create session
            new_session = CVSession(
                user_id=user.id,
                target_role=session_data.target_role,
                job_description=session_data.job_description,
                status=SessionStatus.INTERVIEWING,
                cv_data=initial_cv_data,
                chat_history=initial_chat
            )
            
            db.add(new_session)
            db.commit()
            db.refresh(new_session)
            
            return CVSessionService._to_response(new_session)
            
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create CV session: {str(e)}"
            )
    
    @staticmethod
    def get_session(
        db: Session,
        session_id: uuid.UUID,
        user: User
    ) -> CVSessionResponse:
        """
        Get a CV session by ID
        
        Args:
            db: Database session
            session_id: Session ID
            user: Current user
            
        Returns:
            CV session
        """
        session = db.query(CVSession).filter(
            CVSession.id == session_id,
            CVSession.user_id == user.id
        ).first()
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="CV session not found"
            )
        
        return CVSessionService._to_response(session)
    
    @staticmethod
    def list_sessions(
        db: Session,
        user: User,
        skip: int = 0,
        limit: int = 100
    ) -> List[CVSessionResponse]:
        """
        List all CV sessions for a user
        
        Args:
            db: Database session
            user: Current user
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of CV sessions
        """
        sessions = db.query(CVSession).filter(
            CVSession.user_id == user.id
        ).order_by(
            CVSession.updated_at.desc()
        ).offset(skip).limit(limit).all()
        
        return [CVSessionService._to_response(s) for s in sessions]
    
    @staticmethod
    def update_session(
        db: Session,
        session_id: uuid.UUID,
        user: User,
        update_data: CVSessionUpdateRequest
    ) -> CVSessionResponse:
        """
        Update a CV session
        
        Args:
            db: Database session
            session_id: Session ID
            user: Current user
            update_data: Update data
            
        Returns:
            Updated CV session
        """
        session = db.query(CVSession).filter(
            CVSession.id == session_id,
            CVSession.user_id == user.id
        ).first()
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="CV session not found"
            )
        
        # Update fields
        if update_data.target_role is not None:
            session.target_role = update_data.target_role
        if update_data.job_description is not None:
            session.job_description = update_data.job_description
        if update_data.status is not None:
            session.status = SessionStatus(update_data.status)
            if update_data.status == "completed" and not session.completed_at:
                session.completed_at = datetime.utcnow()
        
        try:
            db.commit()
            db.refresh(session)
            return CVSessionService._to_response(session)
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to update CV session: {str(e)}"
            )
    
    @staticmethod
    def delete_session(
        db: Session,
        session_id: uuid.UUID,
        user: User
    ) -> None:
        """
        Delete a CV session
        
        Args:
            db: Database session
            session_id: Session ID
            user: Current user
        """
        session = db.query(CVSession).filter(
            CVSession.id == session_id,
            CVSession.user_id == user.id
        ).first()
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="CV session not found"
            )
        
        try:
            db.delete(session)
            db.commit()
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to delete CV session: {str(e)}"
            )
    
    @staticmethod
    async def send_message(
        db: Session,
        session_id: uuid.UUID,
        user: User,
        message_data: ChatMessageRequest
    ) -> ChatResponse:
        """
        Send a message in a CV session and get AI response
        
        Args:
            db: Database session
            session_id: Session ID
            user: Current user
            message_data: Message data
            
        Returns:
            AI response with updated CV data
        """
        session = db.query(CVSession).filter(
            CVSession.id == session_id,
            CVSession.user_id == user.id
        ).first()
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="CV session not found"
            )
        
        # Add user message to chat history
        user_msg = {
            "id": f"msg_{uuid.uuid4().hex[:8]}",
            "role": "user",
            "content": message_data.message,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        chat_history = session.chat_history or []
        chat_history.append(user_msg)
        
        # Get AI response
        ai_message, cv_updates, is_complete = await AIService.process_message(
            message_data.message,
            session.cv_data or {},
            chat_history,
            session.target_role
        )
        
        # Add AI message to chat history
        ai_msg = {
            "id": f"msg_{uuid.uuid4().hex[:8]}",
            "role": "assistant",
            "content": ai_message,
            "timestamp": datetime.utcnow().isoformat()
        }
        chat_history.append(ai_msg)
        
        # Update CV data
        updated_cv_data = AIService.merge_cv_data(
            session.cv_data or {},
            cv_updates
        )
        
        # Update session
        session.chat_history = chat_history
        session.cv_data = updated_cv_data
        
        if is_complete and session.status == SessionStatus.INTERVIEWING:
            session.status = SessionStatus.COMPLETED
            session.completed_at = datetime.utcnow()
        
        try:
            db.commit()
            db.refresh(session)
            
            return ChatResponse(
                message=ChatMessageResponse(**ai_msg),
                cv_data=CVDataResponse(**updated_cv_data),
                is_complete=is_complete,
                next_question=None if is_complete else "Continue conversation"
            )
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to process message: {str(e)}"
            )
    
    @staticmethod
    def _to_response(session: CVSession) -> CVSessionResponse:
        """Convert CVSession model to response schema"""
        chat_history = [
            ChatMessageResponse(**msg)
            for msg in (session.chat_history or [])
        ]
        
        cv_data = CVDataResponse(**(session.cv_data or {}))
        
        return CVSessionResponse(
            id=session.id,
            user_id=session.user_id,
            target_role=session.target_role,
            job_description=session.job_description,
            status=session.status.value,
            cv_data=cv_data,
            chat_history=chat_history,
            created_at=session.created_at,
            updated_at=session.updated_at,
            completed_at=session.completed_at
        )
