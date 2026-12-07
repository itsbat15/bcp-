import os
import subprocess
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_border(cell, **kwargs):
    """
    Set cell borders
    kwargs: top, bottom, left, right
    values: dict(sz=12, val='single', color='000000', space='0')
    """
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.first_child_found_in("w:tcBorders")
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = 'w:{}'.format(edge)
            element = tcBorders.find(qn(tag))
            if element is None:
                element = OxmlElement(tag)
                tcBorders.append(element)
            for key in ["sz", "val", "color", "space", "shadow"]:
                if key in edge_data:
                    element.set(qn('w:{}'.format(key)), str(edge_data[key]))

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_discussion_document():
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

    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    run_t = p_title.add_run("PANDUAN DAN MATERI PERSIAPAN DISKUSI:\nKAITAN DISASTER RECOVERY PLAN (DRP) TERHADAP SERANGAN SIBER")
    run_t.bold = True
    run_t.font.size = Pt(14)
    run_t.font.name = 'Times New Roman'

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(16)
    run_sub = p_sub.add_run("Studi Kasus: Pusat Data UPA TIK Institut Teknologi Kalimantan (ITK)\nMata Kuliah: Manajemen Pusat Data & Business Continuity Plan (Kelas B)\nPenyusun: Ariel Itsbat Nurhaq (NIM 10231018)\nDosen Pengampu: Ir. I Putu Deny Arthawan Sugih Prabowo, M.Eng.")
    run_sub.font.size = Pt(10)
    run_sub.font.italic = True
    run_sub.font.name = 'Times New Roman'

    # Horizontal Rule
    p_hr = doc.add_paragraph()
    p_hr.paragraph_format.space_after = Pt(14)
    p_hr_border = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="1" w:color="000000"/></w:pBdr>')
    p_hr._p.get_or_add_pPr().append(p_hr_border)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(12.5)
        run.font.name = 'Times New Roman'
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(11.5)
        run.font.name = 'Times New Roman'
        return p

    def add_p(text, bold_prefix=None, italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = 'Times New Roman'
            r_pre.font.size = Pt(11)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)
        run.italic = italic
        return p

    def add_bullet(text, bold_prefix=None):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = 'Times New Roman'
            r_pre.font.size = Pt(11)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)
        return p

    def add_quote_box(text, bold_title=None):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.27)
        set_cell_background(cell, "F9F9F9")
        set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
        border_spec = dict(sz=4, val='single', color='CCCCCC')
        border_left = dict(sz=18, val='single', color='000000')
        set_cell_border(cell, top=border_spec, bottom=border_spec, right=border_spec, left=border_left)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_title:
            r_title = p.add_run(bold_title + "\n")
            r_title.bold = True
            r_title.font.name = 'Times New Roman'
            r_title.font.size = Pt(10.5)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_after = Pt(4)

    # -------------------------------------------------------------
    # SECTION 1
    # -------------------------------------------------------------
    add_h1("1. Hubungan dan Kaitan Disaster Recovery Plan (DRP) terhadap Serangan Siber")
    add_p("Secara historis, Disaster Recovery Plan (DRP) berakar dari kebutuhan antisipasi terhadap bencana fisik berskala katastropik, seperti kebakaran gedung, banjir, gempa bumi tektonik, maupun pemadaman listrik total. Pada skenario bencana fisik konvensional, kerusakan yang terjadi terkonsentrasi pada lapisan infrastruktur fasilitas keras, sementara data cadangan (backup) diasumsikan berada dalam kondisi bersih, valid, dan siap dipulihkan seketika ke lokasi server pengganti. Namun demikian, eskalasi kejahatan siber modern telah mendorong terjadinya pergeseran paradigma menuju Cyber-Induced Disaster Recovery atau Ketahanan Siber (Cyber Resilience).")
    
    add_p("Perbedaan mendasar antara DRP Bencana Fisik dan DRP Serangan Siber ditinjau dari tiga karakteristik teknis berikut:")
    add_bullet(" Pada bencana fisik, data cadangan dijamin tidak mengalami kontaminasi logis. Sebaliknya, pada serangan siber (seperti ransomware atau advanced persistent threats / APT), peretas kerap menanamkan kode berbahaya jauh hari sebelum pemicuan (dwell time). Jika administrator sistem melakukan restorasi basis data secara tergesa-gesa tanpa inspeksi forensik, kode jahat akan ikut terestorasi dan memicu siklus infeksi ulang (re-infection loop) yang melumpuhkan sistem kembali.", "Integritas Data dan Asumsi Kebersihan Cadangan:")
    add_bullet(" Varian ransomware modern secara aktif mendeteksi dan menargetkan repositori cadangan terlebih dahulu, termasuk menghapus snapshot mesin virtual dan mengenkripsi media penyimpanan jaringan lokal (NAS) sebelum menyerang server produksi aktif. DRP yang hanya mengandalkan media cadangan lokal di ruangan yang sama dipastikan runtuh seketika.", "Penargetan Langsung terhadap Perangkat Pencadangan:")
    add_bullet(" DRP dalam konteks serangan siber tidak dapat berdiri secara terisolasi, melainkan merupakan kelanjutan langsung dari Incident Response Plan (IRP) berbasis NIST SP 800-61 Rev. 2. Prosedur pemulihan DRP baru boleh dieksekusi setelah tim teknis menuntaskan fase karantina (containment) dan pembersihan celah keamanan (eradication).", "Integrasi Siklus Hidup Tanggap Insiden dan DRP:")

    # -------------------------------------------------------------
    # SECTION 2
    # -------------------------------------------------------------
    add_h1("2. Kontekstualisasi Kasus Riil pada Pusat Data UPA TIK ITK")
    add_p("Berdasarkan laporan perancangan DRP UPA TIK Institut Teknologi Kalimantan (ITK), Pusat Data kampus mengoperasikan 13 unit server fisik di Ruang Server A101B Lantai Dasar Gedung A. Seluruh beban kerja akademik melayani lebih dari 7.000 mahasiswa aktif serta sekitar 400 dosen dan tenaga kependidikan. Dari hasil identifikasi risiko Bab III dan analisis dampak bisnis (BIA) Bab IV, ditemukan kerentanan spesifik yang berkaitan langsung dengan ancaman siber:")
    add_bullet(" Ancaman injeksi kode jahat (code injection) dan peretasan portal web subdomain program studi oleh sindikat judi online (web defacement) akibat celah keamanan aplikasi web dan ketiadaan Web Application Firewall (WAF).", "Ancaman T-06 (Keamanan Siber):")
    add_bullet(" Risiko serangan siber berskala luas (ransomware, pencurian data civitas, dan defacement) dengan skor risiko 16 (Kategori Kritis / Critical). Kerentanan diperparah oleh ketiadaan tim keamanan siber khusus (CSIRT) dan keterbatasan jumlah personel (13 staf teknis).", "Risiko R06 (Aplikasi Web, Basis Data, dan Jaringan):")
    add_bullet(" Keterlambatan respons tanggap darurat di luar jam kerja kedinasan (skor risiko 16, Kategori Kritis). Serangan siber yang dilancarkan pada malam hari atau akhir pekan berisiko terlambat dimitigasi hingga berjam-jam.", "Risiko R04 (Respons Insiden di Luar Jam Kerja):")
    add_bullet(" Seluruh salinan cadangan harian disimpan pada Server NAS lokal yang berada di dalam ruangan yang sama dengan server produksi (skor risiko tertinggi 20). Apabila peretas memperoleh hak akses root pada jaringan lokal, seluruh data produksi dan data cadangan lokal dapat terenkripsi secara serentak.", "Risiko R02 (Konsentrasi Media Cadangan Lokal):")

    # -------------------------------------------------------------
    # SECTION 3
    # -------------------------------------------------------------
    add_h1("3. Kesiapsiagaan Menghadapi Serangan Siber (Preparation and Readiness)")
    add_p("Kesiapan menghadapi bencana siber pada Pusat Data UPA TIK ITK diwujudkan ke dalam tiga pilar operasional:")
    
    add_h2("A. Kesiapan Teknis dan Arsitektural")
    add_bullet(" Menerapkan mekanisme penguncian kriptografis Write Once Read Many (WORM) pada repositori cadangan dengan masa retensi terkunci minimal 30 hari. Kebijakan ini memastikan bahwa berkas cadangan bersifat kedap modifikasi dan tidak dapat dihapus maupun dienkripsi ulang oleh peretas.", "Penerapan Immutable Backup (WORM):")
    add_bullet(" Membagi arsitektur jaringan ke dalam VLAN terisolasi dengan akses berbasis kontrol ketat. VLAN manajemen kluster Proxmox dan VLAN server basis data dipisahkan secara tegas dari VLAN lalu lintas mahasiswa dan publik guna mencegah pergerakan lateral (lateral movement).", "Mikrosegmentasi Jaringan dan VLAN:")
    add_bullet(" Seluruh akses jarak jauh menuju portal Proxmox VE, koneksi SSH server, dan basis data diwajibkan menggunakan verifikasi dua faktor (TOTP / FIDO2 Token), memitigasi risiko kebocoran kredensial melalui phishing.", "Autentikasi Berlapis (Mandatory MFA):")

    add_h2("B. Kesiapan Prosedural dan Tata Kelola")
    add_bullet(" Dokumen prosedur baku pemutusan konektivitas eksternal dan isolasi port switch secara cepat saat terdeteksi anomali transmisi berbahaya.", "SOP Karantina Jaringan Darurat (Network Quarantine):")
    add_bullet(" Matriks penetapan jalur komando darurat, nomor kontak tim teknis UPA TIK, pimpinan universitas, dan narahubung eksternal yang dapat dihubungi 24/7.", "Pohon Panggilan Darurat (Emergency Call Tree):")
    add_bullet(" Panduan terperinci verifikasi dan pemindaian malware pada lingkungan sandbox terisolasi sebelum cadangan dinyatakan layak masuk ke server produksi.", "Clean-Room Recovery Playbook:")

    add_h2("C. Kesiapan Sumber Daya Manusia (SDM)")
    add_bullet(" Peningkatan kompetensi 13 personel UPA TIK dalam analisis lalu lintas jaringan, identifikasi serangan siber, dan penanganan log forensik.", "Pelatihan Tanggap Insiden Siber:")
    add_bullet(" Pelaksanaan simulasi restorasi otomatis berkala setiap akhir pekan tanpa menunggu insiden bencana terjadi, menjamin kesiapan data saat keadaan darurat.", "Pengujian Pemulihan Terjadwal (Automated Dry-Run Restore):")

    # -------------------------------------------------------------
    # SECTION 4
    # -------------------------------------------------------------
    add_h1("4. Rencana Eksekusi DRP saat Terjadi Serangan Siber (Action Plan)")
    add_p("Apabila terjadi insiden serangan siber berskala katastropik yang melumpuhkan kluster server produksi di Gedung A, prosedur DRP dijalankan melalui lima tahapan berjenjang:")
    
    add_p("Incident Commander bersama Tim DRP memverifikasi anomali kritis. Apabila enkripsi ransomware atau sabotase basis data mengakibatkan downtime yang diestimasi melampaui batas Maximum Tolerable Downtime (MTD Gerbang ITK dan SIAKAD adalah 8 jam), status Darurat Bencana Siber dideklarasikan secara formal.", bold_prefix="Tahap 1: Deteksi dan Deklarasi Bencana Siber. ")
    add_p("Tim Jaringan memutus seketika seluruh koneksi internet eksternal serat optik Telkom rute Kilo 13 dan Kilo 15, mematikan port switch Proxmox pada Core Switch MLAG, dan menonaktifkan jalur VPN publik. Tindakan ini bertujuan menghentikan komunikasi command-and-control (C2) penyerang dan mencegah penyebaran malware ke repositori off-site. Tautan darurat Starlink dipertahankan secara khusus untuk kebutuhan komunikasi teknis terisolasi (Out-of-Band Management).", bold_prefix="Tahap 2: Karantina dan Pemutusan Jaringan Total (Containment). ")
    add_p("Tim Administrator menghindari restorasi langsung ke server fisik lokal Gedung A yang telah terinfeksi. Sebaliknya, pemulihan dialihkan ke lingkungan cloud Infrastructure as a Service (IaaS) di Pusat Data Nasional (PDN). Mesin virtual dorman dinyalakan dalam jaringan sandbox terisolasi tanpa akses internet publik untuk dilakukan pemindaian kerentanan dan pemeriksaan webshell tersembunyi.", bold_prefix="Tahap 3: Pemulihan pada Lingkungan Bersih (Clean-Room Recovery di PDN). ")
    add_p("Mengambil berkas cadangan penuh terakhir yang tersimpan pada Encrypted Cloud Object Storage PDN yang terkunci WORM. Menerapkan berkas log transaksi (incremental binlog) hingga titik waktu sesaat sebelum infeksi terjadi (Point-in-Time Recovery / PITR), sehingga data transaksi akademik mahasiswa berhasil diselamatkan dengan target RPO <= 1 jam.", bold_prefix="Tahap 4: Restorasi Data Terverifikasi (Point-in-Time Recovery). ")
    add_p("Setelah integritas aplikasi dinyatakan valid, Tim Jaringan memperbarui rekaman DNS publik (A Record) untuk domain gerbang.itk.ac.id dan siakad.itk.ac.id menuju alamat IP elastis di PDN dengan menurunkan nilai TTL menjadi 300 detik. Layanan dibuka kembali secara bertahap bagi civitas akademika, sementara server fisik di Ruang A101B diisolasi untuk proses penyelidikan forensik digital.", bold_prefix="Tahap 5: Pengalihan Akses Publik (DNS Switchover) dan Investigasi Forensik. ")

    # -------------------------------------------------------------
    # SECTION 5
    # -------------------------------------------------------------
    add_h1("5. Aspek Regulasi, Hukum Positif, dan Standar Acuan")
    add_p("Perancangan dan pelaksanaan DRP siber UPA TIK ITK mengacu pada regulasi nasional serta standar keamanan data center terkemuka:")
    add_bullet(" Sebagai Pengendali Data Pribadi civitas akademika, ITK wajib menjaga keamanan data dari peretasan. Pasal 46 menetapkan kewajiban hukum bahwa dalam hal terjadi kegagalan pelindungan data pribadi (data breach), Pengendali Data Pribadi wajib menyampaikan pemberitahuan tertulis paling lambat 3 x 24 jam kepada Badan Siber dan Sandi Negara (BSSN) dan kepada subjek data pribadi (mahasiswa, dosen, dan staf).", "Undang-Undang No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP):")
    add_bullet(" Mengamanatkan bahwa seluruh instansi pemerintah dan perguruan tinggi negeri wajib mengintegrasikan infrastruktur SPBE ke Pusat Data Nasional (PDN) guna menjamin efisiensi belanja negara dan kelangsungan layanan publik.", "Peraturan Presiden No. 95/2018 dan Perpres No. 82/2023 tentang SPBE:")
    add_bullet(" Mengatur kerangka kerja penanganan krisis siber secara berjenjang, identifikasi infrastruktur informasi vital, serta koordinasi tanggap darurat nasional.", "Perpres No. 47 Tahun 2023 tentang Strategi Keamanan Siber Nasional dan Manajemen Krisis Siber:")
    add_bullet(" Memberikan panduan teknis tata kelola keamanan informasi SPBE serta standar pembentukan Tim Tanggap Insiden Siber (CSIRT) pada instansi pemerintah.", "Peraturan BSSN No. 4 Tahun 2021 tentang Pedoman Manajemen Keamanan Informasi SPBE:")
    add_bullet(" NIST SP 800-34 Rev. 1 (Contingency Planning), NIST SP 800-61 Rev. 2 (Incident Handling), SNI 8799:2023 (Pusat Data Indonesia), dan SNI ISO/IEC 27001 / ISO/IEC 27031 (Keamanan Informasi dan Kesiapan TIK untuk Kelangsungan Bisnis).", "Standar Teknis Nasional dan Internasional:")

    # -------------------------------------------------------------
    # SECTION 6
    # -------------------------------------------------------------
    add_h1("6. Hubungan dengan Pihak Eksternal dan Pemangku Kepentingan (Stakeholders)")
    add_p("Penanganan insiden siber katastropik memerlukan kolaborasi lintas lembaga yang terkoordinasi secara rapi, sebagaimana dijabarkan pada tabel berikut:")

    # Table of Stakeholders
    table_st = doc.add_table(rows=1, cols=3)
    table_st.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table_st.rows[0].cells
    hdr_cells[0].text = "Pihak Eksternal / Stakeholder"
    hdr_cells[1].text = "Peran dan Tanggung Jawab"
    hdr_cells[2].text = "Mekanisme Koordinasi Operasional"
    col_widths = [Inches(1.8), Inches(2.3), Inches(2.17)]
    for i, cell in enumerate(hdr_cells):
        cell.width = col_widths[i]
        set_cell_background(cell, "EAEAEA")
        set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
        p_c = cell.paragraphs[0]
        p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p_c.runs:
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)

    stakeholders_data = [
        ("Badan Siber dan Sandi Negara (BSSN)", 
         "Penerima laporan notifikasi insiden resmi (Pasal 46 UU PDP), penyedia asistensi teknis forensik digital, serta sumber intelijen ancaman siber nasional.", 
         "Kanal pelaporan insiden daring BSSN dan eskalasi langsung melalui nomor darurat penanganan krisis siber nasional."),
        ("Kemendikbudristek-CSIRT", 
         "Tim tanggap insiden sektoral pendidikan tinggi; memfasilitasi koordinasi bantuan teknis antar-kampus dan analisis pola serangan siber.", 
         "Pelaporan berkala melalui helpdesk CSIRT kementerian serta pertukaran data indikator kompromi (IoC)."),
        ("Pengelola Pusat Data Nasional (PDN / Komdigi)", 
         "Penyedia infrastruktur pemulihan awan (IaaS Warm Standby), pengelola cadangan objek terenkripsi, dan proteksi jaringan cloud terpusat.", 
         "Portal administrasi komputasi awan pemerintah, tiket darurat provisi instans, dan kanal aman IPsec VPN."),
        ("Penyedia Jaringan (PT Telkom Indonesia)", 
         "Penyedia tautan serat optik rute Kilo 13 dan Kilo 15; mitigasi serangan banjir lalu lintas (DDoS) di tingkat ISP.", 
         "Koordinasi bersama teknisi on-site SRE Telkom di Gedung A dan aktivasi upstream DDoS scrubbing center."),
        ("Subdit Siber Ditreskrimsus Polda Kaltim", 
         "Penegakan hukum pro-justitia terhadap tindak pidana siber, pemerasan ransomware, atau sindikat peretasan judi online.", 
         "Pelaporan laporan polisi resmi disertai penyerahan barang bukti digital (digital evidence chain of custody)."),
        ("Pimpinan Kampus (Rektorat & Dekanat)", 
         "Otoritas tertinggi pengambil keputusan strategis deklarasi bencana, alokasi anggaran penanganan krisis, dan kebijakan darurat.", 
         "Rapat krisis hibrida bersama Incident Commander dan Tim Penanggulangan Krisis ITK."),
        ("Humas ITK & Civitas Akademika", 
         "Pengelolaan komunikasi krisis publik satu pintu guna meredam kepanikan civitas akademika dan menjaga reputasi universitas.", 
         "Penerbitan siaran pers resmi, notifikasi pembaruan kata sandi akun, dan kanal pengumuman helpdesk.")
    ]

    for row_idx, data in enumerate(stakeholders_data):
        row = table_st.add_row()
        for c_idx, text in enumerate(data):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.text = text
            border_c = dict(sz=4, val='single', color='CCCCCC')
            set_cell_border(cell, top=border_c, bottom=border_c, left=border_c, right=border_c)
            set_cell_margins(cell, top=100, bottom=100, left=130, right=130)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.line_spacing = 1.15
            p_cell.paragraph_format.space_after = Pt(0)
            if c_idx == 0:
                p_cell.runs[0].bold = True
            p_cell.runs[0].font.name = 'Times New Roman'
            p_cell.runs[0].font.size = Pt(9.5)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(6)

    # -------------------------------------------------------------
    # SECTION 7
    # -------------------------------------------------------------
    add_h1("7. Kaitan Detail Rancangan Teknis Bab V terhadap Penanggulangan Bencana Siber")
    add_p("Arsitektur infrastruktur dan kebijakan pencadangan yang telah dirancang pada Bab V memiliki relasi teknis langsung dalam menangkal serangan siber:")
    
    add_h2("A. Kaitan dengan Sub-bab 5.2.4 (Redundansi Jaringan Data dan IT)")
    add_bullet(" Desain multi-homing dengan dua penyedia independen yang diatur perangkat lunak SD-WAN memungkinkan pengalihan rute lalu lintas otomatis apabila salah satu jalur menjadi sasaran serangan banjir paket (DDoS attack).", "Ketahanan terhadap Serangan DDoS (Multi-Homing SD-WAN):")
    add_bullet(" Tautan terminal satelit orbit rendah Starlink yang dilengkapi Quality of Service (QoS) prioritas tinggi berfungsi sebagai Out-of-Band (OOB) survivability link. Jika jaringan lokal kampus mengalami kompromi total atau koneksi kabel darat sengaja diputus untuk isolasi malware, staf teknis tetap dapat mengakses portal komputasi PDN secara independen.", "Kanal Kendali Terisolasi (Starlink Out-of-Band Link):")
    add_bullet(" Penggunaan dua unit Core Switch bertaraf enterprise dengan skema Multi-Chassis Link Aggregation Group (MLAG) memungkinkan pemutusan port server Proxmox yang terinfeksi secara seketika (port disabling) tanpa mengganggu komunikasi antar-server fisik lainnya.", "Isolasi Cepat pada Lapisan Switch (Core MLAG):")

    add_h2("B. Kaitan dengan Sub-bab 5.3 (Arsitektur Hybrid Cloud PDN dan Aturan Pencadangan 3-2-1)")
    add_bullet(" Menjawab kelemahan terbesar sistem pencadangan konvensional terhadap ransomware. Salinan cadangan yang disimpan di NAS lokal dan PDN dikunci secara kriptografis menggunakan mekanisme Write Once Read Many (WORM) minimal 30 hari, sehingga berkas cadangan mustahil dihapus atau dimodifikasi oleh peretas.", "Pilar WORM Immutability (Aturan 3-2-1-1-0):")
    add_bullet(" Salinan cadangan ketiga disimpan di Pusat Data Nasional yang berjarak ratusan kilometer dari Balikpapan dan berada di luar domain direktori kampus. Kompromi pada jaringan lokal kampus tidak akan merambat ke media penyimpanan objek awan PDN.", "Pemisahan Geografis dan Domain (Air-Gapped Off-Site):")
    add_bullet(" Seluruh proses replikasi log transaksi dan citra virtual machine menuju PDN dilindungi terowongan VPN IPsec IKEv2 dengan enkripsi AES-256 GCM, menggagalkan ancaman penyadapan paket data (eavesdropping) maupun serangan pengubahan data di tengah jalan (man-in-the-middle tampering).", "Kanal Terowongan Terenkripsi (Secure Tunneling IPsec):")
    add_bullet(" Prosedur pengujian pemulihan otomatis mingguan (automated dry-run restore) memverifikasi nilai hash checksum berkas secara berkala guna mendeteksi kerusakan berkas atau injeksi skrip jahat sejak dini.", "Verifikasi Otomatis Tanpa Kesalahan (Zero Errors):")

    # -------------------------------------------------------------
    # SECTION 8
    # -------------------------------------------------------------
    add_h1("8. Analisis Kesenjangan dan Rekomendasi Peningkatan untuk UPA TIK ITK")
    add_p("Apabila diposisikan sebagai evaluator maupun pimpinan UPA TIK ITK, terdapat lima usulan peningkatan strategis yang wajib ditambahkan guna memperkuat ketahanan operasional kampus:")
    
    add_bullet(" Kondisi eksisting UPA TIK belum memiliki unit kerja mandiri di bidang keamanan siber (penanganan insiden masih dirangkap oleh staf administrasi teknis biasa). Rekomendasi: Menerbitkan Surat Keputusan Rektor pembentukan ITK-CSIRT yang teregistrasi resmi di BSSN, dilengkapi pembagian peran terstruktur (Incident Handler, Log Analyst, dan Public Communication Officer).", "1. Pembentukan Resmi Tim Tanggap Insiden Siber (ITK-CSIRT):")
    add_bullet(" Portal subdomain web program studi memiliki kerentanan injeksi kode dan risiko defacement situs judi online (ancaman T-06). Rekomendasi: Mengimplementasikan WAF terkelola (misalnya Cloudflare Enterprise atau fitur WAF terintegrasi di PDN) di depan gateway kampus untuk menyaring trafik berbahaya berbasis pola OWASP Top 10 sebelum menyentuh server internal.", "2. Pengadaan Web Application Firewall (WAF) dan Anti-DDoS Terkelola:")
    add_bullet(" Pengawasan infrastruktur server terhenti di luar jam kerja kedinasan PNS (risiko R04). Rekomendasi: Memasang agen EDR/XDR terpusat (seperti Wazuh Open-Source SIEM atau solusi enterprise) pada ke-13 node Proxmox dan seluruh VM kritis yang mampu melakukan pemutusan koneksi otomatis (automated host isolation) saat terdeteksi eksekusi ransomware di malam hari.", "3. Penerapan Endpoint Detection and Response (EDR) dan SIEM 24/7:")
    add_bullet(" Prosedur pemulihan saat ini belum memfasilitasi tahapan pengujian sebelum data masuk ke jaringan publik. Rekomendasi: Menyiapkan satu lingkungan virtual terisolasi (sandbox / clean-room) di PDN khusus untuk menguji integritas berkas cadangan dan memindai malware sebelum mesin virtual dinyalakan ke domain publik.", "4. Penyediaan Fasilitas Karantina Bersih (Clean-Room Sandbox Environment):")
    add_bullet(" Civitas akademika dan staf teknis belum pernah mengikuti simulasi krisis siber terencana. Rekomendasi: Menyelenggarakan latihan simulasi meja bundar (Cyber Tabletop Exercise) setiap 6 bulan sekali bersama pimpinan dan humas, serta mengadakan uji coba penipuan surel (phishing drill) berkala bagi dosen dan staf untuk membangun budaya sadar keamanan informasi.", "5. Penyelenggaraan Cyber Tabletop Exercise dan Phishing Drill Berkala:")

    # -------------------------------------------------------------
    # SECTION 9
    # -------------------------------------------------------------
    add_h1("9. Lembar Panduan Berbicara Diskusi Kelas (Talking Points Cheat-Sheet)")
    add_p("Poin-poin intisari berikut dirancang untuk disampaikan secara lugas dan percaya diri saat sesi tanya-jawab atau pemaparan di kelas:")

    add_quote_box(
        "\"Pada bencana fisik, fasilitas fisiknya rusak tetapi integritas data cadangannya bersih, sehingga pemulihan cukup fokus pada penyediaan server pengganti dan restorasi data. Namun pada serangan siber seperti ransomware, fasilitas fisik utuh tetapi integritas sistem dan datanya disabotase. Terlebih lagi, ransomware modern secara spesifik memburu dan menghapus file backup lokal terlebih dahulu. Oleh karena itu, DRP siber memerlukan isolasi jaringan, verifikasi kebersihan data (clean-room restore), dan media cadangan yang kedap modifikasi (immutable).\"",
        "Pertanyaan 1: Mengapa DRP konvensional tidak cukup untuk menghadapi serangan siber?"
    )

    add_quote_box(
        "\"Dalam Sub-bab 5.3.3, kami memperketat aturan cadangan 3-2-1 menjadi prinsip 3-2-1-1-0. Angka 1 yang pertama adalah salinan di luar kampus (Off-Site di Cloud PDN), angka 1 yang kedua adalah salinan terkunci permanen (WORM Immutability minimal 30 hari), dan angka 0 adalah Zero Errors melalui verifikasi pemulihan otomatis mingguan. Melalui mekanisme WORM, peretas yang berhasil mencuri hak akses administrator Proxmox sekalipun tetap tidak akan dapat menghapus maupun mengenkripsi berkas cadangan institusi.\"",
        "Pertanyaan 2: Bagaimana arsitektur Bab V yang Anda susun menjawab ancaman ransomware?"
    )

    add_quote_box(
        "\"Jika kampus ITK mengalami serangan DDoS massal atau koneksi kabel serat optik darat terpaksa diputus total untuk karantina malware, kami memiliki tautan satelit Starlink dengan aturan Quality of Service (QoS) prioritas tinggi. Tautan ini berfungsi sebagai kanal terpisah (Out-of-Band Management) yang memungkinkan staf teknis tetap dapat mengendalikan server darurat di PDN tanpa terkontaminasi lalu lintas jaringan kampus yang terinfeksi.\"",
        "Pertanyaan 3: Apa fungsi redundansi jaringan (Sub-bab 5.2.4) saat penanganan insiden siber?"
    )

    add_quote_box(
        "\"Berdasarkan UU Pelindungan Data Pribadi (UU PDP No. 27/2022) Pasal 46, jika terjadi kebocoran data pribadi mahasiswa atau dosen, institusi memiliki kewajiban hukum untuk melaporkannya paling lambat 3 x 24 jam kepada BSSN dan subjek data. Selain itu, penanganan insiden dikoordinasikan secara terintegrasi bersama BSSN, Kemendikbudristek-CSIRT, penyedia ISP Telkom, serta Subdit Siber Polda Kaltim untuk penegakan hukum pro-justitia.\"",
        "Pertanyaan 4: Apa dasar hukum pelaporan insiden dan siapa saja pihak eksternal yang terlibat?"
    )

    add_quote_box(
        "\"Prioritas perbaikan paling mendesak adalah pembentukan tim resmi ITK-CSIRT yang memiliki payung hukum SK Rektor dan teregistrasi di BSSN, pengadaan Web Application Firewall (WAF) untuk menutup celah peretasan situs web judi online pada subdomain prodi, serta implementasi sensor Endpoint Detection and Response (EDR) guna mendeteksi ancaman secara otomatis di luar jam kerja kedinasan.\"",
        "Pertanyaan 5: Jika Anda memimpin UPA TIK ITK, apa perbaikan nomor satu yang harus diwujudkan?"
    )

    # Save docx
    docx_path = os.path.abspath(r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD\Materi_Diskusi_DRP_dan_Serangan_Siber_ITK.docx")
    doc.save(docx_path)
    print("DOCX successfully created:", docx_path)
    return docx_path

if __name__ == "__main__":
    create_discussion_document()
