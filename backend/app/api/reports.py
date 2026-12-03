from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
import io
import csv
from backend.app.core.database import get_db
from backend.app.core.deps import get_current_user
from backend.app.models.domain import Student, Intervention, User

router = APIRouter(prefix="/reports", tags=["Report Generation"])

@router.get("/at-risk/csv")
def export_at_risk_students_csv(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    students = db.query(Student).join(User).all()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Student Code", "Full Name", "Email", "Academic Year", "Semester", "Risk Level", "Risk Score", "CGPA"])

    for s in students:
        writer.writerow([
            s.student_code,
            s.user.full_name,
            s.user.email,
            s.academic_year,
            s.current_semester,
            s.current_risk_level.value,
            s.current_risk_score,
            s.cgpa
        ])

    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=at_risk_students_report.csv"}
    )

@router.get("/interventions/csv")
def export_interventions_csv(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    interventions = db.query(Intervention).all()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Intervention ID", "Student Code", "Title", "Type", "Status", "Initial Risk", "Outcome Risk", "Start Date", "Summary"])

    for i in interventions:
        writer.writerow([
            i.id,
            i.student.student_code if i.student else "N/A",
            i.title,
            i.intervention_type,
            i.status.value,
            i.initial_risk_level.value,
            i.outcome_risk_level.value if i.outcome_risk_level else "N/A",
            i.start_date.strftime("%Y-%m-%d") if i.start_date else "",
            i.outcome_summary or ""
        ])

    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=intervention_outcomes_report.csv"}
    )
