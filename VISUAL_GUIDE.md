# 📊 Smart Chatbot - Visual Architecture & Workflow Guides

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                      USER INTERFACE LAYER                        │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  React Web Application (Port 3000)                      │   │
│  │  ┌────────────┐  ┌───────────┐  ┌──────────────────┐   │   │
│  │  │  Chat UI   │  │  Admin    │  │  Auth Pages      │   │   │
│  │  │  (Chat,    │  │  Dashboard │  │  (Login,         │   │   │
│  │  │  History)  │  │  (Analytics)  │   Register)      │   │   │
│  │  └────────────┘  └───────────┘  └──────────────────┘   │   │
│  └──────────────────────────────────────────────────────────┘   │
│                              │                                    │
│                         HTTPS/REST                               │
│                              │                                    │
└──────────────────────────────┼────────────────────────────────────┘
                               ↓
┌──────────────────────────────────────────────────────────────────┐
│                       API LAYER (FastAPI)                         │
│  Port 8000, Uvicorn ASGI Server                                  │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Route Handlers (21 Endpoints)                             │  │
│  │  ├─ Authentication (3)   ├─ Chat (3)                       │  │
│  │  ├─ FAQs (5)             ├─ Orders (2)                     │  │
│  │  ├─ Tickets (4)          ├─ Admin (4)                      │  │
│  │  └─ Health Check         └─ API Docs                       │  │
│  └────────────────────────────────────────────────────────────┘  │
│                              │                                    │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Middleware & Services                                     │  │
│  │  ├─ CORS Handler        ├─ JWT Middleware                 │  │
│  │  ├─ Request Validation  ├─ Error Handling                 │  │
│  │  └─ Logging             └─ Rate Limiting                  │  │
│  └────────────────────────────────────────────────────────────┘  │
│                              │                                    │
└──────────────────────────────┼────────────────────────────────────┘
                               ↓
┌──────────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                           │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  NLP Engine                                              │   │
│  │  ┌──────────────────┐  ┌────────────────────────────┐   │   │
│  │  │ Intent Classifier│  │ FAQ Matcher                │   │   │
│  │  │ (BART zero-shot) │  │ (Embeddings, Similarity)   │   │   │
│  │  └──────────────────┘  └────────────────────────────┘   │   │
│  │                                                          │   │
│  │  ┌──────────────────────────────────────────────────┐   │   │
│  │  │ Entity Extractor (Regex, NER)                    │   │   │
│  │  │ ├─ Order Numbers  ├─ Emails                      │   │   │
│  │  │ ├─ Phone Numbers  ├─ Products                    │   │   │
│  │  │ └─ Amounts                                       │   │   │
│  │  └──────────────────────────────────────────────────┘   │   │
│  └──────────────────────────────────────────────────────────┘   │
│                              │                                    │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Business Services                                       │   │
│  │  ├─ Chat Processing    ├─ Order Tracking               │   │
│  │  ├─ Ticket Management  ├─ FAQ Management               │   │
│  │  └─ Analytics Engine   └─ User Management              │   │
│  └──────────────────────────────────────────────────────────┘   │
└──────────────────────────────┬─────────────────────────────────────┘
                               ↓
┌──────────────────────────────────────────────────────────────────┐
│                    DATA ACCESS LAYER                              │
│  SQLAlchemy ORM                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Database Models (6 Tables)                              │   │
│  │  ├─ Users           ├─ Conversations                      │   │
│  │  ├─ FAQs            ├─ Tickets                            │   │
│  │  ├─ Orders          ├─ Products                           │   │
│  └──────────────────────────────────────────────────────────┘   │
└──────────────────────────────┬─────────────────────────────────────┘
                               ↓
┌──────────────────────────────────────────────────────────────────┐
│                   PERSISTENCE LAYER                               │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  SQLite (Development) / PostgreSQL (Production)          │   │
│  │  • Connection Pooling    • Query Optimization            │   │
│  │  • Transactions          • Data Integrity                │   │
│  └──────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────┘
```

---

## Chat Message Processing Flow

```
┌─────────────────────┐
│  User Sends Message │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────────────────────────────────┐
│  Frontend: Message Input Validation             │
│  • Check: Not empty                             │
│  • Check: Length < 5000 chars                   │
│  • Show: Typing indicator                       │
└──────────┬────────────────────────────────────────┘
           │
           ↓ (HTTP POST)
┌──────────────────────────────────────────────────┐
│  Backend: JWT Validation & Rate Limit Check      │
│  • Verify token                                  │
│  • Check: User has not exceeded rate limit       │
└──────────┬───────────────────────────────────────┘
           │
           ↓
