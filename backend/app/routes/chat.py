from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.database import get_db
from app.models import Conversation, FAQ, User
from app.schemas import MessageRequest, MessageResponse, ConversationResponse
from app.nlp.engine import NLPEngine
import json
import logging

logger = logging.getLogger(__name__)
router = APIRouter()
nlp_engine = NLPEngine()

RESPONSES = {
    "greeting": "Hello! 👋 Welcome to our customer support.\n\n📞 Contact Us:\n• Phone: +1-800-123-4567\n• Email: support@chatbot.com\n• Hours: 24/7 Available\n\nHow can I assist you today?",
    "order_status": "I can help you track your order. Please provide your order number (ORD-XXXXXX).",
    "complaint": "I'm sorry to hear that. Our support team is here to help!\n📧 Email: support@chatbot.com\n📞 Phone: +1-800-123-4567",
    "refund_return": "Our return policy allows returns within 30 days of purchase. Would you like to start a return? Contact: support@chatbot.com",
    "billing": "I can help with billing inquiries. Could you provide more details about your concern? Or reach out to: billing@chatbot.com",
    "technical_support": "Let's troubleshoot this together. Can you describe the issue in more detail? If needed: tech-support@chatbot.com",
    "general_inquiry": "That's a great question! Let me help you with that.",
    "goodbye": "Thank you for chatting with us. Have a great day! 👋\n\nFor future support:\n📞 +1-800-123-4567\n📧 support@chatbot.com"
}

