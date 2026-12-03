from datetime import datetime, timedelta, timezone
from typing import Dict, Any, Optional, Tuple
from sqlalchemy.orm import Session
from backend.app.models.domain import Student, RiskScore, RiskLevelEnum, utc_now
from backend.app.services.notification_service import NotificationService

class RiskEngineService:
    COOLDOWN_HOURS = 24

    @staticmethod
    def evaluate_student_risk(
        db: Session,
        student: Student,
        new_risk_level: RiskLevelEnum,
        new_risk_score: float,
        trigger_reason: str
    ) -> Tuple[bool, str]:
        """
        Evaluates risk state transitions, applies cooldown & anti-spam rules,
        and triggers notifications if risk escalates.
        """
        old_risk_level = student.current_risk_level
        risk_changed = (old_risk_level != new_risk_level)
        
        # Check last risk score entry for cooldown
        last_score = db.query(RiskScore).filter(
            RiskScore.student_id == student.id
        ).order_by(RiskScore.timestamp.desc()).first()

        in_cooldown = False
        if last_score and last_score.timestamp:
            elapsed = (utc_now() - last_score.timestamp).total_seconds() / 3600.0
            if elapsed < RiskEngineService.COOLDOWN_HOURS and not risk_changed:
                in_cooldown = True

        # Update student current risk state
        student.current_risk_level = new_risk_level
        student.current_risk_score = new_risk_score

        # Log risk score history
        if not in_cooldown or risk_changed:
            score_rec = RiskScore(
                student_id=student.id,
                risk_level=new_risk_level,
                risk_score=new_risk_score,
                trigger_reason=trigger_reason,
                timestamp=utc_now()
            )
            db.add(score_rec)
            db.commit()

        # Trigger notification on escalation (e.g. LOW -> MODERATE or MODERATE -> HIGH)
        notification_sent = False
        if risk_changed:
            severity = "INFO"
            if new_risk_level == RiskLevelEnum.HIGH:
                severity = "HIGH"
            elif new_risk_level == RiskLevelEnum.MODERATE:
                severity = "WARNING"
                
            msg = f"Academic risk level for student {student.user.full_name} changed from {old_risk_level.value} to {new_risk_level.value}. Reason: {trigger_reason}"
            
            # Notify student
            NotificationService.create_notification(
                db=db,
                user_id=student.user_id,
                title=f"Academic Performance Alert: {new_risk_level.value} Risk",
                message=msg,
                severity=severity,
                reason="RISK_TRANSITION",
                related_student_id=student.id
            )
            notification_sent = True

        return risk_changed, trigger_reason
