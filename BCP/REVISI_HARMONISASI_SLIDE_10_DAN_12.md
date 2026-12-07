# PANDUAN HARMONISASI PARAMETER PEMULIHAN KRITIS
## SINKRONISASI 100% ANTARA SLIDE 10, SLIDE 12, DAN LAPORAN BAB 3.4
**Mata Kuliah: Perencanaan Keberlangsungan Bisnis (BCP - SI2514034)**  
**Lokus: UPA TIK Institut Teknologi Kalimantan (Ruang Server A101B)**  
**Penyusun: Ariel Itsbat Nurhaq (NIM: 10231018) & Kelompok 4**

---

## 1. KESIMPULAN AUDIT: MANA YANG BENAR?

> ### **KEPUTUSAN RESMI KELOMPOK:**
> **ANGKA PADA SLIDE 10 (SCREENSHOT KELOMPOK) ADALAH YANG BENAR DAN SAH!**

### Mengapa Slide 10 adalah Sumber Kebenaran Tunggal (*Single Source of Truth*)?
1. **Identik 100% dengan Naskah Laporan Bab 3.4**:  
   Pada dokumen laporan resmi `BAB_3_BAGIAN_ARIEL_ITSBAT_3.4_PARAMETER_PEMULIHAN.md` (Tabel 3.4), angka yang tercantum dan telah dinarasikan pada *Sequential Recovery Phase* adalah:
   * Gerbang ITK: $\text{MTD} = \mathbf{8\text{ Jam}}$, $\text{RTO} = 3\text{ Jam}$
   * LMS Moodle: $\text{MTD} = \mathbf{12\text{ Jam}}$, $\text{RTO} = 4\text{ Jam}$
   * SIMKUR & Webmail: $\text{MTD} = \mathbf{24\text{ Jam}}$, $\text{RTO} = 6\text{ Jam}$
   * E-Office & SIM IAT: $\text{MTD} = \mathbf{48\text{ Jam}}$, $\text{RTO} = 12\text{ Jam}$
   * Website Profil Prodi: $\text{MTD} = \mathbf{72\text{ Jam}}$, $\text{RTO} = 24\text{ Jam}$

2. **Realistis dengan Kapasitas Nyata UPA TIK ITK**:  
   UPA TIK hanya memiliki **13 staf** (6 programmer), jam kerja reguler **tanpa shift malam**, dan **belum memiliki Data Center Cadangan (*DRC Hot Site*) otomatis**.  
   Menjanjikan Gerbang ITK pulih dalam 2 jam (seperti di draf Slide 12 lama) adalah janji yang mustahil dipenuhi di lapangan dan akan ditegur oleh praktisi penguji (Pak Dian).  
   Sebaliknya, target $\text{RTO} = 3\text{ jam}$ dan batas $\text{MTD} = 8\text{ jam}$ memberi ruang realistis bagi staf untuk datang ke kampus, menyalakan genset Sarpras secara manual, dan memulihkan mesin virtual Proxmox.

---

## 2. TABEL REVISI RESMI UNTUK SLIDE 12 (CANVA)

Tabel berikut ini adalah tabel yang **wajib Anda salin ke SLIDE 12 PPT** agar tidak lagi bertabrakan dengan Slide 10:

### **Tabel Matriks Parameter Pemulihan Kritis Layanan TIK (Slide 12)**

