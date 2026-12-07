import os
import re
from playwright.sync_api import sync_playwright

md_path = r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\OUTLINE_SLIDE_PPT_MPD_KELOMPOK_4.md"
pdf_path = r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\OUTLINE_SLIDE_PPT_MPD_KELOMPOK_4.pdf"

with open(md_path, 'r', encoding='utf-8') as f:
    raw_md = f.read()

# HTML Template with modern executive styling
html_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Outline & Pembagian Jobdesc Slide Presentasi MPD</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 15mm 15mm 20mm 15mm;
    @bottom-center {{
      content: "Halaman " counter(page) " dari " counter(pages);
      font-size: 8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #64748b;
    }}
  }}

  body {{
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    color: #1e293b;
    line-height: 1.5;
    font-size: 9.5pt;
    margin: 0;
    padding: 0;
    background-color: #ffffff;
  }}

  .header-box {{
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
    color: white;
    padding: 22px 24px;
    border-radius: 10px;
    margin-bottom: 20px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  }}

  .header-box h1 {{
    margin: 0 0 6px 0;
    font-size: 15pt;
    font-weight: 800;
    letter-spacing: -0.3px;
    color: #ffffff;
    text-transform: uppercase;
  }}

  .header-box .sub-title {{
    font-size: 10.5pt;
    font-weight: 600;
    color: #93c5fd;
    margin-bottom: 12px;
  }}

  .header-box .meta-grid {{
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    border-top: 1px solid rgba(255, 255, 255, 0.2);
    padding-top: 10px;
    color: #e2e8f0;
  }}

  .summary-table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 22px;
    font-size: 9pt;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    border: 1px solid #e2e8f0;
  }}

  .summary-table th {{
    background-color: #f1f5f9;
    color: #334155;
    text-align: left;
    padding: 8px 12px;
    font-weight: 700;
    border-bottom: 2px solid #cbd5e1;
    font-size: 8.5pt;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }}

  .summary-table td {{
    padding: 8px 12px;
    border-bottom: 1px solid #e2e8f0;
  }}

  .summary-table tr:nth-child(even) {{
    background-color: #f8fafc;
  }}

  .member-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left: 4.5px solid #2563eb;
    border-radius: 8px;
    padding: 14px 18px;
    margin-bottom: 16px;
    page-break-inside: avoid;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  }}

  .member-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.5px solid #f1f5f9;
    padding-bottom: 8px;
    margin-bottom: 12px;
  }}

  .member-name {{
    font-size: 11.5pt;
    font-weight: 800;
    color: #0f172a;
    display: flex;
    align-items: center;
    gap: 8px;
  }}

  .member-badge {{
    background-color: #eff6ff;
    color: #1d4ed8;
    font-size: 8pt;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 9999px;
    border: 1px solid #bfdbfe;
  }}

  .slide-container {{
    margin-bottom: 12px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 10px 14px;
  }}

  .slide-title {{
    font-size: 10pt;
    font-weight: 700;
    color: #1e3a8a;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  ul {{
    margin: 4px 0 6px 18px;
    padding: 0;
  }}

  li {{
    margin-bottom: 3.5px;
    color: #334155;
    font-size: 9pt;
  }}

  li strong {{
    color: #0f172a;
  }}

  .math-box {{
    background: #ffffff;
    border: 1px dashed #cbd5e1;
    border-radius: 4px;
    padding: 5px 10px;
    margin: 5px 0;
    font-family: 'Cambria Math', 'Times New Roman', serif;
    font-size: 9.5pt;
    color: #0f172a;
    display: inline-block;
  }}

  .footer-note {{
    margin-top: 18px;
    padding: 10px 14px;
    background-color: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-radius: 6px;
    font-size: 8.5pt;
    color: #166534;
    text-align: center;
    page-break-inside: avoid;
  }}
</style>
</head>
<body>

<div class="header-box">
  <h1>OUTLINE & PEMBAGIAN JOBDESC SLIDE PRESENTASI MPD</h1>
  <div class="sub-title">Penyusunan Disaster Recovery Plan (DRP) Data Center UPA TIK ITK Berdasarkan Standar Pusat Data SNI 8799 dan Framework NIST SP 800-34</div>
  <div class="meta-grid">
    <div><strong>Mata Kuliah:</strong> Manajemen Pusat Data (SI2514032)</div>
    <div><strong>Kelas / Angkatan:</strong> Kelas B / Angkatan 2023</div>
    <div><strong>Kelompok:</strong> Kelompok 4 (Total 11 Slide)</div>
  </div>
