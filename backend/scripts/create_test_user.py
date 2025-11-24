"""
Create Test User Script
Creates a test user for development and testing
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models.user import User, SubscriptionTier


def create_test_user():
    """Create a test user in the database"""
    db = SessionLocal()
    
    try:
        # Check if test user already exists
        existing_user = db.query(User).filter(User.email == "test@cvforge.com").first()
        
        if existing_user:
            print("⚠️  Test user already exists!")
            print(f"   Email: {existing_user.email}")
            print(f"   ID: {existing_user.id}")
            return
        
        # Create test user
        test_user = User(
            email="test@cvforge.com",
            password_hash=get_password_hash("TestPass123"),
            full_name="Test User",
            subscription_tier=SubscriptionTier.FREE,
        )
        
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        
        print("✅ Test user created successfully!")
        print(f"   Email: test@cvforge.com")
        print(f"   Password: TestPass123")
        print(f"   ID: {test_user.id}")
        print(f"   Subscription: {test_user.subscription_tier}")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error creating test user: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    create_test_user()
