from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from backend.app.models.domain import SystemRoleEnum, RiskLevelEnum, ModelStatusEnum, InterventionStatusEnum, NotificationSeverityEnum

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: Dict[str, Any]

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    phone: Optional[str] = None
    role: SystemRoleEnum

class UserResponse(BaseModel):
    id: str
    email: str
    full_name: str
    phone: Optional[str] = None
    is_active: bool
    roles: List[str]
    created_at: datetime

    class Config:
        from_attributes = True

# Student & Academic Schemas
class StudentResponse(BaseModel):
    id: str
    student_code: str
    full_name: str
    email: str
    academic_year: str
    current_semester: int
    cgpa: float
    current_risk_level: RiskLevelEnum
    current_risk_score: float
    department_name: Optional[str] = "Computer Science & Engineering"
    program_name: Optional[str] = "B.Tech Computer Science"

    class Config:
        from_attributes = True

# Dataset Onboarding & Column Mapping Schemas
class ColumnMappingRequest(BaseModel):
    dataset_version_id: str
    target_field: str = "final_score" # or risk_level
    mappings: Dict[str, str] # {source_column: canonical_field}

class DatasetProfileResponse(BaseModel):
    dataset_version_id: str
    name: str
    version: str
    row_count: int
    column_count: int
    detected_columns: List[Dict[str, Any]] # [{name, data_type, missing_pct, unique_count, sample_values, suggested_mapping}]
    duplicate_rows: int
    quality_score: float

class DatasetValidationPreviewResponse(BaseModel):
    dataset_version_id: str
    target_field: str
    is_valid: bool
    missing_required_fields: List[str]
    preview_records: List[Dict[str, Any]]
    quality_issues: List[Dict[str, Any]]
    summary: Dict[str, Any]

# Feature Engine Schemas
class FeatureAvailabilityReport(BaseModel):
    dataset_id: str
    available_features: List[str]
    unavailable_features: List[str]
    feature_completeness_pct: Dict[str, float]
    leakage_warnings: List[str]
    ready_for_training: bool
    recommendations: List[str]

# Prediction & SHAP Schemas
class ModelExplanationResponse(BaseModel):
    shap_values: Dict[str, float]
    top_positive_factors: List[Dict[str, Any]]
    top_negative_factors: List[Dict[str, Any]]
    human_explanation: str

class PredictionResponse(BaseModel):
    prediction_id: str
    student_id: str
    predicted_score: Optional[float]
    predicted_risk_level: RiskLevelEnum
    risk_probability: float
    model_version: str
    model_status: ModelStatusEnum
    is_demo: bool
    prediction_timestamp: datetime
    explanation: ModelExplanationResponse

    model_config = {"protected_namespaces": ()}

# Risk & Recommendation Schemas
class RecommendationItem(BaseModel):
    category: str
    priority: str # HIGH, MEDIUM, LOW
    title: str
    description: str
    evidence: str

# Intervention Schemas
class InterventionCreate(BaseModel):
    student_id: str
    title: str
    reason: str
    intervention_type: str = "ACADEMIC_COUNSELING"
    assigned_to_user_id: Optional[str] = None
    target_date: Optional[datetime] = None

class InterventionNoteCreate(BaseModel):
    note_text: str

class InterventionOutcomeUpdate(BaseModel):
    status: InterventionStatusEnum
    outcome_summary: str
    outcome_risk_level: Optional[RiskLevelEnum] = None
    outcome_score: Optional[float] = None
    outcome_attendance: Optional[float] = None

class InterventionResponse(BaseModel):
    id: str
    student_id: str
    student_name: str
    student_code: str
    assigned_by_name: str
    assigned_to_name: Optional[str]
    title: str
    reason: str
    intervention_type: str
    status: InterventionStatusEnum
    initial_risk_level: RiskLevelEnum
    initial_score: Optional[float]
    initial_attendance: Optional[float]
    outcome_risk_level: Optional[RiskLevelEnum]
    outcome_score: Optional[float]
    outcome_attendance: Optional[float]
    outcome_summary: Optional[str]
    notes: List[Dict[str, Any]] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Notification Schemas
class NotificationResponse(BaseModel):
    id: str
    title: str
    message: str
    severity: NotificationSeverityEnum
    reason: Optional[str]
    related_student_id: Optional[str]
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Model Registry / Monitoring Schemas
class MLModelVersionResponse(BaseModel):
    id: str
    name: str
    version: str
    task_type: str
    target_field: str
    algorithm_name: str
    status: ModelStatusEnum
    is_champion: bool
    dataset_version_name: Optional[str]
    metrics: Dict[str, float]
    hyperparameters: Optional[Dict[str, Any]]
    created_at: datetime

    class Config:
        from_attributes = True
