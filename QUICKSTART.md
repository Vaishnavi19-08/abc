# 🚀 QUICKSTART GUIDE - Smart Chatbot

Get the chatbot up and running in less than 10 minutes!

## System Requirements
- Python 3.9+
- Node.js 16+
- 2GB RAM minimum

## ⚡ 5-Minute Quick Start (Windows)

### Terminal 1: Backend Setup
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python init_data.py
python run.py
```

Backend running on: **http://localhost:8000**

### Terminal 2: Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Frontend running on: **http://localhost:3000**

---

## 🔑 Demo Credentials

| Role  | Email                | Password   |
|-------|----------------------|-----------|
| Admin | admin@example.com    | admin123  |
| Agent | agent@example.com    | agent123  |
| User  | john@example.com     | john123   |

---

## 🧪 Testing the Chatbot

### Step 1: Open the App
- Go to http://localhost:3000 in your browser
- Login with demo credentials: `john@example.com` / `john123`

### Step 2: Test Chat Features
Try these queries:

1. **Order Tracking**
   ```
   What's the status of order ORD-20240115-123456?
   ```
   Expected: Bot shows order details and shipping status

2. **FAQ Question**
   ```
   How do I return a product?
   ```
   Expected: Bot provides return policy

3. **Complaint**
   ```
   My headphones are broken
   ```
   Expected: Bot escalates to human agent

4. **General Help**
   ```
   Hello!
   ```
   Expected: Friendly greeting and offer to help

### Step 3: Access Admin Dashboard
- Login as admin: `admin@example.com` / `admin123`
- Click "Admin Panel"
- View analytics, FAQs, and chat logs

---

## 📊 Admin Panel Features

### Analytics Tab
- Total users and conversations
- Ticket resolution rate
- Most asked questions
- Top user intents

### Unresolved Tab
- Open tickets requiring attention
- Recent escalated conversations

### FAQs Tab
- Add and manage FAQs
- Improve bot knowledge

---

## 🔌 API Documentation

Once the backend is running:
- **Interactive API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

### Quick API Test (Python)
```python
import requests

# Login
response = requests.post('http://localhost:8000/api/auth/login', json={
    'email': 'john@example.com',
    'password': 'john123'
})
token = response.json()['access_token']

# Send message
response = requests.post('http://localhost:8000/api/chat/message', json={
    'user_id': 1,
    'message': 'What is your return policy?'
})
print(response.json())
```

---

## 🎯 Key Features to Explore

### 1. NLP Intent Recognition
The bot automatically detects what you're asking about:
- `greeting` - Hello, Hi, Good morning
- `order_status` - Track order, shipping status
- `complaint` - Issue, broken, problem
- `refund_return` - Refund, return, exchange
- `faq` - How do I, What is, Can I
- `billing` - Charge, payment, invoice
- `technical_support` - Error, bug, crash

### 2. Multi-Turn Conversations
The bot maintains conversation context:
```
User: What's my order status?
Bot: I can help track your order. What's your order number?
User: ORD-20240115-123456
Bot: [Shows detailed status]
```

### 3. Entity Extraction
The bot extracts:
- Order numbers (ORD-XXXXXX-XXXXXX)
- Email addresses
- Phone numbers
- Product names

### 4. Confidence Scoring
- High confidence (>0.7): Direct answer from FAQs
- Low confidence (<0.5): Automatic escalation to human agent

---

## 📁 Project Structure

```
smart-chatbot/
├── backend/
│   ├── app/
│   │   ├── models/          # Database models
│   │   ├── routes/          # API endpoints
│   │   ├── nlp/             # NLP engine
│   │   ├── utils/           # Helper functions
│   │   ├── main.py          # FastAPI app
│   │   └── database.py      # DB configuration
│   ├── requirements.txt
│   ├── run.py               # Run backend
│   └── init_data.py         # Initialize sample data
│
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── services/        # API services
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## 🛠️ Customization

### Add a New FAQ
1. Login as admin
2. Go to Admin Panel → FAQs tab
3. Click "Add New FAQ"
4. Enter question, answer, and keywords

### Modify Bot Responses
Edit [backend/app/routes/chat.py](backend/app/routes/chat.py):
```python
RESPONSES = {
    "greeting": "Your custom greeting message here!",
    # ... other intents
}
```

### Change NLP Model
Edit [backend/app/nlp/intent_classifier.py](backend/app/nlp/intent_classifier.py):
```python
self.classifier = pipeline(
    "zero-shot-classification",
    model="your-model-name"  # Change this
)
```

---

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Kill the process or use different port
python run.py  # Default port 8000
```

### Frontend can't connect to API
- Ensure backend is running
- Check `.env` file has correct API URL
- Verify CORS is enabled (it is by default)

### Database errors
```bash
# Reset database
rm chatbot.db
python init_data.py
python run.py
```

### Transformer model not downloading
- Check internet connection
- Try with smaller model: `distilbert-base-uncased`
- Or use fallback keyword matching (built-in)

---

## 📈 Performance Tips

1. **Reduce Model Size**: Use `distilbert` instead of BERT
2. **Enable Caching**: Cache FAQ embeddings
3. **Database Indexing**: Already optimized
4. **Async Processing**: Use FastAPI's async naturally

---

## 🚀 Next Steps

1. **Customize FAQs** - Add your specific questions
2. **Brand the UI** - Customize colors and logos
3. **Add Live Chat** - Implement real-time agent handoff
4. **Deploy to Cloud** - Use Heroku, AWS, or DigitalOcean
5. **Integration** - Connect to your helpdesk system

---

## 📞 Support & Resources

### API Endpoints
- Chat: `POST /api/chat/message`
- FAQs: `GET /api/faqs`, `POST /api/faqs`
- Orders: `GET /api/orders/{order_id}`
- Tickets: `POST /api/tickets`
- Admin: `GET /api/admin/analytics`

### Documentation
- Full Setup Guide: [SETUP_AND_DEPLOYMENT.md](SETUP_AND_DEPLOYMENT.md)
- FastAPI Docs: http://localhost:8000/docs
- React Docs: https://react.dev

### Common Issues
See [SETUP_AND_DEPLOYMENT.md](SETUP_AND_DEPLOYMENT.md#troubleshooting) for detailed troubleshooting

---

## 🎉 You're All Set!

The chatbot is ready to provide 24/7 customer support. Start by:

1. ✅ Running both backend and frontend
2. ✅ Testing with sample queries
3. ✅ Exploring the admin panel
4. ✅ Customizing with your FAQs

Happy coding! 🚀
