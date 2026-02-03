"""Audit log API routes."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.models.audit import AuditLog
from app.schemas.audit import AuditLogResponse

router = APIRouter(prefix="/api/audit", tags=["Audit"])


@router.get("/logs", response_model=List[AuditLogResponse])
def get_audit_logs(
    resource_type: Optional[str] = Query(None),
    resource_id: Optional[int] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get audit logs with optional filtering."""
    query = db.query(AuditLog)
    
    if resource_type:
        query = query.filter(AuditLog.resource_type == resource_type)
    
    if resource_id:
        query = query.filter(AuditLog.resource_id == resource_id)
    
    query = query.order_by(AuditLog.created_at.desc())
    
    return query.offset(skip).limit(limit).all()


@router.get("/loans/{loan_id}", response_model=List[AuditLogResponse])
def get_loan_audit_trail(
    loan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get audit trail for a specific loan."""
    logs = db.query(AuditLog).filter(
        AuditLog.resource_type == "loan",
        AuditLog.resource_id == loan_id
    ).order_by(AuditLog.created_at.asc()).all()
    
    return logs
