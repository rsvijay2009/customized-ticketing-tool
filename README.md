# Loan Approval Management System

A comprehensive enterprise-grade loan approval management system with configurable workflows, hierarchical approvals, delegation management, escalation matrix, and complete audit trails.

## 🚀 Features

### Core Functionality
- ✅ **Hierarchical Role-Based Access Control (RBAC)**: 10 role levels from Branch to CBO
- ✅ **Configurable Approval Workflows**: Product-specific multi-level approval hierarchies
- ✅ **Delegation Management**: Automatic task reassignment for users on leave
- ✅ **SLA-Based Escalation**: Automatic escalation when approvals exceed SLA timelines
- ✅ **Comprehensive Audit Logging**: Complete activity tracking for compliance
- ✅ **Organizational Hierarchy**: Branch → Area → Region → Zone → National structure
- ✅ **Real-World Scenarios**: Handles leave, delegation, escalation, and conditional routing

### User Roles
- **Branch Level**: BCOM (Branch Commercial Manager), BSM (Branch Sales Manager)
- **Area Level**: ACOM (Area Commercial Manager), ASM (Area Sales Manager)
- **Region Level**: RCOM (Regional Commercial Manager), RSM (Regional Sales Manager)
- **Zone Level**: ZCOM (Zonal Commercial Manager), ZSM (Zonal Sales Manager)
- **National Level**: NBM (National Business Manager)
- **Top Level**: CBO (Chief Business Officer)

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI (Python)
- **ORM**: SQLAlchemy
- **Database**: SQLite (development) / PostgreSQL (production-ready)
- **Authentication**: JWT with bcrypt password hashing
- **Validation**: Pydantic schemas

### Frontend
- **Framework**: Next.js 15 with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Radix UI primitives
- **HTTP Client**: Axios

## 📦 Installation & Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Initialize database and seed sample data:
```bash
python -m seeds.initial_data
```

4. Start the FastAPI server:
```bash
python -m app.main
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## 👤 Sample Users

All users have the password: **`Password123`**

| Username | Role | Level | Organization |
|----------|------|-------|--------------|
| `bcom_mumbai` | BCOM | Branch | Mumbai Branch |
| `bsm_mumbai` | BSM | Branch | Mumbai Branch |
| `acom_west` | ACOM | Area | West Area |
| `asm_west` | ASM | Area | West Area |
| `rcom_west` | RCOM | Region | West Region |
| `rsm_west` | RSM | Region | West Region |
| `zcom_zone1` | ZCOM | Zone | Zone 1 |
| `zsm_zone1` | ZSM | Zone | Zone 1 |
| `nbm_national` | NBM | National | National Office |
| `cbo_head` | CBO | Top | National Office |

## 🎯 Quick Start Guide

### 1. Login
- Navigate to `http://localhost:3000/login`
- Use any sample user credentials (e.g., `bcom_mumbai` / `Password123`)

### 2. Create a Loan Application
- Click "New Loan Application" from the dashboard
- Fill in applicant details and loan information
- Save as draft or submit for approval

### 3. Approval Workflow
- Submitted loans appear in the pending approvals list
- Approvers at each level can approve, recommend, or reject
- System automatically routes to the next level upon approval

### 4. Test Delegation Scenario
- Login as `bsm_mumbai`
- Note: `bcom_mumbai` is on leave and has delegated to `bsm_mumbai`
- BSM can approve loans that would normally require BCOM approval

## 📊 Loan Products & Workflows

### Personal Loan
- **Amount Range**: ₹50,000 - ₹10,00,000
- **Workflow**: Branch → Area
- **Levels**: 2

### Home Loan
- **Amount Range**: ₹5,00,000 - ₹1,00,00,000
- **Workflow**: Branch → Area → Region → Zone
- **Levels**: 4

### Business Loan
- **Amount Range**: ₹1,00,000 - ₹5,00,00,000
- **Workflow**: Branch → Area → Region → Zone → National → CBO
- **Levels**: 6

## 📁 Project Structure

```
loan-approval-system/
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── api/             # API routes
│   │   ├── services/        # Business logic
│   │   ├── utils/           # Utilities
│   │   ├── config.py        # Configuration
│   │   ├── database.py      # Database setup
│   │   └── main.py          # FastAPI app
│   ├── seeds/               # Database seed data
│   ├── requirements.txt
│   └── README.md
├── frontend/
│   ├── app/                 # Next.js pages
│   │   ├── dashboard/       # Dashboard page
│   │   ├── loans/           # Loan pages
│   │   ├── login/           # Login page
│   │   └── layout.tsx       # Root layout
│   ├── components/          # React components
│   ├── lib/                 # Utilities & API client
│   ├── types/               # TypeScript types
│   ├── package.json
│   └── next.config.ts
└── docs/
    └── schema.md            # Database schema documentation
```

