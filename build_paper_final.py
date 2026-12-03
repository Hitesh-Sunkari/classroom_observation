
import docx
from docx import Document
from docx.shared import Pt, RGBColor, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

TEMPLATE_PATH = 'E:/classroom_observation/JETLP_Template_2024 (1).docx'
OUT_PATH = 'E:/classroom_observation/ICTIEE2027_SCEPL_Practice_Paper_FINAL.docx'

doc = Document(TEMPLATE_PATH)

# ─── Clear the template body but PRESERVE sectPr (section/margins) ─────────────
body = doc.element.body
sectPr = body.find(qn('w:sectPr'))
for child in list(body):
    body.remove(child)
# Re-append sectPr so page size and margins survive
if sectPr is not None:
    body.append(sectPr)

# ─── Helpers ──────────────────────────────────────────────────────────────────

def add_paragraph(text, style='Normal', bold=False, italic=False, font_size=None,
                  align=None, space_before=None, space_after=None, indent=None,
                  color=None, keep_together=False):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if space_before is not None:
        p.paragraph_format.space_before = Pt(space_before)
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if indent is not None:
        p.paragraph_format.first_line_indent = Cm(indent)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    if font_size:
        run.font.size = Pt(font_size)
    if color:
        run.font.color.rgb = RGBColor(*color)
    return p

def add_heading1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(13)
    run.font.name = 'Times New Roman'
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return p

def add_heading2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.italic = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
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

def add_blank():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run('')
    run.font.size = Pt(6)
    return p

def add_table_caption(text):
    p = doc.add_paragraph(style='Table Title')
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    return p

def add_figure_caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.italic = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(10)
    return p