| No | Layanan TIK Utama | Kategori CBP *(Slide 10)* | MTD *(Toleransi Maksimal)* | RTO *(Target Pemulihan)* | RPO *(Toleransi Data Hilang)* | WRT *(Verifikasi Data)* | MTTR *(Perbaikan Teknis)* | Penanggung Jawab (*PIC*) |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **Core Network & Internet** | **Mission-Critical** | **4 Jam** | **1 Jam** | **0 Jam** *(Real-time)* | **0.5 Jam** | $\le$ **0.5 Jam** | Tim Jaringan & SRE Telkom |
| **2** | **Gerbang ITK (SSO/SIAKAD)**| **Mission-Critical** | **8 Jam** | **3 Jam** | **$\le$ 2 Jam** | **1.0 Jam** | $\le$ **2.0 Jam** | Tim Programmer & Admin DB |
| **3** | **LMS Moodle ITK (Kuliah)** | **Essential** | **12 Jam** | **4 Jam** | **$\le$ 4 Jam** | **1.5 Jam** | $\le$ **2.5 Jam** | Tim Pengembang Aplikasi |
| **4** | **SIMKUR (Penilaian Dosen)** | **Essential** | **24 Jam** | **6 Jam** | **$\le$ 4 Jam** | **2.0 Jam** | $\le$ **4.0 Jam** | Tim SIM & Data Akademik |
| **5** | **Email Institusi (@itk.ac.id)** | **Essential** | **24 Jam** | **6 Jam** | **$\le$ 6 Jam** | **2.0 Jam** | $\le$ **4.0 Jam** | Tim Infrastruktur Server |
| **6** | **E-Office (Persuratan)** | **Necessary** | **48 Jam** | **12 Jam** | **$\le$ 12 Jam** | **4.0 Jam** | $\le$ **8.0 Jam** | Subbag Tata Usaha & IT |
| **7** | **SIM IAT (Uji Bahasa)** | **Necessary** | **48 Jam** | **12 Jam** | **$\le$ 12 Jam** | **3.0 Jam** | $\le$ **9.0 Jam** | Tim IT Support & Bahasa |
| **8** | **Helpdesk Layanan Tiket** | **Necessary** | **24 Jam** | **6 Jam** | **$\le$ 6 Jam** | **2.0 Jam** | $\le$ **4.0 Jam** | Staf Helpdesk UPA TIK |
| **9** | **Web Profil Prodi (`prodi`)** | **Non-Essential** | **72 Jam** | **24 Jam** | **$\le$ 24 Jam** | **4.0 Jam** | $\le$ **20.0 Jam**| IT Support & Web Admin |

---

## 3. PEMBUKTIAN MATEMATIS KONTINJENSI (AIRTIGHT PROOF)

Kedua formula matematis yang diajarkan oleh Ir. I Putu Deny Arthawan Sugih Prabowo, M.Eng. (Slide *BIA Part-01*) kini **terbukti valid 100% tanpa ada anomali**:

### [HUKUM 1]: $\text{RPO} \le \text{RTO} < \text{MTD}$
* **Core Network** : $0\text{ Jam} \le 1\text{ Jam} < 4\text{ Jam}$ $\rightarrow$ **[VALID]**
* **Gerbang ITK**  : $2\text{ Jam} \le 3\text{ Jam} < 8\text{ Jam}$ $\rightarrow$ **[VALID]**
* **LMS ITK**      : $4\text{ Jam} \le 4\text{ Jam} < 12\text{ Jam}$ $\rightarrow$ **[VALID]**
* **SIMKUR**       : $4\text{ Jam} \le 6\text{ Jam} < 24\text{ Jam}$ $\rightarrow$ **[VALID]**
* **E-Office**     : $12\text{ Jam} \le 12\text{ Jam} < 48\text{ Jam}$ $\rightarrow$ **[VALID]**
* **Web Prodi**    : $24\text{ Jam} \le 24\text{ Jam} < 72\text{ Jam}$ $\rightarrow$ **[VALID]**

*Artinya: Toleransi data hilang (RPO) tidak pernah melebihi waktu hidup sistem (RTO), dan sistem selalu pulih jauh sebelum menyentuh batas kematian proses bisnis (MTD).*

