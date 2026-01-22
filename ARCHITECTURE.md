# Smart Chatbot - Architecture & Features Documentation

## 🏗️ System Architecture

### Three-Tier Architecture

```
┌─────────────────────────────────────────────────────┐
│                  Frontend Layer (React)              │
│  - Chat UI (ChatGPT-like interface)                  │
│  - Admin Dashboard                                   │
│  - Authentication Pages                              │
└──────────────────────┬──────────────────────────────┘
                       │ REST API (HTTP/JSON)
┌──────────────────────▼──────────────────────────────┐
│                 API Layer (FastAPI)                  │
│  - Route Handlers                                    │
│  - Request Validation                                │
│  - Authentication (JWT)                              │
└──────────────────────┬──────────────────────────────┘
                       │ ORM (SQLAlchemy)
┌──────────────────────▼──────────────────────────────┐
│            Business Logic & NLP Layer                │
│  - Intent Classification                             │
│  - FAQ Matching (Semantic)                           │
│  - Entity Extraction                                 │
│  - Order Tracking Logic                              │
│  - Ticket Management                                 │
└──────────────────────┬──────────────────────────────┘
                       │ SQL
┌──────────────────────▼──────────────────────────────┐
│              Data Layer (Database)                   │
│  - Users & Authentication                            │
│  - Conversations & Chat History                      │
│  - FAQs & Knowledge Base                             │
│  - Support Tickets                                   │
│  - Orders & Products                                 │
└─────────────────────────────────────────────────────┘
```

## 📦 Core Components

### 1. Frontend Components

**Pages:**
- `LoginPage` - User authentication
- `RegisterPage` - Account creation
- `ChatPage` - Main chat interface
- `AdminDashboard` - Admin panel

**Components:**
- `ChatInput` - Message input field
- `MessageBubble` - Message display
- `TypingIndicator` - Typing animation
- `Sidebar` - Navigation and chat history

**Services:**
- `api.js` - API client with Axios
- `chat.js` - Chat business logic
- `storage.js` - Local storage management

### 2. Backend API Routes

```
POST   /api/auth/register      - User registration
POST   /api/auth/login         - User login
GET    /api/auth/me            - Get current user

POST   /api/chat/message       - Send message
GET    /api/chat/history/{id}  - Get chat history
DELETE /api/chat/clear/{id}    - Clear history

GET    /api/faqs               - Get all FAQs
POST   /api/faqs               - Create FAQ
PUT    /api/faqs/{id}          - Update FAQ
DELETE /api/faqs/{id}          - Delete FAQ

GET    /api/orders/{id}        - Get order status
GET    /api/products           - Get products

POST   /api/tickets            - Create ticket
GET    /api/tickets/{id}       - Get ticket
GET    /api/tickets/user/{id}  - Get user tickets

GET    /api/admin/analytics    - Dashboard analytics
GET    /api/admin/unresolved   - Unresolved queries
GET    /api/admin/chat-logs    - Chat logs
GET    /api/admin/faq-coverage - FAQ analysis
```

### 3. NLP Engine

**Intent Classifier:**
- Uses zero-shot classification (Facebook BART)
- Fallback: Keyword-based matching
- Intents: greeting, order_status, complaint, refund_return, faq, billing, technical_support, general_inquiry, goodbye

**FAQ Matcher:**
- Semantic similarity using Sentence Transformers
- Embedding-based matching
- Fallback: Keyword matching with TF-IDF

**Entity Extractor:**
- Order numbers (ORD-XXXXXX-XXXXXX)
- Email addresses
- Phone numbers (international format)
- Product names
- Monetary amounts

### 4. Database Schema

```sql
-- Users Table
CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  username VARCHAR UNIQUE NOT NULL,
  email VARCHAR UNIQUE NOT NULL,
  password_hash VARCHAR NOT NULL,
  role VARCHAR DEFAULT 'user',  -- user, admin, agent
  created_at TIMESTAMP DEFAULT NOW()
);

-- Conversations Table
CREATE TABLE conversations (
  id INTEGER PRIMARY KEY,
  user_id INTEGER FOREIGN KEY,
  message TEXT NOT NULL,
  response TEXT NOT NULL,
  intent VARCHAR,
  confidence FLOAT,
  entities VARCHAR (JSON),
  escalated BOOLEAN DEFAULT FALSE,
  timestamp TIMESTAMP DEFAULT NOW()
);

-- FAQs Table
CREATE TABLE faqs (
  id INTEGER PRIMARY KEY,
  question TEXT NOT NULL,
  answer TEXT NOT NULL,
  category VARCHAR,
  keywords VARCHAR,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);

-- Tickets Table
CREATE TABLE tickets (
  id INTEGER PRIMARY KEY,
  user_id INTEGER FOREIGN KEY,
  ticket_number VARCHAR UNIQUE,
  subject VARCHAR,
  description TEXT,
  status VARCHAR,  -- open, in_progress, resolved, closed
  priority VARCHAR DEFAULT 'medium',
  category VARCHAR,
  assigned_to VARCHAR,
  created_at TIMESTAMP,
  resolved_at TIMESTAMP
);

-- Orders Table
CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  order_number VARCHAR UNIQUE,
  customer_id INTEGER FOREIGN KEY,
  status VARCHAR,
  items VARCHAR (JSON),
  total FLOAT,
  shipping_address TEXT,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);

-- Products Table
CREATE TABLE products (
  id INTEGER PRIMARY KEY,
  name VARCHAR,
  description TEXT,
  category VARCHAR,
  price FLOAT,
  stock INTEGER,
  created_at TIMESTAMP
);
```

