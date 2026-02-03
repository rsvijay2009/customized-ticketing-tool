from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class PermissionResponse(BaseModel):
    """Permission response schema."""
    id: int
    name: str
    code: str
    resource: str
    action: str
    
    class Config:
        from_attributes = True


class RoleResponse(BaseModel):
    """Role response schema."""
    id: int
    name: str
    code: str
    description: Optional[str] = None
    level: int
    priority: int
    is_active: bool
    
    class Config:
        from_attributes = True


class UserRoleResponse(BaseModel):
    """User role response schema."""
    id: int
    role: RoleResponse
    is_primary: bool
    effective_from: datetime
    effective_to: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class UserBase(BaseModel):
    """Base user schema."""
    username: str
    email: EmailStr
    full_name: str
    employee_id: str
    phone: Optional[str] = None


class UserCreate(UserBase):
    """User creation schema."""
    password: str
    organizational_unit_id: int
    role_id: int


class UserUpdate(BaseModel):
    """User update schema."""
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None
    is_on_leave: Optional[bool] = None


class UserResponse(UserBase):
    """User response schema."""
    id: int
    is_active: bool
    is_on_leave: bool
    organizational_unit_id: int
    created_at: datetime
    last_login: Optional[datetime] = None
    user_roles: List[UserRoleResponse] = []
    
    class Config:
        from_attributes = True
