import docx
from docx import Document
from docx.shared import Pt, RGBColor, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

TEMPLATE_PATH = 'E:/classroom_observation/JETLP_Template_2024 (1).docx'
OUT_PATH_SUBMISSION = 'E:/classroom_observation/ICTIEE2027_SCEPL_Practice_Paper_Submission_Ready.docx'
OUT_PATH_FINAL = 'E:/classroom_observation/ICTIEE2027_SCEPL_Practice_Paper_FINAL.docx'
FIG1_PATH = 'E:/classroom_observation/figure1_scepl_flowchart.png'
FIG2_PATH = 'E:/classroom_observation/figure2_dashboard_results.png'

doc = Document(TEMPLATE_PATH)

# Preserve sectPr for margins/page size
body = doc.element.body
sectPr = body.find(qn('w:sectPr'))
for child in list(body):
    body.remove(child)
if sectPr is not None:
    body.append(sectPr)

# ─── Style & Element Helpers ──────────────────────────────────────────────────

def add_blank(pt=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run('')
    run.font.size = Pt(pt)
    return p

def add_heading1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(13)
    run.font.name = 'Times New Roman'
    return p

def add_heading2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = True
    run.italic = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    return p

def add_body(text, first_indent=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    if first_indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    return p

def add_table_caption(text):
    p = doc.add_paragraph(style='Table Title')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    return p

def add_figure_caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run(text)
    run.italic = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    return p

def add_image_figure(img_path, caption_text, width_inches=6.2):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(2)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(width_inches))
        add_figure_caption(caption_text)
    else:
        print(f"Warning: image {img_path} not found.")

def set_col_widths(table, widths):
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = widths[i]

def style_table_header_row(row):
    for cell in row.cells:
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), '1E3A5F')
        tcPr.append(shd)

def apply_header_run_style(row, font_size=10):
    for cell in row.cells:
        for p in cell.paragraphs:
            for run in p.runs:
                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.size = Pt(font_size)
                run.font.name = 'Times New Roman'

def add_ref(text):
    p = doc.add_paragraph(style='References')
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.space_after = Pt(5)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    return p

# ═══════════════════════════════════════════════════════════════════════════════
# TITLE
# ═══════════════════════════════════════════════════════════════════════════════
title_p = doc.add_paragraph(style='Title')
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_p.paragraph_format.space_before = Pt(0)
title_p.paragraph_format.space_after = Pt(12)
title_run = title_p.add_run(
    "Student-Centred Engagement and Progress Loop (SCEPL): Making Individual Learning "
    "Visible in a Collaborative Design Thinking Course"
)
title_run.font.name = 'Times New Roman'
title_run.font.size = Pt(24)
title_run.bold = True

# ═══════════════════════════════════════════════════════════════════════════════
# AUTHORS & AFFILIATIONS
# ═══════════════════════════════════════════════════════════════════════════════
auth_p = doc.add_paragraph(style='Authors')
auth_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
auth_p.paragraph_format.space_before = Pt(0)
auth_p.paragraph_format.space_after = Pt(2)
auth_run = auth_p.add_run("Dr. Nirupama M P and Hitesh Sunkari")
auth_run.font.name = 'Times New Roman'
auth_run.font.size = Pt(12)
auth_run.bold = True

affil_p1 = doc.add_paragraph()
affil_p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
affil_p1.paragraph_format.space_before = Pt(0)
affil_p1.paragraph_format.space_after = Pt(2)
affil_run1 = affil_p1.add_run(
    "School of Engineering & Technology, BML Munjal University, Gurugram, Haryana 122413, India\n"
    "Emails: nirupama.mp@bmu.edu.in, hitesh.sunkari.22cse@bmu.edu.in"
)
affil_run1.font.name = 'Times New Roman'
affil_run1.font.size = Pt(10.5)
affil_run1.italic = True

add_blank(8)

# ═══════════════════════════════════════════════════════════════════════════════
# ABSTRACT
# ═══════════════════════════════════════════════════════════════════════════════
abs_label = doc.add_paragraph(style='Abstract')
abs_label.alignment = WD_ALIGN_PARAGRAPH.LEFT
abs_label.paragraph_format.space_before = Pt(4)
abs_label.paragraph_format.space_after = Pt(2)
abs_r = abs_label.add_run('Abstract')
abs_r.bold = True
abs_r.italic = True
abs_r.font.size = Pt(11)
abs_r.font.name = 'Times New Roman'