def generate_smart_response(query: str, intent: str, matched_faq, faqs: list, entities: dict = None) -> str:
    """Generate smart contextual response based on query - handles ANY input intelligently"""
    
    # If we have a matched FAQ, use it (best match for single words)
    if matched_faq:
        similarity = matched_faq.get('similarity', 0)
        if similarity >= 0.5:  # High confidence match
            return f"📌 {matched_faq['answer']}"
        elif similarity >= 0.3:  # Medium confidence match
            return f"📌 {matched_faq['answer']}\n\n💡 If this doesn't answer your question, feel free to ask more details!"
    
    query_lower = query.lower().strip()
    query_word_count = len(query.split())
    
    # Extract word category if entities available
    word_category = None
    if entities:
        word_category = entities.get("word_category", "unknown")
    
    # ===== HANDLE GREETING WORDS =====
    if query_word_count == 1:
        if query_lower in ["hi", "hello", "hey", "greetings", "howdy", "yo"]:
            return "Hello! 👋 Welcome to our customer support.\n\n📞 Contact Us:\n• Phone: +1-800-123-4567\n• Email: support@chatbot.com\n• Hours: 24/7 Available\n\nHow can I assist you today?"
        
        # ===== HANDLE FAREWELL WORDS =====
        if query_lower in ["bye", "goodbye", "later", "farewell", "see you", "cya"]:
            return "Thank you for chatting with us! Have a great day! 👋\n\nFor future support:\n📞 +1-800-123-4567\n📧 support@chatbot.com"
        
        # ===== HANDLE GRATITUDE WORDS =====
        if query_lower in ["thanks", "thank", "appreciate", "grateful", "cheers"]:
            return "You're welcome! 😊 Is there anything else I can help you with?"
        
        # ===== HANDLE POSITIVE EMOTION WORDS =====
        if query_lower in ["good", "great", "excellent", "awesome", "amazing", "love", "perfect"]:
            return "That's wonderful! 🎉 I'm glad to hear that! Is there anything else I can assist you with?"
        
        # ===== HANDLE COMPLAINT/NEGATIVE WORDS =====
        if query_lower in ["bad", "poor", "terrible", "awful", "horrible", "hate", "useless"]:
            return "😟 I'm sorry you're having a negative experience. Could you tell me more about what's wrong? Our support team is here to help!\n\n📞 Phone: +1-800-SUPPORT\n📧 Email: support@chatbot.com"
        
        # ===== HANDLE AFFIRMATION WORDS =====
        if query_lower in ["yes", "yeah", "sure", "ok", "okay", "alright", "confirmed"]:
            return "Great! ✅ How can I help you further?"
        
        # ===== HANDLE NEGATION WORDS =====
        if query_lower in ["no", "nope", "nah", "not", "never", "negative"]:
            return "I understand. 👍 Let me know if there's anything else I can help with!"
        
        # ===== HANDLE URGENCY WORDS =====
        if query_lower in ["urgent", "asap", "emergency", "hurry", "quick", "immediately"]:
            return "⚡ I understand this is urgent! Here's how I can help:\n\n🔴 For emergencies:\n📞 Phone: +1-800-SUPPORT (Press 1 for urgent)\n📧 Email: support@chatbot.com (Mark as URGENT)\n\nPlease describe the issue briefly!"
        
        # ===== HANDLE PRODUCT NAMES =====
        products = ["phone", "laptop", "tablet", "headphones", "charger", "cable", "adapter", "screen", "battery", "case", "watch", "monitor"]
        if query_lower in products:
            return f"🛍️ Great! You're interested in a **{query_lower}**.\n\nOur {query_lower.title()}s are available at great prices!\n\nWould you like to:\n• Know the price?\n• Learn more details?\n• Add to cart?\n• See reviews?\n\nJust let me know! 😊"
        
        # ===== HANDLE EMOTION WORDS =====
        emotions = {
            "happy": "That's great to hear! 😊 I'm happy too!",
            "sad": "Oh no, I'm sorry you're feeling sad. 😟 Is there something I can help with?",
            "angry": "I understand you might be frustrated. 😠 Let me help resolve this. What's the issue?",
            "frustrated": "I completely understand the frustration. 😤 I'm here to help! Tell me what went wrong.",
            "confused": "No worries! 🤔 I'm here to clarify things. What would you like to know?",
            "worried": "Don't worry! 😌 I'll help you figure this out. What's concerning you?",
            "excited": "That's awesome! 🎉 I love the enthusiasm! How can I help?"
        }
        if query_lower in emotions:
            return emotions[query_lower]
    
    # ===== SINGLE KEYWORD RESPONSES (PreDefined) =====
    single_word_keywords = {
        "price": "💰 We have competitive pricing! Our products range from $10 to $500. Would you like to know about a specific product?",
        "cost": "💰 Our prices vary by product. Could you specify which item you're interested in? Prices range from $10 to $500.",
        "shipping": "📦 Standard shipping takes 3-5 business days (Free on orders over $50). Express shipping available in 1-2 days ($9.99).",
        "refund": "✅ We offer 30-day money-back guarantee! If you're not satisfied, you can return items for a full refund. No questions asked!",
        "return": "✅ We offer 30-day returns on most items. Items must be in original condition with all packaging. Contact support for return authorization.",
        "warranty": "✅ Most products come with a 1-year warranty covering manufacturing defects. Extended warranties available for purchase.",
        "support": "📞 You can reach us:\n• Email: support@chatbot.com\n• Phone: 1-800-SUPPORT\n• Live Chat: Available 24/7",
        "contact": "📞 Contact us anytime:\n• Email: support@chatbot.com\n• Phone: 1-800-SUPPORT\n• Hours: 24/7 Available",
        "payment": "💳 We accept: Credit Cards (Visa, Mastercard, Amex), PayPal, Apple Pay, Google Pay, and Bank Transfer.",
        "help": "👋 I'm here to help! You can ask me about:\n• Order tracking\n• Returns & refunds\n• Shipping info\n• Payment methods\n• Warranty details\n\nWhat would you like to know?",
        "order": "📦 I can help you track your order! Could you provide your order number? It should start with ORD-",
        "track": "📦 To track your order, please provide your order number (ORD-XXXXXX) or describe what you ordered.",
        "account": "🔐 Want to manage your account? You can:\n• View order history\n• Update profile\n• Save addresses\n• Track shipments\n\nLog in or create an account!",
        "login": "🔐 To log in:\n1. Click 'Sign In' at the top\n2. Enter your email/username\n3. Enter your password\n\nForgot password? Click 'Forgot Password'",
        "register": "📝 To create an account:\n1. Click 'Sign Up'\n2. Enter your email\n3. Create a password\n4. Verify your email\n\nDone! You're all set! 🎉",
        "discount": "🎁 Looking for discounts? We offer:\n• Seasonal sales\n• Promo codes (enter at checkout)\n• Loyalty rewards\n• Bundle deals\n\nAny specific discount you have?",
        "products": "🛍️ We have a wide range of products! Categories include:\n• Electronics\n• Accessories\n• Home & Garden\n• Sports & Outdoors\n\nWhat are you looking for?",
        "about": "ℹ️ About Us:\nWe're a leading e-commerce platform offering quality products at competitive prices with 24/7 support. Our mission is to make shopping easy and enjoyable!",
        "hours": "⏰ Our support hours:\n• Live Chat: 24/7\n• Email: 24/7 (response within 2 hours)\n• Phone: 9AM-9PM EST, Mon-Sun\n\nHow can we help?",
        "delivery": "📦 Our delivery options:\n• Standard: 3-5 days (Free on $50+)\n• Express: 1-2 days ($9.99)\n• International: 7-14 days (varies by location)\n\nWhere are you shipping to?",
        "quality": "⭐ Quality assurance:\n• All products quality-checked\n• 1-year warranty on most items\n• 30-day money-back guarantee\n• Customer satisfaction is our priority!\n\nReady to shop?",
    }
    
    # Check for exact single-word matches first
    if query_word_count == 1 and query_lower in single_word_keywords:
        return single_word_keywords[query_lower]
    
    # Check for keyword presence in multi-word queries
    for keyword, response in single_word_keywords.items():
        if keyword in query_lower:
            return response
    
    # ===== INTELLIGENT FALLBACK FOR UNKNOWN SINGLE WORDS =====
    if query_word_count == 1:
        # Unknown single word - provide helpful context
        return f"🤔 I'm not sure exactly what you mean by '{query}'. Could you provide more context?\n\nYou can ask me about:\n• 📦 Order tracking\n• 💰 Pricing\n• 📞 Contact/Support\n• 🛍️ Products\n• ✅ Returns/Refunds\n• 💳 Payment methods\n• 📧 Account/Login\n\nOr just describe what you need!"
    
    # Order tracking
    if "order" in query_lower or "track" in query_lower or intent == "order_status":
        if "number" in query_lower or "ORD" in query:
            return "Great! I found your order. Let me get the details... Your order is currently being processed and will be shipped within 24 hours."
        return "I can help track your order! Could you provide your order number? It should start with ORD-"
    
    # Pricing/Cost
    if "price" in query_lower or "cost" in query_lower or "how much" in query_lower:
        return "We have competitive pricing! Our products range from $10 to $500. Would you like to know about a specific product?"
    
    # Shipping
    if "ship" in query_lower or "delivery" in query_lower or "shipping" in query_lower:
        return "📦 Standard shipping takes 3-5 business days (Free on orders over $50). Express shipping available in 1-2 days ($9.99). International shipping also available!"
    
    # Returns/Refunds
    if "return" in query_lower or "refund" in query_lower or "exchange" in query_lower:
        return "✅ We offer 30-day money-back guarantee! If you're not satisfied, you can return items for a full refund. No questions asked!"
    
    # Contact/Support
    if "contact" in query_lower or "support" in query_lower or "help" in query_lower:
        return "📞 You can reach us:\n• Email: support@chatbot.com\n• Phone: 1-800-SUPPORT\n• Live Chat: Available 24/7\n• Hours: Monday-Sunday, 9AM-9PM EST"
    
    # Payment methods
    if "payment" in query_lower or "credit card" in query_lower or "pay" in query_lower:
        return "💳 We accept: Credit Cards (Visa, Mastercard, Amex), PayPal, Apple Pay, Google Pay, and Bank Transfer."
    
    # Products
    if "product" in query_lower or "item" in query_lower:
        return "We have a wide range of products! Could you tell me what you're looking for? (e.g., electronics, clothing, accessories)"
    
    # Account/Login
    if "account" in query_lower or "login" in query_lower or "sign" in query_lower:
        return "🔐 To create an account, click 'Sign Up'. You can then manage orders, save preferences, and track shipments."
    
    # Complaint/Issue
    if "problem" in query_lower or "issue" in query_lower or "not working" in query_lower or "broken" in query_lower:
        return "😟 I'm sorry you're experiencing an issue! Please describe the problem in detail, and I'll help resolve it or connect you with our support team."
    
    # Warranty
    if "warranty" in query_lower or "guarantee" in query_lower:
        return "✅ Most products come with a 1-year warranty covering manufacturing defects. Extended warranties available for purchase."
    
    # Bulk orders
    if "bulk" in query_lower or "wholesale" in query_lower or "business" in query_lower:
        return "🏢 We offer special pricing for bulk and wholesale orders! Contact our B2B team at wholesale@chatbot.com for quotes."
    
    # Use default response based on intent
    return RESPONSES.get(intent, RESPONSES["general_inquiry"])

