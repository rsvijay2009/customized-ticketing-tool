from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class AuditLog(Base):
    """Comprehensive audit log for all system activities."""
    
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    # Action details
    action = Column(String(50), nullable=False, index=True)  # 'create', 'update', 'delete', 'approve', 'reject', etc.
    resource_type = Column(String(50), nullable=False, index=True)  # 'loan', 'user', 'workflow', etc.
    resource_id = Column(Integer, index=True)
    
    # Change details
    old_value = Column(Text)  # JSON of old values
    new_value = Column(Text)  # JSON of new values
    description = Column(Text)
    
    # Request metadata
    ip_address = Column(String(45))
    user_agent = Column(String(255))
    
    # Timestamp
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    
    # Relationships
    user = relationship("User", back_populates="audit_logs")
    
    def __repr__(self):
        return f"<AuditLog {self.action} {self.resource_type}:{self.resource_id}>"
