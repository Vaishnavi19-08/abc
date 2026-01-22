# Smart Chatbot - 24/7 Customer Support System

A comprehensive AI-powered chatbot system providing intelligent customer support with NLP capabilities, order tracking, complaint management, and an admin dashboard.

## 🎯 Features

### Core Features
- **Natural Language Understanding (NLU)**: Understands casual English with spelling tolerance
- **Context-Aware Conversations**: Multi-turn chat with conversation history
- **ChatGPT-like Interaction**: Human-like responses with typing indicators
- **FAQ Handling**: Smart FAQ matching and responses
- **Order Tracking**: Real-time order status and product information
- **Complaint Management**: Ticket generation and tracking
- **Smart Escalation**: Detects complex queries and escalates to human support

### Admin Panel
- View comprehensive chat logs and analytics
- Add/edit FAQs and product information
- Monitor unresolved queries and complaints
- Dashboard with most asked questions analytics
- User management

### Security & Performance
- User authentication with JWT
- Data encryption for sensitive information
- Rate limiting on API endpoints
- Comprehensive error handling and logging

## 🛠️ Technology Stack

### Frontend
- **React 18** with Hooks
- **Tailwind CSS** for styling
- **Socket.io** for real-time messaging
- **Axios** for API calls
- **React Router** for navigation

### Backend
- **FastAPI** for REST API
- **SQLAlchemy** for ORM
- **PyJWT** for authentication
- **Transformers** for NLP/Intent Recognition
- **NLTK** for text preprocessing
- **Uvicorn** as ASGI server

### Database
- **SQLite** (development) / **PostgreSQL** (production)
- Schema for Users, Chats, Tickets, FAQs, Orders

### NLP & AI
- **Hugging Face Transformers** for intent classification
- **Sentence Transformers** for semantic similarity
- **NLTK** for tokenization and text processing
- **Spacy** for NER (Named Entity Recognition)

## 📁 Project Structure

```
smart-chatbot/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   ├── utils/
│   │   ├── nlp/
│   │   └── config.py
│   ├── requirements.txt
│   ├── .env.example
│   └── run.py
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── .env.example
└── README.md
```

## 🚀 Quick Start

### Backend Setup
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
python run.py
```

Backend runs on: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

Frontend runs on: `http://localhost:3000`

## 📚 API Endpoints

### Chat
- `POST /api/chat/message` - Send message and get response
- `GET /api/chat/history/{user_id}` - Get conversation history
- `DELETE /api/chat/clear/{user_id}` - Clear chat history

### FAQs
- `GET /api/faqs` - Get all FAQs
- `POST /api/faqs` - Create new FAQ (admin)
- `PUT /api/faqs/{faq_id}` - Update FAQ (admin)
- `DELETE /api/faqs/{faq_id}` - Delete FAQ (admin)

### Orders
- `GET /api/orders/{order_id}` - Get order status
- `GET /api/products` - Get product information

### Tickets
- `POST /api/tickets` - Create complaint ticket
- `GET /api/tickets/{ticket_id}` - Get ticket details
- `GET /api/tickets/user/{user_id}` - Get user tickets

### Admin
- `GET /api/admin/analytics` - Get analytics dashboard
- `GET /api/admin/unresolved-queries` - Get unresolved queries
- `GET /api/admin/chat-logs` - Get all chat logs

## 🔐 Authentication

- User registration and login
- JWT token-based authentication
- Admin role-based access control

## 📊 Database Schema

### Users
- id, username, email, password_hash, role, created_at

### Conversations
- id, user_id, message, response, intent, confidence, timestamp

### FAQs
- id, question, answer, category, keywords, created_at

### Tickets
- id, user_id, subject, description, status, priority, created_at, resolved_at

### Orders
- id, order_number, customer_id, status, items, total, created_at

### Products
- id, name, description, price, category, stock

## 🧠 NLP Features

- **Intent Recognition**: Classifies user queries (greeting, faq, order_status, complaint, etc.)
- **Entity Extraction**: Extracts order numbers, customer names, product names
- **Semantic Similarity**: Matches queries to FAQs using sentence embeddings
- **Spelling Correction**: Handles typos and casual language
- **Multi-turn Context**: Maintains context across conversations

## 🔧 Configuration

See `.env.example` files in backend and frontend directories for required environment variables.

## 📝 Example Queries

- "What's the status of my order?"
- "How do I return a product?"
- "I'm having issues with my account"
- "Can you help me with a refund?"
- "What are your operating hours?"

## 📄 License

MIT License

## 👨‍💻 Support

For issues and feature requests, please create an issue in the repository.
