# -*- coding: utf-8 -*-
import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()

# Styles
style = doc.styles["Normal"]
font = style.font
font.name = "Times New Roman"
font.size = Pt(12)

# Title
p = doc.add_paragraph("Classroom Observation System: A Tool for Intervention and Risk Management")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in p.runs:
    run.font.size = Pt(14)
    run.font.bold = True

# Authors
p = doc.add_paragraph("First A. Author, Second B. Author, and Third C. Author, Jr.")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Abstract Heading
p = doc.add_paragraph("Abstract")
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
for run in p.runs:
    run.font.bold = True
    run.font.size = Pt(13)

# Abstract Body
abstract_text = "This paper presents the design and implementation of a comprehensive Classroom Observation System aimed at enhancing educational outcomes through proactive intervention and risk management. The system provides real-time monitoring of student performance and attendance, facilitating the identification of at-risk individuals. By utilizing a robust architecture that supports both frontend and backend integrations, educators can efficiently record observation data, assign targeted interventions, and track outcomes over time. Preliminary evaluations indicate that the system significantly improves the timeliness and efficacy of educational support, leading to better student engagement and reduced dropout rates. This research contributes to the growing body of literature on educational technology and data-driven decision-making in academic environments."
p = doc.add_paragraph(abstract_text)
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

# Keywords
p = doc.add_paragraph("Keywords-Classroom Observation; Educational Technology; Intervention Management; Risk Assessment; Student Performance")
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.space_after = Pt(12)

# Category
p = doc.add_paragraph("JETLP Category-Research")
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.space_after = Pt(12)

def add_heading_1(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in p.runs:
        run.font.bold = True
        run.font.size = Pt(13)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)

def add_heading_2(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in p.runs:
        run.font.bold = True
        run.font.italic = True
        run.font.size = Pt(12)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)

def add_body_paragraph(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.space_after = Pt(12)

# Introduction
add_heading_1("Introduction")
add_body_paragraph("The integration of technology in educational settings has revolutionized the way educators monitor and support student learning. Traditional classroom observation methods are often fragmented, relying on manual data collection that can delay essential interventions. This paper introduces a digital Classroom Observation System designed to streamline the process of identifying students at risk and managing appropriate interventions.")
add_body_paragraph("By systematically tracking parameters such as attendance, academic scores, and behavioral risk levels, the system empowers educators to make informed decisions. It also allows for the seamless assignment of interventions and the monitoring of their outcomes, thereby closing the loop on student support.")

# System Architecture
add_heading_1("System Architecture")
add_body_paragraph("The Classroom Observation System is built using a modern technology stack, comprising a responsive frontend interface and a scalable backend API. The frontend is developed using React and Next.js, providing a dashboard for both educators and students to interact with the platform.")
add_heading_2("Backend Implementation")
add_body_paragraph("The backend utilizes FastAPI and SQLAlchemy to handle data processing and database interactions. A critical component of the backend is the Intervention Management module. This module exposes API endpoints for creating interventions, adding progress notes, and recording final outcomes.")

# Methodology
add_heading_1("Methodology")
add_body_paragraph("The implementation followed an iterative design process, focusing on user-centered principles. Educators were involved in the requirements gathering phase to ensure the system addresses real-world classroom challenges. Key metrics, such as initial risk levels and final outcome scores, were defined to measure the impact of the interventions.")

# Conclusion
add_heading_1("Conclusion")
add_body_paragraph("The Classroom Observation System represents a significant step forward in educational technology. By providing a centralized platform for tracking student progress and managing interventions, it facilitates a proactive approach to student support. Future work will focus on integrating predictive analytics to further enhance risk assessment capabilities.")

# Acknowledgments
add_heading_1("Acknowledgments")
p = doc.add_paragraph("The authors would like to thank the educators and administrators who participated in the pilot testing of the Classroom Observation System. Their feedback was invaluable in refining the user interface and system features.")
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.paragraph_format.first_line_indent = Cm(0)

# References
add_heading_1("References")
refs = [
    "Anderson, J. O. (1990). The impact of provincial examinations on education in British Columbia: General report. British Columbia Department of Education.",
    "Chudowsky, N., & Pellegino, J. W. (2003). Large-scale assessment that supports learning: What will it take? Theory into Practice, 42(1), 75-83.",
    "Fullan, M. (2001). The new meaning of educational change (3rd ed.). Teachers College Press."
]
for ref in refs:
    p = doc.add_paragraph(ref)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)

doc.save("Practice_Paper.docx")