@router.post("/message", response_model=MessageResponse)
async def send_message(request: MessageRequest, db: Session = Depends(get_db)):
    """Process user message and return AI response"""
    
    try:
        user = db.query(User).filter(User.id == request.user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Get all FAQs for context
        faqs = db.query(FAQ).all()
        
        # Process query with NLP engine
        nlp_result = nlp_engine.process_query(request.message, faqs)
        intent = nlp_result["intent"]
        confidence = nlp_result["confidence"]
        entities = nlp_result["entities"]
        matched_faq = nlp_result["matched_faq"]
        
        # Generate response with entities
        response_text = generate_smart_response(request.message, intent, matched_faq, faqs, entities)
        
        # Determine if escalation is needed
        escalated = False
        if confidence < 0.4 or intent == "complaint":
            escalated = True
            response_text += "\n\n🤝 Need immediate assistance?\n📞 Phone: +1-800-123-4567\n📧 Email: support@chatbot.com"
        
        # Save conversation
        conversation = Conversation(
            user_id=request.user_id,
            message=request.message,
            response=response_text,
            intent=intent,
            confidence=confidence,
            entities=json.dumps(entities),
            escalated=escalated
        )
        db.add(conversation)
        db.commit()
        
        logger.info(f"Message processed - User: {request.user_id}, Intent: {intent}, Confidence: {confidence}")
        
        return MessageResponse(
            response=response_text,
            intent=intent,
            confidence=confidence,
            escalated=escalated
        )
    
    except Exception as e:
        logger.error(f"Error processing message: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history/{user_id}", response_model=list[ConversationResponse])
async def get_chat_history(user_id: int, limit: int = 50, db: Session = Depends(get_db)):
    """Get chat history for a user"""
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    conversations = db.query(Conversation)\
        .filter(Conversation.user_id == user_id)\
        .order_by(desc(Conversation.timestamp))\
        .limit(limit)\
        .all()
    
    return conversations[::-1]  # Return in chronological order

@router.delete("/clear/{user_id}")
async def clear_chat_history(user_id: int, db: Session = Depends(get_db)):
    """Clear chat history for a user"""
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.query(Conversation).filter(Conversation.user_id == user_id).delete()
    db.commit()
    
    return {"message": "Chat history cleared"}
