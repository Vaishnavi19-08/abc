import sys
sys.path.insert(0, '.')
from app.database import SessionLocal
from app.models import User

db = SessionLocal()
users = db.query(User).all()
print('Users in database:')
for user in users:
    print(f'  ID: {user.id}, Username: {user.username}, Email: {user.email}')
db.close()
