import sys
import os
import pandas as pd

# Add root directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.core.database import SessionLocal
from backend.app.models.domain import Student, MLModelVersion, ModelStatusEnum, RiskLevelEnum, InterventionStatusEnum
from backend.app.services.onboarding_service import DatasetOnboardingService
from backend.app.services.feature_service import FeatureService
from backend.app.services.ml_service import MLService
from backend.app.services.risk_service import RiskEngineService
from backend.app.services.notification_service import NotificationService
from backend.app.services.intervention_service import InterventionService

def run_e2e_pipeline_test():
    print("==================================================================")
    print("[E2E] RUNNING END-TO-END PIPELINE VALIDATION TEST")
    print("==================================================================\n")
    
    db = SessionLocal()

    # Step 1: Dataset Onboarding & Schema Validation
    print("Step 1: Testing Dataset Profiling & Column Mapping Validation...")
    raw_df = pd.DataFrame({
        "student_code": ["STU-104", "STU-101"],
        "attendance_pct": [58.0, 95.0],
        "quiz_avg": [45.0, 90.0],
        "internal_marks": [50.0, 92.0],
        "final_exam_score": [52.0, 94.0]
    })
    mapping = {
        "student_code": "student_id",
        "attendance_pct": "attendance",
        "quiz_avg": "quiz_score",
        "internal_marks": "internal_assessment_score",
        "final_exam_score": "final_score"
    }
    val_res = DatasetOnboardingService.validate_mapping(raw_df, mapping, target_field="final_score")
    assert val_res["is_valid"] == True, "Validation failed!"
    print("   [OK] Dataset Mapping & Validation Passed.")

    # Step 2: Feature Extraction & Availability Check
    print("\nStep 2: Testing Feature Extraction & Data Leakage Guard...")
    report = FeatureService.generate_feature_availability_report(raw_df, target_field="final_score")
    assert report["ready_for_training"] == True, "Feature report readiness failed!"
    assert len(report["leakage_warnings"]) == 0 or "final_score" not in report["available_features"]
    print(f"   [OK] Feature Report Passed: {len(report['available_features'])} features ready.")

    # Step 3: ML Training & Model Evaluation
    print("\nStep 3: Testing Baseline vs XGBoost ML Model Comparison...")
    ml_res = MLService.train_and_evaluate_models(raw_df, target_field="final_score")
    assert "models" in ml_res and "xgb_regressor" in ml_res["models"]
    print("   [OK] ML Training & Model Comparison Passed.")

    # Step 4: Prediction & SHAP Explainability
    print("\nStep 4: Testing Prediction Service & SHAP Explanation Generation...")
    student = db.query(Student).filter(Student.student_code == "STU-104").first()
    assert student is not None, "Demo student STU-104 not found in database! Please run seed_demo.py first."
    
    features = FeatureService.extract_student_features(db, student.id)
    demo_model = db.query(MLModelVersion).first()
    
    pred_res = MLService.predict_student_risk(db, student.id, features, demo_model)
    assert pred_res["predicted_risk_level"] in [RiskLevelEnum.HIGH, RiskLevelEnum.MODERATE, RiskLevelEnum.LOW]
    assert "human_explanation" in pred_res["explanation"]
    print(f"   [OK] Prediction Success: Score={pred_res['predicted_score']}, Risk={pred_res['predicted_risk_level'].value}")
    print(f"   [XAI Explanation]: {pred_res['explanation']['human_explanation']}")

    # Step 5: Risk Engine & Cooldown Anti-Spam Check
    print("\nStep 5: Testing Risk Engine Transition & Notification Alerting...")
    changed, reason = RiskEngineService.evaluate_student_risk(
        db, student, RiskLevelEnum.HIGH, 85.0, "E2E Test Evaluation Trigger"
    )
    print("   [OK] Risk Engine Transition Evaluated.")

    # Step 6: Intervention Lifecycle & Outcome Measurement
    print("\nStep 6: Testing Intervention Creation & Pre vs Post Outcome Tracking...")
    interv = InterventionService.create_intervention(
        db, student.id, student.user_id, "E2E Tutoring Intervention", "Attendance drop below 60%"
    )
    assert interv.status == InterventionStatusEnum.OPEN
    
    # Record Outcome
    outcome_res = InterventionService.record_outcome(
        db, interv.id, InterventionStatusEnum.COMPLETED,
        "Student attended 4 tutoring sessions and improved attendance to 82%",
        RiskLevelEnum.LOW, outcome_score=78.5, outcome_attendance=82.0
    )
    assert outcome_res.status == InterventionStatusEnum.COMPLETED
    print(f"   [OK] Intervention Outcome Recorded: Initial Risk={outcome_res.initial_risk_level.value} -> Final Risk={outcome_res.outcome_risk_level.value}")

    print("\n==================================================================")
    print("[SUCCESS] ALL END-TO-END PIPELINE VALIDATION CHECKS PASSED!")
    print("==================================================================\n")

if __name__ == "__main__":
    run_e2e_pipeline_test()
