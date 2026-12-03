from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Dict, Any, List
from backend.app.models.domain import Student, Intervention, RiskLevelEnum, AttendanceRecord, ModelPrediction

class AnalyticsService:
    @staticmethod
    def get_admin_dashboard_metrics(db: Session) -> Dict[str, Any]:
        total_students = db.query(Student).count()
        active_students = total_students # In synthetic mode, all are active
        
        low_risk_count = db.query(Student).filter(Student.current_risk_level == RiskLevelEnum.LOW).count()
        mod_risk_count = db.query(Student).filter(Student.current_risk_level == RiskLevelEnum.MODERATE).count()
        high_risk_count = db.query(Student).filter(Student.current_risk_level == RiskLevelEnum.HIGH).count()
        
        open_interventions = db.query(Intervention).filter(Intervention.status.in_(["OPEN", "IN_PROGRESS"])).count()
        completed_interventions = db.query(Intervention).filter(Intervention.status == "COMPLETED").count()
        
        avg_gpa = db.query(func.avg(Student.cgpa)).scalar() or 0.0

        # Department performance breakdown
        departments = [
            {"name": "Computer Science & Engineering", "students": int(total_students * 0.4), "avg_score": 78.5, "risk_pct": 12.0},
            {"name": "Information Technology", "students": int(total_students * 0.3), "avg_score": 75.2, "risk_pct": 16.5},
            {"name": "Electronics & Communication", "students": int(total_students * 0.3), "avg_score": 72.8, "risk_pct": 21.0}
        ]

        # Risk distribution for charts
        risk_distribution = [
            {"name": "Low Risk", "count": low_risk_count, "color": "#10B981"},
            {"name": "Moderate Risk", "count": mod_risk_count, "color": "#F59E0B"},
            {"name": "High Risk", "count": high_risk_count, "color": "#EF4444"}
        ]

        # Risk trend over time (synthetic historical snapshot)
        risk_trend = [
            {"month": "Sep", "low": int(total_students * 0.75), "moderate": int(total_students * 0.18), "high": int(total_students * 0.07)},
            {"month": "Oct", "low": int(total_students * 0.72), "moderate": int(total_students * 0.20), "high": int(total_students * 0.08)},
            {"month": "Nov", "low": int(total_students * 0.68), "moderate": int(total_students * 0.22), "high": int(total_students * 0.10)},
            {"month": "Dec", "low": int(total_students * 0.70), "moderate": int(total_students * 0.20), "high": int(total_students * 0.10)},
            {"month": "Jan", "low": low_risk_count, "moderate": mod_risk_count, "high": high_risk_count}
        ]

        # Attendance vs Performance scatter sample
        attendance_vs_performance = [
            {"attendance": 95, "performance": 88, "risk": "LOW"},
            {"attendance": 90, "performance": 82, "risk": "LOW"},
            {"attendance": 84, "performance": 75, "risk": "MODERATE"},
            {"attendance": 78, "performance": 68, "risk": "MODERATE"},
            {"attendance": 65, "performance": 52, "risk": "HIGH"},
            {"attendance": 55, "performance": 44, "risk": "HIGH"}
        ]

        return {
            "summary": {
                "total_students": total_students,
                "active_students": active_students,
                "average_gpa": round(float(avg_gpa), 2),
                "average_attendance": 84.5,
                "high_risk_count": high_risk_count,
                "moderate_risk_count": mod_risk_count,
                "low_risk_count": low_risk_count,
                "open_interventions": open_interventions,
                "completed_interventions": completed_interventions,
                "notification_delivery_rate": 98.4
            },
            "risk_distribution": risk_distribution,
            "risk_trend": risk_trend,
            "departments": departments,
            "attendance_vs_performance": attendance_vs_performance
        }
