# System Setup & Demo Scenario Walkthrough Guide

## 1. Local Quick-Start Setup

### Prerequisites
- Python 3.10+
- Node.js 18+ & npm
- Docker & Docker Compose (optional for containerized deployment)

### Environment Setup & Seeding
```bash
# 1. Install Backend Dependencies
pip install -r backend/requirements.txt

# 2. Seed Database with Realistic Multi-Department Synthetic Demo Data
python scripts/seed_demo.py

# 3. Execute End-to-End Pipeline Integration Test
python scripts/run_e2e_test.py
```

### Starting the Applications

#### Backend API Server:
```bash
uvicorn backend.app.main:app --reload --port 8000
```
- OpenAPI Documentation: `http://localhost:8000/docs`

#### Frontend SaaS Application:
```bash
cd frontend
npm install
npm run dev
```
- Frontend UI: `http://localhost:3000`

---

## 2. Pre-Configured Role Demo Credentials

| Role | Email | Password | Primary Features & Dashboard View |
| :--- | :--- | :--- | :--- |
| **Super Admin** | `admin@institution.edu` | `admin123` | Overview KPIs, Onboarding Wizard, Model Registry, Data Quality |
| **Lecturer** | `lecturer@institution.edu` | `lecturer123` | Course At-Risk Table, Attendance, Quick Interventions |
| **Mentor** | `mentor@institution.edu` | `mentor123` | Cohort Risk Change Alerts, Intervention Follow-ups |
| **Student** | `student@institution.edu` | `student123` | Supportive Academic Health Gauge, Recommendations, Student 360 |
| **Parent** | `parent@institution.edu` | `parent123` | Consent-Filtered Attendance & Progress Alerts |

---

## 3. Demo Student Trajectory Scenarios (Students A to F)

1. **Student A (`STU-101`) — High-Performing & Improving**:
   - CGPA: `3.85`, Attendance: `95%`, Risk: `LOW`. Key strengths across all assessments.
2. **Student B (`STU-102`) — Stable Average Performer**:
   - CGPA: `3.20`, Attendance: `86%`, Risk: `LOW`. Consistent baseline performance.
3. **Student C (`STU-103`) — Gradual Declining Performance**:
   - CGPA: `2.70`, Attendance: `76%`, Risk: `MODERATE`. Late assignment submissions and mid-term dip.
4. **Student D (`STU-104`) — Low Attendance & High Risk**:
   - CGPA: `2.10`, Attendance: `58%`, Risk: `HIGH`. 3 consecutive absences, triggered SHAP high-risk alert and mentorship plan.
5. **Student E (`STU-105`) — Sudden Recent Drop**:
   - CGPA: `3.40`, Attendance: `68%`, Risk: `HIGH`. Sudden drop after high baseline performance.
6. **Student F (`STU-106`) — Post-Intervention Recovery**:
   - CGPA: `2.90`, Attendance: `88%`, Risk: `LOW`. Successfully completed tutoring intervention with improved outcome metrics.

---

## 4. Admin Dataset Onboarding Wizard Walkthrough

1. Navigate to **Admin Dashboard** $\rightarrow$ **Dataset Onboarding Wizard**.
2. Upload any CSV or XLSX file.
3. Inspect automatic dataset profiling (Row Count, Column Count, Data Types, Missing %, Quality Score).
4. Select Prediction Target (e.g. `final_score`).
5. Map source headers to system Canonical Fields (`student_id`, `attendance`, `quiz_score`, `internal_assessment_score`, `previous_gpa`).
6. Click **Validate & Preview Transformed Records**.
7. Confirm Onboarding to register dataset version for ML model training.
