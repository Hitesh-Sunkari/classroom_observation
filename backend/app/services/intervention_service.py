from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from backend.app.models.domain import (
    Intervention, InterventionNote, Student, User, RiskLevelEnum,
    InterventionStatusEnum, utc_now
)

class InterventionService:
    @staticmethod
    def create_intervention(
        db: Session,
        student_id: str,
        assigned_by_user_id: str,
        title: str,
        reason: str,
        intervention_type: str = "ACADEMIC_COUNSELING",
        assigned_to_user_id: Optional[str] = None,
        target_date: Optional[Any] = None
    ) -> Intervention:
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            raise ValueError("Student not found")

        # Snapshot current performance before intervention
        intervention = Intervention(
            student_id=student.id,
            assigned_by_user_id=assigned_by_user_id,
            assigned_to_user_id=assigned_to_user_id or assigned_by_user_id,
            title=title,
            reason=reason,
            intervention_type=intervention_type,
            status=InterventionStatusEnum.OPEN,
            start_date=utc_now(),
            target_date=target_date,
            initial_risk_level=student.current_risk_level,
            initial_score=student.cgpa * 25.0, # Approximate score
            initial_attendance=85.0,
            created_at=utc_now()
        )
        db.add(intervention)
        db.commit()
        db.refresh(intervention)
        return intervention

    @staticmethod
    def add_note(db: Session, intervention_id: str, user_id: str, note_text: str) -> InterventionNote:
        note = InterventionNote(
            intervention_id=intervention_id,
            user_id=user_id,
            note_text=note_text,
            created_at=utc_now()
        )
        db.add(note)
        db.commit()
        db.refresh(note)
        return note

    @staticmethod
    def record_outcome(
        db: Session,
        intervention_id: str,
        status: InterventionStatusEnum,
        outcome_summary: str,
        outcome_risk_level: Optional[RiskLevelEnum] = None,
        outcome_score: Optional[float] = None,
        outcome_attendance: Optional[float] = None
    ) -> Intervention:
        intervention = db.query(Intervention).filter(Intervention.id == intervention_id).first()
        if not intervention:
            raise ValueError("Intervention not found")

        intervention.status = status
        intervention.outcome_summary = outcome_summary
        if outcome_risk_level:
            intervention.outcome_risk_level = outcome_risk_level
        if outcome_score is not None:
            intervention.outcome_score = outcome_score
        if outcome_attendance is not None:
            intervention.outcome_attendance = outcome_attendance
            
        intervention.updated_at = utc_now()
        db.commit()
        db.refresh(intervention)
        return intervention

    @staticmethod
    def get_interventions_by_student(db: Session, student_id: str) -> List[Intervention]:
        return db.query(Intervention).filter(
            Intervention.student_id == student_id
        ).order_by(Intervention.created_at.desc()).all()
