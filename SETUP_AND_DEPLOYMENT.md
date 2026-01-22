# SETUP AND DEPLOYMENT GUIDE

## Prerequisites
- Python 3.9+
- Node.js 16+
- pip and npm/yarn

## Backend Setup

### Step 1: Create Virtual Environment
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

Note: If you encounter issues with transformer models, you can skip the transformer installations initially:
```bash
pip install fastapi uvicorn sqlalchemy pydantic python-jose passlib bcrypt python-dotenv
```

### Step 3: Configure Environment
Copy `.env.example` to `.env` and update with your settings:
```bash
cp .env.example .env
```

### Step 4: Initialize Database
```bash
python -c "from app.database import Base, engine; Base.metadata.create_all(bind=engine)"
```

### Step 5: Run Backend Server
```bash
python run.py
```

Backend will run on `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`
- Health Check: `http://localhost:8000/health`

---

## Frontend Setup

### Step 1: Install Dependencies
```bash
cd frontend
npm install
```

### Step 2: Configure Environment
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

### Step 3: Run Frontend Development Server
```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

---

## Database Schema

### Users Table
- User authentication and profile information
- Fields: id, username, email, password_hash, role, created_at

### Conversations Table
- Chat history and message tracking
- Fields: id, user_id, message, response, intent, confidence, entities, escalated, timestamp

### FAQs Table
- Frequently asked questions database
- Fields: id, question, answer, category, keywords, created_at, updated_at

### Tickets Table
- Support tickets and complaints
- Fields: id, user_id, ticket_number, subject, description, status, priority, category, assigned_to, created_at, resolved_at

### Orders Table
- Order information for tracking
- Fields: id, order_number, customer_id, status, items, total, shipping_address, created_at, updated_at

### Products Table
- Product catalog
- Fields: id, name, description, category, price, stock, created_at

---

## API Endpoints Summary

### Authentication
- POST `/api/auth/register` - Register new user
- POST `/api/auth/login` - Login and get JWT token
- GET `/api/auth/me` - Get current user profile

### Chat
- POST `/api/chat/message` - Send message and get AI response
- GET `/api/chat/history/{user_id}` - Get chat history
- DELETE `/api/chat/clear/{user_id}` - Clear chat history

### FAQs
- GET `/api/faqs` - Get all FAQs
- GET `/api/faqs/{faq_id}` - Get specific FAQ
- POST `/api/faqs` - Create new FAQ (admin)
- PUT `/api/faqs/{faq_id}` - Update FAQ (admin)
- DELETE `/api/faqs/{faq_id}` - Delete FAQ (admin)

### Orders
- GET `/api/orders/{order_id}` - Get order status
- GET `/api/orders/category/{category}` - Get products by category

### Tickets
- POST `/api/tickets` - Create support ticket
- GET `/api/tickets/{ticket_id}` - Get ticket details
- GET `/api/tickets/user/{user_id}` - Get user's tickets
- PUT `/api/tickets/{ticket_id}` - Update ticket status (admin)

### Admin
- GET `/api/admin/analytics` - Dashboard analytics
- GET `/api/admin/unresolved-queries` - Unresolved tickets and escalations
- GET `/api/admin/chat-logs` - View all chat logs
- GET `/api/admin/faq-coverage` - FAQ coverage analysis

---

## Key Features Implemented

### 1. Natural Language Processing
- Intent classification (greeting, order_status, complaint, etc.)
- Entity extraction (order numbers, emails, phone numbers)
- FAQ matching using semantic similarity
- Fallback keyword-based matching

### 2. Chatbot Capabilities
- Multi-turn conversation tracking
- Context-aware responses
- Confidence scoring
- Automatic escalation for low-confidence queries
- Typing indicators and real-time updates

### 3. Customer Support Features
- FAQ management system
- Order status tracking
- Complaint ticket generation
- Product information lookup
- Refund and return policy information

### 4. Admin Panel
- Analytics dashboard with key metrics
- Chat log viewing and analysis
- Unresolved query monitoring
- FAQ management interface
- User activity tracking

### 5. Security
- JWT authentication
- Password hashing with bcrypt
- Rate limiting ready
- CORS configuration
- Input validation

### 6. Database
- SQLAlchemy ORM for database abstraction
- Support for SQLite (development) and PostgreSQL (production)
- Automatic schema creation
- Relationship management

---

## Testing

### Test User Credentials (Demo)
- Email: demo@example.com
- Password: demo123

### Sample Queries to Test
1. "Hi, can you help me?" → Greeting intent
2. "What's the status of my order ORD-20240115-123456?" → Order status intent
3. "How do I return a product?" → FAQ intent
4. "My headphones are broken" → Complaint intent
5. "What are your business hours?" → General inquiry

---

## Troubleshooting

### 1. Transformer Model Download Issues
If the transformers are taking too long to download:
```bash
# Use smaller models
# In intent_classifier.py, change to:
# model="distilbert-base-uncased"
```

### 2. Database Lock Error
Delete the `chatbot.db` file and restart:
```bash
rm chatbot.db
python run.py
```

### 3. Port Already in Use
If port 8000 is in use for backend:
```bash
# In run.py, change port to 8001
uvicorn.run(app, host="0.0.0.0", port=8001, reload=True)
```

If port 3000 is in use for frontend:
```bash
npm run dev -- --port 3001
```

### 4. CORS Issues
Ensure backend is running before frontend makes API calls.
Verify API_URL in frontend `.env` matches backend URL.

---

## Production Deployment

### Backend (Using Gunicorn)
```bash
pip install gunicorn
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend (Using Build)
```bash
npm run build
# Deploy the 'dist' folder to a static hosting service
```

### Environment Variables for Production
Set these in your deployment platform:
- DATABASE_URL: Production PostgreSQL connection string
- SECRET_KEY: Strong random secret
- DEBUG: False
- API_HOST: Your production domain

---

## Performance Optimization

1. **NLP Model Caching**: Models are loaded once on startup
2. **FAQ Embedding Cache**: Pre-compute embeddings for faster matching
3. **Database Indexing**: Indices on frequently queried fields
4. **Connection Pooling**: SQLAlchemy handles connection pooling
5. **Response Compression**: Gzip compression ready

---

## Future Enhancements

1. Multi-language support using translation APIs
2. Voice input/output with Speech-to-Text
3. WhatsApp/Telegram integration
4. Machine learning model fine-tuning
5. Advanced analytics with data visualization
6. A/B testing for response quality
7. Sentiment analysis for customer satisfaction
8. Proactive chatbot outreach

---

## Support & Documentation

For issues or questions:
1. Check FastAPI docs: http://localhost:8000/docs
2. Review API response error messages
3. Check backend logs for detailed errors
4. Verify all environment variables are set

---