</div>

<table class="summary-table">
  <thead>
    <tr>
      <th style="width: 5%;">No</th>
      <th style="width: 32%;">Anggota Tim</th>
      <th style="width: 15%;">NIM</th>
      <th style="width: 33%;">Bagian Materi Laporan</th>
      <th style="width: 15%;">Alokasi Slide</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td><strong>Dzakwan Fatih Fadillah</strong></td>
      <td>10231034</td>
      <td>Bab I (Pendahuluan) & Bab II (Standar SNI/NIST)</td>
      <td>Slide 1, 2, 3 (3 Slide)</td>
    </tr>
    <tr>
      <td>2</td>
      <td><strong>Risky Nur Fatimah (Kiky)</strong></td>
      <td>10231084</td>
      <td>Bab III.1 (Inventarisasi Aset & Ketergantungan)</td>
      <td>Slide 4, 5 (2 Slide)</td>
    </tr>
    <tr>
      <td>3</td>
      <td><strong>Ariel Itsbat Nurhaq</strong></td>
      <td>10231018</td>
      <td>Bab III.2 (Identifikasi Ancaman & Kerentanan)</td>
      <td>Slide 6, 7 (2 Slide)</td>
    </tr>
    <tr>
      <td>4</td>
      <td><strong>Muhammad Ariel Rayhan</strong></td>
      <td>10231058</td>
      <td>Bab III.3 (Penilaian Risiko & Matriks Prioritas)</td>
      <td>Slide 8, 9 (2 Slide)</td>
    </tr>
    <tr>
      <td>5</td>
      <td><strong>Raditya Yudianto</strong></td>
      <td>10231076</td>
      <td>Bab III.4 (Strategi Mitigasi MEP & Roadmap)</td>
      <td>Slide 10, 11 (2 Slide)</td>
    </tr>
  </tbody>
</table>

<!-- MEMBER 1: DZAKWAN -->
<div class="member-card" style="border-left-color: #3b82f6;">
  <div class="member-header">
    <div class="member-name">👤 DZAKWAN FATIH FADILLAH (Bab I & Bab II)</div>
    <div class="member-badge">Total 3 Slide (Slide 1, 2, 3)</div>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 1: Cover Proyek & Identitas Tim</div>
    <ul>
      <li><strong>Judul Proyek:</strong> Penyusunan Disaster Recovery Plan (DRP) Data Center UPA TIK Institut Teknologi Kalimantan Berdasarkan Standar Pusat Data SNI 8799 dan Framework NIST SP 800-34</li>
      <li><strong>Agenda:</strong> Laporan Progres Evaluasi Tengah Semester (ETS) / Tugas Besar Manajemen Pusat Data</li>
      <li><strong>Tim Penyusun:</strong> Dzakwan Fatih, Ariel Itsbat, Muhammad Ariel, Raditya Yudianto, Risky Nur Fatimah</li>
      <li><strong>Dosen Pengampu:</strong> Ir. I Putu Deny Arthawan Sugih Prabowo, S.Kom., M.Eng.</li>
    </ul>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 2: Profil Operasional UPA TIK & Urgensi Kebutuhan DRP</div>
    <ul>
      <li><strong>Beban Layanan Riil:</strong> Melayani &gt;7.000 mahasiswa aktif dan ~400 dosen/tendik di atas sistem mandiri (Gerbang ITK, SIAKAD, LMS, SIMKUR, Helpdesk).</li>
      <li><strong>Fasilitas Ruang Server Gedung A (Ruang A101B):</strong> Luas 10 x 5 meter (~50 m²), menampung 13 unit server fisik komputasi on-premise (total beban daya ~9.750 Watt).</li>
      <li><strong>Kesenjangan Tata Kelola (Governance Gap):</strong> Belum memiliki dokumen formal DRP yang teruji, dokumen MRTI/SOP penanganan insiden masih tahap draf internal, dan belum pernah diselenggarakan simulasi pemulihan (disaster recovery exercise).</li>
    </ul>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 3: Landasan Standar: Dua Pilar Acuan (SNI 8799 & NIST SP 800-34)</div>
    <ul>
      <li><strong>Pilar 1 - Fasilitas Fisik Pusat Data (SNI 8799:2023):</strong> Digunakan untuk menilai kelayakan ruang server, kelistrikan, tata udara pendingin, dan menetapkan klasifikasi eksisting pada Strata 1 (fasilitas dasar tanpa komponen redundan).</li>
      <li><strong>Pilar 2 - Prosedur Kontinjensi & Pengujian (NIST SP 800-34 Rev. 1):</strong> Digunakan untuk menyusun siklus tiga fase pemulihan bencana (Aktivasi, Pemulihan, Rekonstitusi), penetapan metrik (RTO/RPO/MTD), dan simulasi Tabletop Exercise.</li>
      <li><strong>Prinsip Ketepatan Lingkup:</strong> Menghindari over-framework dengan menggantikan standar asing ANSI/TIA-942 dan ISO agar selaras dengan kedaulatan regulasi nasional PP No. 71/2019 dan fokus operasional teknis.</li>
    </ul>
  </div>
