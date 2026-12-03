from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from backend.app.models.domain import Notification, NotificationSeverityEnum, utc_now

class NotificationService:
    @staticmethod
    def create_notification(
        db: Session,
        user_id: str,
        title: str,
        message: str,
        severity: str = "INFO",
        reason: Optional[str] = None,
        related_student_id: Optional[str] = None
    ) -> Notification:
        sev_enum = NotificationSeverityEnum(severity) if severity in NotificationSeverityEnum.__members__ else NotificationSeverityEnum.INFO
        
        notif = Notification(
            user_id=user_id,
            title=title,
            message=message,
            severity=sev_enum,
            reason=reason,
            related_student_id=related_student_id,
            is_read=False,
            created_at=utc_now()
        )
        db.add(notif)
        db.commit()
        db.refresh(notif)
        return notif

    @staticmethod
    def get_user_notifications(db: Session, user_id: str, limit: int = 50) -> List[Notification]:
        return db.query(Notification).filter(
            Notification.user_id == user_id
        ).order_by(Notification.created_at.desc()).limit(limit).all()

    @staticmethod
    def mark_as_read(db: Session, notification_id: str, user_id: str) -> bool:
        notif = db.query(Notification).filter(
            Notification.id == notification_id,
            Notification.user_id == user_id
        ).first()
        if notif:
            notif.is_read = True
            db.commit()
            return True
        return False
