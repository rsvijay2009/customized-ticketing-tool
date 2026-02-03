from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class WorkflowLevelResponse(BaseModel):
    """Workflow level response schema."""
    id: int
    level: int
    name: str
    role_id: int
    is_mandatory: bool
    can_approve: bool
    can_recommend: bool
    can_reject: bool
    sla_hours: int
    
    class Config:
        from_attributes = True


class WorkflowResponse(BaseModel):
    """Workflow response schema."""
    id: int
    name: str
    product_id: int
    description: Optional[str] = None
    is_active: bool
    levels: List[WorkflowLevelResponse] = []
    
    class Config:
        from_attributes = True
