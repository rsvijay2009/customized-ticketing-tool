"""Authentication service for user login and token management."""
from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.utils.security import verify_password, create_access_token
from app.schemas.auth import Token


class AuthService:
    """Authentication service."""
    
    @staticmethod
    def authenticate_user(db: Session, username: str, password: str) -> Optional[User]:
        """Authenticate user with username and password."""
        print(f"DEBUG: Attempting to authenticate user: {username}")
        user = db.query(User).filter(User.username == username).first()
        
        if not user:
            print(f"DEBUG: User not found: {username}")
            return None
        
        if not user.is_active:
            print(f"DEBUG: User is inactive: {username}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive"
            )
        
        if not verify_password(password, user.hashed_password):
            print(f"DEBUG: Password verification failed for user: {username}")
            return None
        
        print(f"DEBUG: User authenticated successfully: {username}")
        return user
    
    @staticmethod
    def create_user_token(user: User, db: Session) -> Token:
        """Create access token for user."""
        access_token = create_access_token(
            data={"sub": str(user.id), "username": user.username}
        )
        
        # Update last login
        user.last_login = datetime.utcnow()
        db.commit()
        
        return Token(access_token=access_token, token_type="bearer")
    
    @staticmethod
    def get_current_user(db: Session, user_id: int) -> User:
        """Get current user by ID."""
        user = db.query(User).filter(User.id == user_id).first()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive"
            )
        
        return user
