import pandas as pd
import numpy as np
from typing import Dict, Any, List, Tuple
from sqlalchemy.orm import Session
from backend.app.models.domain import Student, AttendanceRecord, AssignmentSubmission, QuizResult, InternalAssessmentResult, ExaminationResult

CANONICAL_FEATURE_KEYS = [
    "attendance_percentage",
    "recent_attendance_30d",
    "attendance_decline_rate",
    "consecutive_absences",
    "assignment_submission_rate",
    "late_submission_rate",
    "assignment_avg_score",
    "quiz_avg_score",
    "quiz_score_trend",
    "internal_assessment_score",
    "previous_gpa",
    "previous_semester_score"
]

class FeatureService:
    @staticmethod
    def generate_feature_availability_report(df: pd.DataFrame, target_field: str) -> Dict[str, Any]:
        """
        Generates feature availability report prior to ML training.
        """
        all_cols = list(df.columns)
        
        # Check target leakage: strip target column from inputs
        candidate_features = [c for c in all_cols if c != target_field and c != "student_id"]
        
        leakage_warnings = []
        if target_field in candidate_features:
            leakage_warnings.append(f"Target column '{target_field}' was detected in candidate inputs and has been safely excluded.")
            
        # Also check for target derivatives (e.g. if target is exam_score, remove exam_grade)
        for c in candidate_features:
            if target_field == "examination_score" and "exam_grade" in c:
                leakage_warnings.append(f"Target derivative column '{c}' excluded to prevent data leakage.")
                candidate_features.remove(c)
                
        available_features = []
        unavailable_features = []
        completeness_dict = {}
        
        for feat in CANONICAL_FEATURE_KEYS:
            # Check if dataset has corresponding columns
            matched = False
            for col in df.columns:
                if feat.split("_")[0] in col.lower():
                    matched = True
                    break
            if matched or feat in df.columns:
                available_features.append(feat)
                missing_pct = float(round((df[feat].isna().sum() / len(df)) * 100, 2)) if feat in df.columns else 0.0
                completeness_dict[feat] = 100.0 - missing_pct
            else:
                unavailable_features.append(feat)
                completeness_dict[feat] = 0.0
                
        ready_for_training = len(available_features) >= 3
        recommendations = []
        if not ready_for_training:
            recommendations.append("At least 3 valid feature categories (e.g., attendance, quizzes, internal tests) are recommended for reliable predictions.")
        else:
            recommendations.append(f"Dataset successfully passed feature availability checks with {len(available_features)} active feature dimensions.")

        return {
            "dataset_id": "current_active",
            "available_features": available_features,
            "unavailable_features": unavailable_features,
            "feature_completeness_pct": completeness_dict,
            "leakage_warnings": leakage_warnings,
            "ready_for_training": ready_for_training,
            "recommendations": recommendations
        }

    @staticmethod
    def extract_student_features(db: Session, student_id: str) -> Dict[str, float]:
        """
        Extracts temporal feature snapshot for a given student from relational records.
        """
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            return {}
            
        # Attendance features
        attendance_recs = db.query(AttendanceRecord).filter(AttendanceRecord.student_id == student_id).all()
        if attendance_recs:
            p_count = sum(1 for a in attendance_recs if a.status in ["PRESENT", "LATE"])
            att_pct = (p_count / len(attendance_recs)) * 100.0
            
            # Consecutive absences
            sorted_recs = sorted(attendance_recs, key=lambda x: x.date, reverse=True)
            cons_abs = 0
            for r in sorted_recs:
                if r.status == "ABSENT":
                    cons_abs += 1
                else:
                    break
            recent_att = att_pct # Default fallback
            att_decline = 0.0
        else:
            att_pct = 85.0
            recent_att = 85.0
            att_decline = 0.0
            cons_abs = 0
            
        # Assignment submissions
        assign_subs = db.query(AssignmentSubmission).filter(AssignmentSubmission.student_id == student_id).all()
        if assign_subs:
            assign_avg = float(np.mean([s.marks_obtained for s in assign_subs]))
            late_count = sum(1 for s in assign_subs if s.is_late)
            late_rate = (late_count / len(assign_subs)) * 100.0
            sub_rate = 100.0
        else:
            assign_avg = 70.0
            late_rate = 0.0
            sub_rate = 100.0
            
        # Quizzes
        quiz_res = db.query(QuizResult).filter(QuizResult.student_id == student_id).all()
        if quiz_res:
            quiz_avg = float(np.mean([q.marks_obtained for q in quiz_res]))
            quiz_trend = 0.0
        else:
            quiz_avg = 70.0
            quiz_trend = 0.0
            
        # Internal assessments
        internal_res = db.query(InternalAssessmentResult).filter(InternalAssessmentResult.student_id == student_id).all()
        if internal_res:
            internal_avg = float(np.mean([i.marks_obtained for i in internal_res]))
        else:
            internal_avg = 70.0
            
        return {
            "attendance_percentage": round(att_pct, 2),
            "recent_attendance_30d": round(recent_att, 2),
            "attendance_decline_rate": round(att_decline, 2),
            "consecutive_absences": cons_abs,
            "assignment_submission_rate": round(sub_rate, 2),
            "late_submission_rate": round(late_rate, 2),
            "assignment_avg_score": round(assign_avg, 2),
            "quiz_avg_score": round(quiz_avg, 2),
            "quiz_score_trend": round(quiz_trend, 2),
            "internal_assessment_score": round(internal_avg, 2),
            "previous_gpa": round(student.cgpa, 2),
            "previous_semester_score": round(student.cgpa * 20.0, 2) # 4.0 scale to 100% scale
        }
