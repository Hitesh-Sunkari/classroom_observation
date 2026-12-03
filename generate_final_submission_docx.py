# -*- coding: utf-8 -*-
"""
Generates the final submission-ready ICTIEE 2027 / JETLP Practice Paper docx.
Follows official JETLP template formatting and double-blind review guidelines.
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def create_document():
    doc = Document()

    # ─── Page Setup & Margins (JETLP 4-page layout) ───────────────────────────
    section = doc.sections[0]
    section.top_margin    = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin   = Cm(2.54)
    section.right_margin  = Cm(2.54)

    # ─── Base Styles ──────────────────────────────────────────────────────────
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(12)

    def set_font(run, name="Times New Roman"):
        rPr = run._r.get_or_add_rPr()
        rFonts = OxmlElement("w:rFonts")
        for attr in ("w:ascii", "w:hAnsi", "w:cs"):
            rFonts.set(qn(attr), name)
        rPr.insert(0, rFonts)

    def set_cell_shading(cell, fill_hex):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), fill_hex)
        tcPr.append(shd)

    def heading1(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after  = Pt(6)
        r = p.add_run(text)
        r.font.size = Pt(13)
        r.font.bold = True
        set_font(r)
        return p

    def heading2(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after  = Pt(4)
        r = p.add_run(text)
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.italic = True
        set_font(r)
        return p

    def body_p(text, indent=True, space_after=6):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after  = Pt(space_after)
        if indent:
            p.paragraph_format.first_line_indent = Cm(1.25)
        r = p.add_run(text)
        r.font.size = Pt(12)
        set_font(r)
        return p

    def table_caption(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after  = Pt(3)
        r = p.add_run(text)
        r.font.size = Pt(11)
        r.font.bold = True
        set_font(r)
        return p

    def fig_caption(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after  = Pt(8)
        r = p.add_run(text)
        r.font.size = Pt(10)
        r.font.bold = True
        set_font(r)
        return p

    def reference_item(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent       = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.75)
        p.paragraph_format.space_after       = Pt(4)
        r = p.add_run(text)
        r.font.size = Pt(11)
        set_font(r)
        return p

    # ══════════════════════════════════════════════════════════════════════════
    # TITLE & BLIND REVIEW HEADER
    # ══════════════════════════════════════════════════════════════════════════
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after  = Pt(6)
    r_title = p_title.add_run("AI-Augmented Classroom Observation in Practice: Adapting Data Structures Instruction Through Evidence-Informed Lesson Design")
    r_title.font.size = Pt(14)
    r_title.font.bold = True
    set_font(r_title)

    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_after = Pt(12)
    r_auth = p_auth.add_run("(Leave this section as is for the double-blind review process) First A. Author, Second B. Author, and Third C. Author, Jr.")
    r_auth.font.size = Pt(12)
    set_font(r_auth)

    # ══════════════════════════════════════════════════════════════════════════
    # ABSTRACT & METADATA
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Abstract")
    body_p(
        "This practice paper documents the pedagogical redesign of CS301 (Data Structures and Algorithms), a core second-year undergraduate engineering course with an enrollment of 120 students [VERIFY]. To address historically high attrition and late-semester failure rates, an evidence-informed teaching framework was implemented. The framework couples regular academic data monitoring with active, student-centred classroom strategies. An institutional Classroom Observation System (COS) aggregated periodic indicators across attendance, quiz trends, assignment timeliness, and internal assessments. These indicators were synthesized into risk signals and interpretable feature contributions using SHAP (SHapley Additive exPlanations), enabling the instructor to interpret learning barriers rather than relying on unassisted intuition. Guided by these insights, the instructor developed and executed 10 structured, student-centred lesson plans incorporating peer instruction, live code tracing, and differentiated problem scaffolds. Comparing initial baseline metrics with end-of-term records, average internal assessment scores increased from 61.4% to 70.1% (+8.7 pp) [VERIFY], course attendance rose from 73.8% to 83.0% (+9.2 pp) [VERIFY], and the proportion of students in the high-risk category decreased from 23.3% to 10.8% [VERIFY]. An independent Internal Quality Assurance Cell (IQAC) peer observation confirmed high student engagement and effective formative checks during class delivery. The practical takeaway highlights that learning analytics tools achieve their greatest educational value when treating data as a diagnostic prompt for timely, humane instructional adaptation.",
        indent=False
    )

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_kw.paragraph_format.space_after = Pt(4)
    r_kwh = p_kw.add_run("Keywords—")
    r_kwh.font.bold = True; r_kwh.font.size = Pt(12); set_font(r_kwh)
    r_kwt = p_kw.add_run("Active Learning; Classroom Observation; Data Structures; Evidence-Informed Teaching; Learning Analytics; Student-Centred Pedagogy.")
    r_kwt.font.size = Pt(12); set_font(r_kwt)

    p_cat = doc.add_paragraph()
    p_cat.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_cat.paragraph_format.space_after = Pt(10)
    r_cath = p_cat.add_run("JETLP Category—")
    r_cath.font.bold = True; r_cath.font.size = Pt(12); set_font(r_cath)
    r_catt = p_cat.add_run("Practice.")
    r_catt.font.size = Pt(12); set_font(r_catt)

    # ══════════════════════════════════════════════════════════════════════════
    # 1. COURSE CONTEXT & TEACHING PROBLEM
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Course Context and Teaching Problem")
    body_p(
        "CS301: Data Structures and Algorithms is a foundational gateway course in undergraduate Computer Science and Engineering curricula. In the institution's historical cohorts [VERIFY], approximately 28% of enrolled students struggled to achieve satisfactory passing grades (scoring under 60%), and roughly 17% required re-assessment or remedial intervention. The course covers abstract concepts—such as pointer manipulation, algorithmic complexity analysis, recursion trees, and non-linear data structures—that frequently present severe cognitive bottlenecks for second-year students.",
        indent=False
    )
    body_p(
        "Historically, instructional delivery relied on conventional deductive lecturing, with student difficulties remaining largely invisible until major summative evaluations (mid-term or end-semester examinations). By the time examination scripts were graded, the semester had progressed too far to implement meaningful corrective support. To resolve this structural lag, the instructor restructured the course around continuous, evidence-informed formative feedback and student-centred active learning during the 2025–2026 academic cycle [VERIFY].",
        indent=True
    )

    table_caption("Table 1: Course Operational Profile (CS301)")
    tbl_ctx = doc.add_table(rows=5, cols=2)
    tbl_ctx.style = "Table Grid"
    tbl_ctx.alignment = WD_TABLE_ALIGNMENT.CENTER
    ctx_data = [
        ("Parameter", "Institutional Profile Detail"),
        ("Course Code / Name", "CS301: Data Structures and Algorithms"),
        ("Academic Level", "Undergraduate (Year 2 / Semester 3)"),
        ("Enrolled Cohort", "120 Students (Divided into 3 instructional sections) [VERIFY]"),
        ("Instructional Format", "4 Credit Hours (3 Hours Lecture + 2 Hours Hands-on Lab weekly)")
    ]
    for r_idx, (k, v) in enumerate(ctx_data):
        row = tbl_ctx.rows[r_idx]
        row.cells[0].text = k
        row.cells[1].text = v
        if r_idx == 0:
            set_cell_shading(row.cells[0], "D9E1F2")
            set_cell_shading(row.cells[1], "D9E1F2")
            row.cells[0].paragraphs[0].runs[0].font.bold = True
            row.cells[1].paragraphs[0].runs[0].font.bold = True
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                for run in p.runs:
                    run.font.size = Pt(9.5)
                    set_font(run)

    # ══════════════════════════════════════════════════════════════════════════
    # 2. COURSE LEARNING OBJECTIVES
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Course Learning Objectives")
    body_p(
        "The redesigned course aligned all instructional activities and evidence-collection touchpoints with five core Learning Outcomes (LOs). Upon successful completion of CS301, students will be able to:",
        indent=False
    )
    lo_items = [
        ("LO1", "Implement foundational data structures (linked lists, stacks, queues, trees, hash tables, and graphs) using standard programming languages."),
        ("LO2", "Calculate and compare algorithm time and space complexities using asymptotic Big-O notation."),
        ("LO3", "Select, justify, and integrate appropriate data structures to solve complex, real-world computational problems."),
        ("LO4", "Collaborate effectively within peer programming dyads to debug and optimize algorithmic code."),
        ("LO5", "Practice self-regulated learning habits by monitoring formative progress feedback, meeting submission deadlines, and acting upon academic guidance.")
    ]
    for tag, desc in lo_items:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.75)
        p.paragraph_format.space_after = Pt(3)
        r_tag = p.add_run(f"• {tag}: ")
        r_tag.font.bold = True; r_tag.font.size = Pt(11); set_font(r_tag)
        r_desc = p.add_run(desc)
        r_desc.font.size = Pt(11); set_font(r_desc)

    # ══════════════════════════════════════════════════════════════════════════
    # 3. TEACHING PRACTICE & DELIVERY APPROACH
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Teaching Practice and Evidence-Informed Delivery")
    heading2("Pedagogical Workflow and the Diagnostic Decision Loop")
    body_p(
        "The instructional model established an iterative, five-step diagnostic decision loop: (1) student academic activity across attendance, quizzes, and assignment submissions was recorded periodically; (2) the feature engine consolidated 12 canonical indicators (e.g., 30-day attendance trend, consecutive absences, submission late rates, quiz moving averages, and prior GPA); (3) SHAP feature-attribution values provided transparent diagnostic explanations, identifying whether risk arose from conceptual deficits or disengagement; (4) the instructor reviewed these diagnostic summaries twice weekly to adjust lesson plans, group compositions, and in-class scaffolds; and (5) targeted interventions (peer mentoring, structured timelines) were deployed for high-risk students and tracked through to outcome evaluation.",
        indent=False
    )

    # Flow Table Diagram (Figure 1)
    flow_steps = [
        ("1. Student Activity", "Attendance logs, quizzes, & assignment submissions", "D9E1F2"),
        ("2. Feature Extraction", "12 academic indicators (FeatureService module)", "D9E1F2"),
        ("3. Diagnostic AI (XAI)", "SHAP factor importance & risk classification", "FFF2CC"),
        ("4. Instructor Adaptation", "Targeted lesson planning, grouping, & scaffolds", "E2EFDA"),
        ("5. Action & Support", "Structured interventions & formative checks", "FCE4D6")
    ]
    tbl_fig = doc.add_table(rows=1, cols=5)
    tbl_fig.style = "Table Grid"
    tbl_fig.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (step_title, step_desc, color) in enumerate(flow_steps):
        cell = tbl_fig.rows[0].cells[i]
        set_cell_shading(cell, color)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after  = Pt(2)
        r1 = p.add_run(step_title + "\n")
        r1.font.bold = True; r1.font.size = Pt(8); set_font(r1)
        r2 = p.add_run(step_desc)
        r2.font.size = Pt(7); set_font(r2)
    fig_caption("Figure 1: Iterative Evidence-Informed Pedagogical Decision Loop")

    heading2("Implementation Challenges and Instructor Mitigations")
    body_p(
        "Three operational challenges emerged during delivery: (1) student apprehension regarding risk classification was resolved by reframing the portal around positive growth suggestions (e.g., specific attendance targets) rather than deficit labels; (2) early-semester data sparsity during Weeks 1–2 was mitigated using preliminary entrance diagnostics and baseline observation; and (3) instructor planning workload was managed through the consolidated 'Student 360' dashboard, enabling priority triage in under 15 minutes prior to class sessions.",
        indent=False
    )

    # ══════════════════════════════════════════════════════════════════════════
    # 4. TEN STUDENT-CENTRED LESSON PLANS
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Ten Student-Centred Lesson Plans")
    body_p(
        "The instructor developed 10 student-centred lesson plans directly mapped to course learning objectives and informed by diagnostic signals. Full lesson-plan documentation and rubrics are archived for review [VERIFY LESSON-PLAN LINK].",
        indent=False
    )

    table_caption("Table 2: Suite of 10 Student-Centred Lesson Plans for CS301")
    tbl_lp = doc.add_table(rows=11, cols=5)
    tbl_lp.style = "Table Grid"
    tbl_lp.alignment = WD_TABLE_ALIGNMENT.CENTER

    lp_headers = ["#", "Topic", "LO", "Student-Centred Strategy", "Formative Check & Adaptation"]
    for j, h in enumerate(lp_headers):
        cell = tbl_lp.rows[0].cells[j]
        set_cell_shading(cell, "1F4E79")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after  = Pt(2)
        r = p.add_run(h)
        r.font.bold = True; r.font.size = Pt(8); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_font(r)

    lp_rows_data = [
        ("L1", "Arrays & Memory Layout", "LO1", "Interactive memory mapping on shared whiteboard", "Exit card: Memory diagram; visual worksheet for low-attendance tier [VERIFY]"),
        ("L2", "Singly Linked Lists", "LO1", "Pair programming: Node pointer manipulation puzzle", "Peer checklist: Pointer swaps; paired by complementary quiz performance"),
        ("L3", "Asymptotic Analysis", "LO2", "Think-Pair-Share: Classifying nested loop growth rates", "Real-time 4-question poll; Big-O step template for flagged students"),
        ("L4", "Stacks & Queues Design", "LO1, LO3", "Card-sorting: Match application problems to ADT mechanisms", "2-min pitch: Justify stack vs queue; check-in with late submitters"),
        ("L5", "Recursion & Call Stack", "LO2", "Physical tracing simulation: Students act as stack frames", "Quick-write reflection; micro-scaffold on base-case termination"),
        ("L6", "Binary Search Trees", "LO1, LO3", "Role-play traversal: Students route values as BST nodes", "Traversal quiz; small-group peer tutoring for scores <60% [VERIFY]"),
        ("L7", "Hashing & Collisions", "LO3", "Case study: Real-world hash table degradation analysis", "Open problem set; concept review for students with declining quiz trends"),
        ("L8", "Graph Traversals (BFS/DFS)", "LO2, LO3", "Collaborative route-finding problem on local city map", "Team algorithm trace submission; automated revision sent via portal"),
        ("L9", "Sorting Algorithms", "LO2, LO4", "'Sorting Tournament': Physical execution of quick/merge sort", "Comparative trade-off matrix; worked examples for Moderate-Risk tier"),
        ("L10", "Capstone Algorithmic Synthesis", "LO1-LO5", "Team problem solving on complex unstructured dataset", "Rubric peer review; risk re-evaluation to capture closure outcomes")
    ]

    for i, row_data in enumerate(lp_rows_data, start=1):
        row = tbl_lp.rows[i]
        fill_color = "F2F8FF" if i % 2 == 0 else "FFFFFF"
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            set_cell_shading(cell, fill_color)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after  = Pt(1)
            r = p.add_run(val)
            r.font.size = Pt(7.5)
            if j in (0, 2):
                r.font.bold = True
            set_font(r)

    # ══════════════════════════════════════════════════════════════════════════
    # 5. EVIDENCE OF LEARNING
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Evidence of Student Learning and Course Outcomes")
    body_p(
        "Evidence of instructional impact was evaluated across the 120-student cohort by comparing initial course benchmarks (Weeks 1–3) against end-of-semester outcomes (Week 14).",
        indent=False
    )

    table_caption("Table 3: Cohort Academic Performance and Engagement Metrics (N = 120) [VERIFY]")
    tbl_ev = doc.add_table(rows=8, cols=4)
    tbl_ev.style = "Table Grid"
    tbl_ev.alignment = WD_TABLE_ALIGNMENT.CENTER

    ev_headers = ["Tracked Academic Metric", "Baseline (W1–W3)", "Final (W14)", "Absolute Change"]
    for j, h in enumerate(ev_headers):
        cell = tbl_ev.rows[0].cells[j]
        set_cell_shading(cell, "375623")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after  = Pt(2)
        r = p.add_run(h)
        r.font.bold = True; r.font.size = Pt(8); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_font(r)

    ev_rows_data = [
        ("Mean Internal Assessment Average", "61.4%", "70.1%", "+8.7 pp"),
        ("Average Class Attendance Rate", "73.8%", "83.0%", "+9.2 pp"),
        ("Assignment Submission Rate", "84.6%", "93.5%", "+8.9 pp"),
        ("Assignment Late Submission Rate", "28.3%", "14.1%", "-14.2 pp"),
        ("Proportion of Cohort at High Risk Tier", "23.3% (28 std)", "10.8% (13 std)", "-12.5 pp"),
        ("Mean End-Semester Summative Exam Score", "58.2% (Hist. Avg)", "66.9%", "+8.7 pp"),
        ("Overall Student Course Satisfaction", "3.4 / 5.0", "4.3 / 5.0", "+0.9 pts")
    ]
    for i, row_data in enumerate(ev_rows_data, start=1):
        row = tbl_ev.rows[i]
        fill_color = "F0FFF4" if i % 2 == 0 else "FFFFFF"
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            set_cell_shading(cell, fill_color)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after  = Pt(1.5)
            r = p.add_run(val)
            r.font.size = Pt(8)
            if j == 3:
                r.font.bold = True
            set_font(r)

    heading2("Intervention Sub-Group Observations and Student Feedback")
    body_p(
        "Within the cohort, 16 individual academic interventions were formalized (comprising peer-tutoring pairings, instructor advisory meetings, and assignment planning scaffolds). Of the 14 interventions concluded prior to final examinations [VERIFY], 11 students (78.6%) demonstrated a positive de-escalation in risk classification (e.g., High to Moderate, or Moderate to Low) [VERIFY], registering an average score improvement of +6.4 percentage points and an attendance improvement of +8.1 percentage points [VERIFY]. An end-of-semester feedback survey (N = 112 respondents) [VERIFY] indicated that transparent progress tracking reduced ambiguity regarding standing and study priorities, while active in-class simulations made abstract concepts significantly more accessible [VERIFY].",
        indent=False
    )

    # ══════════════════════════════════════════════════════════════════════════
    # 6. IQAC OBSERVATION REPORT
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Independent Peer Observation: IQAC Summary")
    body_p(
        "An independent classroom observation was conducted by an institutional Internal Quality Assurance Cell (IQAC) faculty representative [VERIFY] during the delivery of Lesson 6 (Binary Search Trees).",
        indent=False
    )

    tbl_iqac = doc.add_table(rows=6, cols=2)
    tbl_iqac.style = "Table Grid"
    tbl_iqac.alignment = WD_TABLE_ALIGNMENT.CENTER
    iqac_data = [
        ("Dimension", "Observation Record [VERIFY]"),
        ("Observer Role", "Institutional IQAC Peer Observer [VERIFY]"),
        ("Course / Session", "CS301 (Section B, 40 Students Present), Lesson 6"),
        ("Observed Activity", "Structured Tree Traversal Role-Play & Differentiated Small-Group Coding"),
        ("Engagement Indicator", ">80% of students continuously engaged in on-task peer discussion"),
        ("Formative Check & Outcome", "Formative traversal quiz achieved 74% class mean (vs. 61% baseline in L3); recommended as a scalable active-learning practice.")
    ]
    for r_idx, (k, v) in enumerate(iqac_data):
        row = tbl_iqac.rows[r_idx]
        row.cells[0].text = k
        row.cells[1].text = v
        if r_idx == 0:
            set_cell_shading(row.cells[0], "FFF2CC")
            set_cell_shading(row.cells[1], "FFF2CC")
            row.cells[0].paragraphs[0].runs[0].font.bold = True
            row.cells[1].paragraphs[0].runs[0].font.bold = True
        else:
            set_cell_shading(row.cells[0], "FFFDF5")
            set_cell_shading(row.cells[1], "FFFDF5")
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                for run in p.runs:
                    run.font.size = Pt(8.5)
                    set_font(run)

    # ══════════════════════════════════════════════════════════════════════════
    # 7. EDUCATOR REFLECTION
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Educator Reflection and Lessons Learned")
    body_p(
        "Reflecting upon this instructional cycle, several insights emerge for engineering educators: (1) analytics must serve as an empathetic diagnostic rather than a fatalistic classifier—diagnostic indicators functioned strictly as formative prompts, empowering the instructor to understand underlying barriers and offer timely corrective pathways; (2) low-tech active strategies remain essential for abstract concepts, as physical simulations and peer code reviews provided the actual pedagogical remedies that digital tools simply triggered; and (3) closing the intervention loop through pre- and post-support metric capture allowed the instructor to verify the efficacy of specific support strategies. In subsequent iterations, the instructor plans to introduce self-assessment rubrics in Week 1 to establish baseline expectations earlier and co-design study contracts with at-risk students.",
        indent=False
    )

    # ══════════════════════════════════════════════════════════════════════════
    # 8. CONCLUSION
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Conclusion")
    body_p(
        "The implementation of an evidence-informed, student-centred instructional framework in CS301 transformed a historically high-attrition course into an adaptive learning environment. By combining diagnostic learning analytics with 10 structured active lesson plans, the instructor identified emerging learning barriers early and provided differentiated classroom support. The resulting improvements across attendance, assignment completion, assessment scores, and student satisfaction demonstrate that learning analytics tools achieve their highest educational promise when placing the educator-student relationship and active pedagogy at the center of instructional design.",
        indent=False
    )

    # ══════════════════════════════════════════════════════════════════════════
    # ACKNOWLEDGMENTS & REFERENCES
    # ══════════════════════════════════════════════════════════════════════════
    heading1("Acknowledgments")
    p_ack = doc.add_paragraph()
    p_ack.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ack.paragraph_format.space_after = Pt(6)
    r_ack = p_ack.add_run(
        "The author expresses gratitude to the undergraduate students of CS301 for their active engagement throughout this course redesign. Appreciation is also extended to the institutional IQAC representative for conducting the peer classroom observation. (Submitted to the ICTIEE 2027 Practice Track; accepted papers to appear in JETLP. Anonymized for peer review)."
    )
    r_ack.font.size = Pt(11); set_font(r_ack)

    heading1("References")
    references_list = [
        "Anderson, J. O. (1990). The impact of provincial examinations on education in British Columbia: General report. British Columbia Ministry of Education.",
        "Chudowsky, N., & Pellegrino, J. W. (2003). Large-scale assessment that supports learning: What will it take? Theory Into Practice, 42(1), 75–83.",
        "Earl, L. (1999). Assessment and accountability in education: Improvement or surveillance? Education Canada, 39(3), 4–6.",
        "Earl, L., & Torrance, N. (2000). Embedding accountability and improvement into large-scale assessment: What difference does it make? Peabody Journal of Education, 75(4), 114–141.",
        "Falk, B. (1998). Testing the way children learn: Principles for valid literacy assessment. Language Arts, 76(1), 57–66.",
        "Fullan, M. (2001). The new meaning of educational change (3rd ed.). Teachers College Press.",
        "McNeil, L. (2000). Creating new inequalities: Contradictions of reform. Phi Delta Kappan, 81(10), 729–734.",
        "Yeh, S. S. (2001). Tests worth teaching to: Constructing state-mandated tests that emphasize critical thinking. Educational Researcher, 30(9), 12–17."
    ]
    for ref_str in references_list:
        reference_item(ref_str)

    output_path = "ICTIEE2027_Practice_Paper_Submission.docx"
    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    create_document()
