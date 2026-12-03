# AI-Powered Student Observation and Intelligent Performance Notification System

> **A Data-Agnostic Academic Success & Risk Observation Platform for Higher Education Institutions**

![System Status](https://img.shields.io/badge/Status-Synthetic%20Demo%20Mode-amber)
![Python Version](https://img.shields.io/badge/Python-3.12-blue)
![Next.js Version](https://img.shields.io/badge/Next.js-14.2-black)
![ML Architecture](https://img.shields.io/badge/ML-XGBoost%20%7C%20SHAP%20%7C%20Scikit--Learn-green)

---

## 📌 Architecture & Subsystems

This platform integrates academic data ingestion, validation, dynamic feature engineering, baseline vs advanced ML model comparison, SHAP Explainable AI (XAI), anti-spam risk engine scoring, evidence-backed recommendations, multi-channel notifications, and intervention outcome tracking across 5 role-based dashboards.

### 🌟 Key Capabilities
1. **Data-Agnostic Dataset Onboarding Wizard**: Profile arbitrary institutional CSV/XLSX datasets, infer data types, map headers visually to canonical fields, select target variables, and preview transformed records before onboarding.
2. **Feature Engineering & Leakage Guard**: Dynamic student feature extraction with automated target leakage detection to prevent data leakage prior to model training.
3. **ML Training & SHAP Explainability**: Compare Linear/Logistic Regression baselines with XGBoost and Random Forest. Generates dual explanations (Technical SHAP bar chart + Plain language non-causal narratives).
4. **Model Registry & Promotion Lifecycle**: Manages model statuses (`DEMO`, `TRAINING`, `CANDIDATE`, `VALIDATED`, `CHAMPION`, `RETIRED`). Promotes validated real-data models to production CHAMPION while keeping synthetic models tagged `DEMO`.
5. **Anti-Spam Risk Engine & Notifications**: Evaluates risk transitions with 24-hour cooldown timers and threshold crossing rules to send targeted alerts.
6. **Intervention Lifecycle & Pre vs Post Outcome Tracker**: Records academic interventions (`OPEN` $\rightarrow$ `IN_PROGRESS` $\rightarrow$ `COMPLETED`) and compares pre- vs post-intervention baseline metrics.
7. **Role-Based Dashboards**: Tailored views for Super Admin, Lecturer, Mentor, Student, and Parent/Guardian (consent-verified).
8. **Student 360 Degree Profile**: Unified 360 degree student profile with academic timeline, assessment breakdowns, SHAP explainer, recommendations, and intervention history.

---

## 🚀 Setup & Execution Guide

### 1. Installation & Environment Configuration
```bash
# Clone repository and create configuration
copy .env.example .env

# Install backend dependencies
pip install -r backend/requirements.txt

# Install frontend dependencies
cd frontend && npm install && cd ..
```

### 2. Seed Realistic Synthetic Demo Data
```bash
python scripts/seed_demo.py
```

### 3. Run End-to-End Pipeline Validation Test
```bash
python scripts/run_e2e_test.py
```

### 4. Launch Development Servers

#### Backend API (FastAPI):
```bash
uvicorn backend.app.main:app --reload --port 8000
```
- OpenAPI Documentation: `http://localhost:8000/docs`

#### Frontend App (Next.js):
```bash
cd frontend
npm run dev
```
- Application Web UI: `http://localhost:3000`

---

## 🔑 Demo Persona Accounts

| Persona | Email | Password | Access Path |
| :--- | :--- | :--- | :--- |
| **Super Admin** | `admin@institution.edu` | `admin123` | `/admin/dashboard` |
| **Lecturer** | `lecturer@institution.edu` | `lecturer123` | `/lecturer/dashboard` |
| **Mentor** | `mentor@institution.edu` | `mentor123` | `/mentor/dashboard` |
| **Student (High Risk)** | `student@institution.edu` | `student123` | `/student/dashboard` |
| **Parent / Guardian** | `parent@institution.edu` | `parent123` | `/parent/dashboard` |

---

## 📂 Project Structure

```text
e:\classroom_observation\
├── backend/
│   ├── app/
│   │   ├── api/          # FastAPI routers (auth, onboarding, predictions, interventions, analytics, etc.)
│   │   ├── core/         # Config, DB engine, security, dependencies
│   │   ├── models/       # SQLAlchemy 2.0 ORM entities
│   │   ├── schemas/      # Pydantic v2 schemas
│   │   ├── services/     # Feature engine, risk engine, notification service, onboarding service
│   │   └── analytics/    # Institutional & cohort metric calculators
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── app/              # Next.js 14 App Router dashboards & Student 360 page
│   ├── components/       # UI components, Navbar, Sidebar, SyntheticBadge
│   ├── lib/              # API clients & mock data fallbacks
│   └── package.json
├── scripts/
│   ├── seed_demo.py      # Multi-department synthetic demo data & Students A-F scenarios
│   └── run_e2e_test.py   # Full pipeline validation test script
├── docs/                 # Engineering architecture & demo guide docs
├── docker-compose.yml    # Docker services setup
└── Makefile              # Task execution shortcuts
```

---

## 🛡️ Limitations & Ethics Notice

1. **Synthetic Demo Data**: The system currently operates in **Synthetic Demo Mode** using synthetic demo data. Predictions must not be represented as real institutional student predictions until an approved institutional dataset is onboarded and trained.
2. **Correlational Explanations**: SHAP explanations explicitly use correlational, non-causal language (*"Attendance is associated with predicted risk"*) in accordance with educational research standards.