</div>

<!-- MEMBER 2: KIKY -->
<div class="member-card" style="border-left-color: #ec4899;">
  <div class="member-header">
    <div class="member-name">👤 RISKY NUR FATIMAH BAHAR / KIKY (Bab III.1)</div>
    <div class="member-badge">Total 2 Slide (Slide 4, 5)</div>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 4: Inventarisasi dan Klasifikasi Aset Kritis TIK</div>
    <ul>
      <li><strong>Sistem Teknologi Informasi:</strong> 13 server on-premise kluster Proxmox VE, Server NAS backup internal (rotasi 10-20 salinan harian), rak server tertata kabel power/data terpisah.</li>
      <li><strong>Sistem Informasi & Aplikasi:</strong> 11 aplikasi inti (Gerbang ITK, SIAKAD, LMS, SIMKUR, Helpdesk, Webmail, Website Prodi, Sistem Basis Data).</li>
      <li><strong>Fasilitas Fisik & MEP:</strong> Ruang A101B lantai dasar Gedung A, pasokan listrik tunggal PLN, baterai UPS cadangan, genset darurat Sarpras, 2 AC split rumahan, APAR manual.</li>
      <li><strong>Sistem Transmisi Jaringan:</strong> Dual-route kabel serat optik Telkom (jalur Kilo 13 & Kilo 15) dan cadangan satelit Starlink.</li>
      <li><strong>Sumber Daya Manusia:</strong> 13 personel internal (6 programmer, 4 bidang layanan) dan 1 orang teknisi SRE Telkom dedicated on-site.</li>
    </ul>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 5: Analisis Fungsi & Ketergantungan Antar-Aset (Asset Dependencies)</div>
    <ul>
      <li><strong>Peta Ketergantungan Bertingkat:</strong>
        Layanan Pengguna (Gerbang/SIAKAD/LMS) bergantung mutlak pada Sistem Basis Data &rarr; Sistem Basis Data bergantung pada Server On-Premise &rarr; Server On-Premise bergantung pada Daya Listrik (UPS/Genset) & Pendingin (AC Split) &rarr; Akses Eksternal bergantung 100% pada Serat Optik Telkom.
      </li>
      <li><strong>Identifikasi Titik Kegagalan Tunggal (Single Point of Failure / SPOF):</strong>
        Jaringan merupakan komponen paling kritis karena putusnya FO melumpuhkan seluruh akses civitas secara instan; serta jalur catu daya tunggal PLN menjadi SPOF fatal bagi seluruh komputasi Gedung A.
      </li>
    </ul>
  </div>
</div>

