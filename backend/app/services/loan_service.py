"""Loan service for loan application management and approval workflows."""
from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from fastapi import HTTPException, status
from app.models.loan import LoanApplication, ApprovalAction, LoanStatus, ApprovalStatus, Product
from app.models.user import User, UserRole
from app.models.workflow import ApprovalWorkflow, WorkflowLevel
from app.models.delegation import UserDelegation
from app.models.audit import AuditLog
from app.schemas.loan import LoanApplicationCreate, ApprovalActionCreate
import random
import string


class LoanService:
    """Loan application service."""
    
    @staticmethod
    def generate_application_number() -> str:
        """Generate unique loan application number."""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_suffix = ''.join(random.choices(string.digits, k=4))
        return f"LA{timestamp}{random_suffix}"
    
    @staticmethod
    def create_loan_application(
        db: Session,
        loan_data: LoanApplicationCreate,
        current_user: User
    ) -> LoanApplication:
        """Create a new loan application."""
        # Get product and workflow
        product = db.query(Product).filter(Product.id == loan_data.product_id).first()
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )
        
        workflow = db.query(ApprovalWorkflow).filter(
            ApprovalWorkflow.product_id == product.id,
            ApprovalWorkflow.is_active == 1
        ).first()
        
        if not workflow:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No active workflow found for this product"
            )
        
        # Create loan application
        loan = LoanApplication(
            application_number=LoanService.generate_application_number(),
            product_id=loan_data.product_id,
            applicant_name=loan_data.applicant_name,
            applicant_email=loan_data.applicant_email,
            applicant_phone=loan_data.applicant_phone,
            applicant_pan=loan_data.applicant_pan,
            applicant_address=loan_data.applicant_address,
            requested_amount=loan_data.requested_amount,
            tenure_months=loan_data.tenure_months,
            purpose=loan_data.purpose,
            status=LoanStatus.DRAFT,
            current_level=0,
            workflow_id=workflow.id,
            created_by=current_user.id,
            organizational_unit_id=current_user.organizational_unit_id
        )
        
        db.add(loan)
        db.commit()
        db.refresh(loan)
        
        # Create audit log
        LoanService._create_audit_log(
            db, current_user.id, "create", "loan", loan.id,
            f"Created loan application {loan.application_number}"
        )
        
        return loan
    
    @staticmethod
    def submit_loan_application(
        db: Session,
        loan_id: int,
        current_user: User
    ) -> LoanApplication:
        """Submit loan application for approval."""
        loan = db.query(LoanApplication).filter(LoanApplication.id == loan_id).first()
        
        if not loan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Loan application not found"
            )
        
        if loan.created_by != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only submit your own loan applications"
            )
        
        if loan.status != LoanStatus.DRAFT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only draft applications can be submitted"
            )
        
        # Get first workflow level
        first_level = db.query(WorkflowLevel).filter(
            WorkflowLevel.workflow_id == loan.workflow_id,
            WorkflowLevel.level == 1
        ).first()
        
        if not first_level:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Workflow configuration error: No first level found"
            )
        
        # Find approver for first level
        approver = LoanService._find_approver_for_level(db, loan, first_level)
        
        # Update loan status
        loan.status = LoanStatus.PENDING_APPROVAL
        loan.current_level = 1
        loan.assigned_to = approver.id if approver else None
        loan.submitted_at = datetime.utcnow()
        
        db.commit()
        db.refresh(loan)
        
        # Create audit log
        LoanService._create_audit_log(
            db, current_user.id, "submit", "loan", loan.id,
            f"Submitted loan application {loan.application_number} for approval"
        )
        
        return loan
    
    @staticmethod
    def process_approval_action(
        db: Session,
        loan_id: int,
        action_data: ApprovalActionCreate,
        current_user: User
    ) -> LoanApplication:
        """Process approval action (approve/recommend/reject)."""
        loan = db.query(LoanApplication).filter(LoanApplication.id == loan_id).first()
        
        if not loan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Loan application not found"
            )
        
        if loan.status not in [LoanStatus.PENDING_APPROVAL, LoanStatus.SUBMITTED]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Loan is not pending approval"
            )
        
        # Get current workflow level
        current_level = db.query(WorkflowLevel).filter(
            WorkflowLevel.workflow_id == loan.workflow_id,
            WorkflowLevel.level == loan.current_level
        ).first()
        
        if not current_level:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Workflow configuration error"
            )
        
        # Check if user has permission for this level
        user_role = LoanService._get_user_primary_role(db, current_user.id)
        
        # Check for delegation
        is_delegated = False
        delegated_from_user_id = None
        
        if user_role.role_id != current_level.role_id:
            # Check if user is delegated
            delegation = LoanService._check_active_delegation(db, current_level.role_id, current_user.id)
            if delegation:
                is_delegated = True
                delegated_from_user_id = delegation.from_user_id
            else:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="You don't have permission to approve at this level"
                )
        
        # Create approval action
        approval_action = ApprovalAction(
            loan_id=loan.id,
            user_id=current_user.id,
            role_id=user_role.role_id,
            workflow_level_id=current_level.id,
            action=action_data.action,
            level=loan.current_level,
            comments=action_data.comments,
            is_delegated=1 if is_delegated else 0,
            delegated_from_user_id=delegated_from_user_id
        )
        
        db.add(approval_action)
        
        # Update loan based on action
        if action_data.action == ApprovalStatus.REJECTED:
            loan.status = LoanStatus.REJECTED
            loan.rejected_at = datetime.utcnow()
            loan.assigned_to = None
        elif action_data.action in [ApprovalStatus.APPROVED, ApprovalStatus.RECOMMENDED]:
            # Move to next level
            next_level = db.query(WorkflowLevel).filter(
                WorkflowLevel.workflow_id == loan.workflow_id,
                WorkflowLevel.level == loan.current_level + 1
            ).first()
            
            if next_level:
                # Move to next level
                loan.current_level += 1
                approver = LoanService._find_approver_for_level(db, loan, next_level)
                loan.assigned_to = approver.id if approver else None
            else:
                # Final approval
                loan.status = LoanStatus.APPROVED
                loan.approved_at = datetime.utcnow()
                loan.assigned_to = None
        
        db.commit()
        db.refresh(loan)
        
        # Create audit log
        LoanService._create_audit_log(
            db, current_user.id, action_data.action, "loan", loan.id,
            f"{action_data.action.upper()} loan application {loan.application_number} at level {approval_action.level}"
        )
        
        return loan
    
    @staticmethod
    def get_user_loans(
        db: Session,
        current_user: User,
        status: Optional[str] = None,
        skip: int = 0,
        limit: int = 20
    ) -> List[LoanApplication]:
        """Get loans visible to the current user based on their role and organizational hierarchy."""
        # Get user's primary role
        user_role = LoanService._get_user_primary_role(db, current_user.id)
        
        # Build query based on role level
        query = db.query(LoanApplication)
        
        # Filter by organizational hierarchy
        # Branch level users see only their branch loans
        if user_role.role.level == 1:
            query = query.filter(LoanApplication.organizational_unit_id == current_user.organizational_unit_id)
        # Higher level users see loans from their hierarchy
        elif user_role.role.level >= 2:
            # Get all child organizational units
            org_unit_ids = LoanService._get_child_org_units(db, current_user.organizational_unit_id)
            query = query.filter(LoanApplication.organizational_unit_id.in_(org_unit_ids))
        
        # Filter by status if provided
        if status:
            query = query.filter(LoanApplication.status == status)
        
        # Order by created_at descending
        query = query.order_by(LoanApplication.created_at.desc())
        
        return query.offset(skip).limit(limit).all()
    
    @staticmethod
    def _get_user_primary_role(db: Session, user_id: int) -> UserRole:
        """Get user's primary role."""
        user_role = db.query(UserRole).filter(
            UserRole.user_id == user_id,
            UserRole.is_primary == True
        ).first()
        
        if not user_role:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="User has no primary role assigned"
            )
        
        return user_role
    
    @staticmethod
    def _find_approver_for_level(db: Session, loan: LoanApplication, level: WorkflowLevel) -> Optional[User]:
        """Find appropriate approver for a workflow level."""
        # Find users with the required role in the same organizational hierarchy
        approver = db.query(User).join(UserRole).filter(
            UserRole.role_id == level.role_id,
            UserRole.is_primary == True,
            User.organizational_unit_id == loan.organizational_unit_id,
            User.is_active == True,
            User.is_on_leave == False
        ).first()
        
        # If no approver found or on leave, check for delegation
        if not approver or approver.is_on_leave:
            delegation = db.query(UserDelegation).filter(
                UserDelegation.from_user_id == approver.id if approver else None,
                UserDelegation.is_active == 1,
                UserDelegation.start_date <= datetime.utcnow(),
                UserDelegation.end_date >= datetime.utcnow()
            ).first()
            
            if delegation:
                approver = db.query(User).filter(User.id == delegation.to_user_id).first()
        
        return approver
    
    @staticmethod
    def _check_active_delegation(db: Session, from_role_id: int, to_user_id: int) -> Optional[UserDelegation]:
        """Check if there's an active delegation for the current user."""
        # Find users with from_role_id who have delegated to to_user_id
        delegation = db.query(UserDelegation).join(
            User, UserDelegation.from_user_id == User.id
        ).join(
            UserRole, and_(
                UserRole.user_id == User.id,
                UserRole.role_id == from_role_id,
                UserRole.is_primary == True
            )
        ).filter(
            UserDelegation.to_user_id == to_user_id,
            UserDelegation.is_active == 1,
            UserDelegation.start_date <= datetime.utcnow(),
            UserDelegation.end_date >= datetime.utcnow()
        ).first()
        
        return delegation
    
    @staticmethod
    def _get_child_org_units(db: Session, org_unit_id: int) -> List[int]:
        """Get all child organizational unit IDs recursively."""
        from app.models.organization import OrganizationalUnit
        
        org_ids = [org_unit_id]
        
        def get_children(parent_id):
            children = db.query(OrganizationalUnit).filter(
                OrganizationalUnit.parent_id == parent_id
            ).all()
            
            for child in children:
                org_ids.append(child.id)
                get_children(child.id)
        
        get_children(org_unit_id)
        return org_ids
    
    @staticmethod
    def _create_audit_log(
        db: Session,
        user_id: int,
        action: str,
        resource_type: str,
        resource_id: int,
        description: str
    ):
        """Create audit log entry."""
        audit_log = AuditLog(
            user_id=user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            description=description
        )
        db.add(audit_log)
        db.commit()
