# Smart Chatbot Config
DEBUG = True
ENVIRONMENT = "development"  # development, staging, production

# Database
DATABASE_CONFIG = {
    "development": "sqlite:///./chatbot.db",
    "production": "postgresql://user:password@localhost/chatbot"
}

# NLP Configuration
NLP_CONFIG = {
    "intent_classifier_model": "facebook/bart-large-mnli",
    "sentence_transformer_model": "all-MiniLM-L6-v2",
    "confidence_threshold": 0.5,
    "escalation_threshold": 0.6
}

# Chat Configuration
CHAT_CONFIG = {
    "max_conversation_length": 50,
    "response_timeout": 10,
    "enable_typing_indicator": True,
    "max_messages_per_minute": 10
}

# Support Categories
SUPPORT_CATEGORIES = [
    "orders",
    "returns",
    "billing",
    "technical",
    "general"
]

# Intent Labels
INTENT_LABELS = [
    "greeting",
    "order_status",
    "complaint",
    "refund_return",
    "faq",
    "billing",
    "technical_support",
    "general_inquiry",
    "goodbye"
]

# FAQ Categories
FAQ_CATEGORIES = {
    "orders": "Order-related questions",
    "returns": "Returns and refunds",
    "shipping": "Shipping information",
    "billing": "Payment and billing",
    "technical": "Technical support",
    "general": "General questions"
}

# Response Templates
RESPONSE_TEMPLATES = {
    "not_found": "I'm not sure about that. Let me connect you with a support agent who can help better.",
    "error": "Sorry, something went wrong. Please try again or contact support.",
    "escalation": "I'm connecting you with a human agent who can provide better assistance.",
}

# Rate Limiting
RATE_LIMIT_CONFIG = {
    "requests_per_minute": 60,
    "burst_size": 10,
    "enabled": True
}

# Logging
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "log_file": "chatbot.log"
}
