# Backend Setup Instructions

## Python is Not Installed

The backend requires Python 3.9 or higher. Please follow these steps:

### Step 1: Install Python

**Download Python:**
- Go to: https://www.python.org/downloads/
- Download Python 3.11 or 3.12 (recommended)
- **IMPORTANT**: During installation, check the box "Add Python to PATH"

**Verify Installation:**
```powershell
python --version
# Should show: Python 3.11.x or 3.12.x
```

### Step 2: Install Backend Dependencies

```powershell
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend
pip install -r requirements.txt
```

### Step 3: Initialize Database

```powershell
python -m seeds.initial_data
```

### Step 4: Start Backend Server

```powershell
python -m app.main
```

The backend will be available at: http://localhost:8000

---

## Alternative: Use UV Package Manager (Recommended)

If you prefer using UV (faster and better dependency management):

### Install UV:
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Run Setup Script:
```powershell
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend
.\setup.ps1
```

### Start Server:
```powershell
uv run python -m app.main
```

---

## Current Status

✅ **Frontend**: Running at http://localhost:3000
❌ **Backend**: Not running (Python not installed)

**Error**: `ERR_CONNECTION_REFUSED` on port 8000
**Reason**: Backend server is not running

**Once Backend Starts:**
- The frontend will automatically connect
- You can login with: `bcom_mumbai` / `Password123`
- All features will work

---

## Quick Test (Without Backend)

If you want to test the frontend UI without the backend:

1. The login page will load (http://localhost:3000/login)
2. You'll see the professional gradient design
3. But login won't work until backend is running

---

## Need Help?

If you encounter any issues:
1. Make sure Python is added to PATH during installation
2. Restart your terminal after installing Python
3. Run `python --version` to verify installation
4. Then follow Step 2-4 above