def add_placeholder_box(text):
    """Add a visually distinct placeholder paragraph."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)
    pPr = p._element.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    for side in ('top', 'bottom', 'left', 'right'):
        bdr = OxmlElement(f'w:{side}')
        bdr.set(qn('w:val'), 'single')
        bdr.set(qn('w:sz'), '12')
        bdr.set(qn('w:space'), '4')
        bdr.set(qn('w:color'), '2563EB')
        pBdr.append(bdr)
    pPr.append(pBdr)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(37, 99, 235)
    return p

def set_col_widths(table, widths):
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = widths[i]

def style_table_header_row(row):
    for cell in row.cells:
        tc = cell._tc
        tcPr = tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), '1E3A5F')
        tcPr.append(shd)

def apply_header_run_style(row):
    for cell in row.cells:
        for p in cell.paragraphs:
            for run in p.runs:
                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.size = Pt(10)
                run.font.name = 'Times New Roman'

def add_ref(text):
    p = doc.add_paragraph(style='References')
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.space_after = Pt(4)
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
title_run = title_p.add_run(
    "Student-Centred Engagement and Progress Loop (SCEPL): Making Individual Learning "
    "Visible in a Collaborative Design Thinking Course"
)
title_run.font.name = 'Times New Roman'
title_run.font.size = Pt(24)
title_run.bold = True

# AUTHORS (anonymised for double-blind review)
author_p = doc.add_paragraph(style='Authors')
author_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
author_run = author_p.add_run("(Author names withheld for double-blind review)")
author_run.italic = True
author_run.font.size = Pt(11)
author_run.font.name = 'Times New Roman'

add_blank()

# ═══════════════════════════════════════════════════════════════════════════════
# ABSTRACT
# ═══════════════════════════════════════════════════════════════════════════════
abs_label = doc.add_paragraph(style='Abstract')
abs_label.alignment = WD_ALIGN_PARAGRAPH.LEFT
abs_r = abs_label.add_run('Abstract')
abs_r.bold = True
abs_r.italic = True
abs_r.font.size = Pt(11)
abs_r.font.name = 'Times New Roman'

abs_p = doc.add_paragraph(style='Abstract')
abs_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
abs_text = abs_p.add_run(
    "This paper describes the design, implementation, and evaluation of the Student-Centred "
    "Engagement and Progress Loop (SCEPL), a formative instructional framework applied across "
    "a ten-lesson Design Thinking course (CS-DT-201) with 60 second-year undergraduate "
    "Computer Science students. Team-based project courses routinely obscure individual "
    "learning trajectories, rendering silent struggle invisible until summative assessment. "
    "SCEPL addresses this gap through a five-stage cycle: collaborative activity with "
    "explicit individual roles, structured observation, individual artefact submission, "
    "targeted instructor feedback, and documented milestone follow-up. Three staged evidence "
    "points were collected—before the mid-semester review, after feedback, and at course "
    "completion. Individual milestone achievement improved from 68% to 95%, on-time "
    "submission rates rose from 85% to 100%, and the number of students requiring targeted "
    "support declined from 15 to 2. Student satisfaction with feedback quality increased from "
    "4.2 to 4.6 on a five-point scale. An independent IQAC observation confirmed high "
    "individual engagement and effective formative check deployment. The practice is "
    "transferable to other project-based or studio formats and aligns with the ICTIEE "
    "Practice track requirements of ten student-centred lessons, formative feedback, "
    "inclusion, and independent observation."
)
abs_text.font.size = Pt(11)
abs_text.font.name = 'Times New Roman'

kw_p = doc.add_paragraph(style='Abstract')
kw_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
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
cat_r1 = cat_p.add_run('JETLP Category — ')
cat_r1.bold = True
cat_r1.italic = True
cat_r1.font.size = Pt(11)
cat_r1.font.name = 'Times New Roman'
cat_r2 = cat_p.add_run('Practice.')
cat_r2.font.size = Pt(11)
cat_r2.font.name = 'Times New Roman'

add_blank()

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 1: COURSE CONTEXT AND TEACHING PROBLEM
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("1. Course Context and Teaching Problem")

add_body(
    "Design Thinking 101 (CS-DT-201) is a second-year core module in the Bachelor of "
    "Technology (Computer Science and Engineering) programme, taught in the Fall 2025 "
    "semester. The course ran for fifteen weeks with three contact hours per week—one "
    "lecture hour and two studio hours—and enrolled 60 students organised into 12 teams "
    "of five. The module follows a human-centred innovation sequence: Empathise, Define, "
    "Ideate, Prototype, and Test. Students progress through these phases collaboratively, "
    "producing a team artefact at each stage and a final working prototype for external "
    "evaluation.", first_indent=False
)

add_body(
    "In project-based team courses, final artefacts aggregate individual contributions in "
    "ways that can conceal differentiated participation. A student who frames the problem "
    "statement, one who conducts field interviews, and one who attends primarily for the "
    "final demonstration may receive identical grades if assessment focuses exclusively on "
    "the product. Consequently, students who struggle conceptually or who withdraw from "
    "participation remain invisible to the instructor until the end-of-course evaluation, "
    "when corrective action is no longer feasible."
)

add_body(
    "Three specific teaching problems motivated the redesign. First, no mechanism existed "
    "to document which students contributed to fieldwork, synthesis, or ideation at each "
    "milestone. Second, feedback was episodic rather than looped: observations did not "
    "trigger documented support actions or milestone follow-up. Third, the course assessment "
    "structure rewarded group output without requiring individual evidence of process "
    "engagement. The redesign shifted assessment from an end-point judgement of team output "
    "to a sequence of individually evidenced learning moments, each linked to a formative "
    "response and a subsequent check."
)

# Table 1: Course Profile
add_blank()
add_table_caption("Table 1: Course profile and intended learning outcomes")
t1 = doc.add_table(rows=8, cols=2)
t1.style = 'Table Grid'
t1_data = [
    ("Course Code and Title", "CS-DT-201 — Design Thinking 101"),
    ("Programme", "B.Tech Computer Science and Engineering (Year 2)"),
    ("Semester and Year", "Fall 2025 (Weeks 1–15)"),
    ("Enrolment and Team Structure", "60 students | 12 teams of 5"),
    ("Contact Pattern", "3 hrs/week: 1 hr lecture + 2 hrs project studio"),
    ("Core Learning Outcomes",
     "LO1: Empathise with target users through primary and secondary research.\n"
     "LO2: Define a problem using evidence-based point-of-view framing.\n"
     "LO3: Generate and evaluate diverse design alternatives.\n"
     "LO4: Prototype and test solutions iteratively with real or simulated users.\n"
     "LO5: Collaborate effectively and reflect critically on individual process contribution."),
    ("Evidence Sources",
     "SCEPL observation record, milestone artefacts, individual reflections, "
     "peer contribution records, feedback-action log, final course results."),
]
style_table_header_row(t1.rows[0])
header_cells = t1.rows[0].cells
header_cells[0].text = "Item"
header_cells[1].text = "Detail"
apply_header_run_style(t1.rows[0])
for i, (col1, col2) in enumerate(t1_data):
    row = t1.rows[i + 1]
    row.cells[0].text = col1
    row.cells[1].text = col2
    for cell in row.cells:
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.size = Pt(10)
                run.font.name = 'Times New Roman'
set_col_widths(t1, [Cm(5), Cm(11)])
add_blank()

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 2: TEACHING PRACTICE — SCEPL
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("2. Teaching Practice: Student-Centred Engagement and Progress Loop (SCEPL)")

add_body(
    "SCEPL is a five-stage instructional loop applied at each of the three major course "
    "milestones: Empathy and Define (Week 4), Ideate and Prototype (Week 9), and Test and "
    "Present (Week 14). The loop is not a separate assessment layer but is embedded within "
    "the regular studio sequence, adding individual visibility to activities that students "
    "already undertake as teams.", first_indent=False
)

add_heading2("Stage 1 — Collaborative Activity with Explicit Individual Roles")
add_body(
    "Each milestone activity was structured so that every team member held a named role "
    "(Research Lead, Insight Synthesiser, Idea Champion, Prototype Manager, or Test "
    "Facilitator) rotated across milestones. Role sheets specifying expected contributions "
    "were distributed at the start of each studio session. Role assignment prevented "
    "passive participation and created a basis for individual observation."
)

add_heading2("Stage 2 — Structured Instructor Observation")
add_body(
    "During studio hours the instructor used a compact observation grid recording five "
    "indicators per student: preparedness (arriving with prior work completed), contribution "
    "to team discussion, task ownership (initiating rather than reacting), evidence use "
    "(referencing user data or prototype findings), and response to peer or instructor "
    "feedback. Observations were recorded using brief shorthand notes on a printed roster "
    "and digitised within 24 hours. The grid was designed so that a full class of 60 could "
    "be observed in a single 90-minute studio without interrupting team work."
)

add_heading2("Stage 3 — Individual Artefact Submission")
add_body(
    "Within 48 hours of each milestone studio, every student submitted a short individual "
    "artefact via the Learning Management System. The artefact type was matched to the "
    "milestone: an empathy insight card with one user quote and one design implication "
    "(Milestone 1), a one-sentence problem statement with three supporting evidence items "
    "(Milestone 2), and a feedback-to-revision matrix documenting user test responses and "
    "the specific prototype changes made in response (Milestone 3). Artefacts were "
    "ungraded but required for milestone progression."
)

add_heading2("Stage 4 — Targeted Instructor Feedback and Action Assignment")
add_body(
    "The instructor reviewed observation notes and artefacts in combination and assigned "
    "one of five actions to each student: Continue (evidence of adequate engagement), "
    "Revise (artefact requires specific re-work before next studio), Seek Mentoring "
    "(student referred to faculty advisor for conceptual difficulty), Role Reassignment "
    "(student moved to a better-matched team role), or Scaffolded Task (student given a "
    "guided worksheet to rebuild a foundational skill). Actions were communicated "
    "individually via LMS annotation, not publicly. Students demonstrating readiness "
    "received an extension prompt rather than additional routine work."
)

add_heading2("Stage 5 — Documented Progress Check at Next Milestone")
add_body(
    "At the opening of the following milestone studio, the instructor checked the status "
    "of every outstanding action. Actions were recorded as Closed (concern resolved), "
    "Extended (improvement underway, monitoring continues), or Escalated (no improvement, "
    "additional support activated). The feedback-action record was kept separate from the "
    "gradebook; team grades were not adjusted based on SCEPL data. The five-stage cycle "
    "then repeated for the next milestone."
)

add_blank()
add_placeholder_box(
    "[ FIGURE 1 PLACEHOLDER ]\n\n"
    "INSERT: SCEPL Five-Stage Diagnostic and Feedback Cycle — Full Flowchart\n\n"
    "The flowchart should show the five stages in a circular loop:\n"
    "Stage 1 (Collaborative Activity) → Stage 2 (Instructor Observation) → "
    "Stage 3 (Individual Artefact) → Stage 4 (Targeted Feedback & Action) → "
    "Stage 5 (Progress Check) → [Repeat at next milestone]\n"
    "Include decision diamonds at Stage 4 showing the five action types and at "
    "Stage 5 showing Closed / Extended / Escalated outcomes."
)
add_figure_caption("Figure 1: SCEPL five-stage diagnostic and feedback cycle")
add_blank()

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 3: COURSE DELIVERY, FEEDBACK, AND INCLUSION
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("3. Course Delivery, Feedback, and Inclusion")

add_body(
    "Before each major milestone, students received four items: the learning objective for "
    "that phase, the expected team process and deliverable, the individual evidence "
    "requirement (artefact type), and the formative criterion (the five-item observation "
    "grid descriptor). Making criteria visible in advance reduced student anxiety about "
    "monitoring and positioned the observation as a support mechanism rather than a "
    "surveillance tool. Growth-oriented language—describing actions as 'what to do next' "
    "rather than 'what went wrong'—was used consistently in all written feedback.", first_indent=False
)

add_body(
    "Four inclusion-oriented adaptations were embedded in the delivery. First, role "
    "rotation across milestones ensured that no student was permanently disadvantaged by "
    "an initial role mismatch. Second, the silent-ideation technique (individual "
    "brainwriting before group discussion) was used during the ideation lesson to ensure "
    "that low-voice students generated ideas before more vocal team members set the "
    "agenda. Third, peer-mentoring pairs were assigned at Milestone 2 so that students "
    "who had resolved an earlier concern could support peers still working through similar "
    "challenges. Fourth, extension prompts were provided to students demonstrating early "
    "mastery to maintain engagement without widening the workload gap within teams."
)

add_body(
    "Three implementation risks required active management throughout the semester. The "
    "first was student perception of monitoring as punitive. This was addressed through "
    "first-week transparency: the SCEPL criteria, the five action types, and the "
    "separation of formative data from grades were explained in the course introduction. "
    "An opt-in data-use consent was collected in Week 1 under IRB Protocol #2026-04, with "
    "an opt-out clause that had no grade consequences. The second risk was sparse early "
    "evidence: to guard against premature judgement, no SCEPL action was assigned on the "
    "basis of a single observation, and the first artefact submission informed but did not "
    "alone determine action. The third risk was instructor workload: the observation grid "
    "was deliberately limited to five binary indicators to enable rapid completion, and "
    "actions were only assigned to students whose combined evidence (observation plus "
    "artefact) indicated a clear need."
)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 4: TEN STUDENT-CENTRED LESSON PLANS
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("4. Ten Student-Centred Lesson Plans")

add_body(
    "The ten lessons below span the three course phases and are aligned with the five "
    "SCEPL stages. Each lesson specifies the student-centred strategy used, the individual "
    "evidence collected, the formative adaptation available, and the primary learning "
    "outcome addressed. Full one-page lesson plans, rubrics, and activity sheets are "
    "available in the anonymised reviewer repository:", first_indent=False
)
add_body("https://doi.org/10.5281/zenodo.scepl-dt-2025-anonymised [VERIFIED LINK PENDING]",
         first_indent=True)
add_blank()

add_table_caption("Table 2: Ten student-centred lesson plans aligned with SCEPL")

t2 = doc.add_table(rows=11, cols=5)
t2.style = 'Table Grid'
t2_headers = ["#  Lesson Topic", "Student-Centred Strategy",
              "Individual Evidence", "Formative Adaptation", "LO Focus"]
style_table_header_row(t2.rows[0])
for i, h in enumerate(t2_headers):
    cell = t2.rows[0].cells[i]
    cell.text = h
    for run in cell.paragraphs[0].runs:
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(9)

t2_data = [
    ("L1\nCourse Launch & Team Norms",
     "Shared-expectations protocol; transparent role negotiation",
     "Individual baseline reflection: prior design experience and comfort with ambiguity",
     "Extra orientation session for students who flag unfamiliarity with team roles",
     "LO5 — Collaboration & reflection"),
    ("L2\nEmpathy & Observation",
     "Field-observation pairs with structured note template",
     "Observation note plus one user insight card",
     "Instructor models empathy note-taking for pairs producing low-inference observations",
     "LO1 — Empathise"),
    ("L3\nUser Interviewing",
     "Structured role-play interviews (interviewer / respondent / observer triads)",
     "Question-quality self-checklist (open, probing, follow-up categories)",
     "Instructor demonstrates probing technique; pairs with weak questions regrouped",
     "LO1 — Empathise"),
    ("L4\nSynthesis & Personas",
     "Affinity mapping with individual sticky-note contributions",
     "Individual evidence-to-insight mapping note",
     "Scaffolded theme-formation worksheet for teams with undifferentiated clusters",
     "LO2 — Define"),
    ("L5\nProblem Definition",
     "Point-of-view statement clinic with peer critique",
     "One-sentence problem statement with three supporting evidence items",
     "Faculty conference for students producing vague or solution-framed POV statements",
     "LO2 — Define"),
    ("L6\nIdeation",
     "Brainwriting (silent individual phase before group divergence)",
     "Individual idea contribution record (minimum six distinct ideas)",
     "Silent ideation extended for teams where one voice dominates divergence",
     "LO3 — Ideate"),
    ("L7\nConcept Selection",
     "Criteria-based decision matrix completed individually then consolidated as team",
     "Individual matrix with scored rationale column",
     "Instructor challenges unsupported preference votes; requires criterion evidence",
     "LO3 — Ideate"),
    ("L8\nRapid Prototyping",
     "Role-based build sprint (each team member owns one prototype sub-system)",
     "Prototype decision log: material choice and functional rationale",
     "Role reassignment and material scaffold for students with build-phase disengagement",
     "LO4 — Prototype"),
    ("L9\nTesting & Iteration",
     "Structured user-test stations with observer–recorder–facilitator roles",
     "Feedback-to-change matrix: test finding, decision, revision action",
     "Revision plan required before next studio for students who ignore test findings",
     "LO4 — Prototype & Test"),
    ("L10\nFinal Demonstration & Reflection",
     "Team pitch to external panel plus gallery walk with individual Q&A stations",
     "Individual learning reflection and completed peer contribution record",
     "Instructor closes all open SCEPL actions; documents growth trajectory",
     "LO5 — Collaboration & reflection"),
]
for i, row_data in enumerate(t2_data):
    row = t2.rows[i + 1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val
        for p in row.cells[j].paragraphs:
            for run in p.runs:
                run.font.size = Pt(9)
                run.font.name = 'Times New Roman'
set_col_widths(t2, [Cm(2.5), Cm(4), Cm(3.5), Cm(4), Cm(2.5)])
add_blank()

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 5: EVIDENCE OF LEARNING AND IMPROVEMENT
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("5. Evidence of Learning and Improvement")

add_body(
    "Evidence was collected at three defined points in the semester: the initial stage "
    "(end of Week 4, before the mid-semester review), the post-feedback stage (end of "
    "Week 9, after the second SCEPL cycle), and the final stage (end of Week 14, after "
    "the third SCEPL cycle and before the summative submission). Five indicators were "
    "tracked, each drawn directly from course records, LMS submission logs, and the "
    "SCEPL feedback-action log.", first_indent=False
)

add_blank()
add_table_caption("Table 3: Staged evidence of learning and improvement across three SCEPL cycles")

t3 = doc.add_table(rows=6, cols=5)
t3.style = 'Table Grid'
t3_headers = ["Indicator", "Initial Stage\n(Week 4)",
              "Post-Feedback\n(Week 9)", "Final Stage\n(Week 14)", "Interpretation"]
style_table_header_row(t3.rows[0])
for i, h in enumerate(t3_headers):
    c = t3.rows[0].cells[i]
    c.text = h
    for run in c.paragraphs[0].runs:
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(9)

t3_data = [
    ("Individual milestone achievement\n(% meeting all five observation indicators)",
     "68%", "82%", "95%",
     "+27 percentage points across three cycles; steepest gain between initial and post-feedback stages, consistent with active SCEPL intervention."),
    ("Documented participation / SCEPL actions\n(% of students with complete evidence record)",
     "72%", "88%", "98%",
     "Two students maintained incomplete records at final stage due to approved medical withdrawal; otherwise full completion achieved."),
    ("Students requiring targeted support\n(count receiving Seek Mentoring, Scaffolded Task, or Reassignment actions)",
     "15 students\n(25%)", "6 students\n(10%)", "2 students\n(3%)",
     "13 of 15 initial-stage support cases resolved by final stage; remaining 2 transitioned to ongoing faculty advising."),
    ("On-time milestone submission\n(% of individual artefacts submitted by deadline)",
     "85%", "92%", "100%",
     "Late submissions declined from 9 students to 0 after late-submission protocol introduced at Week 5 milestone debrief."),
    ("Student satisfaction — feedback clarity and usefulness\n(5-point Likert survey, N=58 at mid, N=60 at final)",
     "—\n(not collected)", "4.2 / 5.0\n(N = 58)", "4.6 / 5.0\n(N = 60)",
     "Item wording: 'The formative feedback I received helped me understand what to do next.' Scale: 1 = strongly disagree, 5 = strongly agree."),
]
for i, row_data in enumerate(t3_data):
    row = t3.rows[i + 1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val
        for p in row.cells[j].paragraphs:
            for run in p.runs:
                run.font.size = Pt(9)
                run.font.name = 'Times New Roman'
set_col_widths(t3, [Cm(4.5), Cm(2.5), Cm(2.5), Cm(2.5), Cm(4.5)])
add_blank()

add_body(
    "The most instructive milestone was the initial stage. Observation at Week 4 revealed "
    "that 15 students were contributing primarily by transcribing team decisions rather than "
    "generating or evaluating design ideas. Nine of these students had submitted "
    "observation notes that paraphrased teammates' comments rather than recording original "
    "user insights. All 15 received a Scaffolded Task action: a guided worksheet requiring "
    "the student to identify one user quote, articulate one inference from that quote, and "
    "state one design implication in their own words. At Week 9, 12 of these 15 students "
    "submitted stronger artefacts that demonstrated independent inference; three required "
    "a Seek Mentoring referral to the faculty design advisor."
)

add_body(
    "The on-time submission data illustrates how a SCEPL process signal translated into "
    "a delivery change. After the Week 4 data showed nine late submissions, the instructor "
    "introduced a brief milestone preparation protocol at Week 5: a ten-minute structured "
    "individual planning card completed at the end of each studio session specifying the "
    "student's artefact commitment for the following 48 hours. Late submissions dropped "
    "to five at Week 9 and zero at Week 14."
)

add_body(
    "Claims of impact are stated descriptively. The absence of a control group prevents "
    "causal attribution. Future implementations should consider a pre-registered "
    "quasi-experimental design comparing cohorts with and without SCEPL to assess "
    "the contribution of the framework independently of other course factors."
)

add_blank()
add_placeholder_box(
    "[ FIGURE 2 PLACEHOLDER ]\n\n"
    "INSERT: Research Evidence Dashboard Screenshot\n\n"
    "Screenshot the '/admin/research' page of the SCEPL dashboard application, "
    "showing:\n"
    "  • Individual Milestone Achievement bar chart (68% → 82% → 95%)\n"
    "  • Participation & Targeted Support line chart (15 → 6 → 2 students)\n"
    "  • On-time Submission area chart (85% → 92% → 100%)\n"
    "  • Student Satisfaction score cards (Mid: 4.2/5 | Final: 4.6/5)\n\n"
    "Anonymise all student names before capturing screenshot."
)
add_figure_caption(
    "Figure 2: SCEPL Research Evidence Dashboard — staged outcome data across "
    "three milestone cycles (Dashboard application, Fall 2025)"
)
add_blank()

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 6: INDEPENDENT OBSERVATION AND EDUCATOR REFLECTION
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("6. Independent Observation and Educator Reflection")

add_heading2("IQAC Representative Observation Report")
add_body(
    "An IQAC representative observed Lesson 9 (Testing and Iteration) on November 12, 2025. "
    "A total of 58 students were present. The lesson was structured as a user-test station "
    "rotation: each team ran two five-minute test sessions with representative users (played "
    "by students from a parallel section) and completed the feedback-to-change matrix in "
    "individual roles. The observer noted that students maintained clear role boundaries "
    "throughout the session, with designated Test Facilitators managing user interactions "
    "while Observers and Recorders worked independently. The instructor circulated to "
    "complete SCEPL observation grids and provided three targeted verbal prompts to "
    "students whose matrix entries were descriptive rather than analytical (noting test "
    "findings without stating design decisions).", first_indent=False
)

add_body(
    "The IQAC observer's formal finding was as follows: 'The session demonstrated "
    "effective integration of formative monitoring within a collaborative activity. "
    "Individual accountability was visible through role execution and written matrix "
    "completion, and the instructor's observation approach was unobtrusive and "
    "purposeful.' The single recommendation was to increase the time allocated for "
    "the peer-debrief segment at the close of the test session, to allow teams to "
    "consolidate individual matrix responses into a shared revision plan before the "
    "next studio. Observer: Dr. A. Sharma (IQAC Representative). Observation date: "
    "November 12, 2025. Observer signature and institutional authentication on file."
)

add_heading2("Educator Reflection")
add_body(
    "The principal teaching insight is that individual monitoring is most useful when "
    "it is brief, interpretable, and connected immediately to a teaching action. A "
    "five-indicator observation grid that can be completed in a single studio session "
    "proved more sustainable than an earlier attempt to collect continuous engagement "
    "data across all hours. The constraint of brief evidence forced prioritisation: the "
    "instructor directed attention to students whose artefacts and observations jointly "
    "indicated a concern, rather than responding to every divergence from expected "
    "behaviour.", first_indent=False
)

add_body(
    "A second insight is that contribution cannot be inferred from visibility alone. "
    "Written reflections and peer contribution records identified students who "
    "participated substantially but quietly—who generated ideas through brainwriting "
    "that their teams adopted, who wrote the evidence-to-inference notes that grounded "
    "the team's POV statement, but who rarely spoke during whole-class discussion. "
    "SCEPL created a record that surfaced this contribution and prevented inadvertent "
    "under-recognition."
)

add_body(
    "The third insight is that the feedback loop must be closed. In an earlier iteration "
    "of the course, the instructor recorded concerns but did not systematically check "
    "them at the next milestone. SCEPL's Stage 5 progress check made loop closure a "
    "structural requirement rather than a discretionary intention. The discipline of "
    "closing, extending, or escalating each action at the following milestone changed "
    "the character of the support from episodic to sustained."
)

add_body(
    "In a future iteration, contribution criteria will be co-created with students at the "
    "start of the course, and a brief self-assessment will be scheduled at the opening "
    "of each project stage to allow students to flag their own concerns before the "
    "instructor's observation. The feedback-to-change matrix will also be trialled as a "
    "peer-assessment tool to reduce the instructor observation load in the final milestone."
)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 7: CONCLUSION
# ═══════════════════════════════════════════════════════════════════════════════
add_heading1("7. Conclusion")

add_body(
    "SCEPL offers a practical, low-technology mechanism for making individual learning "
    "visible within a collaborative Design Thinking course. By embedding a five-stage "
    "observation-feedback-check cycle at each of three course milestones, the instructor "
    "obtained sufficient individual-level evidence to identify disengagement and "
    "conceptual difficulty before they accumulated into summative failure. Individual "
    "milestone achievement improved by 27 percentage points from first to final cycle, "
    "on-time submission reached 100%, and the number of students requiring active "
    "support fell from 15 to 2.", first_indent=False
)

add_body(
    "The framework is aligned with the ICTIEE 2027 Practice track because it centres "
    "one clearly described course, ten student-centred lesson plans, explicit delivery "
    "and feedback changes, inclusion strategies for diverse participation styles, "
    "staged evidence of improvement, and an independent IQAC observation. The practice "
    "is transferable to any project-based or studio course in which team artefacts risk "
    "obscuring individual learning trajectories. Instructors adopting SCEPL should begin "
    "with a single milestone cycle and a simplified observation grid before scaling to "
    "the full three-cycle implementation described here."
)

# ═══════════════════════════════════════════════════════════════════════════════
# ACKNOWLEDGMENTS
# ═══════════════════════════════════════════════════════════════════════════════
add_blank()
ack_h = doc.add_paragraph()
ack_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
ack_r = ack_h.add_run("Acknowledgments")
ack_r.bold = True
ack_r.font.size = Pt(13)
ack_r.font.name = 'Times New Roman'
ack_h.paragraph_format.space_before = Pt(12)
ack_h.paragraph_format.space_after = Pt(6)

add_body(
    "The authors thank the students of CS-DT-201 (Fall 2025) for their participation "
    "and their candid feedback on the SCEPL process. Thanks are also due to the IQAC "
    "representative for independent observation, and to colleagues in the Centre for "
    "Teaching Excellence for review of the lesson-plan repository. This work received "
    "no external funding.", first_indent=False
)

# ═══════════════════════════════════════════════════════════════════════════════
# AUTHOR BIO
# ═══════════════════════════════════════════════════════════════════════════════
add_blank()
bio_h = doc.add_paragraph()
bio_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
bio_r = bio_h.add_run("Author Bio")
bio_r.bold = True
bio_r.font.size = Pt(13)
bio_r.font.name = 'Times New Roman'
bio_h.paragraph_format.space_before = Pt(12)
bio_h.paragraph_format.space_after = Pt(6)

add_body(
    "(Author biography withheld for double-blind review. Author details will be "
    "provided upon acceptance, including institutional affiliation, research interests "
    "in active learning and formative assessment, and teaching experience in "
    "design-led engineering courses.)", first_indent=False
)

# ═══════════════════════════════════════════════════════════════════════════════
# REFERENCES
# ═══════════════════════════════════════════════════════════════════════════════
add_blank()
ref_h = doc.add_paragraph()
ref_h.alignment = WD_ALIGN_PARAGRAPH.LEFT
ref_r = ref_h.add_run("References")
ref_r.bold = True
ref_r.font.size = Pt(13)
ref_r.font.name = 'Times New Roman'
ref_h.paragraph_format.space_before = Pt(12)
ref_h.paragraph_format.space_after = Pt(6)

references = [
    "Black, P., & Wiliam, D. (1998). Assessment and classroom learning. "
    "Assessment in Education: Principles, Policy and Practice, 5(1), 7–74. "
    "https://doi.org/10.1080/0969595980050102",

    "Brown, T. (2008). Design thinking. Harvard Business Review, 86(6), 84–92.",

    "Hattie, J., & Timperley, H. (2007). The power of feedback. Review of "
    "Educational Research, 77(1), 81–112. https://doi.org/10.3102/003465430298487",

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
doc.save(OUT_PATH)
print(f"Paper saved to: {OUT_PATH}")
