from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List

# User Schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    role: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Chat Schemas
class MessageRequest(BaseModel):
    user_id: int
    message: str

class MessageResponse(BaseModel):
    response: str
    intent: str
    confidence: float
    escalated: bool

class ConversationResponse(BaseModel):
    id: int
    message: str
    response: str
    intent: str
    timestamp: datetime
    
    class Config:
        from_attributes = True

# FAQ Schemas
class FAQCreate(BaseModel):
    question: str
    answer: str
    category: str
    keywords: str

class FAQUpdate(BaseModel):
    question: Optional[str] = None
    answer: Optional[str] = None
    category: Optional[str] = None
    keywords: Optional[str] = None

class FAQResponse(BaseModel):
    id: int
    question: str
    answer: str
    category: str
    keywords: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Order Schemas
class OrderResponse(BaseModel):
    id: int
    order_number: str
    status: str
    total: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Product Schemas
class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    category: str
    price: float
    stock: int
    
    class Config:
        from_attributes = True

# Ticket Schemas
class TicketCreate(BaseModel):
    user_id: int
    subject: str
    description: str
    category: str
    priority: Optional[str] = "medium"

class TicketResponse(BaseModel):
    id: int
    ticket_number: str
    subject: str
    description: str
    status: str
    priority: str
    category: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Admin Schemas
class AnalyticsResponse(BaseModel):
    total_users: int
    total_conversations: int
    total_tickets: int
    resolved_tickets: int
    avg_response_time: float
    top_intents: List[dict]
    top_questions: List[dict]
