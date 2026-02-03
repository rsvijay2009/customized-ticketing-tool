# Quick Start Guide - Loan Approval System

## Backend Setup with UV Package Manager

### Windows (PowerShell)

#### Option 1: Automated Setup
```powershell
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend
.\setup.ps1
```

#### Option 2: Manual Setup
```powershell
# Install uv (if not installed)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Navigate to backend
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend

# Create virtual environment
uv venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
uv pip install -e .

# Initialize database
uv run python -m seeds.initial_data

# Start server
uv run python -m app.main
```

#### Run Server (After Setup)
```powershell
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend
.\.venv\Scripts\Activate.ps1
uv run python -m app.main
```

---

### Linux/macOS (Bash)

#### Option 1: Automated Setup
```bash
cd ~/loan-approval-system/backend
chmod +x setup.sh
./setup.sh
```

#### Option 2: Manual Setup
```bash
# Install uv (if not installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Navigate to backend
cd ~/loan-approval-system/backend

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
uv pip install -e .

# Initialize database
uv run python -m seeds.initial_data

# Start server
uv run python -m app.main
```

#### Run Server (After Setup)
```bash
cd ~/loan-approval-system/backend
source .venv/bin/activate
uv run python -m app.main
```

---

## Frontend Setup

### Windows & Linux/macOS

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

---

## Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

### Login Credentials

- Username: `bcom_mumbai`
- Password: `Password123`

---

## Common Commands

### Backend

```bash
# Run server with auto-reload
uv run uvicorn app.main:app --reload

# Reset database
rm loan_approval.db  # Linux/macOS
Remove-Item loan_approval.db  # Windows
uv run python -m seeds.initial_data

# Add new dependency
uv pip install <package-name>

# Update dependencies
uv pip install --upgrade -e .
```

### Frontend

```bash
# Development
npm run dev

# Production build
npm run build
npm start

# Lint
npm run lint
```

---

## Troubleshooting

### Backend

**Issue: uv command not found**
```bash
# Reload shell or add to PATH
export PATH="$HOME/.cargo/bin:$PATH"  # Linux/macOS
# Restart PowerShell on Windows
```

**Issue: Module not found**
```bash
uv pip install -e .
```

**Issue: Port 8000 in use**
```bash
uv run uvicorn app.main:app --port 8001
```

### Frontend

**Issue: Port 3000 in use**
```bash
# Edit package.json or run:
npm run dev -- -p 3001
```

**Issue: API connection failed**
- Ensure backend is running on port 8000
- Check `next.config.ts` proxy settings
