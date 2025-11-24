"""
CVForge CV Session Schemas
Pydantic models for CV session management
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
import uuid


# ============================================================================
# Request Schemas
# ============================================================================

class CVSessionCreateRequest(BaseModel):
    """Schema for creating a new CV session"""
    target_role: str = Field(..., min_length=1, max_length=255, description="Target job role")
    job_description: Optional[str] = Field(None, description="Job description (optional)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "target_role": "Senior Full Stack Developer",
                "job_description": "We are looking for an experienced developer..."
            }
        }


class CVSessionUpdateRequest(BaseModel):
    """Schema for updating a CV session"""
    target_role: Optional[str] = Field(None, min_length=1, max_length=255)
    job_description: Optional[str] = None
    status: Optional[str] = Field(None, pattern="^(interviewing|generating|completed|archived)$")
    
    class Config:
        json_schema_extra = {
            "example": {
                "target_role": "Senior Full Stack Developer",
                "status": "completed"
            }
        }


class ChatMessageRequest(BaseModel):
    """Schema for sending a chat message"""
    message: str = Field(..., min_length=1, description="User message")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "I have 5 years of experience in React and Node.js"
            }
        }


# ============================================================================
# Response Schemas
# ============================================================================

class ChatMessageResponse(BaseModel):
    """Schema for a chat message"""
    id: str = Field(..., description="Message ID")
    role: str = Field(..., description="Message role (user/assistant)")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(..., description="Message timestamp")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "msg_123",
                "role": "assistant",
                "content": "Great! Tell me more about your React projects.",
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class CVDataResponse(BaseModel):
    """Schema for CV data"""
    personal_info: Dict[str, Any] = Field(default_factory=dict, description="Personal information")
    experience: List[Dict[str, Any]] = Field(default_factory=list, description="Work experience")
    education: List[Dict[str, Any]] = Field(default_factory=list, description="Education")
    skills: List[str] = Field(default_factory=list, description="Skills")
    languages: List[Dict[str, str]] = Field(default_factory=list, description="Languages")
    certifications: List[Dict[str, Any]] = Field(default_factory=list, description="Certifications")
    projects: List[Dict[str, Any]] = Field(default_factory=list, description="Projects")
    
    class Config:
        json_schema_extra = {
            "example": {
                "personal_info": {
                    "name": "John Doe",
                    "email": "john@example.com",
                    "phone": "+1234567890",
                    "location": "New York, USA"
                },
                "experience": [
                    {
                        "title": "Senior Developer",
                        "company": "Tech Corp",
                        "start_date": "2020-01",
                        "end_date": "present",
                        "description": "Led development of..."
                    }
                ],
                "skills": ["React", "Node.js", "Python", "AWS"]
            }
        }


class CVSessionResponse(BaseModel):
    """Schema for CV session response"""
    id: uuid.UUID = Field(..., description="Session ID")
    user_id: uuid.UUID = Field(..., description="User ID")
    target_role: str = Field(..., description="Target job role")
    job_description: Optional[str] = Field(None, description="Job description")
    status: str = Field(..., description="Session status")
    cv_data: CVDataResponse = Field(default_factory=CVDataResponse, description="CV data")
    chat_history: List[ChatMessageResponse] = Field(default_factory=list, description="Chat history")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "user_id": "550e8400-e29b-41d4-a716-446655440001",
                "target_role": "Senior Full Stack Developer",
                "job_description": "We are looking for...",
                "status": "interviewing",
                "cv_data": {
                    "personal_info": {},
                    "experience": [],
                    "skills": []
                },
                "chat_history": [],
                "created_at": "2024-01-15T10:30:00Z",
                "updated_at": "2024-01-15T10:30:00Z",
                "completed_at": None
            }
        }


class CVSessionListResponse(BaseModel):
    """Schema for list of CV sessions"""
    sessions: List[CVSessionResponse] = Field(..., description="List of CV sessions")
    total: int = Field(..., description="Total number of sessions")
    
    class Config:
        json_schema_extra = {
            "example": {
                "sessions": [],
                "total": 0
            }
        }


class ChatResponse(BaseModel):
    """Schema for chat response"""
    message: ChatMessageResponse = Field(..., description="AI response message")
    cv_data: CVDataResponse = Field(..., description="Updated CV data")
    is_complete: bool = Field(default=False, description="Whether CV is complete")
    next_question: Optional[str] = Field(None, description="Next question to ask")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": {
                    "id": "msg_123",
                    "role": "assistant",
                    "content": "Great! Tell me about your education.",
                    "timestamp": "2024-01-15T10:30:00Z"
                },
                "cv_data": {
                    "skills": ["React", "Node.js"]
                },
                "is_complete": False,
                "next_question": "What is your highest level of education?"
            }
        }
