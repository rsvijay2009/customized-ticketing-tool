# Installation Verification

## ✅ Backend Setup (UV Package Manager)

### Files Created:
- ✅ `backend/pyproject.toml` - UV package configuration
- ✅ `backend/setup.ps1` - Windows setup script
- ✅ `backend/setup.sh` - Linux/macOS setup script
- ✅ `backend/README.md` - Updated with UV instructions

### Installation Commands:

**Windows:**
```powershell
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend
.\setup.ps1
```

**Linux/macOS:**
```bash
cd ~/loan-approval-system/backend
chmod +x setup.sh
./setup.sh
```

---

## ✅ Frontend Setup (NPM)

### Package.json Fixed:
- ✅ Downgraded to stable versions (Next.js 14, React 18)
- ✅ Fixed `tailwind-merge` version to 2.3.0
- ✅ All dependencies successfully installed

### Installation Commands:

```bash
cd frontend
npm install
npm run dev
```

---

## 🚀 Quick Start

### 1. Start Backend (Windows)
```powershell
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\backend
.\setup.ps1
# After setup completes:
uv run python -m app.main
```

### 2. Start Frontend
```powershell
cd C:\Users\rsvij\.gemini\antigravity\scratch\loan-approval-system\frontend
npm install
npm run dev
```

### 3. Access Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### 4. Login
- Username: `bcom_mumbai`
- Password: `Password123`

---

## 📋 Verification Checklist

- [x] Backend pyproject.toml created
- [x] UV setup scripts created (Windows & Linux)
- [x] Frontend package.json fixed
- [x] NPM dependencies installed successfully
- [x] Quick start documentation created
- [ ] Backend server tested
- [ ] Frontend app tested
- [ ] Login flow verified

---

## 🔧 Troubleshooting

### Backend

**Issue: uv not found**
```powershell
# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Issue: Module not found**
```bash
uv pip install -e .
```

### Frontend

**Issue: npm install fails**
```bash
# Clear cache and retry
npm cache clean --force
npm install
```

**Issue: Port 3000 in use**
```bash
npm run dev -- -p 3001
```

---

## 📁 Project Structure

```
loan-approval-system/
├── backend/
│   ├── pyproject.toml       ✅ UV config
│   ├── setup.ps1            ✅ Windows setup
│   ├── setup.sh             ✅ Linux setup
│   ├── app/                 ✅ FastAPI app
│   └── seeds/               ✅ Sample data
├── frontend/
│   ├── package.json         ✅ Fixed versions
│   ├── app/                 ✅ Next.js pages
│   └── components/          ✅ React components
├── docs/
│   └── schema.md            ✅ DB documentation
├── README.md                ✅ Main docs
├── QUICKSTART.md            ✅ Quick reference
└── walkthrough.md           ✅ Feature walkthrough
```

---

## ✨ Next Steps

1. **Test Backend:**
   ```powershell
   cd backend
   uv run python -m app.main
   ```
   Visit http://localhost:8000/docs

2. **Test Frontend:**
   ```bash
   cd frontend
   npm run dev
   ```
   Visit http://localhost:3000

3. **Test Login:**
   - Go to http://localhost:3000/login
   - Use: `bcom_mumbai` / `Password123`

4. **Explore Features:**
   - Dashboard with statistics
   - Create loan applications
   - View approval workflows
   - Check audit logs
