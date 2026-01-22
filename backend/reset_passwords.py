import sys
sys.path.insert(0, '.')
from app.database import SessionLocal
from app.models import User
from app.utils.security import hash_password

db = SessionLocal()

# Update all demo user passwords
users_to_update = [
    ('john_doe', 'john123'),
    ('admin', 'admin123'),
    ('agent1', 'agent123'),
]

for username, password in users_to_update:
    user = db.query(User).filter(User.username == username).first()
    if user:
        user.password_hash = hash_password(password)
        db.commit()
        print(f'✓ Updated {username} password to: {password}')
    else:
        print(f'✗ User {username} not found')

db.close()
