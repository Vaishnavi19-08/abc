# Smart Chatbot - Testing Guide

## Unit Testing

### Backend Testing

Create `backend/tests/test_chat.py`:
```python
import pytest
from app.database import SessionLocal
from app.routes.chat import send_message
from app.schemas import MessageRequest

def test_send_message_greeting():
    """Test greeting intent recognition"""
    request = MessageRequest(user_id=1, message="Hello!")
    result = send_message(request)
    assert result.intent == "greeting"

def test_send_message_order_status():
    """Test order status intent"""
    request = MessageRequest(user_id=1, message="What's my order status?")
    result = send_message(request)
    assert result.intent == "order_status"

def test_send_message_low_confidence():
    """Test escalation for low confidence"""
    request = MessageRequest(user_id=1, message="xyz abc qwerty")
    result = send_message(request)
    assert result.escalated == True
```

### Frontend Testing

Create `frontend/src/__tests__/components/ChatInput.test.jsx`:
```javascript
import { render, screen, fireEvent } from '@testing-library/react';
import ChatInput from '../../components/ChatInput';

describe('ChatInput', () => {
  it('should render input field', () => {
    render(<ChatInput value="" onChange={() => {}} />);
    expect(screen.getByPlaceholderText(/type your message/i)).toBeInTheDocument();
  });

  it('should call onSend when button clicked', () => {
    const mockSend = jest.fn();
    render(
      <ChatInput value="Hello" onChange={() => {}} onSend={mockSend} />
    );
    fireEvent.click(screen.getByText('Send'));
    expect(mockSend).toHaveBeenCalled();
  });
});
```

## Integration Testing

### API Testing

Create `backend/tests/test_api.py`:
```python
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_register_user():
    response = client.post("/api/auth/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "test123"
    })
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

def test_login_user():
    response = client.post("/api/auth/login", json={
        "email": "test@example.com",
        "password": "test123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_send_message():
    response = client.post("/api/chat/message", json={
        "user_id": 1,
        "message": "Hello!"
    })
    assert response.status_code == 200
    assert response.json()["intent"] in ["greeting", "general_inquiry"]
```

### E2E Testing

Create `frontend/tests/e2e/chat.spec.ts`:
```javascript
describe('Chat E2E Tests', () => {
  beforeEach(() => {
    cy.visit('http://localhost:3000');
  });

  it('should login and send message', () => {
    // Login
    cy.get('[data-testid=email-input]').type('john@example.com');
    cy.get('[data-testid=password-input]').type('john123');
    cy.get('[data-testid=login-button]').click();

    // Wait for chat page
    cy.url().should('include', '/chat');

    // Send message
    cy.get('[data-testid=message-input]').type('What is your return policy?');
    cy.get('[data-testid=send-button]').click();

    // Verify response
    cy.get('[data-testid=messages]').should('contain', 'return policy');
  });
});
```

## Manual Testing

### Test Cases

#### 1. Authentication
| Test | Input | Expected Output |
|------|-------|-----------------|
| Register | New user with valid email | User created, can login |
| Login | Valid credentials | JWT token returned |
| Login | Invalid password | Error message |
| Logout | Logout button clicked | Session cleared |

#### 2. Chat Functionality
| Test | Input | Expected Output |
|------|-------|-----------------|
| Send greeting | "Hello" | Greeting response |
| Track order | "What's my order status?" | Order details shown |
| Ask FAQ | "How do I return?" | Return policy displayed |
| Complaint | "My item is broken" | Escalation to agent |

#### 3. Admin Panel
| Test | Input | Expected Output |
|------|-------|-----------------|
| View analytics | Navigate to admin | Dashboard displays metrics |
| Add FAQ | New Q&A | FAQ saved and appears in chat |
| View tickets | Unresolved tab | Open tickets listed |
| Chat logs | Admin logs view | All chats displayed |

## Load Testing

### Using Apache JMeter

