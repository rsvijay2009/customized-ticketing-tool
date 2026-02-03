"""Workflow API routes."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.models.workflow import ApprovalWorkflow
from app.schemas.workflow import WorkflowResponse

router = APIRouter(prefix="/api/workflows", tags=["Workflows"])


@router.get("", response_model=List[WorkflowResponse])
def get_workflows(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all workflows."""
    workflows = db.query(ApprovalWorkflow).filter(ApprovalWorkflow.is_active == 1).all()
    return workflows


@router.get("/products/{product_id}", response_model=WorkflowResponse)
def get_product_workflow(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get workflow for a specific product."""
    workflow = db.query(ApprovalWorkflow).filter(
        ApprovalWorkflow.product_id == product_id,
        ApprovalWorkflow.is_active == 1
    ).first()
    
    if not workflow:
        from fastapi import HTTPException, status
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No workflow found for this product"
        )
    
    return workflow