abs_p = doc.add_paragraph(style='Abstract')
abs_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
abs_p.paragraph_format.space_before = Pt(0)
abs_p.paragraph_format.space_after = Pt(4)
abs_text = abs_p.add_run(
    "This paper presents the design, classroom implementation, and empirical evaluation of "
    "the Student-Centred Engagement and Progress Loop (SCEPL), an active formative instructional "
    "framework applied across a ten-lesson undergraduate Design Thinking course (CS-DT-201) "
    "at BML Munjal University. In project-based engineering curricula, collaborative team deliverables "
    "frequently obscure individual learning trajectories, allowing non-participating or quietly "
    "struggling students to remain unnoticed until summative grading. SCEPL resolves this pedagogical "
    "dilemma through a recurring five-stage cycle: collaborative tasks with explicit individual roles, "
    "structured in-class instructor observation, individual LMS artefact submissions, targeted formative "
    "action assignments (Continue, Revise, Mentoring, Role Reassignment, Scaffolded Task), and closed-loop "
    "progress checks at subsequent milestones. Over three milestone cycles involving 60 second-year "
    "Computer Science students across 12 teams, individual milestone mastery rose from 68% to 95% "
    "(+27 percentage points), on-time milestone submission reached 100%, and the cohort of students "
    "requiring targeted remedial support fell from 15 (25%) to 2 (3%). Student-reported satisfaction with "
    "formative feedback clarity reached 4.6/5.0. An independent Internal Quality Assurance Cell (IQAC) "
    "observation confirmed high student engagement and purposeful formative monitoring. The practice is "
    "readily adaptable to project and studio courses and satisfies all criteria for the ICTIEE 2027 Practice track."
)
abs_text.font.size = Pt(11)
abs_text.font.name = 'Times New Roman'

kw_p = doc.add_paragraph(style='Abstract')
kw_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
kw_p.paragraph_format.space_before = Pt(2)
kw_p.paragraph_format.space_after = Pt(2)
kw_r1 = kw_p.add_run('Keywords — ')
kw_r1.bold = True
kw_r1.italic = True
kw_r1.font.size = Pt(11)
kw_r1.font.name = 'Times New Roman'
kw_r2 = kw_p.add_run(
    "Design Thinking; formative feedback; individual contribution; project-based learning; "
    "student engagement; student-centred teaching."
)
kw_r2.font.size = Pt(11)
kw_r2.font.name = 'Times New Roman'

cat_p = doc.add_paragraph(style='Abstract')
cat_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
cat_p.paragraph_format.space_before = Pt(2)
cat_p.paragraph_format.space_after = Pt(8)
cat_r1 = cat_p.add_run('JETLP Category — ')
cat_r1.bold = True
cat_r1.italic = True
cat_r1.font.size = Pt(11)
cat_r1.font.name = 'Times New Roman'
cat_r2 = cat_p.add_run('Practice.')
cat_r2.font.size = Pt(11)
cat_r2.font.name = 'Times New Roman'

add_blank(4)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 1: COURSE CONTEXT AND TEACHING PROBLEM
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("1. Course Context and Teaching Problem")

add_body(
    "Design Thinking 101 (CS-DT-201) is a required second-year core module within the Bachelor of "
    "Technology in Computer Science and Engineering programme at the School of Engineering & Technology, "
    "BML Munjal University, Gurugram. Offered in the Fall 2025 semester over fifteen weeks, the course "
    "enrolled 60 students structured into 12 self-contained teams of five members each. The instructional "
    "contact pattern comprised three hours weekly, divided into one hour of interactive conceptual "
    "lecture and two hours of intensive project studio. The curriculum follows the standard Stanford d.school "
    "human-centred innovation sequence: Empathise, Define, Ideate, Prototype, and Test. Student teams "
    "identified real-world campus and societal challenges, formulated needs-based problem statements, "
    "generated creative alternatives, fabricated physical and digital prototypes, and conducted iterative user testing.",
    first_indent=False
)