## 🔑 Key Features Demonstrated

### 1. Hierarchical Approval Workflow
- Multi-level approval based on loan amount and product type
- Configurable workflow levels with role-based assignments
- Automatic routing to next level upon approval

### 2. Delegation & Leave Management
- Users can delegate their approval authority
- Automatic reassignment when user is on leave
- Delegation tracking in approval actions

### 3. Escalation Matrix
- SLA-based automatic escalation
- Configurable escalation rules per product and level
- Escalation event tracking and resolution

### 4. Audit Trail
- Complete activity logging for all actions
- User, timestamp, and change tracking
- Exportable audit logs for compliance

### 5. Organizational Visibility
- Branch users see only their branch loans
- Higher-level users see loans from their entire hierarchy
- Role-based data filtering

## 🔒 Security Features

- JWT-based authentication
- Bcrypt password hashing
- Role-based access control (RBAC)
- Permission-based authorization
- Audit logging for all actions

## 📚 API Documentation

Once the backend is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Key Endpoints

**Authentication**
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user

**Loans**
- `GET /api/loans/products` - List products
- `POST /api/loans` - Create loan
- `GET /api/loans` - List loans
- `POST /api/loans/{id}/submit` - Submit for approval
- `POST /api/loans/{id}/approve` - Approve/reject

**Users & Roles**
- `GET /api/users` - List users
- `GET /api/users/roles` - List roles

**Workflows**
- `GET /api/workflows` - List workflows
- `GET /api/workflows/products/{id}` - Get product workflow

**Audit**
- `GET /api/audit/logs` - Get audit logs
- `GET /api/audit/loans/{id}` - Get loan audit trail

## 🧪 Testing Scenarios

### Scenario 1: Standard Approval Flow
1. Login as `bcom_mumbai`
2. Create a Personal Loan application for ₹3,00,000
3. Submit for approval
4. Logout and login as `acom_west`
5. Approve the loan

### Scenario 2: Delegation
1. Note: `bcom_mumbai` is on leave (pre-configured)
2. Create a loan that requires BCOM approval
3. Login as `bsm_mumbai` (delegate)
4. Approve the loan (delegated approval)

### Scenario 3: Multi-Level Approval
1. Login as `bcom_mumbai`
2. Create a Business Loan for ₹1,00,00,000
3. Submit for approval
4. Approve at each level: BCOM → ACOM → RCOM → ZCOM → NBM → CBO

### Scenario 4: Rejection
1. Create any loan application
2. Submit for approval
3. Login as approver
4. Reject with comments

## 🎨 UI Features

- **Modern Design**: Gradient backgrounds, smooth transitions, professional styling
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Real-time Updates**: Dynamic stats and status indicators
- **Intuitive Navigation**: Clear breadcrumbs and navigation
- **Status Badges**: Color-coded status indicators
- **Action Buttons**: Context-aware actions based on user role

## 📈 Future Enhancements

- [ ] Email notifications for approvals and escalations
- [ ] Advanced reporting and analytics dashboard
- [ ] Document upload and management
- [ ] Risk assessment integration
- [ ] Mobile app (React Native)
- [ ] Workflow builder UI
- [ ] Multi-language support
- [ ] Integration with external credit bureaus

## 🤝 Contributing

This is a demonstration project. For production use, consider:
- Migrating to PostgreSQL
- Adding comprehensive test coverage
- Implementing email notifications
- Adding document management
- Enhancing security measures
- Implementing rate limiting
- Adding caching layer (Redis)

## 📄 License

This project is created for demonstration purposes.

## 🆘 Support

For issues or questions:
1. Check the database schema documentation in `docs/schema.md`
2. Review API documentation at `/docs`
3. Check backend logs for errors
4. Verify database initialization completed successfully

## 🎓 Learning Resources

- **FastAPI**: https://fastapi.tiangolo.com/
- **Next.js**: https://nextjs.org/docs
- **SQLAlchemy**: https://docs.sqlalchemy.org/
- **Tailwind CSS**: https://tailwindcss.com/docs

---

**Built with ❤️ for enterprise loan management**
