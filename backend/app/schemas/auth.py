from pydantic import BaseModel


class Token(BaseModel):
    """JWT token response."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Token payload data."""
    user_id: int
    username: str


class LoginRequest(BaseModel):
    """Login request schema."""
    username: str
    password: str