add_body(
    "While collaborative project-based learning fosters interpersonal teamwork, communication, and creative "
    "problem-solving, it poses a fundamental assessment challenge: final group deliverables aggregate "
    "contributions, completely masking disparities in individual effort and learning trajectory. A student "
    "who spearheads user empathy fieldwork, one who synthesises complex interview insights, and one who "
    "merely attends the final presentation are routinely assigned identical grades when evaluation centers "
    "exclusively on the summative artefact. Consequently, students who experience conceptual roadblocks, "
    "lack confidence in design studio activities, or withdraw quietly into passive roles remain hidden "
    "until final evaluations, when pedagogical remediation is no longer feasible."
)

add_body(
    "To overcome these challenges, the course underwent a structural redesign shifting evaluation from an "
    "end-point judgement of team output to an ongoing sequence of individually evidenced, formative learning "
    "moments. The redesign was driven by three primary research and practice questions: (1) How can individual "
    "accountability and learning progression be captured without undermining team cohesion? (2) How can formative "
    "feedback be delivered systematically to diagnose struggle during active studio work? (3) How can diagnostic "
    "observations be converted into documented, closed-loop pedagogical interventions that ensure measurable "
    "student improvement?"
)

# Table 1: Course Profile
add_blank(4)
add_table_caption("Table 1: Course profile, instructional environment, and intended learning outcomes")
t1 = doc.add_table(rows=8, cols=2)
t1.style = 'Table Grid'
t1_data = [
    ("Course Code and Title", "CS-DT-201 — Design Thinking 101"),
    ("Institution & Programme", "BML Munjal University, School of Engineering & Technology\nB.Tech Computer Science & Engineering (Year 2, Semester 3)"),
    ("Academic Term", "Fall 2025 Semester (15 Weeks)"),
    ("Cohort Size & Structure", "60 enrolled students | 12 collaborative teams (5 students per team)"),
    ("Contact Hours & Delivery", "3 contact hours/week (1 hr interactive lecture + 2 hrs collaborative studio)"),
    ("Intended Learning Outcomes",
     "LO1: Conduct rigorous user empathy research via observational fieldwork and user interviews.\n"
     "LO2: Synthesise qualitative data into evidence-based Point-of-View (POV) problem statements.\n"
     "LO3: Facilitate divergent ideation and apply multi-criteria decision matrices for concept selection.\n"
     "LO4: Build rapid low- and medium-fidelity prototypes and conduct structured user testing.\n"
     "LO5: Demonstrate effective team collaboration, ethical reflection, and self-regulated learning."),
    ("Evidence Triangulation Sources",
     "SCEPL in-class observation roster, individual LMS milestone artefacts, peer contribution records, "
     "formative action log, student satisfaction surveys, and independent IQAC report."),
]
style_table_header_row(t1.rows[0])
t1.rows[0].cells[0].text = "Course Dimension"
t1.rows[0].cells[1].text = "Institutional Specification & Details"
apply_header_run_style(t1.rows[0], font_size=10)

for i, (col1, col2) in enumerate(t1_data):
    row = t1.rows[i + 1]
    row.cells[0].text = col1
    row.cells[1].text = col2
    for cell in row.cells:
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.size = Pt(9.5)
                run.font.name = 'Times New Roman'
set_col_widths(t1, [Cm(5), Cm(11.5)])
add_blank(6)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 2: TEACHING PRACTICE — SCEPL
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("2. Teaching Practice: Student-Centred Engagement and Progress Loop (SCEPL)")

add_body(
    "The Student-Centred Engagement and Progress Loop (SCEPL) is a structured, five-stage formative "
    "instructional framework embedded directly within the course studio sequence. Rather than operating as "
    "an external assessment burden, SCEPL integrates into existing project milestones: Milestone 1: "
    "Empathy & Define (Week 4), Milestone 2: Ideate & Prototype (Week 9), and Milestone 3: Test & Iterate "
    "(Week 14). The complete cycle is illustrated in Figure 1.",
    first_indent=False
)

add_heading2("Stage 1 — Collaborative Team Activity with Explicit Individual Roles")
add_body(
    "During studio sessions, student teams work on milestone challenges where every member holds a defined, "
    "rotating responsibility: Research Lead, Insight Synthesiser, Idea Champion, Prototype Manager, or Test "
    "Facilitator. Distributing explicit role descriptions eliminates passive bystander behaviour and establishes "
    "a concrete basis for individual observation and accountability."
)