┌──────────────────────────────────────────────────┐
│  NLP Pipeline Processing                         │
│                                                   │
│  1. Text Preprocessing                           │
│     └─ Lowercase, strip whitespace               │
│                                                   │
│  2. Entity Extraction                            │
│     ├─ Order numbers (ORD-...)                   │
│     ├─ Emails                                    │
│     └─ Phone numbers                             │
│                                                   │
│  3. Intent Classification                        │
│     ├─ Model: facebook/bart-large-mnli           │
│     ├─ Fallback: Keyword matching                │
│     └─ Output: (intent, confidence_score)        │
│                                                   │
│  4. Decision Making                              │
│     ├─ If confidence > 0.7 → FAQ Match           │
│     ├─ If confidence 0.3-0.7 → Template          │
│     └─ If confidence < 0.3 → Escalate            │
│                                                   │
│  5. Response Generation                          │
│     ├─ FAQ Match Found → Return answer           │
│     ├─ No Match → Use template                   │
│     └─ Low Confidence → Escalation message       │
└──────────┬───────────────────────────────────────┘
           │
           ↓
┌──────────────────────────────────────────────────┐
│  Database Operations                             │
│  • Save user message                             │
│  • Save bot response                             │
│  • Log intent & confidence                       │
│  • Track escalation if needed                    │
└──────────┬───────────────────────────────────────┘
           │
           ↓
┌──────────────────────────────────────────────────┐
│  Response Generation & Return                    │
│  • Prepare JSON response                         │
│  • Include metadata (intent, confidence)         │
│  • Set escalation flag if needed                 │
└──────────┬───────────────────────────────────────┘
           │
           ↓ (HTTP 200)
┌──────────────────────────────────────────────────┐
│  Frontend Display                                │
│  • Hide typing indicator                         │
│  • Display bot message                           │
│  • Show confidence score                         │
│  • If escalated: show "Agent will contact you"   │
│  • Save to local history                         │
└──────────────────────────────────────────────────┘
```

---

## NLP Pipeline in Detail

```
INPUT: "Can you track my order ORD-20240115-123456?"
│
├─ PREPROCESSING
│  └─ "can you track my order ord-20240115-123456?"
│
├─ ENTITY EXTRACTION
│  ├─ Order Number: ["ORD-20240115-123456"]
│  ├─ Email: []
│  ├─ Phone: []
│  └─ Amount: []
│
├─ INTENT CLASSIFICATION (BART Zero-Shot)
│  ├─ greeting: 0.05
│  ├─ order_status: 0.95  ← HIGHEST
│  ├─ complaint: 0.03
│  ├─ faq: 0.12
│  └─ other: 0.01
│  
│  Result: order_status, Confidence: 0.95
│
├─ DECISION (Confidence: 0.95 > 0.7)
│  └─ Proceed with specific response
│
├─ RESPONSE GENERATION
│  ├─ Intent: order_status
│  ├─ Extract order number from entities
│  ├─ Query database: "SELECT * FROM orders WHERE order_number = ..."
│  └─ Format response with order details
│
└─ OUTPUT: 
   {
     "response": "Your order ORD-20240115-123456 has been shipped!",
     "intent": "order_status",
     "confidence": 0.95,
     "escalated": false
   }
```

---

## User Authentication Flow

```
┌──────────────────────┐
│   User Opens App     │
└──────────┬───────────┘
           │
           ↓
┌──────────────────────────────┐
│  Check for Stored Token      │
│  localStorage.getItem('token')│
└──────────┬────────────────────┘
           │
     ┌─────┴──────┐
     │            │
  Token Found    No Token
     │            │
     ↓            ↓
  Valid?      Show Login
     │         /Register
  ┌──┴──┐      │
  │     │      ↓
YES    NO   User Registration
  │     │      or Login
  │     │      │
  │     └──────┤
  │            ↓
  │   ┌────────────────────┐
  │   │ POST /api/auth/login
  │   │ or /api/auth/register
  │   └─────────┬──────────┘
  │             │
  │             ↓
  │   ┌────────────────────────────┐
  │   │ Backend Validation         │
  │   │ • Check credentials        │
  │   │ • Hash password (bcrypt)   │
  │   │ • Generate JWT token       │
  │   └─────────┬──────────────────┘
  │             │
  └─────────────┤
                ↓
      ┌──────────────────────────┐
      │ Store Token & User ID    │
      │ localStorage.setItem()   │
      └──────────┬───────────────┘
                 │
                 ↓
      ┌──────────────────────────┐
      │ Navigate to Chat Page    │
      │ Redirect to /chat        │
      └──────────────────────────┘
```

---

## Admin Dashboard Data Flow

```
┌─────────────────┐
│  Admin Login    │
└────────┬────────┘
         │
         ↓
┌──────────────────────────┐
│ Admin Dashboard Loads    │
│ Default: Analytics Tab   │
└────────┬─────────────────┘
         │
    ┌────┴──────────────┬──────────────┬─────────────┐
    │                   │              │             │
    ↓                   ↓              ↓             ↓
Analytics Tab      Unresolved      FAQs Tab    Chat Logs
    │              Queries Tab         │            │
    │                   │              │            │
    ↓                   ↓              ↓            ↓
GET /api/admin/     GET /api/admin/  GET /api/    GET /api/
analytics           unresolved-      faqs         admin/
    │               queries               │       chat-logs
    ↓                   │                 ↓            │
Database Query      Database Query   Database     Database
(Complex Join)      (Open Tickets)   Query        Query
    │                   │            (FAQs)       (All Convs)
    ↓                   ↓              ↓            ↓
