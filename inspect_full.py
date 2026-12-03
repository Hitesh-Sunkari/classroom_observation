import docx
from docx.oxml.ns import qn

def inspect_full_template():
    template_path = 'E:/classroom_observation/JETLP_Template_2024 (1).docx'
    doc = docx.Document(template_path)
    
    print("=== ALL PARAGRAPHS WITH STYLES ===")
    for i, p in enumerate(doc.paragraphs):
        print(f"[{i}] Style='{p.style.name}' | Align={p.alignment} | Text='{p.text[:120]}'")
    
    print("\n=== AVAILABLE STYLES ===")
    for s in doc.styles:
        if s.type.name in ['PARAGRAPH', 'CHARACTER']:
            print(f"  - '{s.name}' (type={s.type.name})")
    
    print("\n=== ALL TABLES ===")
    for i, table in enumerate(doc.tables):
        print(f"--- Table {i+1} ---")
        for row in table.rows:
            row_data = [cell.text[:60].replace('\n',' ') for cell in row.cells]
            print(" | ".join(row_data))
    
    print("\n=== DOCUMENT SECTIONS/MARGINS ===")
    for section in doc.sections:
        print(f"  Page size: {section.page_width.inches:.2f}\" x {section.page_height.inches:.2f}\"")
        print(f"  Margins: top={section.top_margin.inches:.2f}\", bottom={section.bottom_margin.inches:.2f}\", left={section.left_margin.inches:.2f}\", right={section.right_margin.inches:.2f}\"")

inspect_full_template()