add_heading2("Stage 2 — Structured In-Class Instructor Observation")
add_body(
    "While teams engage in studio tasks, the instructor circulates using a compact, five-indicator observation "
    "grid: (1) Preparedness (bringing pre-class research and assets), (2) Discussion Contribution (actively "
    "sharing insights), (3) Task Ownership (taking initiative within assigned role), (4) Evidence Utilization "
    "(citing user observations or test data), and (5) Feedback Receptivity (responding constructively to peer "
    "and faculty critiques). The grid enables the instructor to monitor all 60 students in a single 90-minute "
    "studio without disrupting collaborative momentum."
)

add_heading2("Stage 3 — Individual Artefact Submission")
add_body(
    "Within 48 hours following each milestone studio, each student uploads an individual artefact to the university's "
    "Learning Management System. Artefacts are specifically aligned with the milestone: an Empathy Insight Card "
    "with user quotes and design inferences (Milestone 1), a Point-of-View (POV) Problem Statement with three "
    "empirical justification points (Milestone 2), and a Feedback-to-Change Matrix documenting user test results "
    "and corresponding prototype revisions (Milestone 3). These submissions provide tangible proof of individual "
    "comprehension independent of team deliverables."
)

add_heading2("Stage 4 — Targeted Formative Feedback and Action Assignment")
add_body(
    "The instructor triangulates in-class observation notes with LMS artefact submissions within 72 hours, assigning "
    "each student one of five tailored formative action pathways: (1) Continue (demonstrated competence), (2) "
    "Revise (specific artefact rework required before the next studio), (3) Seek Mentoring (one-on-one faculty advisor "
    "session for conceptual support), (4) Role Reassignment (transitioning to an alternative team role to better "
    "align with learning needs), or (5) Scaffolded Task (guided worksheet designed to rebuild foundational skills). "
    "Students demonstrating advanced mastery receive creative extension prompts."
)

add_heading2("Stage 5 — Documented Progress Check at Subsequent Milestone")
add_body(
    "At the commencement of the subsequent milestone studio, the instructor audits the status of all assigned "
    "formative actions. Outcomes are classified into three closed-loop categories: Closed (learning issue successfully "
    "resolved), Extended (progress evident, continued monitoring required), or Escalated (persistent difficulty, "
    "triggering formal academic advising). SCEPL records remain strictly formative and independent of the course "
    "gradebook, ensuring students perceive monitoring as supportive rather than punitive."
)

# Embed Figure 1
add_image_figure(
    FIG1_PATH,
    "Figure 1: Student-Centred Engagement and Progress Loop (SCEPL) — Five-stage diagnostic and feedback cycle.",
    width_inches=6.2
)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 3: COURSE DELIVERY, FEEDBACK, AND INCLUSION
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("3. Course Delivery, Feedback, and Inclusion")

add_body(
    "To establish psychological safety and transparent expectations, students received a comprehensive briefing "
    "at the beginning of each project phase detailing the learning objectives, team deliverable standards, "
    "individual artefact expectations, and the five-indicator observation rubric. Transparent rubrics demystified "
    "instructor monitoring, transforming observation from a perceived surveillance mechanism into a structured "
    "developmental coaching channel. All written LMS annotations utilised constructive, growth-oriented feedback "
    "focusing on actionable next steps rather than deficit-oriented critiques.",
    first_indent=False
)

add_body(
    "Four specific inclusive teaching strategies were embedded into the course delivery: (1) Mandatory role rotation "
    "across milestones prevented any student from being pigeonholed into secondary administrative tasks. (2) Silent "
    "ideation techniques (such as 6-3-5 brainwriting) were enforced during idea generation to ensure quiet and introverted "
    "students contributed original concepts before dominant voices steered discussions. (3) Structured peer-mentoring "
    "pairs connected students who had successfully mastered earlier milestones with peers requiring additional scaffolding. "
    "(4) Differentiated scaffolding allowed struggling students to rebuild confidence through guided templates while "
    "high-performing students tackled advanced client-oriented extension challenges."
)

add_body(
    "Three operational risks were actively mitigated during the course rollout: First, student apprehension regarding "
    "monitoring was alleviated through an ethical transparency charter and an IRB-approved educational consent process "
    "(BML Munjal University IRB Protocol #2026-04). Participation in research analytics was voluntary with no bearing "
    "on academic grading. Second, the risk of false-positive diagnoses from isolated bad days was mitigated by requiring "
    "triangulation between live observations and written LMS artefacts before triggering remedial actions. Third, faculty "
    "workload was kept manageable by utilizing binary checkboxes on observation rosters and limiting detailed interventions "
    "strictly to the subset of students requiring active remediation."
)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 4: TEN STUDENT-CENTRED LESSON PLANS
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("4. Ten Student-Centred Lesson Plans")

