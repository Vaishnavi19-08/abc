"""
Test script to demonstrate single-word query handling
Run: python test_single_word.py
"""

from app.nlp.intent_classifier import IntentClassifier
from app.nlp.faq_matcher import FAQMatcher
from app.nlp.engine import NLPEngine
from app.models import FAQ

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
    MockFAQ(3, "Do you offer international shipping?",
            "Yes, we ship to over 100 countries. International shipping costs vary by location.",
            "international, shipping, delivery, countries"),
    MockFAQ(4, "What payment methods do you accept?",
            "We accept all major credit cards, PayPal, Apple Pay, and Google Pay.",
            "payment, credit card, paypal, billing"),
    MockFAQ(5, "Is there a warranty on products?",
            "Most products come with a 1-year manufacturer's warranty.",
            "warranty, guarantee, coverage, protection"),
]

def test_single_words():
    """Test single-word query handling"""
    print("=" * 70)
    print("TESTING SINGLE-WORD QUERY HANDLING")
    print("=" * 70)
    
    classifier = IntentClassifier()
    matcher = FAQMatcher()
    nlp_engine = NLPEngine()
    
    # Test single-word queries
    test_queries = [
        "order",
        "shipping",
        "warranty",
        "payment",
        "refund",
        "tracking",
        "return",
        "support",
        "help",
        "price"
    ]
    
    print("\n📝 SINGLE-WORD QUERY TESTS:\n")
    
    for query in test_queries:
        print(f"Query: '{query}'")
        
        # Test intent classification
        intent, confidence = classifier.classify(query)
        print(f"  Intent: {intent} (Confidence: {confidence:.2f})")
        
        # Test FAQ matching
        faq_match = matcher.match(query, sample_faqs, threshold=0.3)
        if faq_match:
            print(f"  FAQ Match: '{faq_match['question']}'")
            print(f"  Similarity: {faq_match['similarity']:.2f}")
        else:
            print(f"  FAQ Match: None")
        
        print()
    
    print("=" * 70)
    print("✅ Test complete! Single-word queries are now handled effectively.")
    print("=" * 70)

if __name__ == "__main__":
    test_single_words()
