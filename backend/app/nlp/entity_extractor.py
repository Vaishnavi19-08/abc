import re
import logging

logger = logging.getLogger(__name__)

class EntityExtractor:
    """Extract entities like order numbers, customer names, product names"""
    
    # Semantic word categories for intelligent single-word handling
    WORD_CATEGORIES = {
        "greeting": ["hi", "hello", "hey", "greetings", "howdy", "yo"],
        "farewell": ["bye", "goodbye", "later", "farewell", "see you", "cya"],
        "gratitude": ["thanks", "thank", "appreciate", "grateful", "cheers"],
        "complaint": ["bad", "poor", "terrible", "awful", "horrible", "hate", "useless"],
        "positive": ["good", "great", "excellent", "awesome", "amazing", "love", "perfect"],
        "query": ["what", "how", "why", "where", "when", "which"],
        "affirmation": ["yes", "yeah", "sure", "ok", "okay", "alright", "confirmed"],
        "negation": ["no", "nope", "nah", "not", "never", "negative"],
        "time": ["today", "tomorrow", "tonight", "now", "soon", "later", "asap"],
        "urgency": ["urgent", "asap", "emergency", "hurry", "quick", "immediately"],
        "products": ["phone", "laptop", "tablet", "headphones", "charger", "cable", "adapter", "screen", "battery", "case", "watch", "monitor"],
        "emotions": ["happy", "sad", "angry", "frustrated", "confused", "worried", "excited"],
    }
    
    def extract(self, text: str):
        """Extract entities from user query"""
        entities = {
            "order_numbers": self._extract_order_numbers(text),
            "email": self._extract_email(text),
            "phone": self._extract_phone(text),
            "products": self._extract_products(text),
            "numbers": self._extract_numbers(text),
            "word_category": self._categorize_word(text)
        }
        return entities
    
    def _categorize_word(self, text: str):
        """Categorize single words for semantic understanding"""
        text_lower = text.lower().strip()
        words = text_lower.split()
        
        # Check first word for category
        first_word = words[0] if words else ""
        
        for category, word_list in self.WORD_CATEGORIES.items():
            if first_word in word_list:
                return category
        
        return "unknown"
    
    def _extract_order_numbers(self, text: str):
        """Extract order numbers (e.g., ORD-123456)"""
        pattern = r'ORD[-]?\d{6,}'
        return re.findall(pattern, text, re.IGNORECASE)
    
    def _extract_email(self, text: str):
        """Extract email addresses"""
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        return re.findall(pattern, text)
    
    def _extract_phone(self, text: str):
        """Extract phone numbers"""
        pattern = r'(\+\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        return re.findall(pattern, text)
    
    def _extract_products(self, text: str):
        """Extract product-related terms"""
        product_keywords = [
            "phone", "laptop", "tablet", "headphones", "charger", 
            "cable", "adapter", "screen", "battery", "case"
        ]
        
        found = []
        for keyword in product_keywords:
            if keyword.lower() in text.lower():
                found.append(keyword)
        return found
    
    def _extract_numbers(self, text: str):
        """Extract numbers (order amounts, quantities, etc.)"""
        pattern = r'\$?\d+(?:[.,]\d{2})?'
        return re.findall(pattern, text)