<!-- MEMBER 3: ITSBAT -->
<div class="member-card" style="border-left-color: #8b5cf6;">
  <div class="member-header">
    <div class="member-name">👤 ARIEL ITSBAT NURHAQ (Bab III.2)</div>
    <div class="member-badge">Total 2 Slide (Slide 6, 7)</div>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 6: Taksonomi 12 Ancaman Pusat Data (T-01 s.d. T-12)</div>
    <ul>
      <li><strong>Kelistrikan & MEP:</strong> [T-01] Pemadaman massal PLN & genset kampus gagal; [T-03] Akumulasi panas & malfungsi AC split (overheating).</li>
      <li><strong>Data & Storage:</strong> [T-02] Kehilangan data permanen (backup hanya di NAS lokal tanpa off-site/DRC); [T-09] Kerusakan fisik server (hardware failure) non-stop 24/7 & multi-database.</li>
      <li><strong>SDM & Tata Kelola:</strong> [T-04] Keterlambatan respon insiden luar jam kerja & ketiadaan DRP teruji; [T-10] Ketiadaan log pemeliharaan preventif resmi & baseline SLA.</li>
      <li><strong>Kapasitas & Siber:</strong> [T-05] Lonjakan trafik ekstrem periode FRS/KRS; [T-06] Serangan siber injeksi web judi online (judol) prodi.</li>
      <li><strong>Jaringan & Lingkungan Fisik:</strong> [T-08] Putusnya kabel serat optik Telkom Kilo 13 & 15; [T-07] Kebakaran fisik ruang server; [T-11] Akses fisik tanpa kontrol biometrik; [T-12] Bencana alam skala makro (petir ekstrem, gempa).</li>
    </ul>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 7: Evaluasi Kerentanan Eksisting & Matriks Pemetaan (Tabel 3.1)</div>
    <ul>
      <li><strong>Temuan Kunci Kerentanan Eksisting:</strong> Fasilitas ruang server A101B terkonfirmasi level <strong>Strata 1 (SNI 8799-1:2023)</strong> tanpa komponen redundan; pendingin AC split rumahan tanpa kontrol kelembaban otomatis ASHRAE TC 9.9; proteksi kebakaran manual APAR tanpa VESDA; tidak ada shift pemantauan 24/7.</li>
      <li><strong>Matriks Pemetaan Hubungan:</strong> Menghubungkan secara presisi 12 ancaman (T-01 s.d. T-12), kerentanan internal, dan aset kritis terdampak sebagai masukan langsung (input) bagi penilaian risiko di Sub-bab 3.3.</li>
    </ul>
  </div>
</div>

<!-- MEMBER 4: ARIEL RAYHAN -->
<div class="member-card" style="border-left-color: #f59e0b;">
  <div class="member-header">
    <div class="member-name">👤 MUHAMMAD ARIEL RAYHAN (Bab III.3)</div>
    <div class="member-badge">Total 2 Slide (Slide 8, 9)</div>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 8: Kriteria Penilaian Risiko & Analisis Skor 12 Risiko (R01 s.d. R12)</div>
    <ul>
      <li><strong>Metode Pengukuran Risiko (NIST SP 800-30):</strong>
        <div class="math-box">Skor Risiko = Kemungkinan / Likelihood (1 - 5) &times; Dampak / Impact (1 - 5)</div>
      </li>
      <li><strong>Skala Kategori:</strong> Kritis (Skor 16 - 25), Tinggi (Skor 10 - 15), Sedang (Skor 5 - 9), Rendah (Skor 1 - 4).</li>
      <li><strong>Tabel Analisis Risiko:</strong> Menjabarkan pembobotan nilai L, I, dan Skor untuk ke-12 peristiwa risiko (R01 sampai R12) yang diturunkan 1-ke-1 dari ancaman T-01 sampai T-12.</li>
    </ul>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 9: Matriks Penilaian Risiko (Heatmap 5x5) & Urutan Prioritas Risiko</div>
    <ul>
      <li><strong>Visualisasi Risk Heatmap 5x5:</strong> Menampilkan konsentrasi profil risiko UPA TIK pada zona Kritis dan Tinggi.</li>
      <li><strong>6 Risiko Prioritas Utama Kategori Kritis:</strong>
        <br>&bull; R01: Pemadaman PLN & genset manual gagal saat weekend (Skor 20 - Kritis)
        <br>&bull; R02: Kehilangan data permanen akibat backup hanya di NAS lokal tanpa off-site/DRC (Skor 20 - Kritis)
        <br>&bull; R03: Kegagalan pendinginan AC split dan kepadatan kabel tray 95% (Skor 16 - Kritis)
        <br>&bull; R04: Keterlambatan respon insiden luar jam kerja & ketiadaan DRP teruji (Skor 16 - Kritis)
        <br>&bull; R05: Overload kapasitas server saat periode FRS/KRS (Skor 16 - Kritis)
        <br>&bull; R06: Serangan siber injeksi web defacement judol (Skor 16 - Kritis)
      </li>
      <li><strong>4 Risiko Kategori Tinggi:</strong> R07 (Kebakaran ruang server - Skor 15), R08 (FO putus - Skor 12), R09 (Hardware failure - Skor 12), R10 (Ketiadaan log SLA - Skor 12).</li>
    </ul>
  </div>
