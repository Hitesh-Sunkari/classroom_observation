import uuid
from datetime import datetime, timezone
from sqlalchemy import (
    Column, String, Integer, Float, Boolean, DateTime, Text, ForeignKey, Enum as SQLEnum, JSON, Table, UniqueConstraint, Index
)
from sqlalchemy.orm import relationship
import enum
from backend.app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

def utc_now():
    return datetime.now(timezone.utc)

class SystemRoleEnum(str, enum.Enum):
    ADMIN = "ADMIN"
    LECTURER = "LECTURER"
    MENTOR = "MENTOR"
    STUDENT = "STUDENT"
    PARENT = "PARENT"

class RiskLevelEnum(str, enum.Enum):
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"

class ModelStatusEnum(str, enum.Enum):
    DEMO = "DEMO"
    TRAINING = "TRAINING"
    CANDIDATE = "CANDIDATE"
    VALIDATED = "VALIDATED"
    CHAMPION = "CHAMPION"
    RETIRED = "RETIRED"

class InterventionStatusEnum(str, enum.Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    NEEDS_FOLLOW_UP = "NEEDS_FOLLOW_UP"
    CANCELLED = "CANCELLED"

class NotificationSeverityEnum(str, enum.Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

# Identity & Access Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    phone = Column(String(50), nullable=True)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now)

    roles = relationship("UserRole", back_populates="user", cascade="all, delete-orphan")
    audit_logs = relationship("AuditLog", back_populates="user")
    
    student_profile = relationship("Student", back_populates="user", uselist=False)
    lecturer_profile = relationship("Lecturer", back_populates="user", uselist=False)
    mentor_profile = relationship("Mentor", back_populates="user", uselist=False)
    parent_profile = relationship("ParentGuardian", back_populates="user", uselist=False)

class Role(Base):
    __tablename__ = "roles"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(String(255), nullable=True)

class UserRole(Base):
    __tablename__ = "user_roles"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    role_name = Column(String(50), nullable=False)

    user = relationship("User", back_populates="roles")

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    action = Column(String(100), nullable=False)
    resource_type = Column(String(100), nullable=False)
    resource_id = Column(String(100), nullable=True)
    details = Column(JSON, nullable=True)
    ip_address = Column(String(50), nullable=True)
    timestamp = Column(DateTime(timezone=True), default=utc_now)

    user = relationship("User", back_populates="audit_logs")

# Academic Structure
class Institution(Base):
    __tablename__ = "institutions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(255), nullable=False)
    code = Column(String(50), unique=True, nullable=False)
    address = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now)

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    institution_id = Column(String(36), ForeignKey("institutions.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False)
    code = Column(String(50), nullable=False)

class Program(Base):
    __tablename__ = "programs"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    department_id = Column(String(36), ForeignKey("departments.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False)
    code = Column(String(50), nullable=False)
    duration_years = Column(Integer, default=4)

class Subject(Base):
    __tablename__ = "subjects"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    department_id = Column(String(36), ForeignKey("departments.id", ondelete="CASCADE"), nullable=False)
    code = Column(String(50), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    credits = Column(Integer, default=3)

# People Entities
class Student(Base):
    __tablename__ = "students"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    student_code = Column(String(50), unique=True, nullable=False, index=True)
    department_id = Column(String(36), ForeignKey("departments.id"), nullable=True)
    program_id = Column(String(36), ForeignKey("programs.id"), nullable=True)
    academic_year = Column(String(20), nullable=False, default="2025-2026")
    current_semester = Column(Integer, nullable=False, default=1)
    cgpa = Column(Float, default=0.0)
    current_risk_level = Column(SQLEnum(RiskLevelEnum), default=RiskLevelEnum.LOW)
    current_risk_score = Column(Float, default=0.0)
    created_at = Column(DateTime(timezone=True), default=utc_now)

    user = relationship("User", back_populates="student_profile")
    enrollments = relationship("StudentEnrollment", back_populates="student")
    attendance_records = relationship("AttendanceRecord", back_populates="student")
    assignment_submissions = relationship("AssignmentSubmission", back_populates="student")
    quiz_results = relationship("QuizResult", back_populates="student")
    internal_assessment_results = relationship("InternalAssessmentResult", back_populates="student")
    examination_results = relationship("ExaminationResult", back_populates="student")
    risk_scores = relationship("RiskScore", back_populates="student")
    interventions = relationship("Intervention", back_populates="student")

class Lecturer(Base):
    __tablename__ = "lecturers"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    staff_code = Column(String(50), unique=True, nullable=False)
    department_id = Column(String(36), ForeignKey("departments.id"), nullable=True)

    user = relationship("User", back_populates="lecturer_profile")

class Mentor(Base):
    __tablename__ = "mentors"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    staff_code = Column(String(50), unique=True, nullable=False)
    department_id = Column(String(36), ForeignKey("departments.id"), nullable=True)

    user = relationship("User", back_populates="mentor_profile")

class ParentGuardian(Base):
    __tablename__ = "parents_guardians"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    consent_given = Column(Boolean, default=True)

    user = relationship("User", back_populates="parent_profile")

class StudentGuardian(Base):
    __tablename__ = "student_guardians"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    parent_id = Column(String(36), ForeignKey("parents_guardians.id", ondelete="CASCADE"), nullable=False)
    relationship_type = Column(String(50), default="PARENT")
    is_authorized = Column(Boolean, default=True)

class StudentMentor(Base):
    __tablename__ = "student_mentors"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    mentor_id = Column(String(36), ForeignKey("mentors.id", ondelete="CASCADE"), nullable=False)

class StudentEnrollment(Base):
    __tablename__ = "student_enrollments"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    subject_id = Column(String(36), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    academic_year = Column(String(20), nullable=False)
    semester = Column(Integer, nullable=False)

    student = relationship("Student", back_populates="enrollments")

class LecturerSubjectAssignment(Base):
    __tablename__ = "lecturer_subject_assignments"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    lecturer_id = Column(String(36), ForeignKey("lecturers.id", ondelete="CASCADE"), nullable=False)
    subject_id = Column(String(36), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    academic_year = Column(String(20), nullable=False)
    semester = Column(Integer, nullable=False)

# Academic Records
class AttendanceRecord(Base):
    __tablename__ = "attendance_records"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    subject_id = Column(String(36), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    date = Column(DateTime, nullable=False, index=True)
    status = Column(String(20), nullable=False) # PRESENT, ABSENT, EXCUSED, LATE
    percentage = Column(Float, nullable=True) # Computed or row-level

    student = relationship("Student", back_populates="attendance_records")

class Assignment(Base):
    __tablename__ = "assignments"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    subject_id = Column(String(36), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    max_marks = Column(Float, default=100.0)
    due_date = Column(DateTime, nullable=False)

class AssignmentSubmission(Base):
    __tablename__ = "assignment_submissions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    assignment_id = Column(String(36), ForeignKey("assignments.id", ondelete="CASCADE"), nullable=False)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    submission_date = Column(DateTime, default=utc_now)
    marks_obtained = Column(Float, nullable=False)
    is_late = Column(Boolean, default=False)

    student = relationship("Student", back_populates="assignment_submissions")

class Quiz(Base):
    __tablename__ = "quizzes"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    subject_id = Column(String(36), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    max_marks = Column(Float, default=100.0)

class QuizResult(Base):
    __tablename__ = "quiz_results"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    quiz_id = Column(String(36), ForeignKey("quizzes.id", ondelete="CASCADE"), nullable=False)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    marks_obtained = Column(Float, nullable=False)

    student = relationship("Student", back_populates="quiz_results")

class InternalAssessment(Base):
    __tablename__ = "internal_assessments"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    subject_id = Column(String(36), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    max_marks = Column(Float, default=100.0)

class InternalAssessmentResult(Base):
    __tablename__ = "internal_assessment_results"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    assessment_id = Column(String(36), ForeignKey("internal_assessments.id", ondelete="CASCADE"), nullable=False)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    marks_obtained = Column(Float, nullable=False)

    student = relationship("Student", back_populates="internal_assessment_results")

class Examination(Base):
    __tablename__ = "examinations"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    subject_id = Column(String(36), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    exam_type = Column(String(50), default="SEMESTER_FINAL")
    max_marks = Column(Float, default=100.0)

class ExaminationResult(Base):
    __tablename__ = "examination_results"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    examination_id = Column(String(36), ForeignKey("examinations.id", ondelete="CASCADE"), nullable=False)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    marks_obtained = Column(Float, nullable=False)

    student = relationship("Student", back_populates="examination_results")

# Dataset Onboarding & Data Quality Engine
class DatasetVersion(Base):
    __tablename__ = "dataset_versions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(255), nullable=False)
    version = Column(String(50), nullable=False)
    source_description = Column(Text, nullable=True)
    is_demo = Column(Boolean, default=False)
    row_count = Column(Integer, default=0)
    column_count = Column(Integer, default=0)
    mapping_config = Column(JSON, nullable=True)
    quality_summary = Column(JSON, nullable=True)
    status = Column(String(50), default="VALIDATED") # UPLOADED, PROFILED, MAPPED, CONFIRMED
    uploaded_at = Column(DateTime(timezone=True), default=utc_now)

class DataQualityIssue(Base):
    __tablename__ = "data_quality_issues"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    dataset_version_id = Column(String(36), ForeignKey("dataset_versions.id", ondelete="CASCADE"), nullable=False)
    issue_type = Column(String(100), nullable=False) # MISSING, INVALID_TYPE, OUT_OF_RANGE, DUPLICATE, ORPHAN_ID
    field_name = Column(String(100), nullable=True)
    affected_rows = Column(Integer, default=0)
    severity = Column(String(20), default="WARNING") # INFO, WARNING, ERROR
    details = Column(Text, nullable=True)

# ML & Models
class MLModelVersion(Base):
    __tablename__ = "ml_model_versions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(255), nullable=False)
    version = Column(String(50), nullable=False)
    task_type = Column(String(50), nullable=False) # REGRESSION, CLASSIFICATION
    target_field = Column(String(100), nullable=False)
    algorithm_name = Column(String(100), nullable=False)
    dataset_version_id = Column(String(36), ForeignKey("dataset_versions.id"), nullable=True)
    status = Column(SQLEnum(ModelStatusEnum), default=ModelStatusEnum.DEMO)
    is_champion = Column(Boolean, default=False)
    hyperparameters = Column(JSON, nullable=True)
    feature_names = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now)

class MLModelMetric(Base):
    __tablename__ = "ml_model_metrics"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    model_version_id = Column(String(36), ForeignKey("ml_model_versions.id", ondelete="CASCADE"), nullable=False)
    metric_name = Column(String(50), nullable=False) # accuracy, recall_high_risk, f1, precision, roc_auc, rmse, mae, r2
    metric_value = Column(Float, nullable=False)
    split_type = Column(String(20), default="TEST") # TRAIN, VALIDATION, TEST

class ModelPrediction(Base):
    __tablename__ = "model_predictions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    model_version_id = Column(String(36), ForeignKey("ml_model_versions.id"), nullable=False)
    predicted_score = Column(Float, nullable=True)
    predicted_risk_level = Column(SQLEnum(RiskLevelEnum), nullable=False)
    risk_probability = Column(Float, nullable=False)
    prediction_timestamp = Column(DateTime(timezone=True), default=utc_now)
    feature_snapshot_timestamp = Column(DateTime(timezone=True), default=utc_now)

class ModelExplanation(Base):
    __tablename__ = "model_explanations"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    prediction_id = Column(String(36), ForeignKey("model_predictions.id", ondelete="CASCADE"), unique=True, nullable=False)
    shap_values = Column(JSON, nullable=False) # {feature_name: shap_val}
    top_positive_factors = Column(JSON, nullable=False)
    top_negative_factors = Column(JSON, nullable=False)
    human_explanation = Column(Text, nullable=False)

# Risk & Interventions
class RiskScore(Base):
    __tablename__ = "risk_scores"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    risk_level = Column(SQLEnum(RiskLevelEnum), nullable=False)
    risk_score = Column(Float, nullable=False)
    trigger_reason = Column(String(255), nullable=True)
    timestamp = Column(DateTime(timezone=True), default=utc_now)

    student = relationship("Student", back_populates="risk_scores")

class Intervention(Base):
    __tablename__ = "interventions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    student_id = Column(String(36), ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    assigned_by_user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    assigned_to_user_id = Column(String(36), ForeignKey("users.id"), nullable=True)
    title = Column(String(255), nullable=False)
    reason = Column(Text, nullable=False)
    intervention_type = Column(String(100), default="ACADEMIC_COUNSELING") # COUNSELING, TUTORING, ATTENDANCE_WARNING, MENTOR_MEETING
    status = Column(SQLEnum(InterventionStatusEnum), default=InterventionStatusEnum.OPEN)
    start_date = Column(DateTime, default=utc_now)
    target_date = Column(DateTime, nullable=True)
    initial_risk_level = Column(SQLEnum(RiskLevelEnum), nullable=False)
    initial_score = Column(Float, nullable=True)
    initial_attendance = Column(Float, nullable=True)
    outcome_risk_level = Column(SQLEnum(RiskLevelEnum), nullable=True)
    outcome_score = Column(Float, nullable=True)
    outcome_attendance = Column(Float, nullable=True)
    outcome_summary = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now)

    student = relationship("Student", back_populates="interventions")
    notes = relationship("InterventionNote", back_populates="intervention", cascade="all, delete-orphan")

class InterventionNote(Base):
    __tablename__ = "intervention_notes"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    intervention_id = Column(String(36), ForeignKey("interventions.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    note_text = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), default=utc_now)

    intervention = relationship("Intervention", back_populates="notes")

# Notifications Engine
class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    severity = Column(SQLEnum(NotificationSeverityEnum), default=NotificationSeverityEnum.INFO)
    reason = Column(String(100), nullable=True)
    related_student_id = Column(String(36), ForeignKey("students.id", ondelete="SET NULL"), nullable=True)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=utc_now)

class SystemSetting(Base):
    __tablename__ = "system_settings"
    
    key = Column(String(100), primary_key=True)
    value = Column(JSON, nullable=False)
    description = Column(String(255), nullable=True)
