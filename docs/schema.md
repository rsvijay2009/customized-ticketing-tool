# Database Schema Documentation

## Overview

The Loan Approval Management System uses a comprehensive relational database schema designed to support hierarchical approval workflows, delegation management, escalation rules, and complete audit trails.

## Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ USER_ROLES : has
    USERS ||--o{ LOAN_APPLICATIONS : creates
    USERS ||--o{ APPROVAL_ACTIONS : performs
    USERS ||--o{ USER_DELEGATIONS : delegates_from
    USERS ||--o{ USER_DELEGATIONS : delegates_to
    USERS ||--o{ AUDIT_LOGS : generates
    USERS }o--|| ORGANIZATIONAL_UNITS : belongs_to
    
    ROLES ||--o{ USER_ROLES : assigned_to
    ROLES ||--o{ ROLE_PERMISSIONS : has
    ROLES ||--o{ WORKFLOW_LEVELS : requires
    
    PERMISSIONS ||--o{ ROLE_PERMISSIONS : granted_in
    
    ORGANIZATIONAL_UNITS ||--o{ ORGANIZATIONAL_UNITS : parent_of
    ORGANIZATIONAL_UNITS ||--o{ LOAN_APPLICATIONS : contains
    
    PRODUCTS ||--o{ LOAN_APPLICATIONS : has
    PRODUCTS ||--o{ APPROVAL_WORKFLOWS : defines
    PRODUCTS ||--o{ ESCALATION_MATRICES : configures
    
    LOAN_APPLICATIONS ||--o{ LOAN_DOCUMENTS : has
    LOAN_APPLICATIONS ||--|| LOAN_RISK_ASSESSMENTS : assessed_by
    LOAN_APPLICATIONS ||--o{ APPROVAL_ACTIONS : receives
    LOAN_APPLICATIONS ||--o{ ESCALATION_EVENTS : triggers
    LOAN_APPLICATIONS }o--|| APPROVAL_WORKFLOWS : follows
    
    APPROVAL_WORKFLOWS ||--o{ WORKFLOW_LEVELS : contains
    APPROVAL_WORKFLOWS ||--o{ WORKFLOW_RULES : has
    
    WORKFLOW_LEVELS ||--o{ APPROVAL_ACTIONS : performed_at
    
    ESCALATION_MATRICES ||--o{ ESCALATION_EVENTS : defines
```

## Core Tables

### Users & Authentication

#### users
Stores user account information and authentication credentials.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique user identifier |
| username | VARCHAR(50) | UNIQUE, NOT NULL | Login username |
| email | VARCHAR(100) | UNIQUE, NOT NULL | User email address |
| hashed_password | VARCHAR(255) | NOT NULL | Bcrypt hashed password |
| full_name | VARCHAR(100) | NOT NULL | User's full name |
| employee_id | VARCHAR(50) | UNIQUE, NOT NULL | Employee identification number |
| phone | VARCHAR(20) | | Contact phone number |
| is_active | BOOLEAN | DEFAULT TRUE | Account active status |
| is_on_leave | BOOLEAN | DEFAULT FALSE | Leave status for delegation |
| organizational_unit_id | INTEGER | FOREIGN KEY | Reference to organizational unit |
| created_at | TIMESTAMP | DEFAULT NOW() | Account creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |
| last_login | TIMESTAMP | | Last successful login |

**Indexes:** username, email, employee_id, organizational_unit_id

---

#### roles
Defines hierarchical roles in the organization.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique role identifier |
| name | VARCHAR(50) | UNIQUE, NOT NULL | Role display name |
| code | VARCHAR(20) | UNIQUE, NOT NULL | Role code (BCOM, ASM, etc.) |
| description | VARCHAR(255) | | Role description |
| level | INTEGER | NOT NULL | Hierarchy level (1-6) |
| priority | INTEGER | DEFAULT 0 | Priority within same level |
| is_active | BOOLEAN | DEFAULT TRUE | Role active status |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

**Hierarchy Levels:**
- Level 1: Branch (BCOM, BSM)
- Level 2: Area (ACOM, ASM)
- Level 3: Region (RCOM, RSM)
- Level 4: Zone (ZCOM, ZSM)
- Level 5: National (NBM)
- Level 6: CBO

---

#### permissions
Granular permissions for access control.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique permission identifier |
| name | VARCHAR(100) | UNIQUE, NOT NULL | Permission display name |
| code | VARCHAR(50) | UNIQUE, NOT NULL | Permission code |
| description | VARCHAR(255) | | Permission description |
| resource | VARCHAR(50) | NOT NULL | Resource type (loan, user, etc.) |
| action | VARCHAR(50) | NOT NULL | Action type (view, create, approve) |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |

---

#### role_permissions
Many-to-many relationship between roles and permissions.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| role_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to role |
| permission_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to permission |
| created_at | TIMESTAMP | DEFAULT NOW() | Assignment timestamp |

---

#### user_roles
User role assignments with temporal validity.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| user_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to user |
| role_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to role |
| effective_from | TIMESTAMP | DEFAULT NOW() | Role start date |
| effective_to | TIMESTAMP | | Role end date (null = active) |
| is_primary | BOOLEAN | DEFAULT TRUE | Primary role flag |
| created_at | TIMESTAMP | DEFAULT NOW() | Assignment timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

### Organizational Structure

#### organizational_units
Hierarchical organizational structure (Branch → Area → Region → Zone → National).

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| name | VARCHAR(100) | NOT NULL | Unit name |
| code | VARCHAR(20) | UNIQUE, NOT NULL | Unit code |
| type | VARCHAR(20) | NOT NULL | Unit type (branch, area, region, zone, national) |
| parent_id | INTEGER | FOREIGN KEY | Reference to parent unit |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

### Loan Management

#### products
Loan product definitions.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| name | VARCHAR(100) | NOT NULL | Product name |
| code | VARCHAR(20) | UNIQUE, NOT NULL | Product code |
| description | TEXT | | Product description |
| min_amount | DECIMAL(15,2) | NOT NULL | Minimum loan amount |
| max_amount | DECIMAL(15,2) | NOT NULL | Maximum loan amount |
| interest_rate_min | DECIMAL(5,2) | | Minimum interest rate |
| interest_rate_max | DECIMAL(5,2) | | Maximum interest rate |
| tenure_min_months | INTEGER | | Minimum tenure |
| tenure_max_months | INTEGER | | Maximum tenure |
| is_active | BOOLEAN | DEFAULT TRUE | Product active status |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

#### loan_applications
Core loan application data.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| application_number | VARCHAR(50) | UNIQUE, NOT NULL | Application reference number |
| product_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to product |
| applicant_name | VARCHAR(100) | NOT NULL | Applicant full name |
| applicant_email | VARCHAR(100) | | Applicant email |
| applicant_phone | VARCHAR(20) | | Applicant phone |
| applicant_pan | VARCHAR(10) | | Applicant PAN number |
| applicant_address | TEXT | | Applicant address |
| requested_amount | DECIMAL(15,2) | NOT NULL | Requested loan amount |
| approved_amount | DECIMAL(15,2) | | Approved loan amount |
| interest_rate | DECIMAL(5,2) | | Approved interest rate |
| tenure_months | INTEGER | | Loan tenure |
| purpose | TEXT | | Loan purpose |
| status | ENUM | NOT NULL | Application status |
| current_level | INTEGER | DEFAULT 0 | Current approval level |
| workflow_id | INTEGER | FOREIGN KEY | Reference to workflow |
| created_by | INTEGER | FOREIGN KEY, NOT NULL | User who created |
| assigned_to | INTEGER | FOREIGN KEY | Currently assigned user |
| organizational_unit_id | INTEGER | FOREIGN KEY, NOT NULL | Originating unit |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |
| submitted_at | TIMESTAMP | | Submission timestamp |
| approved_at | TIMESTAMP | | Approval timestamp |
| rejected_at | TIMESTAMP | | Rejection timestamp |

**Status Values:** draft, submitted, pending_approval, approved, rejected, disbursed, closed

---

#### approval_actions
History of approval actions on loan applications.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| loan_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to loan |
| user_id | INTEGER | FOREIGN KEY, NOT NULL | User who performed action |
| role_id | INTEGER | FOREIGN KEY, NOT NULL | Role at time of action |
| workflow_level_id | INTEGER | FOREIGN KEY | Workflow level |
| action | ENUM | NOT NULL | Action type |
| level | INTEGER | NOT NULL | Approval level |
| comments | TEXT | | Action comments |
| is_delegated | BOOLEAN | DEFAULT FALSE | Delegated action flag |
| delegated_from_user_id | INTEGER | FOREIGN KEY | Original assignee |
| created_at | TIMESTAMP | DEFAULT NOW() | Action timestamp |

**Action Values:** pending, approved, recommended, rejected, delegated

---

### Workflow Configuration

#### approval_workflows
Product-specific approval workflow templates.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| name | VARCHAR(100) | NOT NULL | Workflow name |
| product_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to product |
| description | TEXT | | Workflow description |
| is_active | BOOLEAN | DEFAULT TRUE | Workflow active status |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

#### workflow_levels
Hierarchical approval levels within workflows.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| workflow_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to workflow |
| level | INTEGER | NOT NULL | Level number (1, 2, 3...) |
| role_id | INTEGER | FOREIGN KEY, NOT NULL | Required role |
| name | VARCHAR(100) | NOT NULL | Level name |
| description | TEXT | | Level description |
| is_mandatory | BOOLEAN | DEFAULT TRUE | Must be completed |
| can_approve | BOOLEAN | DEFAULT TRUE | Can approve |
| can_recommend | BOOLEAN | DEFAULT TRUE | Can recommend |
| can_reject | BOOLEAN | DEFAULT TRUE | Can reject |
| sla_hours | INTEGER | DEFAULT 24 | SLA in hours |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

#### workflow_rules
Conditional routing rules for workflows.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| workflow_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to workflow |
| name | VARCHAR(100) | NOT NULL | Rule name |
| description | TEXT | | Rule description |
| condition_type | VARCHAR(50) | NOT NULL | Condition type |
| condition_operator | VARCHAR(20) | NOT NULL | Comparison operator |
| condition_value | VARCHAR(100) | NOT NULL | Condition value |
| action_type | VARCHAR(50) | NOT NULL | Action to perform |
| action_value | VARCHAR(100) | NOT NULL | Action parameter |
| priority | INTEGER | DEFAULT 0 | Rule priority |
| is_active | BOOLEAN | DEFAULT TRUE | Rule active status |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

### Delegation & Escalation

#### user_delegations
User delegation for leave and absence management.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| from_user_id | INTEGER | FOREIGN KEY, NOT NULL | Delegating user |
| to_user_id | INTEGER | FOREIGN KEY, NOT NULL | Delegate user |
| start_date | TIMESTAMP | NOT NULL | Delegation start |
| end_date | TIMESTAMP | NOT NULL | Delegation end |
| reason | TEXT | | Delegation reason |
| is_active | BOOLEAN | DEFAULT TRUE | Delegation active status |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

#### escalation_matrices
SLA-based escalation configuration.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| product_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to product |
| level | INTEGER | NOT NULL | Workflow level |
| sla_hours | INTEGER | NOT NULL | SLA threshold |
| escalation_level | INTEGER | NOT NULL | Escalate to level |
| notify_users | TEXT | | JSON array of user IDs |
| notify_roles | TEXT | | JSON array of role IDs |
| is_active | BOOLEAN | DEFAULT TRUE | Rule active status |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

#### escalation_events
Triggered escalation instances.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| loan_id | INTEGER | FOREIGN KEY, NOT NULL | Reference to loan |
| escalation_matrix_id | INTEGER | FOREIGN KEY | Reference to matrix |
| from_level | INTEGER | NOT NULL | Original level |
| to_level | INTEGER | NOT NULL | Escalated to level |
| reason | TEXT | | Escalation reason |
| status | VARCHAR(20) | DEFAULT 'active' | Event status |
| resolved_by | INTEGER | FOREIGN KEY | Resolving user |
| resolved_at | TIMESTAMP | | Resolution timestamp |
| resolution_notes | TEXT | | Resolution notes |
| created_at | TIMESTAMP | DEFAULT NOW() | Escalation timestamp |
| updated_at | TIMESTAMP | | Last update timestamp |

---

### Audit & Compliance

#### audit_logs
Comprehensive system activity logging.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY | Unique identifier |
| user_id | INTEGER | FOREIGN KEY | User who performed action |
| action | VARCHAR(50) | NOT NULL | Action type |
| resource_type | VARCHAR(50) | NOT NULL | Resource type |
| resource_id | INTEGER | | Resource identifier |
| old_value | TEXT | | JSON of old values |
| new_value | TEXT | | JSON of new values |
| description | TEXT | | Action description |
| ip_address | VARCHAR(45) | | Client IP address |
| user_agent | VARCHAR(255) | | Client user agent |
| created_at | TIMESTAMP | DEFAULT NOW() | Action timestamp |

**Indexes:** user_id, action, resource_type, resource_id, created_at

---

## Sample Data

### Sample Users by Role

**Branch Level (Mumbai)**
- Username: `bcom_mumbai` | Role: BCOM | Employee ID: EMP001
- Username: `bsm_mumbai` | Role: BSM | Employee ID: EMP002

**Area Level (West)**
- Username: `acom_west` | Role: ACOM | Employee ID: EMP007
- Username: `asm_west` | Role: ASM | Employee ID: EMP008

**Region Level (West)**
- Username: `rcom_west` | Role: RCOM | Employee ID: EMP011
- Username: `rsm_west` | Role: RSM | Employee ID: EMP012

**Zone Level**
- Username: `zcom_zone1` | Role: ZCOM | Employee ID: EMP015
- Username: `zsm_zone1` | Role: ZSM | Employee ID: EMP016

**National Level**
- Username: `nbm_national` | Role: NBM | Employee ID: EMP017

**Top Level**
- Username: `cbo_head` | Role: CBO | Employee ID: EMP018

**Default Password:** `Password123` (for all users)

---

## Workflow Examples

### Personal Loan Workflow
1. **Level 1:** BCOM (Branch Commercial Manager) - 24h SLA
2. **Level 2:** ACOM (Area Commercial Manager) - 48h SLA

### Home Loan Workflow
1. **Level 1:** BCOM - 24h SLA
2. **Level 2:** ACOM - 48h SLA
3. **Level 3:** RCOM - 72h SLA
4. **Level 4:** ZCOM - 96h SLA

### Business Loan Workflow
1. **Level 1:** BCOM - 24h SLA
2. **Level 2:** ACOM - 48h SLA
3. **Level 3:** RCOM - 72h SLA
4. **Level 4:** ZCOM - 96h SLA
5. **Level 5:** NBM - 120h SLA
6. **Level 6:** CBO - 48h SLA

---

## Database Initialization

To initialize the database with sample data:

```bash
cd backend
python -m seeds.initial_data
```

This will create:
- 10 roles with hierarchical levels
- 20 permissions
- 18 sample users across all organizational levels
- 13 organizational units (branches, areas, regions, zones, national)
- 3 loan products
- 3 approval workflows with multiple levels
- Escalation matrices for all products
- Sample delegation (BCOM Mumbai on leave, delegated to BSM Mumbai)
