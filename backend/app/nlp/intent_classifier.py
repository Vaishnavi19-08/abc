import logging
import re

logger = logging.getLogger(__name__)

class IntentClassifier:
    """Intent classification using keyword matching"""
    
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
    
    # Keyword mappings for each intent
    INTENT_KEYWORDS = {
        "greeting": ["hello", "hi", "hey", "greetings", "good morning", "good afternoon", "good evening"],
        "order_status": ["order", "track", "status", "delivery", "shipped", "tracking", "package"],
        "complaint": ["issue", "problem", "complaint", "angry", "frustrated", "unhappy", "broken", "damaged"],
        "refund_return": ["refund", "return", "money back", "exchange", "replace"],
        "faq": ["help", "how", "what", "why", "where", "when", "question", "guide"],
        "billing": ["bill", "payment", "invoice", "charge", "price", "cost", "refund"],
        "technical_support": ["error", "bug", "crash", "technical", "not working", "issue", "support"],
        "goodbye": ["bye", "goodbye", "see you", "thanks", "thank you", "end chat"]
    }
    
    def __init__(self):
        pass
    
    def classify(self, text: str):
        """Classify intent with confidence score"""
        return self._keyword_classify(text)
    
    def _keyword_classify(self, text: str):
        """Keyword-based intent classification"""
        text_lower = text.lower()
        scores = {}
        
        # Check for exact word matches (important for single-word queries)
        text_words = set(text_lower.split())
        
        for intent, keywords in self.INTENT_KEYWORDS.items():
            score = 0
            for keyword in keywords:
                # Exact word match gets higher score
                if keyword in text_words:
                    score += 2
                # Substring match gets lower score
                elif keyword in text_lower:
                    score += 1
            scores[intent] = score
        
        # Find intent with highest score
        if max(scores.values()) == 0:
            return "general_inquiry", 0.5
        
        best_intent = max(scores, key=scores.get)
        confidence = min(scores[best_intent] / 3, 0.95)  # Cap at 0.95
        
        return best_intent, confidence
    
    def _fallback_classify(self, text: str):
        """Fallback classification using keyword matching"""
        text_lower = text.lower()
        
        keywords = {
            "greeting": ["hi", "hello", "hey", "good morning", "good afternoon", "greetings"],
            "order_status": ["order", "status", "tracking", "shipped", "delivered", "when"],
            "complaint": ["issue", "problem", "broken", "not working", "defective", "complaint"],
            "refund_return": ["refund", "return", "money back", "exchange", "refund policy"],
            "billing": ["charge", "payment", "invoice", "bill", "credit card"],
            "technical_support": ["error", "bug", "not working", "crash", "technical"],
            "goodbye": ["bye", "goodbye", "see you", "thanks", "thank you"]
        }
        
        for intent, words in keywords.items():
            if any(word in text_lower for word in words):
                return intent, 0.85
        
        return "general_inquiry", 0.6
