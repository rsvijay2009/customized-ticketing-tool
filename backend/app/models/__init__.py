"""SQLAlchemy models for the loan approval system."""

from app.database import Base

# Import all models to ensure they're registered with Base
from app.models.user import User, Role, Permission, RolePermission, UserRole
from app.models.organization import OrganizationalUnit
from app.models.loan import (
    Product,
    LoanApplication,
    LoanDocument,
    LoanRiskAssessment,
    ApprovalAction
)
from app.models.workflow import (
    ApprovalWorkflow,
    WorkflowLevel,
    WorkflowRule
)
from app.models.delegation import UserDelegation
from app.models.escalation import EscalationMatrix, EscalationEvent
from app.models.audit import AuditLog

__all__ = [
    "Base",
    "User",
    "Role",
    "Permission",
    "RolePermission",
    "UserRole",
    "OrganizationalUnit",
    "Product",
    "LoanApplication",
    "LoanDocument",
    "LoanRiskAssessment",
    "ApprovalAction",
    "ApprovalWorkflow",
    "WorkflowLevel",
    "WorkflowRule",
    "UserDelegation",
    "EscalationMatrix",
    "EscalationEvent",
    "AuditLog",
]
