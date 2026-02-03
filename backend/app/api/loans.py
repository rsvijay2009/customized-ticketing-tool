"""Loan application API routes."""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.models.loan import Product
from app.schemas.loan import (
    LoanApplicationCreate, LoanApplicationResponse,
    LoanApplicationListResponse, ApprovalActionCreate,
    ProductResponse
)
from app.services.loan_service import LoanService

router = APIRouter(prefix="/api/loans", tags=["Loans"])


@router.get("/products", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    """Get all active loan products."""
    products = db.query(Product).filter(Product.is_active == 1).all()
    return products


@router.post("", response_model=LoanApplicationResponse, status_code=status.HTTP_201_CREATED)
def create_loan_application(
    loan_data: LoanApplicationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new loan application."""
    return LoanService.create_loan_application(db, loan_data, current_user)


@router.get("", response_model=List[LoanApplicationListResponse])
def get_loan_applications(
    status: Optional[str] = Query(None, description="Filter by status"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get loan applications visible to current user."""
    return LoanService.get_user_loans(db, current_user, status, skip, limit)


@router.get("/{loan_id}", response_model=LoanApplicationResponse)
def get_loan_application(
    loan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get loan application details."""
    from app.models.loan import LoanApplication
    
    loan = db.query(LoanApplication).filter(LoanApplication.id == loan_id).first()
    
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan application not found"
        )
    
    # TODO: Add permission check based on organizational hierarchy
    
    return loan


@router.post("/{loan_id}/submit", response_model=LoanApplicationResponse)
def submit_loan_application(
    loan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit loan application for approval."""
    return LoanService.submit_loan_application(db, loan_id, current_user)


@router.post("/{loan_id}/approve", response_model=LoanApplicationResponse)
def approve_loan(
    loan_id: int,
    action_data: ApprovalActionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Process approval action (approve/recommend/reject)."""
    return LoanService.process_approval_action(db, loan_id, action_data, current_user)
