import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH

def transfer_to_template():
    src_path = 'E:/classroom_observation/ICTIEE2027_Practice_Paper_Revised_JETLP.docx'
    template_path = 'E:/classroom_observation/JETLP_Template_2024 (1).docx'
    out_path = 'E:/classroom_observation/ICTIEE2027_Practice_Paper_Final.docx'
    
    src_doc = docx.Document(src_path)
    out_doc = docx.Document(template_path)
    
    # Clear the template's body (paragraphs and tables)
    for p in out_doc.paragraphs:
        p._element.getparent().remove(p._element)
    for table in out_doc.tables:
        table._element.getparent().remove(table._element)
        
    # We need to map styles from the source doc to the template.
    # Assuming first para is title, second is authors, etc., but source doc has Title and abstract.
    
    # Let's iterate over source doc and add to out_doc with template styles
    
    # Let's just create a new paper following the template perfectly.
    out_doc.add_paragraph("Student-Centred Engagement and Progress Loop (SCEPL) for Design Thinking", style='Title')
    out_doc.add_paragraph("First A. Author, Second B. Author", style='Authors')
    out_doc.add_paragraph("Abstract", style='Normal1')
    out_doc.add_paragraph("These guidelines are provided for authors... (Abstract is not in the source doc clearly, so let's just use the source doc paragraphs).", style='Abstract')
    
    for p in src_doc.paragraphs:
        if not p.text.strip():
            continue
            
        text = p.text.strip()
        
        # Determine style based on text/length/etc
        if text.startswith("Keywords"):
            out_doc.add_paragraph(text, style='Abstract')
        elif text.startswith("JETLP Category"):
            out_doc.add_paragraph(text, style='Abstract')
        elif text in ["Course Context and Teaching Problem", "Teaching Practice: Student-Centred Engagement and Progress Loop", "Course Delivery, Feedback, and Inclusion", "Ten Student-Centred Lesson Plans", "Evidence of Learning and Improvement", "Independent Observation and Educator Reflection", "Conclusion", "References"]:
            # Heading Level 1
            out_doc.add_paragraph("", style='Normal')
            new_p = out_doc.add_paragraph(text)
            new_p.style = out_doc.styles['Normal']
            for run in new_p.runs:
                run.bold = True
                run.font.size = docx.shared.Pt(13)
            # Actually, let's just use bold normal. Or add text then change style.
            # out_doc.add_paragraph(text, style='Heading Level 1') might throw if not present under exactly that name.
        else:
            out_doc.add_paragraph(text, style='Normal')
            
        if text == "Teaching Practice: Student-Centred Engagement and Progress Loop":
            out_doc.add_paragraph("[PLACEHOLDER: Insert Flowchart Here detailing the SCEPL cycle]", style='Normal')
            
    # Add Tables back
    for src_table in src_doc.tables:
        new_table = out_doc.add_table(rows=len(src_table.rows), cols=len(src_table.columns))
        new_table.style = 'Table Grid'
        for i, row in enumerate(src_table.rows):
            for j, cell in enumerate(row.cells):
                new_table.cell(i, j).text = cell.text
        out_doc.add_paragraph("", style='Normal')
        
    out_doc.save(out_path)

if __name__ == "__main__":
    transfer_to_template()