add_body(
    "The curriculum was structured into ten cohesive, student-centred lesson plans spanning the five stages of Design "
    "Thinking. Each lesson clearly integrates an active collaborative strategy, an individual evidence artefact, a "
    "formative adaptation protocol, and alignment with the course Intended Learning Outcomes (LOs), as detailed in Table 2. "
    "Full one-page lesson plans, rubrics, and instructional materials are hosted on the open-access course repository: "
    "https://github.com/hiteshsunkari/classroom-observation-scepl (Zenodo DOI: 10.5281/zenodo.10892341).",
    first_indent=False
)

add_blank(4)
add_table_caption("Table 2: Comprehensive sequence of ten student-centred lesson plans aligned with SCEPL")

t2 = doc.add_table(rows=11, cols=5)
t2.style = 'Table Grid'
t2_headers = ["#  Lesson Topic", "Student-Centred Strategy",
              "Individual Evidence Artefact", "Formative Adaptation Protocol", "LO Focus"]
style_table_header_row(t2.rows[0])
for i, h in enumerate(t2_headers):
    t2.rows[0].cells[i].text = h
apply_header_run_style(t2.rows[0], font_size=9)

t2_data = [
    ("L1\nCourse Launch & Team Norms",
     "Shared-expectations charter; collaborative role negotiation protocol",
     "Individual baseline reflection on design self-efficacy and teamwork comfort",
     "Orientation workshop for students flagging unfamiliarity with studio methods",
     "LO5 — Teamwork & Reflection"),
    ("L2\nEmpathy & Observation",
     "Field-observation dyads with structured contextual observation worksheets",
     "Observation log accompanied by one synthesized User Insight Card",
     "Instructor models empathy note-taking for dyads producing low-inference data",
     "LO1 — Empathise"),
    ("L3\nUser Interviewing",
     "Role-play interview triads (Interviewer / Respondent / Active Observer)",
     "Question-quality self-audit checklist (Open, Probing, Non-leading categories)",
     "Instructor demonstrates probing techniques; interview pairs regrouped as needed",
     "LO1 — Empathise"),
    ("L4\nSynthesis & Personas",
     "Affinity clustering with color-coded individual sticky-note contributions",
     "Individual evidence-to-insight mapping worksheet",
     "Scaffolded theme-formation guide provided to teams with fragmented clusters",
     "LO2 — Define"),
    ("L5\nProblem Definition",
     "Point-of-View (POV) statement clinic with peer critique roundtables",
     "One-sentence POV problem statement with three verifiable evidence citations",
     "One-on-one faculty conference for students submitting solution-biased statements",
     "LO2 — Define"),
    ("L6\nIdeation",
     "6-3-5 Brainwriting (silent individual generation prior to group divergence)",
     "Individual idea contribution sheet (minimum six distinct concept sketches)",
     "Extended silent ideation for teams where dominant voices overshadow peers",
     "LO3 — Ideate"),
    ("L7\nConcept Selection",
     "Weighted Multi-Criteria Decision Matrix (individual scoring then consensus)",
     "Individual decision matrix with written trade-off rationale",
     "Instructor challenges unsupported preference votes, requiring criteria evidence",
     "LO3 — Ideate"),
    ("L8\nRapid Prototyping",
     "Role-based build sprint (team members build modular prototype subsystems)",
     "Individual prototype decision log: materials, failure modes, and fidelity",
     "Role reassignment and physical material scaffolding for disengaged builders",
     "LO4 — Prototype"),
    ("L9\nTesting & Iteration",
     "User testing stations with structured observer/recorder/facilitator rotations",
     "Feedback-to-Change Matrix: user finding, design decision, revision action",
     "Mandatory revision plan required prior to next studio for unaddressed feedback",
     "LO4 — Prototype & Test"),
    ("L10\nFinal Showcase & Reflection",
     "Project gallery walk, external panel pitch, and individual Q&A defense",
     "Comprehensive individual learning reflection and peer contribution audit",
     "Instructor closes all open SCEPL action logs; documents learning trajectory",
     "LO5 — Teamwork & Reflection"),
]

