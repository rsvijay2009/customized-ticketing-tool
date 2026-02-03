from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class EscalationMatrix(Base):
    """Escalation matrix configuration for SLA-based escalations."""
    
    __tablename__ = "escalation_matrices"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    level = Column(Integer, nullable=False)
    
    # SLA configuration
    sla_hours = Column(Integer, nullable=False)
    escalation_level = Column(Integer, nullable=False)  # Which level to escalate to
    
    # Notification
    notify_users = Column(Text)  # JSON array of user IDs to notify
    notify_roles = Column(Text)  # JSON array of role IDs to notify
    
    # Configuration
    is_active = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    product = relationship("Product", back_populates="escalation_matrices")
    
    def __repr__(self):
        return f"<EscalationMatrix product_id={self.product_id} level={self.level}>"


class EscalationEvent(Base):
    """Triggered escalation events."""
    
    __tablename__ = "escalation_events"
    
    id = Column(Integer, primary_key=True, index=True)
    loan_id = Column(Integer, ForeignKey("loan_applications.id"), nullable=False)
    escalation_matrix_id = Column(Integer, ForeignKey("escalation_matrices.id"))
    
    # Escalation details
    from_level = Column(Integer, nullable=False)
    to_level = Column(Integer, nullable=False)
    reason = Column(Text)
    status = Column(String(20), default="active", nullable=False)  # 'active', 'resolved', 'cancelled'
    
    # Resolution
    resolved_by = Column(Integer, ForeignKey("users.id"))
    resolved_at = Column(DateTime(timezone=True))
    resolution_notes = Column(Text)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    loan = relationship("LoanApplication", back_populates="escalation_events")
    
    def __repr__(self):
        return f"<EscalationEvent loan_id={self.loan_id} status={self.status}>"
