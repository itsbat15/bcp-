import os
import re
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_border(cell, **kwargs):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.first_child_found_in("w:tcBorders")
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = f'w:{edge}'
            element = tcBorders.find(qn(tag))
            if element is None:
                element = OxmlElement(tag)
                tcBorders.append(element)
            for key in ["sz", "val", "color", "space", "shadow"]:
                if key in edge_data:
                    element.set(qn(f'w:{key}'), str(edge_data[key]))

def set_cell_background(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_bab5_doc():
    doc = Document()
    
    # Page setup - A4, 1 inch margins
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base style
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Times New Roman'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0, 0, 0)

    md_path = r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD\BAB_5_BAGIAN_ITSBAT_5.2.4_DAN_5.3.md"
    with open(md_path, 'r', encoding='utf-8') as f:
        md_text = f.read()

    lines = md_text.split('\n')
    i = 0
    in_table = False
    table_rows = []

    def flush_table(rows):
        if not rows:
            return
        # Filter rows
        valid_rows = []
        for r in rows:
            cells = [c.strip() for c in r.strip('|').split('|')]
            # check if separator row
            if all(re.match(r'^:?-+:?$', c) for c in cells if c):
                continue
            valid_rows.append(cells)
            
        if not valid_rows:
            return
            
        num_cols = max(len(r) for r in valid_rows)
        tbl = doc.add_table(rows=len(valid_rows), cols=num_cols)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # calculate widths
        total_width = Inches(6.27)
        col_w = total_width / num_cols
        
        for r_idx, r_data in enumerate(valid_rows):
            for c_idx in range(num_cols):
                c_text = r_data[c_idx] if c_idx < len(r_data) else ""
                cell = tbl.cell(r_idx, c_idx)
                cell.width = col_w
                cell.text = c_text.replace('**', '').replace('*', '').replace('$', '')
                
                border_spec = dict(sz=4, val='single', color='000000')
                set_cell_border(cell, top=border_spec, bottom=border_spec, left=border_spec, right=border_spec)
                set_cell_margins(cell, top=90, bottom=90, left=120, right=120)
                
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.15
                if r_idx == 0:
                    set_cell_background(cell, "F0F0F0")
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for run in p.runs:
                        run.bold = True
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(9.5)
                else:
                    for run in p.runs:
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(9.5)
                        
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_after = Pt(4)

    while i < len(lines):
        line = lines[i]
        
        # Table handling
        if line.strip().startswith('|'):
            table_rows.append(line.strip())
            i += 1
            continue
        elif table_rows:
            flush_table(table_rows)
            table_rows = []

        line_str = line.strip()
        
        if not line_str or line_str == '---':
            i += 1
            continue

        # Image handling
        img_match = re.search(r'!\[(.*?)\]\((.*?)\)', line_str)
        if img_match:
            img_caption = img_match.group(1)
            img_filename = img_match.group(2)
            img_path = os.path.join(r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD", img_filename)
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(8)
                p_img.paragraph_format.space_after = Pt(2)
                run_img = p_img.add_run()
                run_img.add_picture(img_path, width=Inches(5.8))
            i += 1
            continue

        # Heading 1
        if line_str.startswith('# '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(8)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            run = p.add_run(line_str[2:])
            run.bold = True
            run.font.size = Pt(14)
            run.font.name = 'Times New Roman'
            i += 1
            continue

        # Heading 2
        if line_str.startswith('## '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(line_str[3:])
            run.bold = True
            run.font.size = Pt(12.5)
            run.font.name = 'Times New Roman'
            i += 1
            continue

        # Heading 3
        if line_str.startswith('### '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(line_str[4:])
            run.bold = True
            run.font.size = Pt(11.5)
            run.font.name = 'Times New Roman'
            i += 1
            continue

        # Heading 4
        if line_str.startswith('#### '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            clean_h4 = line_str[5:].replace('**', '').replace('*', '')
            run = p.add_run(clean_h4)
            run.bold = True
            run.font.size = Pt(11)
            run.font.name = 'Times New Roman'
            i += 1
            continue

        # Bold Table / Figure title
        if line_str.startswith('**Tabel ') or line_str.startswith('**Gambar '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            clean_title = line_str.replace('**', '')
            if 'Gambar' in clean_title:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(clean_title)
            run.bold = True
            run.font.size = Pt(10)
            run.font.name = 'Times New Roman'
            i += 1
            continue

        # Bullet list
        if line_str.startswith('- '):
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            text = line_str[2:]
            # parse bold
            parts = re.split(r'(\*\*.*?\*\*)', text)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    r = p.add_run(part[2:-2])
                    r.bold = True
                else:
                    r = p.add_run(part.replace('*', '').replace('$', ''))
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
            i += 1
            continue

        # Numbered list
        num_match = re.match(r'^(\d+\.)\s+(.*)', line_str)
        if num_match:
            p = doc.add_paragraph(style='List Number')
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            text = num_match.group(2)
            parts = re.split(r'(\*\*.*?\*\*)', text)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    r = p.add_run(part[2:-2])
                    r.bold = True
                else:
                    r = p.add_run(part.replace('*', '').replace('$', ''))
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
            i += 1
            continue

        # Regular Paragraph
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        parts = re.split(r'(\*\*.*?\*\*)', line_str)
        for part in parts:
            if part.startswith('**') and part.endswith('**'):
                r = p.add_run(part[2:-2])
                r.bold = True
            else:
                subparts = re.split(r'(\*.*?\*)', part)
                for sp in subparts:
                    if sp.startswith('*') and sp.endswith('*') and len(sp) > 2:
                        r = p.add_run(sp[1:-1])
                        r.italic = True
                    else:
                        r = p.add_run(sp.replace('$', ''))
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)
        i += 1

    if table_rows:
        flush_table(table_rows)

    out_docx = r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD\BAB_5_BAGIAN_ITSBAT_5.2.4_DAN_5.3.docx"
    doc.save(out_docx)
    print("Bab 5 DOCX created:", out_docx)

if __name__ == "__main__":
    create_bab5_doc()
