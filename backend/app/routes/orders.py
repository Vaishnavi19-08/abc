from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Order, Product
from app.schemas import OrderResponse, ProductResponse
from typing import List

router = APIRouter()

# Mock order data
MOCK_ORDERS = {
    "ORD-20240115-123456": {
        "order_number": "ORD-20240115-123456",
        "status": "shipped",
        "items": ["Wireless Headphones", "USB-C Cable"],
        "total": 129.99,
        "tracking": "1Z999AA10123456784"
    },
    "ORD-20240110-654321": {
        "order_number": "ORD-20240110-654321",
        "status": "delivered",
        "items": ["Phone Case", "Screen Protector"],
        "total": 29.99,
        "tracking": "1Z999AA10654321001"
    }
}

@router.get("/{order_id}")
async def get_order_status(order_id: str, db: Session = Depends(get_db)):
    """Get order status and tracking information"""
    
    # Check mock data first
    if order_id in MOCK_ORDERS:
        order = MOCK_ORDERS[order_id]
        return {
            "order_number": order["order_number"],
            "status": order["status"],
            "items": order["items"],
            "total": order["total"],
            "tracking_number": order.get("tracking"),
            "message": f"Your order {order_id} is currently {order['status']}"
        }
    
    # Check database
    order = db.query(Order).filter(Order.order_number == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return {
        "order_number": order.order_number,
        "status": order.status,
        "items": order.items,
        "total": order.total,
        "message": f"Your order {order_id} is currently {order.status}"
    }

@router.get("/", response_model=List[ProductResponse])
async def get_products(category: str = None, db: Session = Depends(get_db)):
    """Get product information"""
    
    query = db.query(Product)
    if category:
        query = query.filter(Product.category == category)
    
    return query.all()

# Add some mock products if needed
MOCK_PRODUCTS = [
    {
        "name": "Wireless Headphones",
        "description": "High-quality noise-cancelling headphones",
        "category": "electronics",
        "price": 99.99,
        "stock": 50
    },
    {
        "name": "USB-C Cable",
        "description": "Fast charging USB-C cable",
        "category": "accessories",
        "price": 19.99,
        "stock": 200
    },
    {
        "name": "Phone Case",
        "description": "Durable protective phone case",
        "category": "accessories",
        "price": 24.99,
        "stock": 150
    }
]

@router.get("/category/{category}")
async def get_products_by_category(category: str, db: Session = Depends(get_db)):
    """Get products by category"""
    
    products = db.query(Product).filter(Product.category == category).all()
    return products if products else MOCK_PRODUCTS
