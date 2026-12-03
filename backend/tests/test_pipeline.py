import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.services.onboarding_service import DatasetOnboardingService
from backend.app.services.feature_service import FeatureService
from backend.app.services.recommendation_service import RecommendationEngineService
import pandas as pd

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "HEALTHY"

def test_dataset_profiling():
    csv_data = b"student_id,attendance,quiz,final_score\nSTU-101,85.0,75.0,82.0\nSTU-102,60.0,50.0,58.0"
    profile = DatasetOnboardingService.profile_dataset("test.csv", csv_data)
    assert profile["row_count"] == 2
    assert profile["column_count"] == 4
    assert profile["quality_score"] > 80.0

def test_feature_availability_report():
    df = pd.DataFrame({
        "student_id": ["STU-101", "STU-102"],
        "attendance_percentage": [85.0, 60.0],
        "quiz_avg_score": [75.0, 50.0],
        "final_score": [82.0, 58.0]
    })
    report = FeatureService.generate_feature_availability_report(df, target_field="final_score")
    assert report["ready_for_training"] == True
    assert "attendance_percentage" in report["available_features"]
    assert "final_score" not in report["available_features"] # Leakage guard check

def test_recommendation_engine():
    features = {
        "attendance_percentage": 58.0,
        "internal_assessment_score": 50.0,
        "consecutive_absences": 3
    }
    recs = RecommendationEngineService.generate_recommendations(features, risk_level="HIGH")
    assert len(recs) >= 2
    assert recs[0]["category"] == "ATTENDANCE"
    assert recs[0]["priority"] == "HIGH"
