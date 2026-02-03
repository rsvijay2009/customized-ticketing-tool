from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class OrganizationalUnit(Base):
    """Organizational hierarchy model (Branch -> Area -> Region -> Zone -> National)."""
    
    __tablename__ = "organizational_units"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False, index=True)
    type = Column(String(20), nullable=False)  # 'branch', 'area', 'region', 'zone', 'national'
    parent_id = Column(Integer, ForeignKey("organizational_units.id"))
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    parent = relationship("OrganizationalUnit", remote_side=[id], backref="children")
    users = relationship("User", back_populates="organizational_unit")
    loans = relationship("LoanApplication", back_populates="organizational_unit")
    
    def __repr__(self):
        return f"<OrganizationalUnit {self.code} ({self.type})>"
