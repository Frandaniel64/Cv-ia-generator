"""
CVForge CV Session Model
"""

from sqlalchemy import Column, String, Text, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
import enum

from app.core.database import Base


class SessionStatus(str, enum.Enum):
    """CV Session status"""
    INTERVIEWING = "interviewing"
    GENERATING = "generating"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class CVSession(Base):
    """CV Session model"""
    
    __tablename__ = "cv_sessions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    target_role = Column(String(255), nullable=False)
    job_description = Column(Text)
    status = Column(
        Enum(SessionStatus),
        default=SessionStatus.INTERVIEWING,
        nullable=False,
        index=True,
    )
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )
    
    # CV Data stored as JSON
    cv_data = Column(JSONB, default=dict, nullable=False)
    
    # Chat history stored as JSON array
    chat_history = Column(JSONB, default=list, nullable=False)
    
    completed_at = Column(DateTime)
    
    # Relationships
    user = relationship("User", back_populates="cv_sessions")
    
    def __repr__(self):
        return f"<CVSession {self.id} - {self.target_role}>"
