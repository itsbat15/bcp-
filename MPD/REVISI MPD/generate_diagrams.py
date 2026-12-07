import os
from playwright.sync_api import sync_playwright

output_dir = r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD"
os.makedirs(output_dir, exist_ok=True)

# 1. HTML FOR ARSITEKTUR HYBRID DRP
html_hybrid = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', -apple-system, Roboto, Helvetica, Arial, sans-serif; }
  body { background: #f1f5f9; display: flex; justify-content: center; align-items: center; min-height: 100vh; padding: 24px; }
  .canvas { width: 1280px; background: #ffffff; border-radius: 16px; box-shadow: 0 10px 25px -5px rgba(0,0,0,0.1), 0 8px 10px -6px rgba(0,0,0,0.05); padding: 32px; border: 1px solid #e2e8f0; }
  
  .header { text-align: center; margin-bottom: 26px; }
  .title { font-size: 23px; font-weight: 800; color: #0f172a; letter-spacing: -0.5px; text-transform: uppercase; margin-bottom: 6px; }
  .subtitle { font-size: 13.5px; font-weight: 600; color: #2563eb; }
  .badge-bar { display: flex; justify-content: center; gap: 10px; margin-top: 10px; }
  .badge { background: #e0e7ff; color: #3730a3; font-size: 11px; font-weight: 700; padding: 4px 10px; border-radius: 999px; border: 1px solid #c7d2fe; }

  .diagram-grid { display: grid; grid-template-columns: 1fr 240px 1fr; gap: 20px; align-items: stretch; }

  .zone-card { background: #f8fafc; border-radius: 12px; border: 2px solid; padding: 20px; display: flex; flex-direction: column; }
  .primary-zone { border-color: #3b82f6; }
  .recovery-zone { border-color: #10b981; }

  .zone-header { display: flex; align-items: center; gap: 12px; margin-bottom: 16px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0; }
  .zone-icon { width: 44px; height: 44px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 18px; font-weight: 800; color: white; }
  .primary-icon { background: linear-gradient(135deg, #1d4ed8, #3b82f6); }
  .recovery-icon { background: linear-gradient(135deg, #059669, #10b981); }

  .zone-title { font-size: 15px; font-weight: 800; color: #0f172a; }
  .zone-loc { font-size: 12px; font-weight: 600; color: #64748b; }

  .box-item { background: #ffffff; border-radius: 8px; border: 1px solid #cbd5e1; padding: 12px 14px; margin-bottom: 12px; box-shadow: 0 1px 3px rgba(0,0,0,0.04); }
  .box-item:last-child { margin-bottom: 0; }
  .box-label { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; color: #64748b; margin-bottom: 4px; }
  .box-main { font-size: 13.5px; font-weight: 700; color: #1e293b; line-height: 1.4; }
  .box-desc { font-size: 11.5px; color: #475569; margin-top: 3px; line-height: 1.35; }

  /* MIDDLE CONNECTOR */
  .connector-col { display: flex; flex-direction: column; justify-content: center; gap: 14px; padding: 10px 0; }
  .conn-box { background: #ffffff; border-radius: 10px; border: 1.5px dashed #6366f1; padding: 12px; text-align: center; box-shadow: 0 2px 4px rgba(99,102,241,0.06); }
  .conn-title { font-size: 11px; font-weight: 800; color: #4338ca; text-transform: uppercase; margin-bottom: 4px; }
  .conn-detail { font-size: 11px; color: #334155; line-height: 1.35; font-weight: 600; }
  .arrow-indicator { font-size: 18px; color: #4f46e5; font-weight: 800; margin: 2px 0; }

  .footer-note { margin-top: 22px; padding-top: 14px; border-top: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; font-size: 11.5px; color: #64748b; }
  .footer-stat { font-weight: 700; color: #0f172a; }
</style>
</head>
<body>
<div class="canvas">
  <div class="header">
    <div class="title">Arsitektur Hybrid Cluster & Disaster Recovery (DRP)</div>
    <div class="subtitle">Pusat Data UPA TIK Institut Teknologi Kalimantan (ITK)</div>
    <div class="badge-bar">
      <span class="badge">SNI 8799-1:2023 Strata 2</span>
      <span class="badge">ANSI/TIA-942 Rated 2</span>
      <span class="badge">NIST SP 800-34 Rev. 1</span>
      <span class="badge">SPBE Perpres 82/2023</span>
    </div>
  </div>

  <div class="diagram-grid">
    <!-- SISI KIRI: PRIMARY SITE -->
    <div class="zone-card primary-zone">
      <div class="zone-header">
        <div class="zone-icon primary-icon">P</div>
        <div>
          <div class="zone-title">SITUS PRIMER (PRODUCTION)</div>
          <div class="zone-loc">Ruang Server A101B, Gedung A ITK Balikpapan</div>
        </div>
      </div>
      
      <div class="box-item">
        <div class="box-label">Komputasi & Virtualisasi</div>
        <div class="box-main">13 Server Fisik Proxmox VE Cluster</div>
        <div class="box-desc">Virtualisasi mandiri hosting Gerbang ITK, SIAKAD, LMS, SIMKUR, Helpdesk, dan Webmail.</div>
      </div>

      <div class="box-item">
        <div class="box-label">Multi-Database Management</div>
        <div class="box-main">Cluster MySQL, MariaDB & MSSQL</div>
        <div class="box-desc">Penyimpanan data transaksi harian >7.000 mahasiswa aktif dan 400 dosen/tendik.</div>
      </div>

      <div class="box-item">
        <div class="box-label">Penyimpanan Cadangan Lokal</div>
        <div class="box-main">Server NAS Storage (RAID-6)</div>
        <div class="box-desc">Pencadangan full dump otomatis lokal harian pukul 02.00 WITA (rotasi 14 salinan).</div>
      </div>

      <div class="box-item">
        <div class="box-label">Infrastruktur Jaringan Inti</div>
        <div class="box-main">Dual Core Switch (MLAG) + Dual NIC</div>
        <div class="box-desc">Bonding 802.3ad LACP terisolasi, eliminasi SPOF jaringan lokal Ruang A101B.</div>
      </div>
    </div>

    <!-- TENGAH: CONNECTOR -->
    <div class="connector-col">
      <div class="conn-box">
        <div class="conn-title">Jalur Transmisi WAN</div>
        <div class="arrow-indicator">&#8644;</div>
        <div class="conn-detail">Dual Route FO Telkom (Kilo 13 & 15)<br>+ ISP Sekunder Independen</div>
      </div>

      <div class="conn-box" style="border-color: #059669; background: #f0fdf4;">
        <div class="conn-title" style="color: #047857;">Kanal Enkripsi Terowongan</div>
        <div class="arrow-indicator" style="color: #059669;">&#128274;</div>
        <div class="conn-detail">VPN IPsec IKEv2<br>Enkripsi AES-256 GCM<br>Proteksi Data Publik</div>
      </div>

      <div class="conn-box" style="border-color: #d97706; background: #fffbeb;">
        <div class="conn-title" style="color: #b45309;">Mekanisme Replikasi</div>
        <div class="arrow-indicator" style="color: #d97706;">&#8646;</div>
        <div class="conn-detail">Async DB Binlog (Per 1 Jam)<br>Delta Sync NAS (03.30 WITA)<br>Target RPO &#8804; 1 Jam</div>
      </div>

      <div class="conn-box" style="border-color: #64748b;">
        <div class="conn-title" style="color: #475569;">Failover Darurat</div>
        <div class="arrow-indicator" style="color: #64748b;">&#128225;</div>
        <div class="conn-detail">Satelit Starlink LEO<br>QoS Prioritas Database<br>DNS Switchover (TTL 300s)</div>
      </div>
    </div>

    <!-- SISI KANAN: RECOVERY SITE -->
    <div class="zone-card recovery-zone">
      <div class="zone-header">
        <div class="zone-icon recovery-icon">DR</div>
        <div>
          <div class="zone-title">SITUS PEMULIHAN (DRC / PDN)</div>
          <div class="zone-loc">Pusat Data Nasional (Cloud Pemerintah)</div>
        </div>
      </div>

      <div class="box-item">
        <div class="box-label">Komputasi Cadangan Awan</div>
        <div class="box-main">IaaS Warm Standby Instances</div>
        <div class="box-desc">Mesin virtual siap spin-up untuk Gerbang ITK & SIAKAD saat status bencana aktif.</div>
      </div>

      <div class="box-item">
        <div class="box-label">Basis Data Siaga (Replica)</div>
        <div class="box-main">Standby Target DB Replication</div>
        <div class="box-desc">Sinkronisasi asinkron log transaksi berkala, menjamin data termutakhir siap dipulihkan.</div>
      </div>

      <div class="box-item">
        <div class="box-label">Penyimpanan Off-Site Terenkripsi</div>
        <div class="box-main">Cloud Object Storage (WORM)</div>
        <div class="box-desc">Retensi cadangan 4 mingguan & 12 bulanan, terkunci permanen kebal serangan ransomware.</div>
      </div>

      <div class="box-item">
        <div class="box-label">Pengalihan Akses Publik</div>
        <div class="box-main">DNS Failover & Traffic Switcher</div>
        <div class="box-desc">Pengalihan instan rute domain resmi kampus menuju DRC dalam waktu RTO &#8804; 3 Jam.</div>
      </div>
    </div>
  </div>

  <div class="footer-note">
    <div><span>Status Perancangan: </span><span class="footer-stat">Transformasi Menuju Strata 2 SNI 8799-1:2023 & Standar DRP NIST SP 800-34</span></div>
    <div><span>Target Parameter: </span><span class="footer-stat">RTO &#8804; 3 Jam | RPO &#8804; 1 Jam | MTD 8 Jam (Mission-Critical)</span></div>
  </div>
</div>
</body>
</html>
"""

temp_html_1 = os.path.join(output_dir, "temp_hybrid.html")
with open(temp_html_1, "w", encoding="utf-8") as f:
    f.write(html_hybrid)

# 2. HTML FOR ATURAN PENCADANGAN 3-2-1
html_backup = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', -apple-system, Roboto, Helvetica, Arial, sans-serif; }
  body { background: #f8fafc; display: flex; justify-content: center; align-items: center; min-height: 100vh; padding: 24px; }
  .canvas { width: 1280px; background: #ffffff; border-radius: 16px; box-shadow: 0 10px 25px -5px rgba(0,0,0,0.1), 0 8px 10px -6px rgba(0,0,0,0.05); padding: 34px; border: 1px solid #e2e8f0; }

  .header { text-align: center; margin-bottom: 28px; }
  .title { font-size: 23px; font-weight: 800; color: #0f172a; letter-spacing: -0.5px; text-transform: uppercase; margin-bottom: 6px; }
  .subtitle { font-size: 13.5px; font-weight: 600; color: #0284c7; }
  .badge-bar { display: flex; justify-content: center; gap: 10px; margin-top: 10px; }
  .badge { background: #e0f2fe; color: #0369a1; font-size: 11px; font-weight: 700; padding: 4px 12px; border-radius: 999px; border: 1px solid #bae6fd; }

  .grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; margin-bottom: 26px; }

  .card-rule { border-radius: 12px; border: 1.5px solid #e2e8f0; padding: 18px 14px; display: flex; flex-direction: column; align-items: center; text-align: center; position: relative; background: #ffffff; box-shadow: 0 2px 4px rgba(0,0,0,0.03); }
  
  .card-num { width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 22px; font-weight: 900; color: white; margin-bottom: 12px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.15); }
  .card-1 { border-top: 5px solid #2563eb; }
  .card-1 .card-num { background: linear-gradient(135deg, #1d4ed8, #3b82f6); }
  .card-2 { border-top: 5px solid #0284c7; }
  .card-2 .card-num { background: linear-gradient(135deg, #0369a1, #0ea5e9); }
  .card-3 { border-top: 5px solid #0d9488; }
  .card-3 .card-num { background: linear-gradient(135deg, #0f766e, #14b8a6); }
  .card-4 { border-top: 5px solid #f59e0b; }
  .card-4 .card-num { background: linear-gradient(135deg, #d97706, #fbbf24); }
  .card-5 { border-top: 5px solid #10b981; }
  .card-5 .card-num { background: linear-gradient(135deg, #047857, #10b981); }

  .card-title { font-size: 14px; font-weight: 800; color: #0f172a; margin-bottom: 4px; line-height: 1.25; }
  .card-sub { font-size: 10.5px; font-weight: 700; color: #64748b; text-transform: uppercase; margin-bottom: 10px; letter-spacing: 0.3px; }
  .card-body { font-size: 11.5px; color: #334155; line-height: 1.45; text-align: left; background: #f8fafc; padding: 12px 10px; border-radius: 8px; width: 100%; border: 1px solid #f1f5f9; flex-grow: 1; }
  .card-body ul { padding-left: 15px; margin: 0; }
  .card-body li { margin-bottom: 6px; }
  .card-body li:last-child { margin-bottom: 0; }

  /* TIMELINE ROW */
  .timeline-bar { background: #f1f5f9; border-radius: 10px; padding: 14px 18px; border: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; }
  .time-item { display: flex; align-items: center; gap: 8px; font-size: 11.5px; color: #1e293b; }
  .time-badge { background: #0f172a; color: #ffffff; font-weight: 700; padding: 4px 8px; border-radius: 6px; font-size: 10.5px; }
  .time-desc { font-weight: 600; color: #334155; }
  .time-arrow { color: #94a3b8; font-size: 15px; font-weight: 800; }
</style>
</head>
<body>
<div class="canvas">
  <div class="header">
    <div class="title">Strategi Kebijakan Pencadangan Data Aturan 3-2-1-1-0</div>
    <div class="subtitle">Pusat Data UPA TIK Institut Teknologi Kalimantan (ITK)</div>
    <div class="badge-bar">
      <span class="badge">NIST SP 800-34 Rev. 1 Klausul 3.4</span>
      <span class="badge">SNI 8799-2:2023 Tata Kelola</span>
      <span class="badge">Ransomware Resilience</span>
      <span class="badge">Target RPO &#8804; 1 Jam</span>
    </div>
  </div>

  <div class="grid-5">
    <!-- 3 SALINAN -->
    <div class="card-rule card-1">
      <div class="card-num">3</div>
      <div class="card-title">Salinan Data Terverifikasi</div>
      <div class="card-sub">Data Redundancy</div>
      <div class="card-body">
        <ul>
          <li><strong>1x Data Produksi Aktif:</strong> Server Proxmox A101B.</li>
          <li><strong>1x Salinan Cadangan Lokal:</strong> Server NAS mandiri Gedung A.</li>
          <li><strong>1x Salinan Luar Wilayah:</strong> Replikasi Cloud PDN.</li>
        </ul>
      </div>
    </div>

    <!-- 2 MEDIA -->
    <div class="card-rule card-2">
      <div class="card-num">2</div>
      <div class="card-title">Jenis Media Berbeda</div>
      <div class="card-sub">Media Diversity</div>
      <div class="card-body">
        <ul>
          <li><strong>Media 1:</strong> Storage array NVMe/SSD lokal server produksi Proxmox.</li>
          <li><strong>Media 2:</strong> Array disk magnetic RAID-6 Server NAS (tahan 2 disk fail).</li>
          <li>Mencegah SPOF kegagalan fisik media sejenis.</li>
        </ul>
      </div>
    </div>

    <!-- 1 OFF-SITE -->
    <div class="card-rule card-3">
      <div class="card-num">1</div>
      <div class="card-title">Salinan di Luar Kampus</div>
      <div class="card-sub">Off-Site Storage</div>
      <div class="card-body">
        <ul>
          <li>Disimpan di luar struktur Gedung A Balikpapan.</li>
          <li>Replikasi ke <strong>Pusat Data Nasional (PDN)</strong> terpisah geografis (&gt;100 km).</li>
          <li>Mitigasi bencana makro kebakaran & gempa.</li>
        </ul>
      </div>
    </div>

    <!-- 1 IMMUTABLE -->
    <div class="card-rule card-4">
      <div class="card-num">1</div>
      <div class="card-title">Salinan Terkunci Permanen</div>
      <div class="card-sub">WORM Immutability</div>
      <div class="card-body">
        <ul>
          <li>Fitur <em>Write Once Read Many</em> (WORM) retensi 30 hari.</li>
          <li>File backup dikunci secara kriptografis.</li>
          <li><strong>Kebal Ransomware:</strong> Tidak dapat diedit/dihapus siapapun.</li>
        </ul>
      </div>
    </div>

    <!-- 0 ERROR -->
    <div class="card-rule card-5">
      <div class="card-num">0</div>
      <div class="card-title">Nol Kesalahan Pemulihan</div>
      <div class="card-sub">Verification Restore</div>
      <div class="card-body">
        <ul>
          <li>Otomatisasi pengujian pemulihan berkala <em>(dry-run restore)</em> mingguan.</li>
          <li>Verifikasi integritas struktur basis data (checksum hash).</li>
          <li>Menjamin data 100% siap digunakan saat krisis.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- SIKLUS EKSEKUSI JADWAL PENCADANGAN -->
  <div class="timeline-bar">
    <div class="time-item">
      <span class="time-badge">Per 1 Jam / 15 Menit</span>
      <span class="time-desc">Log Shipping Asinkron Transaksi DB (MySQL/MSSQL) &#8594; Target RPO &#8804; 1 Jam</span>
    </div>
    <div class="time-arrow">&#8594;</div>
    <div class="time-item">
      <span class="time-badge">02.00 WITA</span>
      <span class="time-desc">Full Database Dump Otomatis ke NAS Lokal Ruang A101B</span>
    </div>
    <div class="time-arrow">&#8594;</div>
    <div class="time-item">
      <span class="time-badge">03.30 WITA</span>
      <span class="time-desc">Sinkronisasi Terenkripsi (AES-256) ke Cloud PDN Off-Site</span>
    </div>
    <div class="time-arrow">&#8594;</div>
    <div class="time-item">
      <span class="time-badge">Sabtu 23.00 WITA</span>
      <span class="time-desc">Incremental VM Snapshot Proxmox VE Backup</span>
    </div>
  </div>
</div>
</body>
</html>
"""

temp_html_2 = os.path.join(output_dir, "temp_backup.html")
with open(temp_html_2, "w", encoding="utf-8") as f:
    f.write(html_backup)

png_hybrid = os.path.join(output_dir, "arsitektur_hybrid_drp_itk.png")
png_backup = os.path.join(output_dir, "aturan_pencadangan_321_itk.png")

print("Converting HTML to high-resolution PNG using Playwright Edge...")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge")
    
    # 1. Screenshot Hybrid DRP
    page1 = browser.new_page(viewport={"width": 1360, "height": 820}, device_scale_factor=2)
    path_url_1 = "file:///" + temp_html_1.replace("\\", "/")
    page1.goto(path_url_1)
    canvas1 = page1.locator(".canvas")
    canvas1.screenshot(path=png_hybrid)
    page1.close()
    print(f"Diagram 1 generated: {png_hybrid}")

    # 2. Screenshot Backup 3-2-1
    page2 = browser.new_page(viewport={"width": 1360, "height": 820}, device_scale_factor=2)
    path_url_2 = "file:///" + temp_html_2.replace("\\", "/")
    page2.goto(path_url_2)
    canvas2 = page2.locator(".canvas")
    canvas2.screenshot(path=png_backup)
    page2.close()
    print(f"Diagram 2 generated: {png_backup}")

    browser.close()

# Cleanup temp html files
if os.path.exists(temp_html_1):
    os.remove(temp_html_1)
if os.path.exists(temp_html_2):
    os.remove(temp_html_2)

print("All diagrams generated successfully!")
