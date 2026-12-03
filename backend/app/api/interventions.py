from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.app.core.database import get_db
from backend.app.core.deps import get_current_user
from backend.app.models.domain import User, SystemRoleEnum, Intervention, InterventionStatusEnum, RiskLevelEnum
from backend.app.schemas.domain import InterventionCreate, InterventionNoteCreate, InterventionOutcomeUpdate, InterventionResponse
from backend.app.services.intervention_service import InterventionService

router = APIRouter(prefix="/interventions", tags=["Intervention Management"])

@router.post("", response_model=InterventionResponse)
def create_intervention(
    payload: InterventionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        interv = InterventionService.create_intervention(
            db=db,
            student_id=payload.student_id,
            assigned_by_user_id=current_user.id,
            title=payload.title,
            reason=payload.reason,
            intervention_type=payload.intervention_type,
            assigned_to_user_id=payload.assigned_to_user_id,
            target_date=payload.target_date
        )
        return {
            "id": interv.id,
            "student_id": interv.student_id,
            "student_name": interv.student.user.full_name,
            "student_code": interv.student.student_code,
            "assigned_by_name": current_user.full_name,
            "assigned_to_name": current_user.full_name,
            "title": interv.title,
            "reason": interv.reason,
            "intervention_type": interv.intervention_type,
            "status": interv.status,
            "initial_risk_level": interv.initial_risk_level,
            "initial_score": interv.initial_score,
            "initial_attendance": interv.initial_attendance,
            "outcome_risk_level": interv.outcome_risk_level,
            "outcome_score": interv.outcome_score,
            "outcome_attendance": interv.outcome_attendance,
            "outcome_summary": interv.outcome_summary,
            "notes": [],
            "created_at": interv.created_at,
            "updated_at": interv.updated_at
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{intervention_id}/notes")
def add_intervention_note(
    intervention_id: str,
    payload: InterventionNoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    note = InterventionService.add_note(db, intervention_id, current_user.id, payload.note_text)
    return {"status": "SUCCESS", "note_id": note.id, "created_at": note.created_at}

@router.post("/{intervention_id}/outcome")
def record_intervention_outcome(
    intervention_id: str,
    payload: InterventionOutcomeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    interv = InterventionService.record_outcome(
        db=db,
        intervention_id=intervention_id,
        status=payload.status,
        outcome_summary=payload.outcome_summary,
        outcome_risk_level=payload.outcome_risk_level,
        outcome_score=payload.outcome_score,
        outcome_attendance=payload.outcome_attendance
    )
    return {"status": "SUCCESS", "message": "Intervention outcome successfully recorded."}
