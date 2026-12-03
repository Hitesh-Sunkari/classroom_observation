import pandas as pd
import numpy as np
import io
import json
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from backend.app.models.domain import DatasetVersion, DataQualityIssue, AuditLog, utc_now

CANONICAL_FIELDS = {
    "student_id": {"label": "Student ID / Code", "required": True, "type": "string"},
    "academic_year": {"label": "Academic Year", "required": False, "type": "string"},
    "semester": {"label": "Semester", "required": False, "type": "integer"},
    "department": {"label": "Department", "required": False, "type": "string"},
    "program": {"label": "Program", "required": False, "type": "string"},
    "subject": {"label": "Subject Code/Name", "required": False, "type": "string"},
    "attendance": {"label": "Attendance Percentage (%)", "required": False, "type": "float"},
    "assignment_score": {"label": "Average Assignment Score", "required": False, "type": "float"},
    "assignment_completion": {"label": "Assignment Completion Rate (%)", "required": False, "type": "float"},
    "quiz_score": {"label": "Average Quiz Score", "required": False, "type": "float"},
    "lab_score": {"label": "Laboratory Score", "required": False, "type": "float"},
    "internal_assessment_score": {"label": "Internal Assessment Score", "required": False, "type": "float"},
    "examination_score": {"label": "Examination Score", "required": False, "type": "float"},
    "previous_gpa": {"label": "Previous GPA", "required": False, "type": "float"},
    "previous_score": {"label": "Previous Semester Score", "required": False, "type": "float"},
    "final_score": {"label": "Final Score / Target", "required": False, "type": "float"},
    "risk_level": {"label": "Risk Level Target (LOW/MODERATE/HIGH)", "required": False, "type": "string"}
}

class DatasetOnboardingService:
    @staticmethod
    def profile_dataset(filename: str, content: bytes) -> Dict[str, Any]:
        if filename.endswith('.csv'):
            df = pd.read_csv(io.BytesIO(content))
        elif filename.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(io.BytesIO(content))
        else:
            raise ValueError("Unsupported file format. Please upload CSV or XLSX.")
            
        row_count, col_count = df.shape
        duplicate_rows = int(df.duplicated().sum())
        
        detected_columns = []
        for col in df.columns:
            series = df[col]
            missing_count = int(series.isna().sum())
            missing_pct = float(round((missing_count / max(row_count, 1)) * 100, 2))
            unique_count = int(series.nunique())
            
            # Type inference
            dtype_str = str(series.dtype)
            if "int" in dtype_str or "float" in dtype_str:
                inferred_type = "float" if "float" in dtype_str else "integer"
            else:
                inferred_type = "string"
                
            sample_vals = series.dropna().unique()[:5].tolist()
            
            # Simple heuristic mapping recommendation
            col_lower = str(col).lower().strip().replace(" ", "_")
            suggested = ""
            for canon_key in CANONICAL_FIELDS.keys():
                if canon_key in col_lower or col_lower in canon_key:
                    suggested = canon_key
                    break
            if not suggested:
                if "roll" in col_lower or "id" in col_lower or "reg" in col_lower:
                    suggested = "student_id"
                elif "attend" in col_lower:
                    suggested = "attendance"
                elif "assign" in col_lower:
                    suggested = "assignment_score"
                elif "quiz" in col_lower:
                    suggested = "quiz_score"
                elif "internal" in col_lower or "mid" in col_lower:
                    suggested = "internal_assessment_score"
                elif "exam" in col_lower or "final" in col_lower:
                    suggested = "final_score"
                elif "gpa" in col_lower:
                    suggested = "previous_gpa"

            detected_columns.append({
                "name": col,
                "data_type": inferred_type,
                "missing_pct": missing_pct,
                "unique_count": unique_count,
                "sample_values": sample_vals,
                "suggested_mapping": suggested
            })

        quality_score = max(0.0, round(100.0 - (duplicate_rows / max(row_count, 1) * 20) - np.mean([c["missing_pct"] for c in detected_columns]), 1))

        return {
            "name": filename,
            "row_count": row_count,
            "column_count": col_count,
            "detected_columns": detected_columns,
            "duplicate_rows": duplicate_rows,
            "quality_score": quality_score
        }

    @staticmethod
    def validate_mapping(df: pd.DataFrame, mapping: Dict[str, str], target_field: str) -> Dict[str, Any]:
        """
        Validate source dataset against selected canonical mappings and target field.
        """
        mapped_canonicals = set(mapping.values())
        missing_required = []
        
        # Student ID must always be mapped
        if "student_id" not in mapped_canonicals:
            missing_required.append("student_id")
            
        # Target field must be mapped
        if target_field not in mapped_canonicals and target_field not in CANONICAL_FIELDS:
            missing_required.append(target_field)
            
        quality_issues = []
        
        # Check for out-of-range numerical values in mapped columns
        for source_col, canon_col in mapping.items():
            if source_col in df.columns:
                series = df[source_col]
                if canon_col in ["attendance", "assignment_completion"]:
                    out_of_bounds = series[(series < 0) | (series > 100)]
                    if len(out_of_bounds) > 0:
                        quality_issues.append({
                            "issue_type": "OUT_OF_RANGE",
                            "field_name": source_col,
                            "affected_rows": len(out_of_bounds),
                            "severity": "WARNING",
                            "details": f"Values outside 0-100% range found in column '{source_col}'"
                        })
                elif canon_col in ["previous_gpa"]:
                    out_of_bounds = series[(series < 0) | (series > 10.0)]
                    if len(out_of_bounds) > 0:
                        quality_issues.append({
                            "issue_type": "OUT_OF_RANGE",
                            "field_name": source_col,
                            "affected_rows": len(out_of_bounds),
                            "severity": "WARNING",
                            "details": f"GPA values outside 0.0-10.0 scale in column '{source_col}'"
                        })
                        
        # Create transformed preview (first 10 rows)
        preview_records = []
        preview_df = df.head(10)
        for _, row in preview_df.iterrows():
            record = {}
            for source_col, canon_col in mapping.items():
                if source_col in row and not pd.isna(row[source_col]):
                    record[canon_col] = row[source_col]
            preview_records.append(record)

        is_valid = len(missing_required) == 0 and not any(q["severity"] == "ERROR" for q in quality_issues)

        return {
            "target_field": target_field,
            "is_valid": is_valid,
            "missing_required_fields": missing_required,
            "preview_records": preview_records,
            "quality_issues": quality_issues,
            "summary": {
                "total_rows": len(df),
                "mapped_fields_count": len(mapping),
                "target_selected": target_field
            }
        }
