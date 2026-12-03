import sys
import os
from datetime import datetime, timedelta, timezone

# Add root directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.core.database import SessionLocal, engine, Base
from backend.app.core.security import get_password_hash
from backend.app.models.domain import (
    User, Role, UserRole, Institution, Department, Program, Subject,
    Student, Lecturer, Mentor, ParentGuardian, StudentGuardian, StudentMentor,
    AttendanceRecord, Assignment, AssignmentSubmission, Quiz, QuizResult,
    InternalAssessment, InternalAssessmentResult, ModelPrediction, ModelExplanation,
    MLModelVersion, RiskLevelEnum, ModelStatusEnum, Intervention, InterventionStatusEnum,
    Notification, NotificationSeverityEnum, DatasetVersion, utc_now
)

def seed():
    print("[INFO] Seeding realistic synthetic demo data...")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # 1. Institution, Department, Program, Subject
    inst = Institution(name="National Institute of Technology", code="NIT-01", address="University Campus, Academic Block A")
    db.add(inst)
    db.flush()

    dept1 = Department(institution_id=inst.id, name="Computer Science & Engineering", code="CSE")
    dept2 = Department(institution_id=inst.id, name="Information Technology", code="IT")
    db.add_all([dept1, dept2])
    db.flush()

    prog1 = Program(department_id=dept1.id, name="B.Tech Computer Science", code="CS-BTECH", duration_years=4)
    db.add(prog1)
    db.flush()

    sub1 = Subject(department_id=dept1.id, code="CS101", name="Data Structures & Algorithms", credits=4)
    sub2 = Subject(department_id=dept1.id, code="CS204", name="Database Management Systems", credits=3)
    sub3 = Subject(department_id=dept1.id, code="CS302", name="Operating Systems", credits=3)
    db.add_all([sub1, sub2, sub3])
    db.flush()

    # 2. Roles & Users
    roles_list = ["ADMIN", "LECTURER", "MENTOR", "STUDENT", "PARENT"]
    for r in roles_list:
        db.add(Role(name=r, description=f"{r} System Role"))
    db.flush()

    def create_user(email, password, name, role):
        u = User(
            email=email,
            hashed_password=get_password_hash(password),
            full_name=name,
            is_active=True
        )
        db.add(u)
        db.flush()
        db.add(UserRole(user_id=u.id, role_name=role))
        db.flush()
        return u

    admin_user = create_user("admin@institution.edu", "admin123", "Dr. Sarah Jenkins (Institution Admin)", "ADMIN")
    lecturer_user = create_user("lecturer@institution.edu", "lecturer123", "Prof. Robert Vance (Lecturer)", "LECTURER")
    mentor_user = create_user("mentor@institution.edu", "mentor123", "Dr. Elena Rostova (Mentor)", "MENTOR")
    parent_user = create_user("parent@institution.edu", "parent123", "Arthur Miller (Parent)", "PARENT")

    lecturer_profile = Lecturer(user_id=lecturer_user.id, staff_code="LEC-901", department_id=dept1.id)
    mentor_profile = Mentor(user_id=mentor_user.id, staff_code="MNT-401", department_id=dept1.id)
    parent_profile = ParentGuardian(user_id=parent_user.id, consent_given=True)
    db.add_all([lecturer_profile, mentor_profile, parent_profile])
    db.flush()

    # 3. Model Version
    demo_model = MLModelVersion(
        id="demo-xgboost-v1",
        name="Synthetic Demo XGBoost + RF Classifier",
        version="v1.0-demo",
        task_type="REGRESSION",
        target_field="final_score",
        algorithm_name="XGBoost Regressor & Random Forest Classifier",
        status=ModelStatusEnum.DEMO,
        is_champion=True,
        hyperparameters={"n_estimators": 100, "max_depth": 4, "learning_rate": 0.05}
    )
    db.add(demo_model)
    db.flush()

    # 4. Scenario Demo Students A to F
    scenarios = [
        {"code": "STU-101", "name": "Student A (High Performer)", "email": "studenta@institution.edu", "gpa": 3.85, "risk": RiskLevelEnum.LOW, "score": 15.0, "att": 95.0, "quiz": 90.0},
        {"code": "STU-102", "name": "Student B (Average Performer)", "email": "studentb@institution.edu", "gpa": 3.20, "risk": RiskLevelEnum.LOW, "score": 25.0, "att": 86.0, "quiz": 78.0},
        {"code": "STU-103", "name": "Student C (Declining Performance)", "email": "studentc@institution.edu", "gpa": 2.70, "risk": RiskLevelEnum.MODERATE, "score": 55.0, "att": 76.0, "quiz": 65.0},
        {"code": "STU-104", "name": "Student D (Low Attendance & High Risk)", "email": "studentd@institution.edu", "gpa": 2.10, "risk": RiskLevelEnum.HIGH, "score": 85.0, "att": 58.0, "quiz": 45.0},
        {"code": "STU-105", "name": "Student E (Sudden Performance Drop)", "email": "studente@institution.edu", "gpa": 3.40, "risk": RiskLevelEnum.HIGH, "score": 78.0, "att": 68.0, "quiz": 50.0},
        {"code": "STU-106", "name": "Student F (Post-Intervention Recovery)", "email": "studentf@institution.edu", "gpa": 2.90, "risk": RiskLevelEnum.LOW, "score": 30.0, "att": 88.0, "quiz": 82.0}
    ]

    # Main demo student user mapped to STU-104 for student dashboard view
    student_user = create_user("student@institution.edu", "student123", "Student D (High Risk Demo)", "STUDENT")
    
    student_entities = []
    for sc in scenarios:
        if sc["code"] == "STU-104":
            u = student_user
        else:
            u = create_user(sc["email"], "student123", sc["name"], "STUDENT")

        s = Student(
            user_id=u.id,
            student_code=sc["code"],
            department_id=dept1.id,
            program_id=prog1.id,
            academic_year="2025-2026",
            current_semester=3,
            cgpa=sc["gpa"],
            current_risk_level=sc["risk"],
            current_risk_score=sc["score"]
        )
        db.add(s)
        db.flush()
        student_entities.append((s, sc))

        # Map parent to STU-104
        if sc["code"] == "STU-104":
            db.add(StudentGuardian(student_id=s.id, parent_id=parent_profile.id, relationship_type="FATHER", is_authorized=True))
        db.add(StudentMentor(student_id=s.id, mentor_id=mentor_profile.id))

        # Add Attendance records
        for i in range(10):
            d = datetime.now() - timedelta(days=i*3)
            status_val = "PRESENT" if i < int(sc["att"] / 10) else "ABSENT"
            db.add(AttendanceRecord(student_id=s.id, subject_id=sub1.id, date=d, status=status_val, percentage=sc["att"]))

        # Add Quiz result
        qz = Quiz(subject_id=sub1.id, title="Module 1 Evaluation", max_marks=100.0)
        db.add(qz)
        db.flush()
        db.add(QuizResult(quiz_id=qz.id, student_id=s.id, marks_obtained=sc["quiz"]))

        # Add Internal Assessment
        ia = InternalAssessment(subject_id=sub1.id, title="Mid-Term Assessment", max_marks=100.0)
        db.add(ia)
        db.flush()
        db.add(InternalAssessmentResult(assessment_id=ia.id, student_id=s.id, marks_obtained=sc["quiz"] + 5.0))

        # Add Predictions & Explanations
        pred = ModelPrediction(
            student_id=s.id,
            model_version_id=demo_model.id,
            predicted_score=round(sc["quiz"] + 8.0, 1),
            predicted_risk_level=sc["risk"],
            risk_probability=round(sc["score"] / 100.0, 2),
            prediction_timestamp=utc_now(),
            feature_snapshot_timestamp=utc_now()
        )
        db.add(pred)
        db.flush()

        exp = ModelExplanation(
            prediction_id=pred.id,
            shap_values={"attendance_percentage": -0.32, "quiz_avg_score": -0.25},
            top_positive_factors=[{"feature": "previous_gpa", "impact": 0.15, "value": sc["gpa"]}],
            top_negative_factors=[{"feature": "attendance_percentage", "impact": -0.32, "value": sc["att"]}],
            human_explanation=f"Attendance ({sc['att']}%) and recent quiz scores are associated with current {sc['risk'].value} risk prediction."
        )
        db.add(exp)

        # Intervention for Student D & Student F
        if sc["code"] in ["STU-104", "STU-106"]:
            status_val = InterventionStatusEnum.COMPLETED if sc["code"] == "STU-106" else InterventionStatusEnum.IN_PROGRESS
            inv = Intervention(
                student_id=s.id,
                assigned_by_user_id=lecturer_user.id,
                assigned_to_user_id=mentor_user.id,
                title=f"Academic Mentorship & Attendance Plan ({sc['code']})",
                reason="High risk alert triggered due to attendance drop below 60%",
                intervention_type="ACADEMIC_COUNSELING",
                status=status_val,
                start_date=utc_now() - timedelta(days=14),
                initial_risk_level=RiskLevelEnum.HIGH,
                initial_score=48.0,
                initial_attendance=55.0,
                outcome_risk_level=sc["risk"],
                outcome_summary="Student met with mentor and agreed to weekly progress check-ins." if sc["code"] == "STU-106" else None
            )
            db.add(inv)

    db.commit()
    print("[SUCCESS] Seed completed successfully!")
    print("\nDemo Accounts Created:")
    print(" Admin:    admin@institution.edu / admin123")
    print(" Lecturer: lecturer@institution.edu / lecturer123")
    print(" Mentor:   mentor@institution.edu / mentor123")
    print(" Student:  student@institution.edu / student123")
    print(" Parent:   parent@institution.edu / parent123\n")

if __name__ == "__main__":
    seed()
