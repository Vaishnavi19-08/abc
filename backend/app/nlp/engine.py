from app.nlp.intent_classifier import IntentClassifier
from app.nlp.faq_matcher import FAQMatcher
from app.nlp.entity_extractor import EntityExtractor
import logging

logger = logging.getLogger(__name__)

class NLPEngine:
    def __init__(self):
        self.intent_classifier = IntentClassifier()
        self.faq_matcher = FAQMatcher()
        self.entity_extractor = EntityExtractor()
    
    def process_query(self, query: str, faqs: list):
        """Process user query and extract intent, entities, and matched FAQ if applicable"""
        
        # Extract entities
        entities = self.entity_extractor.extract(query)
        
        # Classify intent
        intent, confidence = self.intent_classifier.classify(query)
        
        # Match FAQs if intent is FAQ or knowledge_base
        matched_faq = None
        if intent in ["faq", "knowledge_base", "general"]:
            matched_faq = self.faq_matcher.match(query, faqs)
        
        return {
            "intent": intent,
            "confidence": confidence,
            "entities": entities,
            "matched_faq": matched_faq
        }
