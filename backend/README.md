# Loan Approval Management System - Backend

Enterprise-grade loan approval management system with configurable workflows, hierarchical approvals, and comprehensive audit trails.

## Features

- **User & Role Management**: Hierarchical RBAC with 10 role levels (BCOM to CBO)
- **Loan Application Management**: Create, submit, and track loan applications
- **Configurable Workflows**: Product-specific approval hierarchies
- **Delegation Management**: Automatic reassignment for users on leave
- **Escalation Matrix**: SLA-based escalation rules
- **Comprehensive Audit Logging**: Track all system activities

## Prerequisites

- Python 3.9+
- [uv](https://github.com/astral-sh/uv) package manager

## Installation

### Install uv (if not already installed)

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux/macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Setup Project

**Windows:**
```powershell
# Navigate to backend directory
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend

# Create virtual environment and install dependencies
uv venv
.venv\Scripts\activate
uv pip install -e .

# Initialize database with seed data
uv run python -m seeds.initial_data

# Start the server
uv run python -m app.main
```

**Linux/macOS:**
```bash
# Navigate to backend directory
cd ~/path/to/loan-approval-system/backend

# Create virtual environment and install dependencies
uv venv
source .venv/bin/activate
uv pip install -e .

# Initialize database with seed data
uv run python -m seeds.initial_data

# Start the server
uv run python -m app.main
```

## Quick Start Commands

### Windows (PowerShell)

```powershell
# One-time setup
cd backend
uv venv
.venv\Scripts\activate
uv pip install -e .
uv run python -m seeds.initial_data

# Run server (subsequent runs)
uv run python -m app.main

# Alternative: Run with uvicorn directly
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Linux/macOS (Bash)

```bash
# One-time setup
cd backend
uv venv
source .venv/bin/activate
uv pip install -e .
uv run python -m seeds.initial_data

# Run server (subsequent runs)
uv run python -m app.main

# Alternative: Run with uvicorn directly
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Using uv Commands

### Install dependencies
```bash
uv pip install -e .
```

### Install with dev dependencies
```bash
uv pip install -e ".[dev]"
```

### Add a new dependency
```bash
uv pip install <package-name>
```

### Update dependencies
```bash
uv pip install --upgrade -e .
```

### Run Python scripts
```bash
uv run python -m seeds.initial_data
uv run python -m app.main
```

### Run tests (if dev dependencies installed)
```bash
uv run pytest
```

## API Access

Once the server is running:

- **API Base URL**: `http://localhost:8000`
- **Interactive API Docs (Swagger)**: `http://localhost:8000/docs`
- **Alternative API Docs (ReDoc)**: `http://localhost:8000/redoc`
- **Health Check**: `http://localhost:8000/health`

## Sample Users

All users have password: **`Password123`**

### Branch Level
- `bcom_mumbai` - Branch Commercial Manager
- `bsm_mumbai` - Branch Sales Manager

### Area Level
- `acom_west` - Area Commercial Manager
- `asm_west` - Area Sales Manager

### Region Level
- `rcom_west` - Regional Commercial Manager
- `rsm_west` - Regional Sales Manager

### Zone Level
- `zcom_zone1` - Zonal Commercial Manager
- `zsm_zone1` - Zonal Sales Manager

### National Level
- `nbm_national` - National Business Manager

### Top Level
- `cbo_head` - Chief Business Officer

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user

### Loans
- `GET /api/loans/products` - Get loan products
- `POST /api/loans` - Create loan application
- `GET /api/loans` - List loan applications
- `GET /api/loans/{id}` - Get loan details
- `POST /api/loans/{id}/submit` - Submit for approval
- `POST /api/loans/{id}/approve` - Approve/recommend/reject

### Users
- `GET /api/users` - List users
- `GET /api/users/roles` - List roles

### Workflows
- `GET /api/workflows` - List workflows
- `GET /api/workflows/products/{id}` - Get product workflow

### Audit
- `GET /api/audit/logs` - Get audit logs
- `GET /api/audit/loans/{id}` - Get loan audit trail

## Database

The system uses SQLite for development (easily upgradable to PostgreSQL for production).

**Database file location**: `backend/loan_approval.db`

### Reset Database

**Windows:**
```powershell
Remove-Item loan_approval.db -ErrorAction SilentlyContinue
uv run python -m seeds.initial_data
```

**Linux/macOS:**
```bash
rm -f loan_approval.db
uv run python -m seeds.initial_data
```

## Development

### Code Formatting (with dev dependencies)
```bash
uv run black app/
```

### Linting
```bash
uv run ruff check app/
```

### Run in Development Mode
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Environment Variables

Create a `.env` file in the backend directory:

```env
# Application
APP_NAME=Loan Approval Management System
DEBUG=True

# Database
DATABASE_URL=sqlite:///./loan_approval.db

# Security
SECRET_KEY=your-secret-key-change-in-production-min-32-chars-long
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# CORS
CORS_ORIGINS=["http://localhost:3000","http://localhost:3001"]
```

## Production Deployment

For production deployment:

1. **Change to PostgreSQL**:
   ```env
   DATABASE_URL=postgresql://user:password@localhost/loan_approval
   ```

2. **Update SECRET_KEY**:
   ```bash
   # Generate a secure secret key
   uv run python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

3. **Set DEBUG to False**:
   ```env
   DEBUG=False
   ```

4. **Run with production server**:
   ```bash
   uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

## Troubleshooting

### Issue: Module not found
```bash
# Reinstall dependencies
uv pip install -e .
```

### Issue: Database locked
```bash
# Stop all running instances and restart
uv run python -m app.main
```

### Issue: Port already in use
```bash
# Change port in command
uv run uvicorn app.main:app --port 8001
```

## Project Structure

```
backend/
├── app/
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── api/             # API routes
│   ├── services/        # Business logic
│   ├── utils/           # Utilities
│   ├── config.py        # Configuration
│   ├── database.py      # Database setup
│   └── main.py          # FastAPI app
├── seeds/               # Database seed data
├── pyproject.toml       # uv package configuration
└── README.md
```

## Support

For detailed database schema documentation, see `../docs/schema.md`

For API usage examples, visit the Swagger UI at `/docs` when the server is running.
