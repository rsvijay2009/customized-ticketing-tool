from sqlalchemy import Column, Integer, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class UserDelegation(Base):
    """User delegation model for leave and absence management."""
    
    __tablename__ = "user_delegations"
    
    id = Column(Integer, primary_key=True, index=True)
    from_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    to_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Delegation period
    start_date = Column(DateTime(timezone=True), nullable=False)
    end_date = Column(DateTime(timezone=True), nullable=False)
    
    # Delegation details
    reason = Column(Text)
    is_active = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    from_user = relationship("User", back_populates="delegations_from", foreign_keys=[from_user_id])
    to_user = relationship("User", back_populates="delegations_to", foreign_keys=[to_user_id])
    
    def __repr__(self):
        return f"<UserDelegation from={self.from_user_id} to={self.to_user_id}>"
