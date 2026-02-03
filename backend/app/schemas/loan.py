from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


class ProductResponse(BaseModel):
    """Product response schema."""
    id: int
    name: str
    code: str
    description: Optional[str] = None
    min_amount: Decimal
    max_amount: Decimal
    
    class Config:
        from_attributes = True


class LoanApplicationBase(BaseModel):
    """Base loan application schema."""
    product_id: int
    applicant_name: str
    applicant_email: Optional[str] = None
    applicant_phone: Optional[str] = None
    applicant_pan: Optional[str] = None
    applicant_address: Optional[str] = None
    requested_amount: Decimal
    tenure_months: Optional[int] = None
    purpose: Optional[str] = None


class LoanApplicationCreate(LoanApplicationBase):
    """Loan application creation schema."""
    pass


class LoanApplicationUpdate(BaseModel):
    """Loan application update schema."""
    applicant_name: Optional[str] = None
    applicant_email: Optional[str] = None
    applicant_phone: Optional[str] = None
    requested_amount: Optional[Decimal] = None
    tenure_months: Optional[int] = None
    purpose: Optional[str] = None


class ApprovalActionCreate(BaseModel):
    """Approval action creation schema."""
    action: str  # 'approved', 'recommended', 'rejected'
    comments: Optional[str] = None


class ApprovalActionResponse(BaseModel):
    """Approval action response schema."""
    id: int
    loan_id: int
    user_id: int
    action: str
    level: int
    comments: Optional[str] = None
    is_delegated: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class LoanApplicationResponse(LoanApplicationBase):
    """Loan application response schema."""
    id: int
    application_number: str
    status: str
    current_level: int
    created_by: int
    assigned_to: Optional[int] = None
    organizational_unit_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    submitted_at: Optional[datetime] = None
    approved_at: Optional[datetime] = None
    rejected_at: Optional[datetime] = None
    approval_actions: List[ApprovalActionResponse] = []
    
    class Config:
        from_attributes = True


class LoanApplicationListResponse(BaseModel):
    """Loan application list response schema."""
    id: int
    application_number: str
    product_id: int
    applicant_name: str
    requested_amount: Decimal
    status: str
    current_level: int
    created_at: datetime
    
    class Config:
        from_attributes = True
