"""
Seed data for the loan approval system.
Optimized for performance and idempotency.
"""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import SessionLocal, init_db
from app.models import (
    User, Role, Permission, RolePermission, UserRole,
    OrganizationalUnit, Product, ApprovalWorkflow, WorkflowLevel,
    EscalationMatrix, UserDelegation
)
from app.utils.security import get_password_hash


def create_permissions(db: Session):
    """Create system permissions."""
    permissions_data = [
        {"name": "View Loans", "code": "view_loan", "resource": "loan", "action": "view"},
        {"name": "Create Loan", "code": "create_loan", "resource": "loan", "action": "create"},
        {"name": "Update Loan", "code": "update_loan", "resource": "loan", "action": "update"},
        {"name": "Delete Loan", "code": "delete_loan", "resource": "loan", "action": "delete"},
        {"name": "Approve Loan", "code": "approve_loan", "resource": "loan", "action": "approve"},
        {"name": "Recommend Loan", "code": "recommend_loan", "resource": "loan", "action": "recommend"},
        {"name": "Reject Loan", "code": "reject_loan", "resource": "loan", "action": "reject"},
        {"name": "View Users", "code": "view_user", "resource": "user", "action": "view"},
        {"name": "Create User", "code": "create_user", "resource": "user", "action": "create"},
        {"name": "Update User", "code": "update_user", "resource": "user", "action": "update"},
        {"name": "Delete User", "code": "delete_user", "resource": "user", "action": "delete"},
        {"name": "View Roles", "code": "view_role", "resource": "role", "action": "view"},
        {"name": "Manage Roles", "code": "manage_role", "resource": "role", "action": "manage"},
        {"name": "View Workflows", "code": "view_workflow", "resource": "workflow", "action": "view"},
        {"name": "Configure Workflows", "code": "configure_workflow", "resource": "workflow", "action": "configure"},
        {"name": "View Delegations", "code": "view_delegation", "resource": "delegation", "action": "view"},
        {"name": "Create Delegation", "code": "create_delegation", "resource": "delegation", "action": "create"},
        {"name": "View Audit Logs", "code": "view_audit", "resource": "audit", "action": "view"},
        {"name": "Export Audit Logs", "code": "export_audit", "resource": "audit", "action": "export"},
    ]
    
    existing_perms = {p.code for p in db.query(Permission.code).all()}
    perms_to_add = [Permission(**p) for p in permissions_data if p["code"] not in existing_perms]
    
    if perms_to_add:
        db.add_all(perms_to_add)
        db.commit()
    
    return {p.code: p for p in db.query(Permission).all()}


def create_roles(db: Session):
    """Create hierarchical roles."""
    roles_data = [
        {"name": "Branch Commercial Manager", "code": "BCOM", "level": 1, "priority": 2, "description": "Branch level commercial manager"},
        {"name": "Branch Sales Manager", "code": "BSM", "level": 1, "priority": 1, "description": "Branch level sales manager"},
        {"name": "Area Commercial Manager", "code": "ACOM", "level": 2, "priority": 2, "description": "Area level commercial manager"},
        {"name": "Area Sales Manager", "code": "ASM", "level": 2, "priority": 1, "description": "Area level sales manager"},
        {"name": "Regional Commercial Manager", "code": "RCOM", "level": 3, "priority": 2, "description": "Regional commercial manager"},
        {"name": "Regional Sales Manager", "code": "RSM", "level": 3, "priority": 1, "description": "Regional sales manager"},
        {"name": "Zonal Commercial Manager", "code": "ZCOM", "level": 4, "priority": 2, "description": "Zonal commercial manager"},
        {"name": "Zonal Sales Manager", "code": "ZSM", "level": 4, "priority": 1, "description": "Zonal sales manager"},
        {"name": "National Business Manager", "code": "NBM", "level": 5, "priority": 1, "description": "National business manager"},
        {"name": "Chief Business Officer", "code": "CBO", "level": 6, "priority": 1, "description": "Chief business officer"},
    ]
    
    existing_roles = {r.code for r in db.query(Role.code).all()}
    roles_to_add = [Role(**r) for r in roles_data if r["code"] not in existing_roles]
    
    if roles_to_add:
        db.add_all(roles_to_add)
        db.commit()
    
    return {r.code: r for r in db.query(Role).all()}


