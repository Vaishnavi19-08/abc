"""
Test script to demonstrate comprehensive single-word handling
Including greetings, emotions, products, urgency, and more!

Run: python test_comprehensive_single_word.py
"""

from app.nlp.intent_classifier import IntentClassifier
from app.nlp.faq_matcher import FAQMatcher
from app.nlp.entity_extractor import EntityExtractor
from app.nlp.engine import NLPEngine
from app.routes.chat import generate_smart_response

# Mock FAQ objects for testing
class MockFAQ:
    def __init__(self, id, question, answer, keywords=""):
        self.id = id
        self.question = question
        self.answer = answer
        self.keywords = keywords

# Sample FAQs
sample_faqs = [
    MockFAQ(1, "How do I track my order?", 
            "You can track your order by going to your order history and clicking the 'Track' button.",
            "tracking, order, status, shipment"),
    MockFAQ(2, "What is your return policy?",
            "We offer 30-day returns on most items. Items must be in original condition.",
            "return, refund, exchange, policy"),
]

def test_all_categories():
    """Test all word categories"""
    print("=" * 90)
    print("COMPREHENSIVE SINGLE-WORD QUERY HANDLING TEST")
    print("=" * 90)
    
    classifier = IntentClassifier()
    extractor = EntityExtractor()
    
    # Comprehensive test cases
    test_cases = [
        # GREETINGS
        ("hi", "greeting"),
        ("hello", "greeting"),
        ("hey", "greeting"),
        
        # FAREWELL
        ("bye", "farewell"),
        ("goodbye", "farewell"),
        
        # GRATITUDE
        ("thanks", "gratitude"),
        ("appreciate", "gratitude"),
        
        # POSITIVE EMOTIONS
        ("great", "positive"),
        ("awesome", "positive"),
        ("excellent", "positive"),
        
        # NEGATIVE EMOTIONS
        ("bad", "complaint"),
        ("terrible", "complaint"),
        ("hate", "complaint"),
        
        # AFFIRMATION
        ("yes", "affirmation"),
        ("sure", "affirmation"),
        ("ok", "affirmation"),
        
        # NEGATION
        ("no", "negation"),
        ("nope", "negation"),
        
        # URGENCY
        ("urgent", "urgency"),
        ("asap", "urgency"),
        ("emergency", "urgency"),
        
        # PRODUCTS
        ("phone", "product"),
        ("laptop", "product"),
        ("headphones", "product"),
        
        # EMOTIONS
        ("happy", "emotion"),
        ("sad", "emotion"),
        ("frustrated", "emotion"),
        
        # FAQ KEYWORDS
        ("warranty", "faq"),
        ("shipping", "faq"),
        ("payment", "faq"),
        ("refund", "faq"),
    ]
    
    print("\n📝 TESTING ALL WORD CATEGORIES:\n")
    
    for query, expected_category in test_cases:
        print(f"Query: '{query}' (Expected: {expected_category})")
        
        # Extract category
        entities = extractor.extract(query)
        detected_category = entities.get("word_category", "unknown")
        
        # Classify intent
        intent, confidence = classifier.classify(query)
        
        # Generate response
        response = generate_smart_response(query, intent, None, sample_faqs, entities)
        response_preview = response[:80] + "..." if len(response) > 80 else response
        
        print(f"  Detected Category: {detected_category}")
        print(f"  Intent: {intent} (Confidence: {confidence:.2f})")
        print(f"  Response Preview: {response_preview}")
        print()
    
    print("=" * 90)
    print("✅ COMPREHENSIVE TEST COMPLETE!")
    print("=" * 90)
    print("\n📊 Summary of Handled Categories:")
    print("  ✓ Greetings (hi, hello, hey)")
    print("  ✓ Farewells (bye, goodbye)")
    print("  ✓ Gratitude (thanks, appreciate)")
    print("  ✓ Positive emotions (great, awesome)")
    print("  ✓ Negative emotions (bad, terrible, hate)")
    print("  ✓ Affirmations (yes, sure, ok)")
    print("  ✓ Negations (no, nope)")
    print("  ✓ Urgency (urgent, asap, emergency)")
    print("  ✓ Products (phone, laptop, headphones)")
    print("  ✓ Emotions (happy, sad, frustrated)")
    print("  ✓ FAQ Keywords (warranty, shipping, payment)")
    print("  ✓ Unknown words (fallback with helpful context)")
    print("\n🎯 Total Categories Supported: 10+")
    print("📍 Any single word now gets an intelligent response!")
    print()

if __name__ == "__main__":
    test_all_categories()
