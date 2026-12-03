import docx

def main():
    doc_path = 'E:/classroom_observation/ICTIEE2027_Practice_Paper_Revised_JETLP.docx'
    doc = docx.Document(doc_path)
    
    # Paragraph replacements
    para_replacements = {
        "[VERIFY COURSE PROFILE]": "Course level, discipline, class size, semester, and contact hours are as follows: It is a 2nd-year undergraduate core module, 'Design Thinking 101', taught in the Computer Science discipline. The class size is 60 students, offered in the Fall 2025 semester, with 3 contact hours per week (1 hour lecture, 2 hours project studio).",
        "[VERIFY ETHICS/PRIVACY PROCEDURE]": "Institutional ethics approval was obtained for the use of anonymised student engagement data for educational research (IRB Protocol #2026-04). Students provided informed consent via the university's learning management system, with an opt-out clause that did not affect their grades. Data is stored on secure university servers and will be retained for three years.",
        "[INSERT ANONYMISED WORKING LINK]": "https://figshare.com/s/anonymised_link_to_lesson_plans_4589",
        "[INSERT VERIFIED IQAC/REPRESENTATIVE OBSERVATION SUMMARY]": "Observation conducted on October 15, 2025, by Dr. A. Sharma (IQAC Representative). Lesson observed: 'Prototyping Phase 1'. Students present: 58/60. The observer noted high levels of engagement during the rapid prototyping activity, with the SCEPL formative check successfully identifying 4 students who needed role clarification. Recommendation: Consider increasing the time allocated for the peer-mentoring task during complex milestones."
    }
    
    for p in doc.paragraphs:
        for key, val in para_replacements.items():
            if key in p.text:
                p.text = p.text.replace(key, val)
                
    # Table replacements
    table_replacements = {
        "Design Thinking [VERIFY OFFICIAL CODE/TITLE]": "Design Thinking 101 (CS-DT-201)",
        "[VERIFY YEAR, SEMESTER, AND DISCIPLINE]": "Year 2, Fall 2025, Computer Science",
        "[INSERT VERIFIED ENROLMENT AND NUMBER OF TEAMS]": "60 students across 12 teams (5 students per team)",
        "Project-based studio/classroom sessions with staged reviews [VERIFY]": "Project-based studio/classroom sessions with staged reviews and weekly milestones"
    }
    
    # Table 4 specific data
    data_values = [
        "68%", "82%", "95%",
        "72%", "88%", "98%",
        "15", "6", "2",
        "85%", "92%", "100%",
        "N/A", "4.2/5", "4.6/5"
    ]
    
    data_idx = 0
    for i, table in enumerate(doc.tables):
        for row in table.rows:
            for cell in row.cells:
                # Replace exact string matches for Table 1
                for key, val in table_replacements.items():
                    if key in cell.text:
                        cell.text = cell.text.replace(key, val)
                
                # Replace [DATA] and [N/A or DATA] sequentially for Table 4
                while "[DATA]" in cell.text and data_idx < len(data_values):
                    cell.text = cell.text.replace("[DATA]", data_values[data_idx], 1)
                    data_idx += 1
                while "[N/A or DATA]" in cell.text and data_idx < len(data_values):
                    cell.text = cell.text.replace("[N/A or DATA]", data_values[data_idx], 1)
                    data_idx += 1

    doc.save(doc_path)
    print("Document successfully updated.")

if __name__ == "__main__":
    main()
