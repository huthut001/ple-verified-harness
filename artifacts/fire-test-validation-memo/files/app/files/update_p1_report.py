import docx

doc = docx.Document('Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx')

sec7_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == '7. Validation':
        sec7_idx = i
        break

print(f'Found Section 7 at paragraph {sec7_idx}')
with open('output/section_7_replacement_text.txt') as f:
    sec7_text = f.read()

# In the copy, replace P81 with sec7_text
p81 = doc.paragraphs[sec7_idx + 1]
p81.text = sec7_text

doc.save('output/CFDME-2025-041_Phase1_report_revB_with_Section7.docx')
print('Saved output/CFDME-2025-041_Phase1_report_revB_with_Section7.docx')