### [HUKUM 2]: $\text{Total Downtime} = \text{MTTR} + \text{WRT} \le \text{RTO}$
* **Gerbang ITK**  : $2.0\text{ Jam (Teknis)} + 1.0\text{ Jam (Cek DB)} = 3.0\text{ Jam} \le 3.0\text{ Jam (RTO)}$ $\rightarrow$ **[VALID]**
* **LMS ITK**      : $2.5\text{ Jam (Teknis)} + 1.5\text{ Jam (Sinkronisasi)} = 4.0\text{ Jam} \le 4.0\text{ Jam (RTO)}$ $\rightarrow$ **[VALID]**
* **SIMKUR**       : $4.0\text{ Jam (Teknis)} + 2.0\text{ Jam (Cek Nilai)} = 6.0\text{ Jam} \le 6.0\text{ Jam (RTO)}$ $\rightarrow$ **[VALID]**
* **Web Prodi**    : $20.0\text{ Jam (Teknis)} + 4.0\text{ Jam (Cek Web)} = 24.0\text{ Jam} \le 24.0\text{ Jam (RTO)}$ $\rightarrow$ **[VALID]**

*Artinya: Waktu yang dihabiskan teknisi untuk memperbaiki hardware/server (MTTR) ditambah waktu verifikasi data oleh tim akademik (WRT) tidak akan melanggar janji waktu pemulihan (RTO).*

---

## 4. PERBANDINGAN SEBELUM & SESUDAH (PERUBAHAN SLIDE 12)

| Layanan TIK | Nilai MTD di Slide 12 LAMA | Nilai MTD di Slide 12 BARU (Harmonis) | Dampak Penyelarasan |
| :--- | :---: | :---: | :--- |
| **Core Network** | 2 Jam | **4 Jam** | Sama persis dengan Slide 10 |
| **Gerbang ITK** | 4 Jam | **8 Jam** | Sama persis dengan Slide 10 & Laporan |
| **LMS ITK** | 4 Jam (Mission-Critical) | **12 Jam (Essential)** | Kategori & MTD sama persis dengan Slide 10 |
| **SIMKUR** | 8 Jam | **24 Jam** | Sama persis dengan Slide 10 & Laporan |
| **Email Resmi** | 8 Jam | **24 Jam** | Sama persis dengan Slide 10 & Laporan |
| **E-Office** | 24 Jam | **48 Jam** | Sama persis dengan Slide 10 & Laporan |
| **Web Prodi** | 48 Jam | **72 Jam** | Sama persis dengan Slide 10 & Laporan |

---

## 5. SKRIP JAWABAN SAAT UJIAN LISAN (GRADE A+)

Jika Dosen Penguji (**Pak Deny** atau **Pak Dian**) bertanya:
> *"Kenapa MTD Gerbang ITK kalian tetapkan 8 jam dan LMS 12 jam? Kenapa tidak dibuat 2 jam saja biar keren?"*

### Jawaban Ariel Itsbat:
> *"Izin menjawab Bapak. Penetapan MTD 8 jam untuk Gerbang ITK dan 12 jam untuk LMS adalah hasil analisis dampak bisnis yang kami selaraskan secara realistis dengan kondisi eksisting UPA TIK ITK.*  
> *Berdasarkan wawancara kami dengan Kepala UPA TIK Bapak Riska Abdullah, UPA TIK saat ini memiliki 13 personel tanpa shift operasional 24 jam dan belum memiliki Data Center Cadangan (Hot Site) otomatis di luar kampus.*  
> *Jika terjadi bencana kelistrikan PLN atau kabel FO putus pada akhir pekan, menetapkan target pemulihan 1-2 jam adalah asumsi yang tidak dapat dipertanggungjawabkan di lapangan. Nilai RTO 3 jam dan MTD 8 jam untuk Gerbang ITK memberikan jendela waktu darurat yang realistis bagi tim teknis untuk memobilisasi personel ke Gedung A, mengalihkan suplai daya genset Sarpras secara manual, dan memulihkan database dari Server NAS sebelum proses akademik kampus terhenti total."*