Create `backend/tests/load_test.jmx`:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<jmeterTestPlan>
  <TestPlan>
    <ThreadGroup>
      <num_threads>100</num_threads>
      <ramp_time>10</ramp_time>
      <HTTPSamplerProxy>
        <scheme>http</scheme>
        <domain>localhost</domain>
        <port>8000</port>
        <path>/api/chat/message</path>
        <method>POST</method>
      </HTTPSamplerProxy>
    </ThreadGroup>
  </TestPlan>
</jmeterTestPlan>
```

Run:
```bash
jmeter -n -t backend/tests/load_test.jmx -l results.jtl -j jmeter.log
```

### Using Python (Locust)

Create `backend/tests/locustfile.py`:
```python
from locust import HttpUser, task

class ChatbotUser(HttpUser):
    @task
    def send_message(self):
        self.client.post(
            "/api/chat/message",
            json={"user_id": 1, "message": "Hello!"}
        )

    @task
    def get_history(self):
        self.client.get("/api/chat/history/1")

    @task
    def get_faqs(self):
        self.client.get("/api/faqs")
```

Run:
```bash
locust -f backend/tests/locustfile.py --host=http://localhost:8000
```

## Performance Testing

### Response Time Benchmarks
- Chat message: < 500ms
- FAQ fetch: < 100ms
- Order lookup: < 200ms
- Analytics: < 1s
- Chat history: < 500ms

### Load Capacity
- Concurrent users: 1000+
- Messages per minute: 10,000+
- Database connections: 20+ simultaneous
- API availability: 99.5%+

## Security Testing

### Test Cases

1. **SQL Injection**
   ```sql
   Input: '; DROP TABLE users; --
   Expected: Error message, data intact
   ```

2. **XSS Attack**
   ```javascript
   Input: <script>alert('XSS')</script>
   Expected: Escaped and displayed as text
   ```

3. **CSRF Protection**
   ```
   Test: POST without CSRF token
   Expected: Request rejected
   ```

4. **Authentication**
   ```
   Test: Access /admin without token
   Expected: 401 Unauthorized
   ```

5. **Rate Limiting**
   ```
   Test: 100 requests in 1 second
   Expected: Requests throttled after limit
   ```

## Regression Testing

### Automated Regression Suite

Create `backend/tests/test_regression.py`:
```python
def test_existing_functionality():
    """Verify no regression in core features"""
    # Test all endpoints
    endpoints = [
        ("/health", "GET"),
        ("/api/faqs", "GET"),
        ("/api/orders/ORD-123", "GET"),
    ]
    
    for endpoint, method in endpoints:
        if method == "GET":
            response = client.get(endpoint)
        assert response.status_code in [200, 404]
```

## Test Coverage

### Target Coverage Goals
- Backend: 80%+ coverage
- Frontend: 70%+ coverage
- Critical paths: 100% coverage

### Run Coverage Report
```bash
# Backend
pytest --cov=app backend/tests/

# Frontend
npm run test -- --coverage
```

## Continuous Integration

### GitHub Actions Example

Create `.github/workflows/test.yml`:
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    - uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - uses: actions/setup-node@v2
      with:
        node-version: 16
    
    - name: Install dependencies
      run: |
        pip install -r backend/requirements.txt
        cd frontend && npm install
    
    - name: Run backend tests
      run: pytest backend/tests/
    
    - name: Run frontend tests
      run: cd frontend && npm test
```

## Bug Report Template

```markdown
## Bug Report

**Title:** Brief description

**Severity:** Critical / High / Medium / Low

**Steps to Reproduce:**
1. Step 1
2. Step 2
3. Step 3

**Expected Result:**
What should happen

**Actual Result:**
What actually happened

**Screenshots:**
[Add if applicable]

**Environment:**
- OS: Windows/Linux/Mac
- Browser: Chrome/Firefox/Safari
- Version: 1.0.0
```

## Testing Checklist

### Before Release
- [ ] All unit tests pass
- [ ] All integration tests pass
- [ ] Load testing passed
- [ ] Security testing passed
- [ ] No critical bugs
- [ ] Performance benchmarks met
- [ ] Documentation updated
- [ ] Staging environment tested
- [ ] Data migration tested
- [ ] Rollback procedure tested

---

**Last Updated:** January 2024
