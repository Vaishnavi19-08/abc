"""
Initialize sample data for the chatbot system
Run: python init_data.py
"""

from app.database import SessionLocal, engine, Base
from app.models import User, FAQ, Product, Order
from app.utils.security import hash_password
from datetime import datetime, timedelta

def init_database():
    """Create all tables"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created")

def init_sample_data():
    """Initialize sample FAQs, products, and users"""
    db = SessionLocal()
    
    # Check if data already exists
    if db.query(User).first():
        print("⚠️  Sample data already exists")
        db.close()
        return
    
    # Create sample users
    users = [
        User(
            username="admin",
            email="admin@example.com",
            password_hash=hash_password("admin123"),
            role="admin"
        ),
        User(
            username="agent1",
            email="agent@example.com",
            password_hash=hash_password("agent123"),
            role="agent"
        ),
        User(
            username="john_doe",
            email="john@example.com",
            password_hash=hash_password("john123"),
            role="user"
        ),
    ]
    db.add_all(users)
    db.commit()
    print("✅ Sample users created")
    
    # Create sample FAQs with expanded answers
    faqs = [
        FAQ(
            question="How do I track my order?",
            answer="You can track your order by going to your order history and clicking the 'Track' button. You'll receive a tracking number via email once your order ships. For real-time updates, check your account dashboard or contact our support team.",
            category="orders",
            keywords="tracking, order, status, shipment"
        ),
        FAQ(
            question="What is your return policy?",
            answer="We offer 30-day returns on most items. Items must be in original condition with all packaging and accessories. To start a return:\n1. Go to your order history\n2. Click 'Return Item'\n3. Select reason\n4. Print prepaid label\n5. Ship it back\nYou'll get a refund within 5-7 days!",
            category="returns",
            keywords="return, refund, exchange, policy"
        ),
        FAQ(
            question="Do you offer international shipping?",
            answer="Yes! We ship to over 100 countries worldwide. International shipping typically takes 7-14 business days depending on the destination. Customs and duties may apply. You can calculate exact costs and delivery times at checkout. Check your country's specific policies too.",
            category="shipping",
            keywords="international, shipping, delivery, countries"
        ),
        FAQ(
            question="How do I contact customer support?",
            answer="We're here 24/7! Contact us through:\n📞 Phone: +1-800-SUPPORT (9AM-9PM EST)\n📧 Email: support@example.com (response in 2 hours)\n💬 Live Chat: Available on our website\n📱 WhatsApp: +1-800-123-4567\nWe typically respond within 2 hours to all inquiries.",
            category="general",
            keywords="contact, support, help, phone, email"
        ),
        FAQ(
            question="What payment methods do you accept?",
            answer="We accept multiple payment options for your convenience:\n✓ Credit Cards: Visa, Mastercard, American Express, Discover\n✓ Digital Wallets: Apple Pay, Google Pay, PayPal\n✓ Bank Transfer: Direct bank deposits\n✓ Buy Now Pay Later: Klarna, Afterpay (0% interest)\nAll transactions are 100% secure with SSL encryption.",
            category="billing",
            keywords="payment, credit card, paypal, billing"
        ),
        FAQ(
            question="Is there a warranty on products?",
            answer="Most of our products come with a 1-year manufacturer's warranty that covers defects and hardware failures. Extended warranties (3, 5, or 10 years) are available at checkout for an additional fee. Warranty covers manufacturing defects but not normal wear & tear. Check individual product pages for specific warranty details.",
            category="warranty",
            keywords="warranty, guarantee, coverage, protection"
        ),
        FAQ(
            question="How can I apply a discount code?",
            answer="To use a discount code:\n1. Add items to your cart\n2. Go to checkout\n3. Look for 'Promo Code' or 'Coupon' field\n4. Enter your code\n5. Click 'Apply' - discount shows instantly!\nCodes are usually 15-20 characters. Some codes can't be combined. See our page for current active codes!",
            category="billing",
            keywords="discount, promo code, coupon, sale"
        ),
        FAQ(
            question="What should I do if I receive a damaged item?",
            answer="We're sorry! If you receive a damaged item:\n1. Take clear photos of the damage\n2. Email them to support@example.com with your order number\n3. Provide a brief description\n4. We'll send a replacement or refund within 24 hours!\nWe value your satisfaction and will make it right!",
            category="returns",
            keywords="damaged, broken, defective, replacement"
        ),
        FAQ(
            question="Can I modify or cancel my order?",
            answer="Order modifications and cancellations depend on the order status:\n✓ Before shipping: Full cancellation available\n✓ Pending: May modify shipping address\n✓ Shipped: Cannot modify, but can refuse delivery\nTo modify: Contact support immediately with your order number. We'll help if possible!",
            category="orders",
            keywords="modify, cancel, change, order"
        ),
        FAQ(
            question="Do you offer free shipping?",
            answer="Yes! Free shipping is available:\n✓ Standard shipping: Orders over $50\n✓ Express shipping: Orders over $100\n✓ Members: Free on all orders\n✓ Bundle purchases: Often qualify for free shipping\nShipping costs are calculated at checkout based on location and method.",
            category="shipping",
            keywords="free, shipping, delivery, cost"
        ),
        FAQ(
            question="What is your privacy policy?",
            answer="Your privacy is our top priority! We:\n✓ Never share your data with third parties\n✓ Use 256-bit SSL encryption for all transactions\n✓ Comply with GDPR and all privacy laws\n✓ Have transparent data practices\n✓ Allow you to delete your account anytime\nRead our full privacy policy on our website.",
            category="general",
            keywords="privacy, data, security, protection"
        ),
        FAQ(
            question="How do I create an account?",
            answer="Creating an account is easy:\n1. Click 'Sign Up' on our website\n2. Enter your email address\n3. Create a strong password\n4. Verify your email\n5. Set up your profile\nBonus: Get 10% off your first order when you sign up!",
            category="general",
            keywords="account, sign up, register, create"
        ),
        FAQ(
            question="What is your loyalty rewards program?",
            answer="Join our rewards program and earn:\n• 1% cashback on every purchase\n• Points redeemable for discounts\n• VIP status perks (free shipping, priority support)\n• Birthday bonuses\n• Exclusive early access to sales\n• Double points on special days\nIt's free to join!",
            category="general",
            keywords="loyalty, rewards, points, membership"
        ),
    ]
    db.add_all(faqs)
    db.commit()
    print("✅ Sample FAQs created")
    
    # Create sample products with more details
    products = [
        Product(
            name="Wireless Headphones",
            description="Premium noise-cancelling wireless headphones with 30-hour battery life, Bluetooth 5.0, and premium sound quality. Perfect for work, travel, or daily use.",
            category="electronics",
            price=99.99,
            stock=50
        ),
        Product(
            name="USB-C Cable",
            description="Fast charging 6-foot USB-C cable compatible with all devices. Supports 100W power delivery, durable braided design, and lifetime guarantee.",
            category="accessories",
            price=19.99,
            stock=200
        ),
        Product(
            name="Phone Case",
            description="Durable protective phone case available in multiple colors. Shock-absorbing, slim design, wireless charging compatible, and drop-tested.",
            category="accessories",
            price=24.99,
            stock=150
        ),
        Product(
            name="Screen Protector",
            description="Tempered glass screen protector with 9H hardness rating. Easy installation, no bubbles, responsive touch, and 99.9% clarity preservation.",
            category="accessories",
            price=12.99,
            stock=300
        ),
        Product(
            name="Portable Charger",
            description="High-capacity 20000mAh portable battery with fast charging support. Multiple USB ports, LED display, compact design, and safe charging technology.",
            category="electronics",
            price=45.99,
            stock=75
        ),
        Product(
            name="Laptop Stand",
            description="Ergonomic aluminum laptop stand for better posture. Adjustable height, holds up to 17 inches, improves airflow, lightweight and portable.",
            category="accessories",
            price=34.99,
            stock=40
        ),
        Product(
            name="Wireless Mouse",
            description="Silent wireless mouse with precision tracking and 18-month battery life. Ergonomic design, 2.4GHz connection, works on any surface.",
            category="electronics",
            price=29.99,
            stock=85
        ),
    ]
    db.add_all(products)
    db.commit()
    print("✅ Sample products created")
    
    # Create sample orders
    orders = [
        Order(
            order_number="ORD-20240115-123456",
            customer_id=users[2].id,
            status="shipped",
            items="[\"Wireless Headphones\", \"USB-C Cable\"]",
            total=129.99,
            shipping_address="123 Main St, City, State 12345"
        ),
        Order(
            order_number="ORD-20240110-654321",
            customer_id=users[2].id,
            status="delivered",
            items="[\"Phone Case\", \"Screen Protector\"]",
            total=39.99,
            shipping_address="123 Main St, City, State 12345"
        ),
    ]
    db.add_all(orders)
    db.commit()
    print("✅ Sample orders created")
    
    db.close()
    print("\n🎉 Sample data initialization complete!")
    print("\n📝 Sample Login Credentials:")
    print("   Admin:  admin@example.com / admin123")
    print("   Agent:  agent@example.com / agent123")
    print("   User:   john@example.com / john123")

if __name__ == "__main__":
    print("🚀 Initializing chatbot database...\n")
    init_database()
    init_sample_data()
    print("\n✅ Ready to start the server with: python run.py")
