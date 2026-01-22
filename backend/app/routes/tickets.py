from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Ticket
from app.schemas import TicketCreate, TicketResponse
from app.utils.helpers import generate_ticket_number
from typing import List

router = APIRouter()

@router.post("/", response_model=TicketResponse)
async def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    """Create a new complaint/support ticket"""
    
    ticket_number = generate_ticket_number()
    
    new_ticket = Ticket(
        user_id=ticket.user_id,
        ticket_number=ticket_number,
        subject=ticket.subject,
        description=ticket.description,
        category=ticket.category,
        priority=ticket.priority,
        status="open"
    )
    
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    
    return new_ticket

@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    """Get ticket details"""
    
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    return ticket

@router.get("/user/{user_id}", response_model=List[TicketResponse])
async def get_user_tickets(user_id: int, status: str = None, db: Session = Depends(get_db)):
    """Get tickets for a specific user"""
    
    query = db.query(Ticket).filter(Ticket.user_id == user_id)
    if status:
        query = query.filter(Ticket.status == status)
    
    return query.all()

@router.put("/{ticket_id}")
async def update_ticket_status(ticket_id: int, status: str, db: Session = Depends(get_db)):
    """Update ticket status (admin only)"""
    
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    ticket.status = status
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    
    return {"message": f"Ticket {ticket_id} status updated to {status}"}

@router.get("/")
async def get_all_tickets(db: Session = Depends(get_db)):
    """Get all tickets (admin only)"""
    
    return db.query(Ticket).all()
