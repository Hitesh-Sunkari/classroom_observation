from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from backend.app.core.database import get_db
from backend.app.core.deps import get_current_user
from backend.app.models.domain import Student, User, ModelPrediction, ModelExplanation, Intervention, AttendanceRecord, QuizResult, InternalAssessmentResult
from backend.app.services.feature_service import FeatureService
from backend.app.services.recommendation_service import RecommendationEngineService
from backend.app.schemas.domain import StudentResponse

router = APIRouter(prefix="/students", tags=["Students & Student 360"])

@router.get("", response_model=List[StudentResponse])
def get_students(
    search: Optional[str] = Query(None),
    risk_level: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Student).join(User)
    
    if search:
        term = f"%{search}%"
        query = query.filter((Student.student_code.ilike(term)) | (User.full_name.ilike(term)))
        
    if risk_level:
        query = query.filter(Student.current_risk_level == risk_level.upper())
        
    students = query.limit(100).all()
    
    res = []
    for s in students:
        res.append({
            "id": s.id,
            "student_code": s.student_code,
            "full_name": s.user.full_name,
            "email": s.user.email,
            "academic_year": s.academic_year,
            "current_semester": s.current_semester,
            "cgpa": s.cgpa,
            "current_risk_level": s.current_risk_level,
            "current_risk_score": s.current_risk_score,
            "department_name": "Computer Science & Engineering",
            "program_name": "B.Tech Computer Science"
        })
    return res

@router.get("/{student_id}/360")
def get_student_360(student_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Complete Student 360 Degree Profile API
    """
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
        
    features = FeatureService.extract_student_features(db, student_id)
    
    # Latest prediction & explanation
    latest_pred = db.query(ModelPrediction).filter(
        ModelPrediction.student_id == student_id
    ).order_by(ModelPrediction.prediction_timestamp.desc()).first()
    
    explanation = None
    if latest_pred:
        exp_rec = db.query(ModelExplanation).filter(ModelExplanation.prediction_id == latest_pred.id).first()
        if exp_rec:
            explanation = {
                "shap_values": exp_rec.shap_values,
                "top_positive_factors": exp_rec.top_positive_factors,
                "top_negative_factors": exp_rec.top_negative_factors,
                "human_explanation": exp_rec.human_explanation
            }
            
    # Practical Recommendations
    recommendations = RecommendationEngineService.generate_recommendations(features, student.current_risk_level.value)

    # Interventions list
    interventions = db.query(Intervention).filter(Intervention.student_id == student_id).order_by(Intervention.created_at.desc()).all()
    interventions_data = []
    for i in interventions:
        interventions_data.append({
            "id": i.id,
            "title": i.title,
            "reason": i.reason,
            "status": i.status.value,
            "initial_risk": i.initial_risk_level.value,
            "outcome_risk": i.outcome_risk_level.value if i.outcome_risk_level else None,
            "outcome_summary": i.outcome_summary,
            "created_at": i.created_at
        })

    # Academic Timeline (synthetic trajectory for charts)
    timeline = [
        {"period": "Sem 1", "gpa": 3.6, "attendance": 92.0, "score": 85.0},
        {"period": "Sem 2", "gpa": 3.4, "attendance": 88.0, "score": 80.0},
        {"period": "Sem 3", "gpa": round(student.cgpa, 2), "attendance": features.get("attendance_percentage", 85.0), "score": features.get("internal_assessment_score", 75.0)}
    ]

    return {
        "student_info": {
            "id": student.id,
            "student_code": student.student_code,
            "full_name": student.user.full_name,
            "email": student.user.email,
            "academic_year": student.academic_year,
            "current_semester": student.current_semester,
            "cgpa": student.cgpa,
            "current_risk_level": student.current_risk_level.value,
            "current_risk_score": student.current_risk_score
        },
        "features": features,
        "prediction": {
            "predicted_score": latest_pred.predicted_score if latest_pred else 74.5,
            "predicted_risk_level": latest_pred.predicted_risk_level.value if latest_pred else student.current_risk_level.value,
            "risk_probability": latest_pred.risk_probability if latest_pred else 0.45,
            "is_demo": True,
            "explanation": explanation
        },
        "recommendations": recommendations,
        "interventions": interventions_data,
        "timeline": timeline
    }
