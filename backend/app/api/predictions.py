from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.core.deps import get_current_user
from backend.app.models.domain import User, Student, MLModelVersion, ModelStatusEnum
from backend.app.schemas.domain import PredictionResponse
from backend.app.services.feature_service import FeatureService
from backend.app.services.ml_service import MLService
from backend.app.services.risk_service import RiskEngineService

router = APIRouter(prefix="/predictions", tags=["ML Predictions & Explainability"])

@router.post("/predict/{student_id}", response_model=PredictionResponse)
def run_student_prediction(
    student_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Fetch active champion model or active demo model
    active_model = db.query(MLModelVersion).filter(
        (MLModelVersion.is_champion == True) | (MLModelVersion.status == ModelStatusEnum.DEMO)
    ).first()

    if not active_model:
        # Fallback dummy model version
        active_model = MLModelVersion(
            id="demo-model-v1",
            name="Synthetic Demo Model",
            version="v1.0-demo",
            task_type="REGRESSION",
            target_field="final_score",
            algorithm_name="XGBoost Regressor + Random Forest",
            status=ModelStatusEnum.DEMO,
            is_champion=False
        )

    # Extract dynamic feature snapshot
    features = FeatureService.extract_student_features(db, student_id)
    
    # Run prediction & SHAP explanation
    pred_res = MLService.predict_student_risk(db, student_id, features, active_model)

    # Evaluate risk transition & cooldown anti-spam
    RiskEngineService.evaluate_student_risk(
        db=db,
        student=student,
        new_risk_level=pred_res["predicted_risk_level"],
        new_risk_score=pred_res["risk_probability"] * 100.0,
        trigger_reason="Model inference prediction update"
    )

    return pred_res