Aggregate Data:     List Data:       Display:    Log View:
• Total users       • Tickets        • Q&A       • User msg
• Conversations     • Escalations    • Answers   • Bot resp
• Metrics           • Status         • Category  • Intent
• Charts            • Priority                   • Timestamp
    │                   │              │            │
    └───────────────────┴──────────────┴────────────┘
                       │
                       ↓
            Frontend Displays Data
            in React Components
```

---

## Intent Recognition Examples

```
Intent: greeting (0.92 confidence)
┌─────────────────────────────────────────┐
│ Input: "Hi there! How are you?"          │
│ Keywords detected: hi, how, you          │
│ Response: "Hello! Welcome to support..." │
└─────────────────────────────────────────┘

Intent: order_status (0.89 confidence)
┌─────────────────────────────────────────┐
│ Input: "Where's my package?"             │
│ Keywords detected: where, package        │
│ Entities: Order number (if provided)     │
│ Response: Order details from database    │
└─────────────────────────────────────────┘

Intent: complaint (0.87 confidence)
┌─────────────────────────────────────────┐
│ Input: "This item is defective!"         │
│ Keywords detected: defective, item       │
│ Action: Create support ticket            │
│ Response: "Creating ticket, will help.." │
│ Escalation: YES (automatically)          │
└─────────────────────────────────────────┘

Intent: faq (0.91 confidence)
┌─────────────────────────────────────────┐
│ Input: "How do I return an item?"        │
│ Keywords detected: how, return, item     │
│ FAQ Match: "What is return policy?"      │
│ Response: Return policy answer           │
└─────────────────────────────────────────┘

Intent: general_inquiry (0.58 confidence) → ESCALATE
┌─────────────────────────────────────────┐
│ Input: "xyzabc qwerty123"                │
│ Keywords: None matched                   │
│ Confidence: Low (< 0.6)                  │
│ Action: Escalate to human agent          │
│ Response: "Connecting with an agent.."   │
└─────────────────────────────────────────┘
```

---

## Confidence Scoring Logic

```
Confidence Score Range & Action

0.0 ──┬─ Very Low (< 0.3)
      │  Action: Escalate immediately
      │  Message: "Connecting you with an agent..."
      │
0.3 ──┼─ Low (0.3-0.5)
      │  Action: Use template response
      │  Escalation: Consider if no follow-up
      │
0.5 ──┼─ Medium (0.5-0.7)
      │  Action: Provide response with disclaimer
      │  Escalation: Offer if user not satisfied
      │
0.7 ──┼─ High (0.7-0.85)
      │  Action: Provide confident answer
      │  Escalation: Only if user requests
      │
0.85 ─┼─ Very High (0.85-1.0)
      │  Action: Direct FAQ match, confident response
      │  Escalation: No, unless user requests
      │
1.0 ──┘

Example:
  Order Status Intent (95% confidence)
  └─ Direct order lookup from database ✓
  
  General Inquiry (55% confidence)
  └─ Template response + offer to escalate
  
  Unknown Query (25% confidence)
  └─ Immediate escalation to agent
```

---

## Database Relationship Diagram

```
┌──────────────┐
│    Users     │
├──────────────┤
│ id (PK)      │
│ username     │
│ email        │
│ password_hash│
│ role         │
│ created_at   │
└────┬─────────┘
     │
     ├─────────────────┬──────────────────┬─────────────────┐
     │                 │                  │                 │
     ↓                 ↓                  ↓                 ↓
┌─────────────┐  ┌──────────────┐  ┌─────────────┐  ┌──────────────┐
│Conversations│  │   Tickets    │  │   Orders    │  │   Products   │
├─────────────┤  ├──────────────┤  ├─────────────┤  ├──────────────┤
│ id (PK)     │  │ id (PK)      │  │ id (PK)     │  │ id (PK)      │
│ user_id(FK) │  │ user_id(FK)  │  │ customer_id │  │ name         │
│ message     │  │ subject      │  │ order_number│  │ description  │
│ response    │  │ description  │  │ status      │  │ price        │
│ intent      │  │ status       │  │ items(JSON) │  │ stock        │
│ confidence  │  │ priority     │  │ total       │  │ category     │
│ timestamp   │  │ created_at   │  │ created_at  │  │ created_at   │
└─────────────┘  └──────────────┘  └─────────────┘  └──────────────┘
     △                  △                  △
     │                  │                  │
     │                  │                  │
     └──────────────────┴──────────────────┘
            (user relationships)

┌──────────┐
│   FAQs   │
├──────────┤
│ id (PK)  │
│ question │
│ answer   │
│ category │
│ keywords │
│ created_ │
│ at       │
└──────────┘
     │
     └─────────────────────────┐
                               │
         Referenced by Intent  │
         Classification for    │
         FAQ Matching          │
```

---

This comprehensive visual guide shows how all the components work together to provide a seamless 24/7 customer support chatbot experience!

---

**Last Updated**: January 2024  
**Version**: 1.0.0
