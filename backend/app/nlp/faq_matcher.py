import logging

logger = logging.getLogger(__name__)

# Lazy import for sentence_transformers to avoid heavy dependencies on startup
SENTENCE_TRANSFORMERS_AVAILABLE = False
SentenceTransformer = None
util = None

def _try_load_sentence_transformers():
    global SENTENCE_TRANSFORMERS_AVAILABLE, SentenceTransformer, util
    try:
        from sentence_transformers import SentenceTransformer as ST
        from sentence_transformers import util as u
        SentenceTransformer = ST
        util = u
        SENTENCE_TRANSFORMERS_AVAILABLE = True
    except Exception as e:
        logger.warning(f"sentence_transformers not available, using keyword matching only: {e}")
        SENTENCE_TRANSFORMERS_AVAILABLE = False

class FAQMatcher:
    """Match user queries to FAQs using semantic similarity (with fallback to keyword matching)"""
    
    def __init__(self):
        self.model = None
        # Don't load on init - load lazily only if needed
    
    def _load_model(self):
        """Lazily load sentence transformer model"""
        if self.model is not None:
            return True
        
        if not SENTENCE_TRANSFORMERS_AVAILABLE:
            _try_load_sentence_transformers()
        
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            try:
                self.model = SentenceTransformer('all-MiniLM-L6-v2')
                return True
            except Exception as e:
                logger.warning(f"Could not load sentence transformer model: {e}")
                self.model = None
                return False
        return False
    
    def match(self, query: str, faqs: list, threshold: float = 0.6):
        """Find best matching FAQ based on semantic similarity or keyword matching"""
        
        if not faqs:
            return None
        
        # For single-word queries or very short queries, use keyword matching first (faster)
        if len(query.split()) <= 2:
            keyword_match = self._keyword_match(query, faqs)
            if keyword_match and keyword_match.get("similarity", 0) >= 0.3:
                return keyword_match
        
        # Try semantic matching if model is available
        if self._load_model() and self.model is not None:
            try:
                query_embedding = self.model.encode(query, convert_to_tensor=True)
                
                best_match = None
                best_score = 0
                
                for faq in faqs:
                    faq_embedding = self.model.encode(faq.question, convert_to_tensor=True)
                    similarity = util.pytorch_cos_sim(query_embedding, faq_embedding)[0][0].item()
                    
                    if similarity > best_score and similarity >= threshold:
                        best_score = similarity
                        best_match = {
                            "id": faq.id,
                            "question": faq.question,
                            "answer": faq.answer,
                            "similarity": similarity
                        }
                
                return best_match
            except Exception as e:
                logger.error(f"FAQ semantic matching error: {e}, falling back to keyword matching")
        
        # Fall back to keyword matching
        return self._keyword_match(query, faqs)
    
    def _keyword_match(self, query: str, faqs: list):
        """Fallback keyword-based matching - improved for single words"""
        query_words = set(query.lower().split())
        
        best_match = None
        best_score = 0
        
        for faq in faqs:
            faq_words = set(faq.question.lower().split())
            keywords = set(faq.keywords.lower().split(", ") if faq.keywords else [])
            
            # Exact word matches in keywords (higher priority for single-word queries)
            exact_keyword_matches = query_words & keywords
            # Word matches in question
            question_matches = query_words & faq_words
            
            # Calculate similarity - prioritize keyword matches
            similarity = 0
            if exact_keyword_matches:
                similarity = (len(exact_keyword_matches) * 2) / max(len(query_words), len(keywords), 1)
            else:
                similarity = len(question_matches) / max(len(query_words), len(faq_words), 1)
            
            if similarity > best_score:
                best_score = similarity
                best_match = {
                    "id": faq.id,
                    "question": faq.question,
                    "answer": faq.answer,
                    "similarity": similarity
                }
        
        if best_score >= 0.3:
            return best_match
        return None