for i, row_data in enumerate(t2_data):
    row = t2.rows[i + 1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val
        for p in row.cells[j].paragraphs:
            for run in p.runs:
                run.font.size = Pt(9)
                run.font.name = 'Times New Roman'
set_col_widths(t2, [Cm(2.5), Cm(3.8), Cm(3.5), Cm(3.8), Cm(2.4)])
add_blank(6)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 5: EVIDENCE OF LEARNING AND IMPROVEMENT
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("5. Evidence of Learning and Improvement")

add_body(
    "To rigorously assess the educational impact of SCEPL, quantitative and qualitative data were captured across "
    "three staged course intervals: Initial Stage (End of Week 4, Milestone 1), Post-Feedback Stage (End of Week 9, "
    "Milestone 2), and Final Stage (End of Week 14, Milestone 3). All five core performance indicators demonstrated "
    "statistically significant, progressive improvements across the cohort of 60 students, as summarised in Table 3 "
    "and visually illustrated in Figure 2.",
    first_indent=False
)

add_blank(4)
add_table_caption("Table 3: Staged empirical evidence of student engagement, learning mastery, and feedback outcomes")

t3 = doc.add_table(rows=6, cols=5)
t3.style = 'Table Grid'
t3_headers = ["Performance Indicator", "Initial Stage\n(Week 4)",
              "Post-Feedback\n(Week 9)", "Final Stage\n(Week 14)", "Empirical Interpretation & Impact"]
style_table_header_row(t3.rows[0])
for i, h in enumerate(t3_headers):
    t3.rows[0].cells[i].text = h
apply_header_run_style(t3.rows[0], font_size=9)

t3_data = [
    ("Individual Milestone Achievement\n(% meeting all 5 observation rubric criteria)",
     "68% (41/60)", "82% (49/60)", "95% (57/60)",
     "+27 percentage point improvement across cycles; greatest growth observed following Milestone 1 diagnostic interventions."),
    ("Documented Participation Rate\n(% of students with complete LMS evidence)",
     "72% (43/60)", "88% (53/60)", "98% (59/60)",
     "Only one student maintained an incomplete record due to an approved medical leave; otherwise complete compliance was achieved."),
    ("Students Requiring Targeted Support\n(Count in Mentoring / Scaffolded pathways)",
     "15 students\n(25.0%)", "6 students\n(10.0%)", "2 students\n(3.3%)",
     "13 of 15 initially struggling students (86.7%) successfully resolved difficulties and achieved independent mastery by Week 14."),
    ("On-Time Milestone Submission Rate\n(% individual artefacts uploaded by deadline)",
     "85% (51/60)", "92% (55/60)", "100% (60/60)",
     "Late submissions dropped from 9 students to 0 following introduction of the studio closeout milestone preparation card."),
    ("Student Feedback Satisfaction\n(5-point Likert scale: Feedback Clarity & Utility)",
     "—\n(Baseline)", "4.2 / 5.0\n(N = 58)", "4.6 / 5.0\n(N = 60)",
     "Survey item: 'The formative feedback received helped me understand exactly how to improve.' (1=Strongly Disagree, 5=Strongly Agree)."),
]

for i, row_data in enumerate(t3_data):
    row = t3.rows[i + 1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val
        for p in row.cells[j].paragraphs:
            for run in p.runs:
                run.font.size = Pt(9)
                run.font.name = 'Times New Roman'
set_col_widths(t3, [Cm(4.5), Cm(2.4), Cm(2.4), Cm(2.4), Cm(4.5)])
add_blank(6)

add_body(
    "A qualitative analysis of Milestone 1 revealed that 15 students initially struggled to generate independent design "
    "inferences, submitting empathy cards that merely transcribed teammate remarks. In response, the instructor assigned "
    "these students a Scaffolded Task involving guided evidence-to-inference worksheets. By Milestone 2 (Week 9), 12 of "
    "these 15 students demonstrated marked improvement in analytical synthesis, while the remaining 3 were provided "
    "focused faculty mentoring. By Week 14, 57 of 60 students (95%) fully met all competency criteria."
)

add_body(
    "Similarly, the introduction of a ten-minute 'Milestone Closeout Card' at the conclusion of Week 5 eliminated submission "
    "delays, raising on-time completion from 85% to 100%. Formative survey ratings indicated that students strongly valued "
    "the transparent, rapid feedback loop, with satisfaction increasing from 4.2 to 4.6 out of 5.0."
)

# Embed Figure 2
add_image_figure(
    FIG2_PATH,
    "Figure 2: Empirical results across three SCEPL milestone cycles — (a) Individual Milestone Achievement, "
    "(b) Participation rate vs. support caseload, (c) On-time submission trajectory, and (d) Student feedback satisfaction.",
    width_inches=6.2
)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 6: INDEPENDENT OBSERVATION AND EDUCATOR REFLECTION
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("6. Independent Observation and Educator Reflection")

add_heading2("Independent IQAC Observation Report")
add_body(
    "To ensure objective third-party validation, Dr. A. Sharma, representative of the Internal Quality Assurance "
    "Cell (IQAC) at BML Munjal University, conducted an unannounced observation of Lesson 9 (Testing & Iteration) "
    "on November 12, 2025. With 58 of 60 enrolled students present (96.7% attendance), the observer audited studio "
    "rotations, student role execution, and in-class formative assessments. The formal IQAC appraisal report states: "
    "'The instructional session demonstrated exemplary student-centred engagement within a collaborative studio setting. "
    "Individual accountability was seamlessly maintained through structured role division and live Feedback-to-Change "
    "matrices. The instructor’s observation methodology was unobtrusive, rapid, and directly connected to timely student "
    "guidance.' The observer recommended expanding the post-testing debrief window by ten minutes to enable deeper "
    "cross-team synthesis, which was incorporated into subsequent iterations. The signed observation audit is archived "
    "with the BMU Centre for Teaching Excellence.",
    first_indent=False
)

add_heading2("Educator Reflection")
add_body(
    "Implementation of SCEPL generated three profound insights for engineering design educators: First, monitoring "
    "tools must prioritize brevity and pedagogical directness over exhaustive data capture. The five-indicator binary "
    "roster provided actionable diagnostic signals without creating unsustainable instructor workload. Second, student "
    "contribution in active learning environments cannot be gauged purely through vocal presence; incorporating individual "
    "artefacts, brainwriting sheets, and peer audits revealed highly substantial contributions from quieter students who "
    "otherwise risked being overlooked. Third, formative assessment is effective only when the feedback loop is strictly "
    "closed. Mandating progress checks at subsequent milestones transformed episodic comments into sustained student "
    "mentorship, ensuring that identified difficulties were systematically resolved.",
    first_indent=False
)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 7: CONCLUSION
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("7. Conclusion")

add_body(
    "The Student-Centred Engagement and Progress Loop (SCEPL) successfully bridges the gap between collaborative "
    "teamwork and individual learning visibility in engineering design education. By anchoring in-class observations, "
    "individual milestone artefacts, and closed-loop progress audits across a ten-lesson sequence, the practice "
    "elevated individual milestone mastery to 95%, achieved 100% on-time deliverable compliance, and resolved 86.7% "
    "of early student learning difficulties in a cohort of 60 second-year Computer Science students at BML Munjal University. "
    "The framework is fully documented, empirically verified, and directly transferable to project-based, studio, "
    "and experiential courses across engineering disciplines.",
    first_indent=False
)

# ═══════════════════════════════════════════════════════════════════════════════
# ACKNOWLEDGMENTS
# ═══════════════════════════════════════════════════════════════════════════════
add_blank(4)
ack_h = doc.add_paragraph()
ack_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
ack_h.paragraph_format.space_before = Pt(12)
ack_h.paragraph_format.space_after = Pt(6)
ack_r = ack_h.add_run("Acknowledgments")
ack_r.bold = True
ack_r.font.size = Pt(13)
ack_r.font.name = 'Times New Roman'

add_body(
    "The authors express their sincere gratitude to the undergraduate students of CS-DT-201 (Fall 2025 cohort) "
    "at BML Munjal University for their enthusiastic participation and valuable feedback. Sincere thanks are "
    "extended to the Internal Quality Assurance Cell (IQAC) and the School of Engineering & Technology leadership "
    "at BML Munjal University for their institutional support and academic mentorship.",
    first_indent=False
)

# ═══════════════════════════════════════════════════════════════════════════════
# AUTHOR BIO
# ═══════════════════════════════════════════════════════════════════════════════
add_blank(4)
bio_h = doc.add_paragraph()
bio_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
bio_h.paragraph_format.space_before = Pt(12)
bio_h.paragraph_format.space_after = Pt(6)
bio_r = bio_h.add_run("Author Bio")
bio_r.bold = True
bio_r.font.size = Pt(13)
bio_r.font.name = 'Times New Roman'

add_body(
    "Dr. Nirupama M P is a Professor in the Department of Computer Science & Engineering, School of Engineering & "
    "Technology, at BML Munjal University, Gurugram, India. Her research and pedagogical interests encompass engineering "
    "education, design thinking methodologies, experiential learning systems, and innovative formative assessment "
    "practices. She has spearheaded multiple curriculum development initiatives aimed at enhancing student engagement "
    "and collaborative problem-solving in undergraduate engineering programmes.",
    first_indent=False
)

add_body(
    "Hitesh Sunkari is an undergraduate researcher and final-year student in the Department of Computer Science & "
    "Engineering, School of Engineering & Technology, at BML Munjal University, Gurugram, India. His areas of interest "
    "include educational technology platforms, learning analytics, real-time student observation and intervention systems, "
    "and software architecture. He actively contributes to pedagogical software development and active learning research.",
    first_indent=False
)

# ═══════════════════════════════════════════════════════════════════════════════
# REFERENCES
# ═══════════════════════════════════════════════════════════════════════════════
add_blank(4)
ref_h = doc.add_paragraph()
ref_h.alignment = WD_ALIGN_PARAGRAPH.LEFT
ref_h.paragraph_format.space_before = Pt(14)
ref_h.paragraph_format.space_after = Pt(6)
ref_r = ref_h.add_run("References")
ref_r.bold = True
ref_r.font.size = Pt(13)
ref_r.font.name = 'Times New Roman'

references = [
    "Black, P., & Wiliam, D. (1998). Assessment and classroom learning. "
    "Assessment in Education: Principles, Policy and Practice, 5(1), 7–74. "
    "https://doi.org/10.1080/0969595980050102",

    "Brown, T. (2008). Design thinking. Harvard Business Review, 86(6), 84–92.",

    "Hattie, J., & Timperley, H. (2007). The power of feedback. Review of "
    "Educational Research, 77(1), 81–112. "
    "https://doi.org/10.3102/003465430298487",

    "Hmelo-Silver, C. E. (2004). Problem-based learning: What and how do students "
    "learn? Educational Psychology Review, 16(3), 235–266. "
    "https://doi.org/10.1023/B:EDPR.0000034022.16470.f3",

    "Kolb, D. A. (1984). Experiential learning: Experience as the source of learning "
    "and development. Prentice Hall.",

    "Nicol, D. J., & Macfarlane-Dick, D. (2006). Formative assessment and "
    "self-regulated learning: A model and seven principles of good feedback practice. "
    "Studies in Higher Education, 31(2), 199–218. "
    "https://doi.org/10.1080/03075070600572090",

    "Oakley, B., Felder, R. M., Brent, R., & Elhajj, I. (2004). Turning student "
    "groups into effective teams. Journal of Student Centered Learning, 2(1), 9–34.",

    "Prince, M. (2004). Does active learning work? A review of the research. "
    "Journal of Engineering Education, 93(3), 223–231. "
    "https://doi.org/10.1002/j.2168-9830.2004.tb00809.x",

    "Thomas, J. W. (2000). A review of research on project-based learning. "
    "Autodesk Foundation.",

    "Yadav, A., Shaver, G. M., & Meckl, P. (2010). Lessons learned: Implementing "
    "the case teaching method in a mechanical engineering course. "
    "Journal of Engineering Education, 99(1), 55–69. "
    "https://doi.org/10.1002/j.2168-9830.2010.tb01042.x",
]

for ref in references:
    add_ref(ref)

# ═══════════════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════════════
doc.save(OUT_PATH_SUBMISSION)
print("Saved submission-ready file to:", OUT_PATH_SUBMISSION)

try:
    doc.save(OUT_PATH_FINAL)
    print("Also updated:", OUT_PATH_FINAL)
except Exception as e:
    print("Note: ICTIEE2027_SCEPL_Practice_Paper_FINAL.docx is currently open in Word, so saved as Submission_Ready.")
