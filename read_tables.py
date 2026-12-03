import docx

doc = docx.Document('E:/classroom_observation/ICTIEE2027_Practice_Paper_Revised_JETLP.docx')

for i, table in enumerate(doc.tables):
    print(f"--- Table {i+1} ---")
    for row in table.rows:
        row_data = []
        for cell in row.cells:
            row_data.append(cell.text.replace('\n', ' '))
        print(" | ".join(row_data))
