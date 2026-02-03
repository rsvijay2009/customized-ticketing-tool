import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.user import User
from app.utils.security import verify_password, get_password_hash

# Diagnostic script to check users in the database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./loan_approval.db")
print(f"Checking database at: {DATABASE_URL}")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

try:
    users = db.query(User).all()
    print(f"Total users found: {len(users)}")
    
    for user in users:
        print(f"\nUser: {user.username}")
        print(f"Email: {user.email}")
        print(f"Hashed Password: {user.hashed_password[:20]}...")
        
        test_pass = "Password123"
        is_valid = verify_password(test_pass, user.hashed_password)
        print(f"Password '{test_pass}' is valid: {is_valid}")
        
    if not users:
        print("ALERT: No users found in database!")
        
except Exception as e:
    print(f"ERROR: {e}")
finally:
    db.close()
