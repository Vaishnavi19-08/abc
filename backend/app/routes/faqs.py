from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import FAQ
from app.schemas import FAQCreate, FAQUpdate, FAQResponse
from typing import List

router = APIRouter()

@router.get("/", response_model=List[FAQResponse])
async def get_faqs(category: str = None, db: Session = Depends(get_db)):
    """Get all FAQs or filter by category"""
    
    query = db.query(FAQ)
    if category:
        query = query.filter(FAQ.category == category)
    
    return query.all()

@router.get("/{faq_id}", response_model=FAQResponse)
async def get_faq(faq_id: int, db: Session = Depends(get_db)):
    """Get specific FAQ"""
    
    faq = db.query(FAQ).filter(FAQ.id == faq_id).first()
    if not faq:
        raise HTTPException(status_code=404, detail="FAQ not found")
    
    return faq

@router.post("/", response_model=FAQResponse)
async def create_faq(faq: FAQCreate, db: Session = Depends(get_db)):
    """Create new FAQ (admin only)"""
    
    new_faq = FAQ(
        question=faq.question,
        answer=faq.answer,
        category=faq.category,
        keywords=faq.keywords
    )
    db.add(new_faq)
    db.commit()
    db.refresh(new_faq)
    
    return new_faq

@router.put("/{faq_id}", response_model=FAQResponse)
async def update_faq(faq_id: int, faq_update: FAQUpdate, db: Session = Depends(get_db)):
    """Update FAQ (admin only)"""
    
    faq = db.query(FAQ).filter(FAQ.id == faq_id).first()
    if not faq:
        raise HTTPException(status_code=404, detail="FAQ not found")
    
    update_data = faq_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(faq, key, value)
    
    db.add(faq)
    db.commit()
    db.refresh(faq)
    
    return faq

@router.delete("/{faq_id}")
async def delete_faq(faq_id: int, db: Session = Depends(get_db)):
    """Delete FAQ (admin only)"""
    
    faq = db.query(FAQ).filter(FAQ.id == faq_id).first()
    if not faq:
        raise HTTPException(status_code=404, detail="FAQ not found")
    
    db.delete(faq)
    db.commit()
    
    return {"message": "FAQ deleted"}
