from typing import List, Dict, Any

class RecommendationEngineService:
    @staticmethod
    def generate_recommendations(features: Dict[str, float], risk_level: str) -> List[Dict[str, Any]]:
        """
        Generates rule-based, evidence-backed practical academic recommendations.
        """
        recs = []
        att = features.get("attendance_percentage", 100.0)
        internal = features.get("internal_assessment_score", 100.0)
        assign = features.get("assignment_avg_score", 100.0)
        quiz = features.get("quiz_avg_score", 100.0)
        late_rate = features.get("late_submission_rate", 0.0)
        absences = features.get("consecutive_absences", 0)

        # Rule 1: Low Attendance
        if att < 75.0 or absences >= 2:
            recs.append({
                "category": "ATTENDANCE",
                "priority": "HIGH" if att < 65.0 else "MEDIUM",
                "title": "Prioritize Lecture & Class Attendance",
                "description": "Consistent attendance is strongly correlated with course mastery. Aim to achieve at least 85% attendance over the next 4 weeks.",
                "evidence": f"Current attendance is {att:.1f}% with {absences} consecutive absence(s)."
            })

        # Rule 2: Low Internal Assessment Performance
        if internal < 65.0:
            recs.append({
                "category": "ASSESSMENT_PREP",
                "priority": "HIGH",
                "title": "Schedule Subject Revision & Support Session",
                "description": "Connect with the subject lecturer or course mentor to review key mid-term concepts and revision materials.",
                "evidence": f"Current internal assessment score average is {internal:.1f}%."
            })

        # Rule 3: Assignment Delays
        if late_rate > 20.0 or assign < 70.0:
            recs.append({
                "category": "ASSIGNMENT_MANAGEMENT",
                "priority": "MEDIUM",
                "title": "Establish Structured Study & Submission Workflow",
                "description": "Break assignment tasks into smaller daily goals to ensure timely submission and avoid late score deductions.",
                "evidence": f"Assignment submission late rate is {late_rate:.1f}% with an average score of {assign:.1f}%."
            })

        # Rule 4: Quiz & Knowledge Checks
        if quiz < 70.0:
            recs.append({
                "category": "KNOWLEDGE_CHECKS",
                "priority": "LOW",
                "title": "Complete Practice Quizzes & Flashcards",
                "description": "Utilize self-assessment practice quizzes to strengthen core foundational concepts prior to semester examinations.",
                "evidence": f"Average quiz score is currently {quiz:.1f}%."
            })

        # Fallback if student is performing high across all metrics
        if not recs:
            recs.append({
                "category": "EXCELLENCE",
                "priority": "LOW",
                "title": "Maintain Current High Academic Trajectory",
                "description": "Performance across attendance and assessments remains strong. Consider participating in advanced project work or peer tutoring.",
                "evidence": f"Consistently strong metrics: Attendance ({att:.1f}%), Internal ({internal:.1f}%)."
            })

        return recs
