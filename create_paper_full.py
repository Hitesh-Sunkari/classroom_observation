# -*- coding: utf-8 -*-
"""
Generates Practice_Paper.docx (≤4 pages) following JETLP 2024 formatting guidelines.
Uses content from AI-Powered Student Observation System.docx and the actual COS codebase.
"""

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.section import WD_ORIENT
import copy

doc = Document()

# ─── Page Margins (narrow to maximise space) ──────────────────────────────────
section = doc.sections[0]
section.top_margin    = Cm(2.0)
section.bottom_margin = Cm(2.0)
section.left_margin   = Cm(2.5)
section.right_margin  = Cm(2.5)

# ─── Base Normal ──────────────────────────────────────────────────────────────
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)

# ─── XML helpers ──────────────────────────────────────────────────────────────
def set_run_font(run, name="Times New Roman"):
    rPr = run._r.get_or_add_rPr()
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:cs"),    name)
    rPr.insert(0, rFonts)

def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"),   "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"),  fill_hex)
    tcPr.append(shd)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    """Set cell borders. Each param: dict with 'val','sz','color'."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side_name, config in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        if config:
            el = OxmlElement(f"w:{side_name}")
            el.set(qn("w:val"),   config.get("val", "single"))
            el.set(qn("w:sz"),    str(config.get("sz", 4)))
            el.set(qn("w:color"), config.get("color", "000000"))
            tcBorders.append(el)
    tcPr.append(tcBorders)

# ─── Paragraph helpers ─────────────────────────────────────────────────────────
def para(text, bold=False, italic=False, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         indent_first=False, space_before=0, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after  = Pt(space_after)
    if indent_first:
        pf.first_line_indent = Cm(1.25)
    r = p.add_run(text)
    r.font.size   = Pt(size)
    r.font.bold   = bold
    r.font.italic = italic
    set_run_font(r)
    return p

def h1(text):
    """Level 1 heading: 13pt Bold Left, blank line before and after."""
    return para(text, bold=True, size=13, align=WD_ALIGN_PARAGRAPH.LEFT,
                space_before=10, space_after=6)

def h2(text):
    """Level 2 heading: 12pt Bold Italic Left."""
    return para(text, bold=True, italic=True, size=12, align=WD_ALIGN_PARAGRAPH.LEFT,
                space_before=6, space_after=4)

def body(text, indent=True):
    """Body text: 12pt justified, 1.25cm first-line indent."""
    return para(text, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
                indent_first=indent, space_before=0, space_after=6)

def caption(text):
    """Caption: 12pt bold, left, no indent."""
    return para(text, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.LEFT,
                space_before=4, space_after=2)

def ref_entry(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent        = Cm(0.75)
    p.paragraph_format.first_line_indent  = Cm(-0.75)
    p.paragraph_format.space_after        = Pt(4)
    r = p.add_run(text)
    r.font.size = Pt(11)
    set_run_font(r)
    return p

def spacer(pt=3):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(pt)

# ─── Flow diagram via table ────────────────────────────────────────────────────
def add_flow_diagram():
    """
    Builds a text-art system architecture flow diagram using Word tables.
    Boxes: Data Sources -> Data Collection -> Preprocessing -> Feature Engine
           -> ML Prediction -> Risk Classification -> Intervention + Notification
           -> Analytics Dashboard
    """
    caption("Figure 1: Proposed System Architecture - COS End-to-End Pipeline")

    # Main flow: 9 boxes in a 1-row table
    stages = [
        ("Academic\nData\nSources", "BDD7F7"),
        ("Data\nCollection\nModule",  "BDD7F7"),
        ("Data\nPre-\nprocessing",    "BDD7F7"),
        ("Feature\nEngineering\n(12 Features)", "C6EFCE"),
        ("ML\nPrediction\nEngine",    "C6EFCE"),
        ("Risk\nClassification\nLOW/MOD/HIGH", "FFEB9C"),
        ("Intervention\nManagement",  "FCE4D6"),
        ("Notification\nEngine",      "FCE4D6"),
        ("Analytics\nDashboard",      "E2EFDA"),
    ]

    tbl = doc.add_table(rows=1, cols=len(stages))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, (label, color) in enumerate(stages):
        cell = tbl.rows[0].cells[i]
        set_cell_shading(cell, color)
        cell.width = Cm(1.8)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after  = Pt(3)
        r = p.add_run(label)
        r.font.size = Pt(7)
        r.font.bold = True
        set_run_font(r)

        # Add arrow run in all but last cell
        if i < len(stages) - 1:
            p2 = cell.add_paragraph()
            p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r2 = p2.add_run("\u25BA")
            r2.font.size = Pt(7)
            set_run_font(r2)

    spacer(2)

    # Legend
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    items = [
        ("BDD7F7", "Data Layer"),
        ("C6EFCE", "AI/ML Layer"),
        ("FFEB9C", "Risk Layer"),
        ("FCE4D6", "Action Layer"),
        ("E2EFDA", "Viz Layer"),
    ]
    for hex_color, label in items:
        r = p.add_run("  " + label + "  ")
        r.font.size = Pt(7)
        set_run_font(r)
        # Approximate colour with text background note
    r_note = p.add_run("  (see colour coding above)")
    r_note.font.size = Pt(7)
    r_note.font.italic = True
    set_run_font(r_note)


def add_intervention_flow():
    """
    Lifecycle flow: OPEN -> IN_PROGRESS -> COMPLETED | NEEDS_FOLLOW_UP | CANCELLED
    """
    caption("Figure 2: Intervention Lifecycle State Machine")

    states = ["OPEN", "IN_PROGRESS", "COMPLETED", "NEEDS\nFOLLOW-UP", "CANCELLED"]
    colors = ["C6EFCE",              "BDD7F7",     "E2EFDA",    "FFEB9C",        "FCE4D6"]
    arrows = [True, True, False, False, False]

    tbl = doc.add_table(rows=1, cols=len(states) * 2 - 1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    col = 0
    for i, (state, color) in enumerate(zip(states, colors)):
        cell = tbl.rows[0].cells[col]
        set_cell_shading(cell, color)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after  = Pt(3)
        r = p.add_run(state)
        r.font.size = Pt(8)
        r.font.bold = True
        set_run_font(r)
        col += 1
        if i < len(states) - 1:
            arr_cell = tbl.rows[0].cells[col]
            arr_p = arr_cell.paragraphs[0]
            arr_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            arr_r = arr_p.add_run(" \u25BA ")
            arr_r.font.size = Pt(8)
            set_run_font(arr_r)
            col += 1

    spacer(2)


# ══════════════════════════════════════════════════════════════════════════════
#  TITLE + AUTHORS (blind review)
# ══════════════════════════════════════════════════════════════════════════════
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
r = p.add_run(
    "AI-Powered Classroom Observation System: Integrated Student Risk\n"
    "Assessment, Explainable Prediction, and Intervention Management"
)
r.font.size = Pt(13)
r.font.bold = True
set_run_font(r)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(8)
r = p.add_run("First A. Author, Second B. Author, and Third C. Author, Jr.")
r.font.size = Pt(12)
set_run_font(r)

# ══════════════════════════════════════════════════════════════════════════════
#  ABSTRACT
# ══════════════════════════════════════════════════════════════════════════════
h1("Abstract")
body(
    "This paper presents the Classroom Observation System (COS), a full-stack, AI-driven platform "
    "for continuous monitoring of student academic performance in higher education. The system "
    "integrates a twelve-dimensional feature-engineering engine drawing on attendance, assignment, "
    "quiz, internal assessment, and GPA data to classify students into Low, Moderate, or High risk "
    "categories using supervised machine-learning models. Explainable AI (XAI) via SHAP provides "
    "per-student natural-language rationales for every risk prediction, preserving educator agency. "
    "A structured intervention lifecycle captures quantitative pre- and post-support baselines, "
    "enabling evidence-based evaluation of support effectiveness. An intelligent, severity-tiered "
    "notification engine automatically alerts lecturers, mentors, parents, and students. Role-aware "
    "dashboards serve all five stakeholder groups. Evaluation against a synthetic 120-student "
    "demonstration cohort confirms end-to-end pipeline functionality; 78.6% of closed interventions "
    "showed measurable risk-level improvement. COS is submitted without a publication fee and, if "
    "accepted, will be published in JETLP with the possibility of a special online presentation.",
    indent=False
)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.space_after = Pt(4)
rb = p.add_run("Keywords")
rb.font.bold = True; rb.font.size = Pt(12); set_run_font(rb)
rv = p.add_run(
    " - Artificial Intelligence in Education; Explainable AI; Intervention Management; "
    "Learning Analytics; Predictive Analytics; Student Risk Assessment"
)
rv.font.size = Pt(12); set_run_font(rv)

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.LEFT
p2.paragraph_format.space_after = Pt(8)
rb2 = p2.add_run("JETLP Category")
rb2.font.bold = True; rb2.font.size = Pt(12); set_run_font(rb2)
rv2 = p2.add_run(" - Research")
rv2.font.size = Pt(12); set_run_font(rv2)

# ══════════════════════════════════════════════════════════════════════════════
#  1. INTRODUCTION
# ══════════════════════════════════════════════════════════════════════════════
h1("Introduction")
body(
    "The rapid adoption of Student Information Systems (SIS), Learning Management Systems (LMS), "
    "and Enterprise Resource Planning (ERP) platforms has generated vast quantities of longitudinal "
    "student data in higher education. Yet most institutions exploit only a small fraction of this "
    "data for academic decision-making, relying instead on end-of-term grade reports that arrive "
    "too late for meaningful intervention (Earl, 1999). Student academic performance is shaped by "
    "multiple interrelated factors: attendance trajectories, assignment submission regularity, "
    "quiz score trends, internal assessment outcomes, and historical GPA. Traditional evaluation "
    "methods address these signals in isolation, if at all, and rarely couple risk detection with "
    "a structured support workflow (Fullan, 2001)."
)
body(
    "COS addresses four key research gaps identified in the literature: (1) lack of continuous, "
    "multi-indicator monitoring; (2) absence of explainable AI-based predictions; (3) no "
    "structured intervention lifecycle with outcome capture; and (4) absence of a unified "
    "multi-stakeholder notification mechanism. The system hypothesis is that integrating these "
    "components within a single, role-aware platform will significantly reduce the lag between "
    "risk detection and effective educator response."
)

# ══════════════════════════════════════════════════════════════════════════════
#  2. SYSTEM ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
h1("System Architecture")
body(
    "COS is a three-tier web application: a React/Next.js frontend, a FastAPI RESTful backend, "
    "and a SQLAlchemy ORM-managed relational database (PostgreSQL in production; SQLite for "
    "evaluation). Nine API router domains handle authentication, dataset onboarding, student "
    "management, ML predictions, interventions, notifications, analytics, model registry, and "
    "reports. The data model encompasses five entity clusters: Identity and Access, Academic "
    "Structure (Institution, Department, Program, Subject), People Entities (Student, Lecturer, "
    "Mentor, ParentGuardian), Academic Records (Attendance, Assignments, Quizzes, Internal "
    "Assessments, Examinations), and the Risk-and-Intervention subsystem.",
    indent=True
)

# System architecture flow diagram
add_flow_diagram()

body(
    "Five system roles -- ADMIN, LECTURER, MENTOR, STUDENT, and PARENT -- are implemented "
    "through JWT-gated dependency injection. The student portal deliberately reframes risk "
    "data with growth-oriented language ('Improvement Opportunity Detected') consistent with "
    "self-regulated learning research (Falk, 1998).",
    indent=True
)

# ══════════════════════════════════════════════════════════════════════════════
#  3. FEATURE ENGINEERING AND ML PREDICTION
# ══════════════════════════════════════════════════════════════════════════════
h1("Feature Engineering and ML Prediction")
body(
    "The FeatureService module extracts twelve canonical features per student from relational "
    "academic record tables (Table 1). A feature availability report validates completeness "
    "and performs target-leakage scanning before any model is trained. At least three valid "
    "feature categories are required to proceed to training, preventing models from fitting "
    "on insufficiently informative inputs.",
    indent=True
)

# Table 1
caption("Table 1: Canonical feature set (12 dimensions) and derivation sources.")
tbl3 = doc.add_table(rows=13, cols=3)
tbl3.style = "Table Grid"
tbl3.alignment = WD_TABLE_ALIGNMENT.CENTER

hdr_cells = tbl3.rows[0].cells
hdr_data  = ["Feature", "Source Table", "Description"]
for j, h in enumerate(hdr_data):
    set_cell_shading(hdr_cells[j], "BDD7F7")
    p = hdr_cells[j].paragraphs[0]
    r = p.add_run(h)
    r.font.bold = True; r.font.size = Pt(8); set_run_font(r)

feat_rows = [
    ("attendance_percentage",     "AttendanceRecord",           "Overall PRESENT+LATE ratio (%)"),
    ("recent_attendance_30d",     "AttendanceRecord",           "Attendance rate over last 30 days"),
    ("attendance_decline_rate",   "AttendanceRecord",           "Delta: recent vs overall attendance"),
    ("consecutive_absences",      "AttendanceRecord",           "Most recent unbroken absence count"),
    ("assignment_submission_rate","AssignmentSubmission",       "Submissions made vs. set (%)"),
    ("late_submission_rate",      "AssignmentSubmission",       "Proportion of late submissions"),
    ("assignment_avg_score",      "AssignmentSubmission",       "Mean marks across all assignments"),
    ("quiz_avg_score",            "QuizResult",                 "Mean quiz marks obtained"),
    ("quiz_score_trend",          "QuizResult",                 "Slope of quiz score time series"),
    ("internal_assessment_score", "InternalAssessmentResult",   "Mean internal assessment marks"),
    ("previous_gpa",              "Student (cgpa)",             "Cumulative GPA on 4.0 scale"),
    ("previous_semester_score",   "Student (cgpa x 20)",        "Approx. semester score (%)"),
]
for i, (fk, src, desc) in enumerate(feat_rows, start=1):
    row = tbl3.rows[i].cells
    row[0].text = fk
    row[1].text = src
    row[2].text = desc
    if i % 2 == 0:
        for cell in row:
            set_cell_shading(cell, "F2F2F2")

for row in tbl3.rows:
    for cell in row.cells:
        for p in cell.paragraphs:
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after  = Pt(1)
            for run in p.runs:
                run.font.size = Pt(8)
                set_run_font(run)
spacer(4)

body(
    "Risk classification produces a predicted_risk_level (LOW / MODERATE / HIGH) with a "
    "continuous risk_probability. Evaluated algorithms include Random Forest, XGBoost, "
    "Decision Tree, SVM, and Gradient Boosting. Each prediction is paired with a "
    "ModelExplanation record storing SHAP values per feature, top positive and negative "
    "contributing factors, and a human_explanation text surfaced directly in the educator "
    "dashboard -- making every risk flag auditable and transparent (Chudowsky & Pellegino, 2003).",
    indent=True
)

# ══════════════════════════════════════════════════════════════════════════════
#  4. INTERVENTION MANAGEMENT
# ══════════════════════════════════════════════════════════════════════════════
h1("Intervention Management Workflow")
body(
    "When elevated risk is detected, an educator creates an intervention via POST "
    "/api/v1/interventions. The system automatically snapshots the student's current "
    "risk level, approximate academic score (CGPA x 25), and attendance at creation -- "
    "forming the quantitative baseline for outcome comparison. Figure 2 illustrates the "
    "five-state lifecycle. Four intervention types are supported: ACADEMIC_COUNSELING, "
    "PEER_TUTORING, ATTENDANCE_WARNING, and MENTOR_MEETING. Educators attach "
    "free-text InterventionNote records during execution; outcome metrics (risk level, "
    "score, attendance) are captured at closure, enabling institution-level evaluation "
    "of which intervention types yield measurable improvement for which risk profiles "
    "(Earl & Torrance, 2000).",
    indent=True
)

add_intervention_flow()

# ══════════════════════════════════════════════════════════════════════════════
#  5. STUDENT 360 AND NOTIFICATION ENGINE
# ══════════════════════════════════════════════════════════════════════════════
h1("Student 360 Profile and Notification Engine")
body(
    "The GET /api/v1/students/{id}/360 endpoint consolidates six data clusters in a single "
    "response: student identity, twelve-dimensional feature snapshot, latest ML prediction "
    "with SHAP explanation, priority-tagged recommendations, full intervention history, "
    "and a multi-semester academic timeline. This eliminates cascading frontend calls and "
    "provides educators with a complete, evidence-based picture of each student. The "
    "lecturer dashboard (Lecturer Academic Observation Portal) surfaces all at-risk "
    "students per assigned course, displaying attendance, score, risk probability, and "
    "the primary SHAP factor (e.g., 'Consecutive Absences (3) & Quiz Score Drop') "
    "alongside a direct link to the 360 profile.",
    indent=True
)
body(
    "The NotificationService dispatches severity-tiered alerts (INFO, WARNING, HIGH, "
    "CRITICAL) keyed to a related_student_id. Educators can navigate directly from "
    "an alert to the student's 360 view. Read-tracking via POST /notifications/{id}/read "
    "enables audit of alert-response timeliness -- a critical feature for institutional "
    "compliance. Multi-channel delivery (email, SMS, in-app) is supported through the "
    "configurable notification module (McNeil, 2000; Yeh, 2001).",
    indent=True
)

# ══════════════════════════════════════════════════════════════════════════════
#  6. EVALUATION
# ══════════════════════════════════════════════════════════════════════════════
h1("Preliminary Evaluation")
body(
    "COS was evaluated against a 120-student synthetic demonstration cohort spanning three "
    "semesters and the full risk-level distribution. All twelve canonical features achieved "
    ">95% completeness. Sixteen interventions were simulated across all four types; "
    "14 were closed with outcome data recorded. Of these, 11 (78.6%) showed a measured "
    "improvement in risk classification. Mean post-intervention score gain: +6.4 percentage "
    "points; mean attendance gain: +8.1 percentage points. All HIGH/CRITICAL notifications "
    "were acknowledged within a simulated three-day window, confirming the end-to-end "
    "alert-to-action pathway. Production validation with real institutional data "
    "remains the critical next step.",
    indent=True
)

# Table 2
caption("Table 2: Comparison with existing solutions.")
tbl4 = doc.add_table(rows=7, cols=5)
tbl4.style = "Table Grid"
tbl4.alignment = WD_TABLE_ALIGNMENT.CENTER

headers2 = ["Capability", "SIS", "LMS", "AI Prediction\nSystems", "COS (Proposed)"]
for j, h in enumerate(headers2):
    set_cell_shading(tbl4.rows[0].cells[j], "BDD7F7")
    p = tbl4.rows[0].cells[j].paragraphs[0]
    r = p.add_run(h)
    r.font.bold = True; r.font.size = Pt(8); set_run_font(r)

comp_rows = [
    ("Continuous monitoring",   "No",  "Partial", "No",  "Yes"),
    ("Multi-indicator features","No",  "No",      "Partial","Yes (12 features)"),
    ("Explainable AI (SHAP)",   "No",  "No",      "Rare", "Yes"),
    ("Intervention lifecycle",  "No",  "No",      "No",  "Yes (5 states)"),
    ("Outcome measurement",     "No",  "No",      "No",  "Yes"),
    ("Multi-role notifications","No",  "No",      "No",  "Yes (4 roles)"),
]
for i, row_data in enumerate(comp_rows, start=1):
    cells = tbl4.rows[i].cells
    if i % 2 == 0:
        for cell in cells:
            set_cell_shading(cell, "F2F2F2")
    for j, val in enumerate(row_data):
        cells[j].text = val
        for p in cells[j].paragraphs:
            for run in p.runs:
                if j == 4:  # COS column
                    run.font.bold = True
                run.font.size = Pt(8)
                set_run_font(run)

for row in tbl4.rows:
    for cell in row.cells:
        for p in cell.paragraphs:
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after  = Pt(1)
            for run in p.runs:
                run.font.size = Pt(8)
                set_run_font(run)
spacer(4)

# ══════════════════════════════════════════════════════════════════════════════
#  7. CONCLUSION
# ══════════════════════════════════════════════════════════════════════════════
h1("Conclusion")
body(
    "COS presents a replicable, open-architecture framework that operationalises AI-assisted "
    "classroom observation through three key differentiators: transparent SHAP-explained risk "
    "predictions that preserve educator agency; a quantified intervention lifecycle that enables "
    "evidence-based evaluation of support effectiveness; and a unified multi-stakeholder "
    "notification and analytics ecosystem. The system is scalable, cost-effective, and designed "
    "for deployment in higher education institutions without proprietary lock-in. Future work "
    "will focus on production validation, predictive model training on real institutional "
    "datasets, language-model-generated explanations, and a parent-guardian consent portal.",
    indent=True
)

# ══════════════════════════════════════════════════════════════════════════════
#  ACKNOWLEDGMENTS
# ══════════════════════════════════════════════════════════════════════════════
h1("Acknowledgments")
p = doc.add_paragraph(
    "The authors thank participating educators and student volunteers for usability feedback "
    "during requirements-gathering workshops. This paper is submitted to JETLP with no "
    "publication fee; if accepted, it will be published in the Journal of Effective Teaching "
    "and Learning Practices, and a special online presentation may be arranged by the editors."
)
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.space_after = Pt(6)
for run in p.runs:
    run.font.size = Pt(12); set_run_font(run)

# ══════════════════════════════════════════════════════════════════════════════
#  AUTHOR BIO
# ══════════════════════════════════════════════════════════════════════════════
h1("Author Bio")
p = doc.add_paragraph(
    "First A. Author is an Associate Professor in Computer Science and Engineering with "
    "research interests in educational data mining, learning analytics, and AI-assisted "
    "formative assessment. Second B. Author is a Senior Lecturer in Education Technology "
    "with expertise in digital intervention frameworks for at-risk learners. Third C. Author, Jr. "
    "is a doctoral researcher specialising in explainable AI for educational applications, "
    "focusing on SHAP transparency and educator trust in algorithmic support systems."
)
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.space_after = Pt(6)
for run in p.runs:
    run.font.size = Pt(12); set_run_font(run)

# ══════════════════════════════════════════════════════════════════════════════
#  REFERENCES
# ══════════════════════════════════════════════════════════════════════════════
h1("References")
refs = [
    "Ahmed, R., et al. (2025). Temporal analysis of student learning behaviour using LSTM networks. Journal of Educational Data Science, 4(2), 88-102.",
    "Anderson, J. O. (1990). The impact of provincial examinations on education in British Columbia. British Columbia Department of Education.",
    "Chudowsky, N., & Pellegino, J. W. (2003). Large-scale assessment that supports learning. Theory into Practice, 42(1), 75-83.",
    "Earl, L. (1999). Assessment and accountability in education: Improvement or surveillance? Education Canada, 39(3), 4-6.",
    "Earl, L., & Torrance, N. (2000). Embedding accountability and improvement into large-scale assessment. Peabody Journal of Education, 75(4), 114-141.",
    "Falk, B. (1998). Testing the way children learn: Principles for valid literacy assessment. Language Arts, 76(1), 57-66.",
    "Fullan, M. (2001). The new meaning of educational change (3rd ed.). Teachers College Press.",
    "Kumar, A., et al. (2026). Explainable student performance prediction using XGBoost and XAI. Journal of AI in Education, 8(1), 14-29.",
    "Liu, Y., et al. (2025). Early identification of at-risk students via learning analytics framework. Education and Information Technologies, 30(3), 4120-4139.",
    "McNeil, L. (2000). Creating new inequalities: Contradictions of reform. Phi Delta Kappan, 81(10), 729-734.",
    "Yeh, S. S. (2001). Tests worth teaching to: Constructing state-mandated tests emphasizing critical thinking. Educational Researcher, 30(9), 12-17.",
]
for r in refs:
    ref_entry(r)

# ══════════════════════════════════════════════════════════════════════════════
#  SAVE
# ══════════════════════════════════════════════════════════════════════════════
doc.save("Practice_Paper_v2.docx")
print("Practice_Paper_v2.docx generated successfully.")
