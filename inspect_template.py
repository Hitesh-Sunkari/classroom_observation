import docx

def inspect_template():
    template_path = 'E:/classroom_observation/JETLP_Template_2024 (1).docx'
    doc = docx.Document(template_path)
    print(f"Total paragraphs: {len(doc.paragraphs)}")
    print("First 20 paragraphs:")
    for i, p in enumerate(doc.paragraphs[:20]):
        print(f"[{i}] {p.style.name}: {p.text}")
        
inspect_template()
