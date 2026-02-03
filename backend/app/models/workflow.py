from sqlalchemy import Column, Integer, String, ForeignKey, Text, Numeric, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class ApprovalWorkflow(Base):
    """Approval workflow template for products."""
    
    __tablename__ = "approval_workflows"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    description = Column(Text)
    is_active = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    product = relationship("Product", back_populates="workflows")
    levels = relationship("WorkflowLevel", back_populates="workflow", cascade="all, delete-orphan", order_by="WorkflowLevel.level")
    rules = relationship("WorkflowRule", back_populates="workflow", cascade="all, delete-orphan")
    loans = relationship("LoanApplication", back_populates="workflow")
    
    def __repr__(self):
        return f"<ApprovalWorkflow {self.name}>"


class WorkflowLevel(Base):
    """Hierarchical approval levels in a workflow."""
    
    __tablename__ = "workflow_levels"
    
    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("approval_workflows.id"), nullable=False)
    level = Column(Integer, nullable=False)  # 1, 2, 3, etc.
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    
    # Level configuration
    name = Column(String(100), nullable=False)
    description = Column(Text)
    is_mandatory = Column(Integer, default=1, nullable=False)  # Must be completed
    can_approve = Column(Integer, default=1, nullable=False)
    can_recommend = Column(Integer, default=1, nullable=False)
    can_reject = Column(Integer, default=1, nullable=False)
    
    # SLA in hours
    sla_hours = Column(Integer, default=24)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    workflow = relationship("ApprovalWorkflow", back_populates="levels")
    role = relationship("Role", back_populates="workflow_levels")
    
    def __repr__(self):
        return f"<WorkflowLevel workflow_id={self.workflow_id} level={self.level}>"


class WorkflowRule(Base):
    """Conditional routing rules for workflows."""
    
    __tablename__ = "workflow_rules"
    
    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("approval_workflows.id"), nullable=False)
    
    # Rule configuration
    name = Column(String(100), nullable=False)
    description = Column(Text)
    condition_type = Column(String(50), nullable=False)  # 'amount', 'risk_score', 'product_type'
    condition_operator = Column(String(20), nullable=False)  # 'gt', 'lt', 'eq', 'gte', 'lte', 'between'
    condition_value = Column(String(100), nullable=False)
    
    # Action
    action_type = Column(String(50), nullable=False)  # 'skip_level', 'add_level', 'change_sla'
    action_value = Column(String(100), nullable=False)
    
    # Priority
    priority = Column(Integer, default=0)
    is_active = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    workflow = relationship("ApprovalWorkflow", back_populates="rules")
    
    def __repr__(self):
        return f"<WorkflowRule {self.name}>"
