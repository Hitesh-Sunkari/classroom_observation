# System Architecture & Engineering Documentation

## 1. Executive Summary
The **AI-Powered Student Observation and Intelligent Performance Notification System** is a production-quality, data-agnostic academic analytics platform designed for higher education institutions. The system continuously observes academic indicators (attendance, assignments, quizzes, internal assessments, previous GPA) to predict student risk, explain key contributing factors using SHAP Explainable AI (XAI), deliver anti-spam notifications, and manage targeted academic interventions.

---

## 2. End-to-End System Flow

```
+--------------------------+
|  CSV/XLSX Dataset        |
|  Onboarding Wizard       |
+------------+-------------+
             |
             v
+------------+-------------+
| Dataset Profiling &      |
| Schema Mapping Layer     |
+------------+-------------+
             |
             v
+------------+-------------+     +------------------------+
| Data Quality Engine      |---->| PostgreSQL / SQLite    |
| & Validation Checks      |     | Relational Database    |
+--------------------------+     +-----------+------------+
                                             |
                                             v
                                 +-----------+------------+
                                 | Feature Engineering    |
                                 | & Leakage Guard        |
                                 +-----------+------------+
                                             |
                   +-------------------------+-------------------------+
                   |                                                   |
                   v                                                   v
+------------------+-------+                               +-----------+------------+
| ML Training Pipeline     |                               | Prediction & SHAP      |
| (Scikit-Learn/XGBoost)   |                               | Explainability Engine  |
+------------------+-------+                               +-----------+------------+
                   |                                                   |
                   v                                                   v
+------------------+-------+                               +-----------+------------+
| MLflow Model Registry    |                               | Risk Engine &          |
| (DEMO -> CHAMPION Status)|                               | Anti-Spam Cooldown     |
+--------------------------+                               +-----------+------------+
                                                                       |
                                                                       v
                                                           +-----------+------------+
                                                           | Recommend & Notification|
                                                           | Multi-Channel Engine   |
                                                           +-----------+------------+
                                                                       |
                                                                       v
                                                           +-----------+------------+
                                                           | Intervention & Outcome |
                                                           | Tracking System        |
                                                           +-----------+------------+
                                                                       |
                                                                       v
                                                           +-----------+------------+
                                                           | Role-Based Dashboards  |
                                                           | (Admin/Lec/Ment/Stu/Par|
                                                           +------------------------+
```

---

## 3. Core Subsystems

### A. Data Ingestion & Dataset Onboarding Wizard
- **Data-Agnostic Engine**: Accepts arbitrary CSV/XLSX schemas without hardcoded institutional columns.
- **Dataset Profiler**: Computes data types, missing value %, unique value counts, duplicate rows, and quality scores.
- **Column Mapping Layer**: Maps source dataset headers to system Canonical Fields.
- **Transformation Preview**: Displays sample transformed records for validation prior to import.

### B. Feature Engineering & Data Leakage Guard
- Calculates normalized student-level features (`attendance_percentage`, `recent_attendance_30d`, `consecutive_absences`, `assignment_avg_score`, `quiz_avg_score`, `internal_assessment_score`, `previous_gpa`).
- Target Leakage Check automatically excludes prediction target and target-derived fields from model inputs.

### C. ML Training & SHAP Explainability Engine
- Compares baseline models (Linear/Logistic Regression) against advanced models (Random Forest & XGBoost).
- Generates SHAP feature contribution charts alongside plain-language non-causal human narratives (*"Attendance and recent quiz scores are associated with current high risk prediction"*).

### D. Model Registry & Promotion Lifecycle
- Strict status transitions: `DEMO` -> `TRAINING` -> `CANDIDATE` -> `VALIDATED` -> `CHAMPION` -> `RETIRED`.
- Promotes validated real-data models to production CHAMPION while keeping synthetic models labelled `DEMO`.

### E. Risk Engine & Intervention Management
- Applies 24-hour cooldown anti-spam rules.
- Tracks intervention lifecycle (`OPEN` -> `IN_PROGRESS` -> `COMPLETED`) and compares pre- vs post-intervention baseline metrics.