</div>

<!-- MEMBER 5: RADIT -->
<div class="member-card" style="border-left-color: #10b981;">
  <div class="member-header">
    <div class="member-name">👤 RADITYA YUDIANTO (Bab III.4 & Penutup)</div>
    <div class="member-badge">Total 2 Slide (Slide 10, 11)</div>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 10: Strategi Mitigasi Risiko: Pengamanan Preventif MEP & Pemulihan DRP</div>
    <ul>
      <li><strong>Pilar 1 - Pengamanan Preventif MEP (Menuju Strata 2 SNI 8799):</strong>
        <br>&bull; <em>Kelistrikan:</em> Pengadaan panel ATS mandiri ruang server dan sensor daya IoT (peringatan Telegram/WhatsApp).
        <br>&bull; <em>Tata Udara:</em> Pengadaan unit PAC bertahap (suhu 18&deg;C-27&deg;C, RH 40%-60% ASHRAE TC 9.9) & penataan cold aisle tirai PVC.
        <br>&bull; <em>Keselamatan Fisik:</em> Penggantian APAR kimia dengan Clean Agent (Novec/FM-200), sensor asap VESDA, dan akses RFID/biometrik.
      </li>
      <li><strong>Pilar 2 - Strategi Pemulihan & Tata Kelola (NIST SP 800-34):</strong>
        Aturan Pencadangan 3-2-1 (integrasi cloud / Pusat Data Nasional PDN); Formalisasi Tim DRP (Incident Commander, Network, System/DBA, Helpdesk) dan penyusunan Disaster Recovery Runbook teknis.
      </li>
    </ul>
  </div>

  <div class="slide-container">
    <div class="slide-title">🔹 Slide 11: Roadmap Implementasi Bertahap & Kesimpulan Progres ETS</div>
    <ul>
      <li><strong>Peta Jalan Perbaikan Berkelanjutan (Tabel 3.14):</strong>
        <br>&bull; <em>Jangka Pendek (1 - 3 Bulan / Low Cost High Impact):</em> Pengesahan dokumen DRP, SK Tim Tanggap Darurat, backup off-site harian, dan pelaksanaan simulasi Tabletop Exercise perdana.
        <br>&bull; <em>Jangka Menengah (3 - 6 Bulan):</em> Instalasi panel ATS mandiri, sensor lingkungan IoT, tirai cold aisle, dan APAR clean agent.
        <br>&bull; <em>Jangka Panjang (6 - 12 Bulan):</em> Peremajaan sistem pendingin presisi (PAC), sertifikasi Strata 2 SNI 8799, dan integrasi DRC eksternal / PDN.
      </li>
      <li><strong>Kesimpulan Progres:</strong> Profil risiko dan strategi mitigasi data center UPA TIK telah tuntas dan tervalidasi fakta lapangan; siap dilanjutkan ke tahap simulasi pengujian Tabletop Exercise bersama pihak mitra.</li>
    </ul>
  </div>
</div>

<div class="footer-note">
  <strong>Catatan Koordinasi:</strong> Pembagian materi telah diselaraskan 100% dengan Laporan Akhir (MPD_DRP_4.pdf). Setiap anggota memiliki alokasi waktu berbicara rata-rata 2 hingga 3 menit.
</div>

</body>
</html>
"""

html_temp_path = r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\temp_slide_outline.html"
with open(html_temp_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print("HTML written. Converting to PDF via Playwright...")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge")
    page = browser.new_page()
    page.goto(f"file:///{html_temp_path.replace(os.sep, '/')}")
    page.pdf(
        path=pdf_path,
        format="A4",
        print_background=True,
        margin={"top": "15mm", "bottom": "15mm", "left": "15mm", "right": "15mm"}
    )
    browser.close()

if os.path.exists(html_temp_path):
    os.remove(html_temp_path)

print(f"PDF successfully generated at: {pdf_path}")
