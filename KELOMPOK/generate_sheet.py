import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def create_styled_spreadsheet():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Pembagian Kelompok"

    # Ensure grid lines are visible
    ws.views.sheetView[0].showGridLines = True

    # Color Palette (Modern Executive Navy & Soft Slate/Blue Theme)
    HEADER_FILL = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid") # Dark Royal Navy
    HEADER_FONT = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    
    TITLE_FONT = Font(name="Segoe UI", size=16, bold=True, color="0F172A")
    SUBTITLE_FONT = Font(name="Segoe UI", size=10, italic=True, color="475569")
    
    GROUP_FONT = Font(name="Segoe UI", size=11, bold=True, color="1E293B")
    DATA_FONT = Font(name="Segoe UI", size=10, color="1E293B")
    DATA_BOLD_FONT = Font(name="Segoe UI", size=10, bold=True, color="1E293B")
    
    # Border styles
    THIN_BORDER_COLOR = "CBD5E1"
    GROUP_BORDER_COLOR = "94A3B8"
    
    thin_side = Side(style='thin', color=THIN_BORDER_COLOR)
    medium_bottom = Side(style='medium', color=GROUP_BORDER_COLOR)
    double_bottom = Side(style='double', color="1E3A8A")
    
    cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    
    # Palette for alternating groups
    GROUP_FILLS = [
        PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid"), # Slate 50
        PatternFill(start_color="EFF6FF", end_color="EFF6FF", fill_type="solid"), # Blue 50
    ]
    
    GROUP_BADGE_FILLS = [
        PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid"), # Slate 200
        PatternFill(start_color="DBEAFE", end_color="DBEAFE", fill_type="solid"), # Blue 100
    ]

    # 1. Title Section
    ws.merge_cells("B2:F2")
    ws["B2"] = "DAFTAR PEMBAGIAN KELOMPOK PESERTA"
    ws["B2"].font = TITLE_FONT
    ws["B2"].alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[2].height = 25

    ws.merge_cells("B3:F3")
    ws["B3"] = "Total: 43 Peserta | 10 Kelompok (Kelompok 1–3: 5 Orang, Kelompok 4–10: 4 Orang)"
    ws["B3"].font = SUBTITLE_FONT
    ws["B3"].alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[3].height = 18

    # 2. Table Headers (Row 5)
    headers = [
        ("B5", "Kelompok"),
        ("C5", "No"),
        ("D5", "NIM"),
        ("E5", "Nama Lengkap"),
        ("F5", "Peran / Jabatan")
    ]

    ws.row_dimensions[5].height = 28

    for pos, text in headers:
        cell = ws[pos]
        cell.value = text
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = cell_border

    # 3. Data Rows Configuration:
    # 3 kelompok x 5 orang = 15 orang
    # 7 kelompok x 4 orang = 28 orang
    # Total = 10 kelompok / 43 peserta
    groups_config = [
        ("Kelompok 1", 5),
        ("Kelompok 2", 5),
        ("Kelompok 3", 5),
        ("Kelompok 4", 4),
        ("Kelompok 5", 4),
        ("Kelompok 6", 4),
        ("Kelompok 7", 4),
        ("Kelompok 8", 4),
        ("Kelompok 9", 4),
        ("Kelompok 10", 4),
    ]

    current_row = 6
    participant_no = 1

    for g_idx, (group_name, member_count) in enumerate(groups_config):
        start_row = current_row
        end_row = current_row + member_count - 1
        
        group_bg = GROUP_FILLS[g_idx % 2]
        badge_bg = GROUP_BADGE_FILLS[g_idx % 2]
        
        # Merge Kelompok Column (Column B)
        ws.merge_cells(start_row=start_row, start_column=2, end_row=end_row, end_column=2)
        
        # Populate members for this group
        for row in range(start_row, end_row + 1):
            ws.row_dimensions[row].height = 22
            
            # Kelompok Cell (Merged anchor is at start_row)
            cell_b = ws.cell(row=row, column=2)
            if row == start_row:
                cell_b.value = group_name
                cell_b.font = GROUP_FONT
                cell_b.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell_b.fill = badge_bg
            
            # No (1 s/d 43)
            cell_c = ws.cell(row=row, column=3, value=participant_no)
            cell_c.font = DATA_BOLD_FONT
            cell_c.alignment = Alignment(horizontal="center", vertical="center")
            cell_c.fill = group_bg
            
            # NIM (text format for leading zero preservation)
            cell_d = ws.cell(row=row, column=4, value="")
            cell_d.font = DATA_FONT
            cell_d.alignment = Alignment(horizontal="center", vertical="center")
            cell_d.number_format = '@'
            cell_d.fill = group_bg
            
            # Nama Lengkap (left aligned with indent)
            cell_e = ws.cell(row=row, column=5, value="")
            cell_e.font = DATA_FONT
            cell_e.alignment = Alignment(horizontal="left", vertical="center", indent=1)
            cell_e.fill = group_bg
            
            # Peran (default: 1st member is Ketua, others Anggota)
            peran_val = "Ketua Kelompok" if (row == start_row) else "Anggota"
            cell_f = ws.cell(row=row, column=6, value=peran_val)
            cell_f.font = Font(name="Segoe UI", size=9, italic=(peran_val == "Anggota"), bold=(peran_val != "Anggota"), color="334155")
            cell_f.alignment = Alignment(horizontal="center", vertical="center")
            cell_f.fill = group_bg
            
            # Apply borders
            for col in range(2, 7):
                c = ws.cell(row=row, column=col)
                if row == end_row:
                    c.border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=medium_bottom)
                else:
                    c.border = cell_border
                    
            participant_no += 1
            
        current_row = end_row + 1

    # 4. Summary / Footer Section
    ws.merge_cells(start_row=current_row, start_column=2, end_row=current_row, end_column=4)
    footer_label = ws.cell(row=current_row, column=2, value="TOTAL PESERTA")
    footer_label.font = Font(name="Segoe UI", size=10, bold=True, color="1E3A8A")
    footer_label.alignment = Alignment(horizontal="center", vertical="center")
    footer_label.fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
    
    footer_val = ws.cell(row=current_row, column=5, value=f"{participant_no - 1} Orang")
    footer_val.font = Font(name="Segoe UI", size=10, bold=True, color="1E3A8A")
    footer_val.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    footer_val.fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")

    footer_empty = ws.cell(row=current_row, column=6, value="10 Kelompok")
    footer_empty.font = Font(name="Segoe UI", size=10, bold=True, color="1E3A8A")
    footer_empty.alignment = Alignment(horizontal="center", vertical="center")
    footer_empty.fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")

    for col in range(2, 7):
        c = ws.cell(row=current_row, column=col)
        c.border = Border(left=thin_side, right=thin_side, top=medium_bottom, bottom=double_bottom)
    ws.row_dimensions[current_row].height = 24

    # 5. Set Optimal Column Widths
    column_widths = {
        'A': 4,
        'B': 18, # Kelompok
        'C': 8,  # No
        'D': 18, # NIM
        'E': 35, # Nama Lengkap
        'F': 20, # Peran / Jabatan
    }

    for col_letter, width in column_widths.items():
        ws.column_dimensions[col_letter].width = width

    output_file = "c:/Users/ARIEL/OneDrive - MSFT/Documents/SEMESTER 7/BCP/Template_Pembagian_Kelompok_43_Peserta.xlsx"
    wb.save(output_file)
    print(f"File updated successfully at: {output_file}")

if __name__ == "__main__":
    create_styled_spreadsheet()
