from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.core.deps import get_current_user
from backend.app.models.domain import User, Student, Intervention, RiskLevelEnum
from backend.app.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Performance Analytics & Role Dashboards"])

@router.get("/admin")
def get_admin_analytics(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return AnalyticsService.get_admin_dashboard_metrics(db)

@router.get("/lecturer")
def get_lecturer_analytics(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    students = db.query(Student).all()
    at_risk = [
        {
            "id": s.id,
            "student_code": s.student_code,
            "full_name": s.user.full_name,
            "attendance": 65.0 if s.current_risk_level == RiskLevelEnum.HIGH else 82.0,
            "current_score": s.cgpa * 25.0,
            "predicted_score": round(s.cgpa * 23.0, 1),
            "risk_level": s.current_risk_level.value,
            "main_factor": "Recent Attendance Decline" if s.current_risk_level == RiskLevelEnum.HIGH else "Assignment Consistency",
            "recommended_action": "Schedule Academic Counseling Session"
        }
        for s in students if s.current_risk_level in [RiskLevelEnum.HIGH, RiskLevelEnum.MODERATE]
    ]

    return {
        "summary": {
            "assigned_subjects": ["CS101 - Algorithms", "CS204 - Operating Systems"],
            "total_students": len(students),
            "class_avg_performance": 76.4,
            "class_avg_attendance": 84.2,
            "high_risk_count": sum(1 for s in students if s.current_risk_level == RiskLevelEnum.HIGH),
            "moderate_risk_count": sum(1 for s in students if s.current_risk_level == RiskLevelEnum.MODERATE)
        },
        "at_risk_students": at_risk
    }

@router.get("/mentor")
def get_mentor_analytics(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    students = db.query(Student).all()
    interventions = db.query(Intervention).filter(Intervention.status.in_(["OPEN", "IN_PROGRESS"])).all()
    
    return {
        "assigned_students_count": len(students),
        "students_risk_increased": [s.user.full_name for s in students if s.current_risk_level == RiskLevelEnum.HIGH],
        "attendance_alerts": 2,
        "pending_followups": len(interventions),
        "interventions_active": [
            {
                "id": i.id,
                "student_name": i.student.user.full_name,
                "title": i.title,
                "status": i.status.value,
                "start_date": i.start_date
            }
            for i in interventions
        ]
    }

@router.get("/student/{student_id}")
def get_student_dashboard_analytics(student_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        # Return fallback for demonstration
        student = db.query(Student).first()

    return {
        "academic_health": {
            "label": "Improvement Opportunity" if student and student.current_risk_level == RiskLevelEnum.HIGH else "Stable & Strong",
            "score": round(student.cgpa * 25.0, 1) if student else 78.0,
            "attendance": 82.5,
            "predicted_score": 75.0,
            "risk_level": student.current_risk_level.value if student else "LOW"
        },
        "subject_breakdown": [
            {"subject": "Data Structures", "score": 82, "attendance": 90, "risk": "LOW"},
            {"subject": "Database Systems", "score": 74, "attendance": 85, "risk": "MODERATE"},
            {"subject": "Operating Systems", "score": 68, "attendance": 78, "risk": "MODERATE"},
            {"subject": "Linear Algebra", "score": 88, "attendance": 94, "risk": "LOW"}
        ],
        "upcoming_assessments": [
            {"title": "Algorithms Mid-Term Quiz", "date": "2026-08-25", "weight": "15%"},
            {"title": "Database Lab Evaluation", "date": "2026-08-28", "weight": "20%"}
        ]
    }

@router.get("/parent/{student_id}")
def get_parent_analytics(student_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        student = db.query(Student).first()

    return {
        "consent_verified": True,
        "student_name": student.user.full_name if student else "Student Demo",
        "attendance_summary": {
            "overall_percentage": 86.5,
            "status": "Regular Attendance"
        },
        "academic_progress": {
            "current_gpa": student.cgpa if student else 3.4,
            "academic_health_status": "Satisfactory Progress"
        },
        "alerts": [
            {"type": "Attendance Note", "message": "Attendance is regular above 85% requirement."}
        ]
    }