## 🧠 NLP Pipeline

### Flow Diagram
```
User Input
    ↓
Text Preprocessing (lowercase, strip)
    ↓
Entity Extraction → Extracts: emails, order numbers, etc.
    ↓
Intent Classification → Determines: greeting, order_status, etc.
    ↓
Confidence Check
    ├─ High (>0.7) → FAQ Matching
    │              ↓
    │         Semantic Match Found?
    │         ├─ Yes → Return FAQ Answer
    │         └─ No → Use template response
    │
    └─ Low (<0.5) → Escalate to Human Agent

Response Generation
    ↓
Save to Database
    ↓
Send to User
```

## 🔐 Security Features

### Authentication
- JWT token-based authentication
- Password hashing with bcrypt
- Token expiration (30 minutes default)
- Refresh token support (ready for implementation)

### Authorization
- Role-based access control (user, admin, agent)
- Admin-only endpoints for FAQ management
- User data isolation

### Data Protection
- CORS enabled for frontend
- SQL injection prevention via ORM
- Input validation on all endpoints
- Rate limiting support

### Logging
- All API calls logged
- Error tracking and reporting
- Audit trail for admin actions

## 📊 Analytics & Monitoring

### Dashboard Metrics
- Total users and active conversations
- Ticket resolution rate
- Average response time
- Top user intents
- Most asked questions
- FAQ coverage analysis

### Monitoring Points
- Low-confidence queries (< 0.5)
- Escalated conversations
- Open tickets by priority
- API response times
- Database query performance

## 🎯 Intent Recognition System

### Intent Types
1. **greeting** - Hello, Hi, Good morning
2. **order_status** - Track order, Where's my package
3. **complaint** - Issue, broken, problem
4. **refund_return** - Refund, return, exchange
5. **faq** - How do I, What is, Can I
6. **billing** - Charge, payment, invoice
7. **technical_support** - Error, bug, crash
8. **general_inquiry** - Other questions
9. **goodbye** - Bye, see you later

### Confidence Scoring
- High Confidence (0.8-1.0): Direct answer
- Medium Confidence (0.6-0.8): Matching FAQ
- Low Confidence (0.3-0.6): Template response
- Very Low (<0.3): Escalate to agent

## 🔄 Multi-Turn Conversation

### Context Management
```
Turn 1:
  User: "What's my order status?"
  Bot: "I can help! What's your order number?"

Turn 2:
  User: "ORD-20240115-123456"
  Bot: "Your order is on its way! Tracking: 1Z999AA..."
  
Turn 3:
  User: "When will it arrive?"
  Bot: "Expected delivery: January 22, 2024"
```

### Conversation Memory
- Last 50 messages stored per user
- Context extracted from message history
- Entity references maintained across turns

## 📈 Performance Optimization

### Frontend
- Component lazy loading
- Message virtualization for large chat histories
- Local caching of user preferences
- Optimistic UI updates

### Backend
- Database connection pooling
- NLP model caching
- FAQ embedding pre-computation
- Async request handling

### Database
- Indexes on frequently queried fields
- Query optimization
- Data archival for old conversations

## 🚀 Scalability Considerations

### Horizontal Scaling
- Stateless API design
- Database replication ready
- Load balancing support
- Session storage externalization

### Database Scaling
- SQLite for single instance
- PostgreSQL for multi-instance
- Redis caching ready
- Query optimization

## 🔌 Integration Points

### External APIs (Ready for Integration)
- Email service (SendGrid, AWS SES)
- SMS notifications (Twilio)
- Payment processing (Stripe)
- CRM system (HubSpot, Salesforce)
- Help desk (Zendesk, Jira)

## 📚 Data Models

### User Model
```python
User(
  id: int,
  username: str,
  email: str,
  password_hash: str,
  role: str,  # user, admin, agent
  created_at: datetime
)
```

### Message Model
```python
Conversation(
  id: int,
  user_id: int,
  message: str,
  response: str,
  intent: str,
  confidence: float,
  entities: dict,
  escalated: bool,
  timestamp: datetime
)
```

### Ticket Model
```python
Ticket(
  id: int,
  user_id: int,
  ticket_number: str,
  subject: str,
  description: str,
  status: str,
  priority: str,
  category: str,
  assigned_to: str,
  created_at: datetime,
  resolved_at: datetime
)
```

## 🎓 Learning & Improvement

### Feedback Loop
1. User provides feedback on response quality
2. Low-confidence responses are tagged
3. New FAQs suggested for recurring questions
4. NLP model can be fine-tuned on domain data

### Analytics for Improvement
- Track response satisfaction
- Identify unanswered questions
- Monitor escalation patterns
- Analyze FAQ effectiveness

---

**Last Updated:** January 2024
**Version:** 1.0.0
