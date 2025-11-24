"""
Database Reset Script
Drops all tables and recreates them
WARNING: This will delete all data!
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.database import engine, Base
from app.models.user import User
from app.models.cv_session import CVSession


def reset_db():
    """Drop all tables and recreate them"""
    print("⚠️  WARNING: This will delete all existing data!")
    print("Dropping all tables...")
    Base.metadata.drop_all(bind=engine)
    print("✅ All tables dropped!")
    
    print("\nCreating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")


if __name__ == "__main__":
    reset_db()
