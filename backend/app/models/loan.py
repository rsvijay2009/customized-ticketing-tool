from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum


class LoanStatus(str, enum.Enum):
    """Loan application status enum."""
    DRAFT = "draft"
    SUBMITTED = "submitted"
    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    REJECTED = "rejected"
    DISBURSED = "disbursed"
    CLOSED = "closed"


class ApprovalStatus(str, enum.Enum):
    """Approval action status enum."""
    PENDING = "pending"
    APPROVED = "approved"
    RECOMMENDED = "recommended"
    REJECTED = "rejected"
    DELEGATED = "delegated"


class Product(Base):
    """Loan product model."""
    
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False, index=True)
    description = Column(Text)
    min_amount = Column(Numeric(15, 2), nullable=False)
    max_amount = Column(Numeric(15, 2), nullable=False)
    interest_rate_min = Column(Numeric(5, 2))
    interest_rate_max = Column(Numeric(5, 2))
    tenure_min_months = Column(Integer)
    tenure_max_months = Column(Integer)
    is_active = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    loans = relationship("LoanApplication", back_populates="product")
    workflows = relationship("ApprovalWorkflow", back_populates="product")
    escalation_matrices = relationship("EscalationMatrix", back_populates="product")
    
    def __repr__(self):
        return f"<Product {self.code}>"


class LoanApplication(Base):
    """Loan application model."""
    
    __tablename__ = "loan_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    application_number = Column(String(50), unique=True, nullable=False, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    
    # Applicant details
    applicant_name = Column(String(100), nullable=False)
    applicant_email = Column(String(100))
    applicant_phone = Column(String(20))
    applicant_pan = Column(String(10))
    applicant_address = Column(Text)
    
    # Loan details
    requested_amount = Column(Numeric(15, 2), nullable=False)
    approved_amount = Column(Numeric(15, 2))
    interest_rate = Column(Numeric(5, 2))
    tenure_months = Column(Integer)
    purpose = Column(Text)
    
    # Status and workflow
    status = Column(SQLEnum(LoanStatus), default=LoanStatus.DRAFT, nullable=False, index=True)
    current_level = Column(Integer, default=0)  # Current approval level
    workflow_id = Column(Integer, ForeignKey("approval_workflows.id"))
    
    # Assignment
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"))
    organizational_unit_id = Column(Integer, ForeignKey("organizational_units.id"), nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    submitted_at = Column(DateTime(timezone=True))
    approved_at = Column(DateTime(timezone=True))
    rejected_at = Column(DateTime(timezone=True))
    
    # Relationships
    product = relationship("Product", back_populates="loans")
    workflow = relationship("ApprovalWorkflow", back_populates="loans")
    created_by_user = relationship("User", back_populates="created_loans", foreign_keys=[created_by])
    assigned_to_user = relationship("User", back_populates="assigned_loans", foreign_keys=[assigned_to])
    organizational_unit = relationship("OrganizationalUnit", back_populates="loans")
    documents = relationship("LoanDocument", back_populates="loan", cascade="all, delete-orphan")
    risk_assessment = relationship("LoanRiskAssessment", back_populates="loan", uselist=False, cascade="all, delete-orphan")
    approval_actions = relationship("ApprovalAction", back_populates="loan", cascade="all, delete-orphan")
    escalation_events = relationship("EscalationEvent", back_populates="loan", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<LoanApplication {self.application_number}>"


class LoanDocument(Base):
    """Loan supporting documents model."""
    
    __tablename__ = "loan_documents"
    
    id = Column(Integer, primary_key=True, index=True)
    loan_id = Column(Integer, ForeignKey("loan_applications.id"), nullable=False)
    document_type = Column(String(50), nullable=False)  # 'identity', 'income', 'address', 'bank_statement', etc.
    document_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer)
    mime_type = Column(String(100))
    uploaded_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # Relationships
    loan = relationship("LoanApplication", back_populates="documents")
    
    def __repr__(self):
        return f"<LoanDocument {self.document_name}>"


class LoanRiskAssessment(Base):
    """Loan risk assessment model."""
    
    __tablename__ = "loan_risk_assessments"
    
    id = Column(Integer, primary_key=True, index=True)
    loan_id = Column(Integer, ForeignKey("loan_applications.id"), nullable=False, unique=True)
    
    # Risk scores
    credit_score = Column(Integer)
    risk_score = Column(Numeric(5, 2))  # 0-100
    risk_category = Column(String(20))  # 'low', 'medium', 'high', 'very_high'
    
    # Assessment details
    debt_to_income_ratio = Column(Numeric(5, 2))
    loan_to_value_ratio = Column(Numeric(5, 2))
    employment_stability_score = Column(Integer)
    
    # Recommendations
    recommended_amount = Column(Numeric(15, 2))
    recommended_interest_rate = Column(Numeric(5, 2))
    recommended_tenure = Column(Integer)
    assessment_notes = Column(Text)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    loan = relationship("LoanApplication", back_populates="risk_assessment")
    
    def __repr__(self):
        return f"<LoanRiskAssessment loan_id={self.loan_id} risk_category={self.risk_category}>"


class ApprovalAction(Base):
    """Approval action history model."""
    
    __tablename__ = "approval_actions"
    
    id = Column(Integer, primary_key=True, index=True)
    loan_id = Column(Integer, ForeignKey("loan_applications.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    workflow_level_id = Column(Integer, ForeignKey("workflow_levels.id"))
    
    # Action details
    action = Column(SQLEnum(ApprovalStatus), nullable=False)
    level = Column(Integer, nullable=False)
    comments = Column(Text)
    
    # Delegation info
    is_delegated = Column(Integer, default=0, nullable=False)
    delegated_from_user_id = Column(Integer, ForeignKey("users.id"))
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # Relationships
    loan = relationship("LoanApplication", back_populates="approval_actions")
    user = relationship("User", back_populates="approval_actions", foreign_keys=[user_id])
    role = relationship("Role")
    workflow_level = relationship("WorkflowLevel")
    
    def __repr__(self):
        return f"<ApprovalAction loan_id={self.loan_id} action={self.action}>"