def assign_role_permissions(db: Session, roles_map, perms_map):
    """Assign permissions to roles based on hierarchy."""
    role_permissions_map = {
        "BCOM": ["view_loan", "create_loan", "update_loan", "approve_loan", "recommend_loan", "reject_loan", "view_delegation", "create_delegation"],
        "BSM": ["view_loan", "create_loan", "update_loan", "approve_loan", "recommend_loan", "reject_loan", "view_delegation", "create_delegation"],
        "ACOM": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "view_delegation", "create_delegation", "view_audit"],
        "ASM": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "view_delegation", "create_delegation", "view_audit"],
        "RCOM": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "view_workflow", "view_delegation", "create_delegation", "view_audit"],
        "RSM": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "view_workflow", "view_delegation", "create_delegation", "view_audit"],
        "ZCOM": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "view_workflow", "view_delegation", "create_delegation", "view_audit", "export_audit"],
        "ZSM": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "view_workflow", "view_delegation", "create_delegation", "view_audit", "export_audit"],
        "NBM": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "create_user", "update_user", "view_workflow", "configure_workflow", "view_delegation", "create_delegation", "view_audit", "export_audit"],
        "CBO": ["view_loan", "approve_loan", "recommend_loan", "reject_loan", "view_user", "create_user", "update_user", "delete_user", "view_role", "manage_role", "view_workflow", "configure_workflow", "view_delegation", "create_delegation", "view_audit", "export_audit"],
    }
    
    existing_rp = {(rp.role_id, rp.permission_id) for rp in db.query(RolePermission).all()}
    rp_to_add = []
    
    for role_code, perm_codes in role_permissions_map.items():
        role = roles_map.get(role_code)
        if not role: continue
        for p_code in perm_codes:
            perm = perms_map.get(p_code)
            if perm and (role.id, perm.id) not in existing_rp:
                rp_to_add.append(RolePermission(role_id=role.id, permission_id=perm.id))
    
    if rp_to_add:
        db.add_all(rp_to_add)
        db.commit()


def create_organizational_units(db: Session):
    """Create organizational hierarchy."""
    existing_units = {u.code: u for u in db.query(OrganizationalUnit).all()}
    
    def get_or_create(name, code, utype, parent_id=None):
        if code in existing_units:
            return existing_units[code]
        unit = OrganizationalUnit(name=name, code=code, type=utype, parent_id=parent_id)
        db.add(unit)
        db.commit()
        db.refresh(unit)
        existing_units[code] = unit
        return unit

    national = get_or_create("National Office", "NAT001", "national")
    zone1 = get_or_create("Zone 1", "ZONE001", "zone", national.id)
    zone2 = get_or_create("Zone 2", "ZONE002", "zone", national.id)
    west_reg = get_or_create("West Region", "REG001", "region", zone1.id)
    north_reg = get_or_create("North Region", "REG002", "region", zone1.id)
    south_reg = get_or_create("South Region", "REG003", "region", zone2.id)
    west_area = get_or_create("West Area", "AREA001", "area", west_reg.id)
    mumbai_br = get_or_create("Mumbai Branch", "BR001", "branch", west_area.id)
    
    return existing_units


def create_users(db: Session, roles_map, org_units_map):
    """Create sample users."""
    print("Checking for existing users...")
    passwd = get_password_hash("Password123")
    
    users_data = [
        {"username": "bcom_mumbai", "email": "bcom.mumbai@loanapp.com", "full_name": "Rajesh Kumar", "employee_id": "EMP001", "role": "BCOM", "org_code": "BR001"},
        {"username": "bsm_mumbai", "email": "bsm.mumbai@loanapp.com", "full_name": "Priya Sharma", "employee_id": "EMP002", "role": "BSM", "org_code": "BR001"},
        {"username": "acom_west", "email": "acom.west@loanapp.com", "full_name": "Vikram Patel", "employee_id": "EMP007", "role": "ACOM", "org_code": "AREA001"},
        {"username": "cbo_head", "email": "cbo@loanapp.com", "full_name": "Ramesh Krishnan", "employee_id": "EMP018", "role": "CBO", "org_code": "NAT001"},
    ]
    
    for u_data in users_data:
        username = u_data["username"]
        role_code = u_data.pop("role")
        org_code = u_data.pop("org_code")
        
        role = roles_map.get(role_code)
        org = org_units_map.get(org_code)
        
        existing = db.query(User).filter(User.username == username).first()
        if not existing:
            print(f"Creating user: {username}")
            if role and org:
                user = User(**u_data, hashed_password=passwd, organizational_unit_id=org.id)
                db.add(user)
                db.commit()
                db.refresh(user)
                db.add(UserRole(user_id=user.id, role_id=role.id, is_primary=True))
                db.commit()
        else:
            print(f"Updating password for existing user: {username}")
            existing.hashed_password = passwd
            # Also ensure they have the role
            role_exists = db.query(UserRole).filter(UserRole.user_id == existing.id, UserRole.role_id == role.id).first()
            if not role_exists and role:
                db.add(UserRole(user_id=existing.id, role_id=role.id, is_primary=True))
            db.commit()


def create_products(db: Session):
    """Create products."""
    products_data = [
        {"name": "Personal Loan", "code": "PL", "min_amount": 50000, "max_amount": 1000000},
        {"name": "Home Loan", "code": "HL", "min_amount": 500000, "max_amount": 10000000},
        {"name": "Business Loan", "code": "BL", "min_amount": 100000, "max_amount": 50000000},
    ]
    existing = {p.code for p in db.query(Product.code).all()}
    to_add = [Product(**p) for p in products_data if p["code"] not in existing]
    if to_add:
        db.add_all(to_add)
        db.commit()
    return {p.code: p for p in db.query(Product).all()}


def seed_database():
    """Main function."""
    print("Initializing...")
    init_db()
    db = SessionLocal()
    try:
        print("Seeding permissions/roles...")
        perms = create_permissions(db)
        roles = create_roles(db)
        assign_role_permissions(db, roles, perms)
        
        print("Seeding organizational units...")
        units = create_organizational_units(db)
        
        print("Seeding users...")
        create_users(db, roles, units)
        
        print("Seeding products...")
        create_products(db)
        
        print("Seeding complete.")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
