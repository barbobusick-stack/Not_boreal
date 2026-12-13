"""Recreate database with new schema."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import create_app
from app.extensions import db

def recreate_db():
    app = create_app()
    
    with app.app_context():
        print("Dropping all tables...")
        db.drop_all()
        print("Creating new tables...")
        db.create_all()
        print("OK Tables recreated successfully!")
        
        # Verify new columns exist
        from app.models import User, Place
        user_cols = [c.name for c in User.__table__.columns]
        place_cols = [c.name for c in Place.__table__.columns]
        
        print(f"\nUser columns: {user_cols}")
        print(f"Place columns: {place_cols}")
        
        if 'is_admin' in user_cols:
            print("OK User.is_admin column exists")
        else:
            print("❌ User.is_admin column MISSING")
            
        if 'status' in place_cols:
            print("OK Place.status column exists")
        else:
            print("❌ Place.status column MISSING")

if __name__ == '__main__':
    recreate_db()
