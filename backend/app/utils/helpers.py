from datetime import datetime
import random
import string

def generate_ticket_number() -> str:
    """Generate unique ticket number"""
    timestamp = datetime.utcnow().strftime("%Y%m%d")
    random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"TKT-{timestamp}-{random_suffix}"

def generate_order_number() -> str:
    """Generate unique order number"""
    timestamp = datetime.utcnow().strftime("%Y%m%d")
    random_suffix = ''.join(random.choices(string.digits, k=6))
    return f"ORD-{timestamp}-{random_suffix}"

def format_timestamp(dt: datetime) -> str:
    """Format datetime to readable string"""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def normalize_text(text: str) -> str:
    """Normalize text for processing"""
    return text.lower().strip()
