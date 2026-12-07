import os
import shutil
from playwright.sync_api import sync_playwright

output_dir = r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD"
art_dir = r"C:\Users\ARIEL\.gemini\antigravity\brain\5aedf8eb-bffe-49bb-bddf-f9e9af4672d6"
os.makedirs(output_dir, exist_ok=True)
os.makedirs(art_dir, exist_ok=True)

# 1. HTML FOR ARSITEKTUR HYBRID DRP (EXACT TEXT FROM MD)
html_hybrid = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', -apple-system, Roboto, Helvetica, Arial, sans-serif; }
  body { background: #f8fafc; display: flex; justify-content: center; align-items: center; min-height: 100vh; padding: 24px; }
  .canvas { width: 1000px; background: #ffffff; border-radius: 14px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); padding: 28px 32px; border: 1.5px solid #cbd5e1; }
  
  .main-title { text-align: center; font-size: 19px; font-weight: 800; color: #0f172a; letter-spacing: 0.5px; text-transform: uppercase; padding-bottom: 16px; border-bottom: 2px solid #e2e8f0; margin-bottom: 24px; }

  .zones-container { display: grid; grid-template-columns: 1fr 1fr; gap: 32px; margin-bottom: 24px; }

  .zone-box { background: #f8fafc; border-radius: 10px; border: 1.5px solid #94a3b8; padding: 18px 20px; }
  .zone-header { margin-bottom: 16px; padding-bottom: 10px; border-bottom: 1px solid #cbd5e1; }
  .zone-name { font-size: 14px; font-weight: 800; color: #0f172a; text-transform: uppercase; letter-spacing: 0.3px; }
  .zone-sub { font-size: 12px; font-weight: 600; color: #475569; margin-top: 2px; }

  .node-item { background: #ffffff; border: 1.5px solid #64748b; border-radius: 8px; padding: 10px 14px; text-align: center; margin-bottom: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.04); }
  .node-title { font-size: 13px; font-weight: 700; color: #0f172a; }
  .node-sub { font-size: 11.5px; color: #475569; margin-top: 3px; }

  .v-line { width: 2px; height: 16px; background: #64748b; margin: 0 auto 8px auto; }

  .tunnel-box { background: #eff6ff; border: 2px dashed #2563eb; border-radius: 10px; padding: 12px 20px; text-align: center; }
  .tunnel-text { font-size: 13px; font-weight: 800; color: #1e40af; letter-spacing: 0.2px; }
</style>
</head>
<body>
<div class="canvas">
  <div class="main-title">ARSITEKTUR HYBRID DRP</div>

  <div class="zones-container">
    <!-- ZONA PRODUKSI -->
    <div class="zone-box">
      <div class="zone-header">
        <div class="zone-name">ZONA PRODUKSI (PRIMARY SITE)</div>
        <div class="zone-sub">Ruang Server A101B Gedung A ITK</div>
      </div>

      <div class="node-item">
        <div class="node-title">[13 Server Fisik Proxmox Cluster]</div>
      </div>

      <div class="v-line"></div>

      <div class="node-item">
        <div class="node-title">[Penyimpanan NAS Harian Lokal]</div>
        <div class="node-sub">- Backup Immutability Snapshot</div>
      </div>

      <div class="v-line"></div>

      <div class="node-item">
        <div class="node-title">[Basis Data Produksi]</div>
        <div class="node-sub">- MySQL / MariaDB / MSSQL</div>
      </div>
    </div>

    <!-- ZONA PEMULIHAN -->
    <div class="zone-box">
      <div class="zone-header">
        <div class="zone-name">ZONA PEMULIHAN (RECOVERY SITE)</div>
        <div class="zone-sub">Pusat Data Nasional (PDN) / Cloud DR</div>
      </div>

      <div class="node-item">
        <div class="node-title">[Infrastructure as a Service (IaaS)]</div>
      </div>

      <div class="v-line"></div>

      <div class="node-item">
        <div class="node-title">[Cloud Object Storage Terenkripsi]</div>
        <div class="node-sub">- Retensi Mingguan/Bulanan</div>
      </div>

      <div class="v-line"></div>

      <div class="node-item">
        <div class="node-title">[Basis Data Standby Replikasi]</div>
        <div class="node-sub">- Asynchronous Log Shipping</div>
      </div>
    </div>
  </div>

  <!-- TUNNEL BAWAH -->
  <div class="tunnel-box">
    <div class="tunnel-text">+======= Enkripsi VPN IPsec / Dedicated WAN Tunnel (Kilo 13/15) =======+</div>
  </div>
</div>
</body>
</html>
"""

# 2. HTML FOR ATURAN PENCADANGAN 3-2-1 (EXACT TEXT FROM MD)
html_backup = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', -apple-system, Roboto, Helvetica, Arial, sans-serif; }
  body { background: #f8fafc; display: flex; justify-content: center; align-items: center; min-height: 100vh; padding: 24px; }
  .canvas { width: 920px; background: #ffffff; border-radius: 14px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); padding: 32px 36px; border: 1.5px solid #cbd5e1; }
  
  .main-title { text-align: center; font-size: 19px; font-weight: 800; color: #0f172a; letter-spacing: 0.5px; text-transform: uppercase; padding-bottom: 16px; border-bottom: 2px solid #e2e8f0; margin-bottom: 24px; }

  .flow-row { display: flex; align-items: center; justify-content: center; margin-bottom: 6px; }
  .box-node { background: #f8fafc; border: 1.5px solid #0f172a; border-radius: 8px; padding: 10px 18px; font-size: 13.5px; font-weight: 800; color: #0f172a; min-width: 200px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
  .arrow-sign { font-size: 15px; font-weight: 800; color: #64748b; margin: 0 16px; }
  .desc-node { font-size: 13px; font-weight: 600; color: #334155; min-width: 320px; line-height: 1.5; }

  .v-line { width: 2px; height: 16px; background: #64748b; margin: 0 auto 6px 100px; }

  /* CONTAINER BAWAH */
  .sub-container { border: 1.5px solid #64748b; border-radius: 10px; background: #f1f5f9; padding: 14px 20px; margin-top: 10px; }
  .sub-row { display: flex; align-items: center; font-size: 13px; color: #1e293b; margin-bottom: 8px; }
  .sub-row:last-child { margin-bottom: 0; }
  .sub-box { font-weight: 800; background: #ffffff; border: 1px solid #94a3b8; border-radius: 6px; padding: 4px 10px; min-width: 180px; text-align: center; }
  .sub-arrow { font-weight: 800; color: #64748b; margin: 0 12px; }
  .sub-desc { font-weight: 600; color: #334155; }
</style>
</head>
<body>
<div class="canvas">
  <div class="main-title">ATURAN PENCADANGAN 3-2-1</div>

  <!-- ROW 1 -->
  <div class="flow-row">
    <div class="box-node">[ 3 SALINAN DATA ]</div>
    <div class="arrow-sign">---&gt;</div>
    <div class="desc-node">1 Data Produksi + 2 Salinan Cadangan</div>
  </div>

  <div class="v-line"></div>

  <!-- ROW 2 -->
  <div class="flow-row">
    <div class="box-node">[ 2 MEDIA BERBEDA ]</div>
    <div class="arrow-sign">---&gt;</div>
    <div class="desc-node">
      <div>Media 1: SSD/NVMe Server Lokal Proxmox</div>
      <div>Media 2: Hard Disk Array RAID-6 Server NAS</div>
    </div>
  </div>

  <div class="v-line"></div>

  <!-- ROW 3 -->
  <div class="flow-row">
    <div class="box-node">[ 1 SALINAN OFF-SITE ]</div>
    <div class="arrow-sign">---&gt;</div>
    <div class="desc-node">Tersimpan di Luar Kampus (Cloud PDN / DRC)</div>
  </div>

  <div class="v-line"></div>

  <!-- CONTAINER BAWAH -->
  <div class="sub-container">
    <div class="sub-row">
      <div class="sub-box">[ 1 Salinan Immutable ]</div>
      <div class="sub-arrow">-&gt;</div>
      <div class="sub-desc">Terkunci WORM (Kebal Ransomware)</div>
    </div>
    <div class="sub-row">
      <div class="sub-box">[ 0 Kesalahan Pulih ]</div>
      <div class="sub-arrow">-&gt;</div>
      <div class="sub-desc">Lolos Verifikasi Uji Restore Otomatis</div>
    </div>
  </div>
</div>
</body>
</html>
"""

temp_html_1 = os.path.join(output_dir, "temp_hybrid_exact.html")
with open(temp_html_1, "w", encoding="utf-8") as f:
    f.write(html_hybrid)

temp_html_2 = os.path.join(output_dir, "temp_backup_exact.html")
with open(temp_html_2, "w", encoding="utf-8") as f:
    f.write(html_backup)

png_hybrid = os.path.join(output_dir, "arsitektur_hybrid_drp_itk.png")
png_backup = os.path.join(output_dir, "aturan_pencadangan_321_itk.png")

print("Generating exact visual PNG diagrams with Playwright Edge...")
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge")
    
    # Diagram 1
    page1 = browser.new_page(viewport={"width": 1100, "height": 650}, device_scale_factor=2)
    path_url_1 = "file:///" + temp_html_1.replace("\\", "/")
    page1.goto(path_url_1)
    page1.locator(".canvas").screenshot(path=png_hybrid)
    page1.close()
    print(f"Generated exact: {png_hybrid}")

    # Diagram 2
    page2 = browser.new_page(viewport={"width": 1050, "height": 550}, device_scale_factor=2)
    path_url_2 = "file:///" + temp_html_2.replace("\\", "/")
    page2.goto(path_url_2)
    page2.locator(".canvas").screenshot(path=png_backup)
    page2.close()
    print(f"Generated exact: {png_backup}")

    browser.close()

# Copy to artifacts directory
shutil.copyfile(png_hybrid, os.path.join(art_dir, "arsitektur_hybrid_drp_itk.png"))
shutil.copyfile(png_backup, os.path.join(art_dir, "aturan_pencadangan_321_itk.png"))

# Clean temp html files
if os.path.exists(temp_html_1): os.remove(temp_html_1)
if os.path.exists(temp_html_2): os.remove(temp_html_2)

print("Both exact diagrams generated and copied to artifact directory successfully!")
