# 🚀 Chatbot Startup Guide

## Backend Status: ✅ RUNNING

The backend server is now running on **http://localhost:8000**

### Server Details
- **API Base URL**: http://localhost:8000/api
- **Swagger Docs**: http://localhost:8000/docs
- **Port**: 8000
- **Status**: Active and Ready

## Frontend Setup

The frontend is configured to connect to the backend at `http://localhost:8000/api`

### Starting the Frontend

Open a new terminal and run:

```bash
cd frontend
npm install    # Run once to install dependencies
npm run dev     # Start development server
```

The frontend will start on **http://localhost:5173**

## Available APIs

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user

### Chat
- `POST /api/message` - Send message to chatbot

### FAQs
- `GET /api/faqs` - Get all FAQs
- `POST /api/faqs` - Create FAQ
- `PUT /api/faqs/{id}` - Update FAQ

### Orders
- `GET /api/orders` - Get user orders
- `POST /api/orders` - Create order

## Test Users

You can log in with these credentials:

| Email | Password | Role |
|-------|----------|------|
| admin@example.com | admin123 | Admin |
| agent@example.com | agent123 | Agent |
| john@example.com | john123 | User |

## Troubleshooting

### Connection Error in Frontend?
✅ **Backend is now running!** Refresh your browser page.

### Backend Not Starting?
1. Make sure port 8000 is not in use:
   ```bash
   netstat -ano | findstr :8000
   ```
2. Check Python environment is activated
3. Verify all dependencies installed:
   ```bash
   pip install -r requirements.txt
   ```

### Database Issues?
Reinitialize the database:
```bash
python init_data.py
```

## Features Enabled

✅ Intelligent single-word handling (11+ categories)  
✅ ChatGPT-like responses  
✅ Emotional intelligence  
✅ Urgency detection & escalation  
✅ Product recognition  
✅ FAQ matching (with keyword fallback)  
✅ User authentication  
✅ Message history  
✅ Admin dashboard  

## Next Steps

1. **Refresh your browser** - You should see the chatbot connected
2. **Try a single word** - Type "hi", "urgent", "phone", "warranty", etc.
3. **Test emotions** - Try "happy", "sad", "frustrated"
4. **Check FAQ** - Try "warranty", "shipping", "payment"

## API Documentation

Visit: **http://localhost:8000/docs** for interactive API documentation

---

**Status**: ✅ Fully Operational  
**Backend**: Running on port 8000  
**Database**: SQLite (chatbot.db)  
**Ready for**: Development & Testing
