#!/usr/bin/env python
"""Initialize database with demo user"""
import sys
sys.path.insert(0, '.')

from app.database import engine, SessionLocal, Base
from app.models import User
from app.utils.security import hash_password

# Create all tables
Base.metadata.create_all(bind=engine)
db = SessionLocal()

try:
    # Check if demo user exists
    existing = db.query(User).filter(User.email == 'demo@example.com').first()
    if not existing:
        demo_user = User(
            username='demo_user',
            email='demo@example.com',
            password_hash=hash_password('password123'),
            role='user'
        )
        db.add(demo_user)
        db.commit()
        print(f'✅ Demo user created with ID: {demo_user.id}')
        print(f'   Email: demo@example.com')
        print(f'   Password: password123')
    else:
        print(f'✅ Demo user already exists')
        print(f'   ID: {existing.id}')
        print(f'   Email: {existing.email}')
finally:
    db.close()
