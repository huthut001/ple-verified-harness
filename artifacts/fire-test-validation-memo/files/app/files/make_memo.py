import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_validation_memo():
    doc = docx.Document()

    # Set page margins (1 inch)
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # XML Helper Functions
    def set_cell_background(cell, fill_hex):
        tcPr = cell._element.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
        tcPr.append(shd)

    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._element.get_or_add_tcPr()
        tcMar = parse_xml(f'''
            <w:tcMar {nsdecls("w")}>
                <w:top w:w="{top}" w:type="dxa"/>
                <w:bottom w:w="{bottom}" w:type="dxa"/>
                <w:left w:w="{left}" w:type="dxa"/>
                <w:right w:w="{right}" w:type="dxa"/>
            </w:tcMar>
        ''')
        tcPr.append(tcMar)

    def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
        tcPr = cell._element.get_or_add_tcPr()
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}/>')
        borders = {'top': top, 'bottom': bottom, 'left': left, 'right': right}
        for b_name, b_style in borders.items():
            if b_style:
                val, sz, space, color = b_style
                b_el = parse_xml(f'<w:{b_name} {nsdecls("w")} w:val="{val}" w:sz="{sz}" w:space="{space}" w:color="{color}"/>')
                tcBorders.append(b_el)
            else:
                b_el = parse_xml(f'<w:{b_name} {nsdecls("w")} w:val="none"/>')
                tcBorders.append(b_el)
        tcPr.append(tcBorders)

    def format_table_header(row, col_widths=None):
        for idx, cell in enumerate(row.cells):
            set_cell_background(cell, "1F4E78")
            set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
            set_cell_borders(cell, bottom=('single', '12', '0', '0E2841'),
                                   top=('single', '4', '0', '1F4E78'),
                                   left=('none', '0', '0', 'auto'),
                                   right=('none', '0', '0', 'auto'))
            if col_widths and idx < len(col_widths):
                cell.width = col_widths[idx]
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for run in p.runs:
                    run.font.name = "Calibri"
                    run.font.size = Pt(9.5)
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(255, 255, 255)

    def format_table_data_cells(table, col_widths=None, alt_color="F7F9FA"):
        for r_idx, row in enumerate(table.rows[1:]):
            bg = alt_color if (r_idx % 2 == 1) else "FFFFFF"
            for c_idx, cell in enumerate(row.cells):
                set_cell_background(cell, bg)
                set_cell_margins(cell, top=80, bottom=80, left=140, right=140)
                set_cell_borders(cell, bottom=('single', '4', '0', 'E2E4E6'),
                                       top=('single', '4', '0', 'E2E4E6'),
                                       left=('none', '0', '0', 'auto'),
                                       right=('none', '0', '0', 'auto'))
                if col_widths and c_idx < len(col_widths):
                    cell.width = col_widths[c_idx]
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.15
                    for run in p.runs:
                        run.font.name = "Calibri"
                        run.font.size = Pt(9.5)
                        run.font.color.rgb = RGBColor(40, 40, 40)

    def add_callout(text_list, title=None, border_color="1F4E78", bg_color="EBF5FB"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.5)
        set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
        set_cell_borders(cell, left=('single', '36', '0', border_color),
                               top=('none', '0', '0', 'auto'),
                               bottom=('none', '0', '0', 'auto'),
                               right=('none', '0', '0', 'auto'))
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        if title:
            r_title = p.add_run(title + "\n")
            r_title.font.name = "Calibri"
            r_title.font.size = Pt(10.5)
            r_title.font.bold = True
            r_title.font.color.rgb = RGBColor(31, 78, 120) if border_color=="1F4E78" else RGBColor(180, 40, 40)
        
        for idx, t in enumerate(text_list):
            if idx > 0 or title:
                p_item = cell.add_paragraph()
                p_item.paragraph_format.space_before = Pt(2)
                p_item.paragraph_format.space_after = Pt(3)
                p_item.paragraph_format.line_spacing = 1.15
                r = p_item.add_run(t)
            else:
                r = p.add_run(t)
            r.font.name = "Calibri"
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(40, 40, 40)
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # Styles setup
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = 'Calibri'
    font_normal.size = Pt(10.5)
    font_normal.color.rgb = RGBColor(34, 34, 34)

    # Document Header
    p_header = doc.add_paragraph()
    p_header.paragraph_format.space_before = Pt(0)
    p_header.paragraph_format.space_after = Pt(2)
    r_firm = p_header.add_run("THE CFD MECHANICAL ENGINEER, LLC\n")
    r_firm.font.size = Pt(16)
    r_firm.font.bold = True
    r_firm.font.color.rgb = RGBColor(31, 78, 120)
    
    r_sub = p_header.add_run("4820 E River Rd, Suite 220, Tucson, AZ 85718  |  www.thecfdme.com  |  AZ Engineering Firm Registration\n")
    r_sub.font.size = Pt(8.5)
    r_sub.font.color.rgb = RGBColor(100, 100, 100)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(12)
    r_t = p_title.add_run("TECHNICAL VALIDATION MEMORANDUM")
    r_t.font.size = Pt(14)
    r_t.font.bold = True
    r_t.font.color.rgb = RGBColor(14, 40, 65)

    # Metadata Table
    meta_table = doc.add_table(rows=8, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_widths = [Inches(1.8), Inches(4.7)]
    meta_data = [
        ("TO:", "Marguerite Falk, PE — Technical Director & Reviewing Engineer (AZ PE #42798)"),
        ("FROM:", "Gordon Selby, PE — Owner & Principal Engineer (AZ PE #48213)"),
        ("DATE:", "October 10, 2025"),
        ("PROJECT ID:", "CFDME-2025-041 — Ocotillo Additive Structures WUI Wildfire, Phase 1"),
        ("MEMORANDUM ID:", "CFDME-2025-041-MEMO-VAL-01"),
        ("SUBJECT:", "ASTM E119 Companion Simulation Validation Evaluation & Disposition — Phase 1 Report Rev B (§7)"),
        ("GOVERNING PROCEDURES:", "CFDME Validation QA Procedure rev 2 (CFDME-QA-VAL-002; ASME V&V 20-2009);\nCFDME Modeling Standards — Fire & Buoyant Flows rev 4; CFDME Units SOP rev 2"),
        ("DISTRIBUTION & STATUS:", "Project QA Folder / Reviewer Queue; Internal Peer Review; Work Product of Record")
    ]
    for row_idx, (lbl, val) in enumerate(meta_data):
        row = meta_table.rows[row_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width, cell_val.width = meta_widths[0], meta_widths[1]
        set_cell_background(cell_lbl, "F2F4F5")
        set_cell_background(cell_val, "FFFFFF")
        set_cell_margins(cell_lbl, 60, 60, 100, 100)
        set_cell_margins(cell_val, 60, 60, 100, 100)
        set_cell_borders(cell_lbl, bottom=('single', '4', '0', 'D5D8DC'))
        set_cell_borders(cell_val, bottom=('single', '4', '0', 'D5D8DC'))
        
        p0 = cell_lbl.paragraphs[0]
        p0.paragraph_format.space_before, p0.paragraph_format.space_after = Pt(0), Pt(0)
        r0 = p0.add_run(lbl)
        r0.font.bold = True
        r0.font.size = Pt(8.5)
        r0.font.color.rgb = RGBColor(31, 78, 120)

        p1 = cell_val.paragraphs[0]
        p1.paragraph_format.space_before, p1.paragraph_format.space_after = Pt(0), Pt(0)
        r1 = p1.add_run(val)
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = RGBColor(34, 34, 34)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(8)
    p_sp.paragraph_format.space_after = Pt(4)

    # Standard Stamp Block Box
    add_callout(
        [
            "SEAL & STAMP BOUNDARY STATEMENT (AZ PE #48213):",
            "\"CFD thermal analysis only. Fire-resistance rating certified separately by others.\"",
            "Notice: In accordance with Arizona Administrative Code R4-30-301 and firm standard CFDME-QA-VAL-002 §9, this memorandum provides computational thermal verification and validation analysis only. It does not certify, issue, modify, or extend any fire-resistance rating, structural rating, or building-code listing. Fire-resistance rating certification is reserved strictly to the certifying fire-protection professional engineer of record (Ironwood Fire Protection Engineering, Marla Kettering, PE, AZ PE #45106)."
        ],
        title="PROFESSIONAL REGULATORY NOTICE & MANDATORY STAMP BLOCK",
        border_color="1F4E78",
        bg_color="F4F6F7"
    )

    print("Header and metadata built.")
    return doc

doc = create_validation_memo()
doc.save("/tmp/test_memo.docx")
print("Saved /tmp/test_memo.docx")
