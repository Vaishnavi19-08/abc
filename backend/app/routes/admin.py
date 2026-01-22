from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import User, Conversation, Ticket, FAQ
from app.schemas import AnalyticsResponse
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/analytics")
async def get_analytics(db: Session = Depends(get_db)):
    """Get analytics dashboard data"""
    
    total_users = db.query(func.count(User.id)).scalar()
    total_conversations = db.query(func.count(Conversation.id)).scalar()
    total_tickets = db.query(func.count(Ticket.id)).scalar()
    resolved_tickets = db.query(func.count(Ticket.id)).filter(Ticket.status == "resolved").scalar()
    
    # Most asked questions
    top_intents = db.query(
        Conversation.intent,
        func.count(Conversation.id).label('count')
    ).group_by(Conversation.intent)\
     .order_by(func.count(Conversation.id).desc())\
     .limit(5).all()
    
    top_intents_list = [{"intent": intent, "count": count} for intent, count in top_intents]
    
    # Most used FAQs
    top_faqs = db.query(
        FAQ.question,
        func.count(Conversation.id).label('count')
    ).join(Conversation, Conversation.intent == "faq")\
     .group_by(FAQ.question)\
     .order_by(func.count(Conversation.id).desc())\
     .limit(5).all()
    
    top_faqs_list = [{"question": q, "count": c} for q, c in top_faqs]
    
    # Average response time (mock calculation)
    avg_response_time = 2.5
    
    return {
        "total_users": total_users,
        "total_conversations": total_conversations,
        "total_tickets": total_tickets,
        "resolved_tickets": resolved_tickets,
        "ticket_resolution_rate": round((resolved_tickets / max(total_tickets, 1)) * 100, 2),
        "avg_response_time_seconds": avg_response_time,
        "top_intents": top_intents_list,
        "top_questions": top_faqs_list
    }

@router.get("/unresolved-queries")
async def get_unresolved_queries(db: Session = Depends(get_db)):
    """Get unresolved tickets and escalated conversations"""
    
    unresolved_tickets = db.query(Ticket)\
        .filter(Ticket.status.in_(["open", "in_progress"]))\
        .all()
    
    escalated_conversations = db.query(Conversation)\
        .filter(Conversation.escalated == True)\
        .order_by(Conversation.timestamp.desc())\
        .limit(10)\
        .all()
    
    return {
        "unresolved_tickets": len(unresolved_tickets),
        "tickets": [
            {
                "id": t.id,
                "ticket_number": t.ticket_number,
                "subject": t.subject,
                "priority": t.priority,
                "status": t.status,
                "created_at": t.created_at
            }
            for t in unresolved_tickets
        ],
        "escalated_conversations": len(escalated_conversations),
        "recent_escalations": [
            {
                "id": c.id,
                "user_id": c.user_id,
                "message": c.message,
                "timestamp": c.timestamp
            }
            for c in escalated_conversations
        ]
    }

@router.get("/chat-logs")
async def get_chat_logs(user_id: int = None, limit: int = 100, db: Session = Depends(get_db)):
    """Get chat logs for analysis"""
    
    query = db.query(Conversation)
    if user_id:
        query = query.filter(Conversation.user_id == user_id)
    
    conversations = query.order_by(Conversation.timestamp.desc())\
        .limit(limit)\
        .all()
    
    return [
        {
            "id": c.id,
            "user_id": c.user_id,
            "message": c.message,
            "response": c.response,
            "intent": c.intent,
            "confidence": c.confidence,
            "escalated": c.escalated,
            "timestamp": c.timestamp
        }
        for c in conversations
    ]

@router.get("/faq-coverage")
async def get_faq_coverage(db: Session = Depends(get_db)):
    """Analyze FAQ coverage for unresolved queries"""
    
    low_confidence_queries = db.query(Conversation)\
        .filter(Conversation.confidence < 0.6)\
        .all()
    
    return {
        "low_confidence_queries": len(low_confidence_queries),
        "suggested_faqs": [
            {
                "message": q.message,
                "confidence": q.confidence,
                "intent": q.intent
            }
            for q in low_confidence_queries[:10]
        ],
        "recommendation": "Consider adding FAQs for these frequently asked but low-confidence queries"
    }
