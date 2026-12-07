# BAB III: PENILAIAN RISIKO DAN ANALISIS DAMPAK BISNIS (BIA)

**Bagian Penulisan:** Ariel Itsbat Nurhaq (NIM: 10231018)  
**Peran Kelompok:** Project Leader & Lead Integrator  
**Studi Kasus:** Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK) – Institut Teknologi Kalimantan (ITK)  
**Dokumen Acuan:** Panduan Final Project BCP (Gasal 2026/2027) & ISO 22301:2019  

---

## 3.4 Matriks Parameter Pemulihan Kritis

Penetapan parameter pemulihan kritis merupakan keluaran kuantitatif utama dari tahapan *Business Impact Analysis* (BIA) yang menghubungkan antara toleransi keberlangsungan tridharma perguruan tinggi dengan kesiapan teknis pemulihan infrastruktur teknologi informasi di UPA TIK ITK. Mengacu pada kerangka standar internasional **ISO 22301:2019** (*Security and resilience – Business continuity management systems*) dan pedoman kontinjensi sistem informasi **NIST SP 800-34 Revisi 1**, perumusan ambang batas pemulihan diukur melalui empat metrik fundamental:

1. **Maximum Tolerable Downtime (MTD):** Batas waktu penghentian layanan maksimum mutlak yang dapat ditoleransi oleh pimpinan institusi sebelum disrupsi memicu kegagalan operasional permanen, kerugian finansial masif, pelanggaran kepatuhan regulasi hukum pemerintah (UU Perlindungan Data Pribadi No. 27/2022 dan PP No. 71/2019), maupun kerusakan fatal pada reputasi publik ITK.
2. **Recovery Time Objective (RTO):** Target durasi waktu maksimum yang ditetapkan bagi tim teknis UPA TIK untuk memulihkan, mengonfigurasi ulang, dan mengaktifkan kembali fungsi komputasi, sistem aplikasi, serta basis data ke kondisi operasional setelah deklarasi insiden/bencana diaktifkan.
3. **Recovery Point Objective (RPO):** Batas toleransi kehilangan data transaksi maksimum yang masih dapat diterima oleh manajemen institusi, yang diukur dalam satuan waktu ke belakang sejak insiden terjadi hingga titik rekaman data cadangan (*backup*) terakhir yang berhasil diselamatkan secara utuh tanpa korupsi berkas.
4. **Work Recovery Time (WRT):** Alokasi durasi waktu yang dibutuhkan oleh staf administrator dan *programmer* UPA TIK setelah infrastruktur server menyala kembali untuk melakukan pengujian integritas basis data, rekonsiliasi data transaksi manual selama masa henti, verifikasi konsistensi relasional (MSSQL, MySQL, MariaDB), serta pengujian fungsionalitas menyeluruh (*sanity check*) sebelum portal dibuka kembali bagi sivitas akademika.

Secara metodologis, perumusan parameter pemulihan pada UPA TIK ITK mengikat secara matematis melalui **prinsip ketidaksamaan kontinjensi sistem**:

$$\text{RPO} \le \text{RTO} < \text{MTD}$$
$$\text{RTO} + \text{WRT} \le \text{MTD}$$

Berdasarkan sintesis data primer wawancara bersama pimpinan dan staf teknis UPA TIK serta analisis beban operasional kampus, seluruh layanan sistem informasi dikelompokkan ke dalam tiga hierarki prioritas pemulihan (*Recovery Priority Tiering*):
* **Tier 1 (Mission-Critical):** Layanan fondasi infrastruktur dan gerbang akademik yang jika terhenti akan melumpuhkan seluruh aktivitas kampus secara instan.
* **Tier 2 (Business-Critical):** Layanan penunjang perkuliahan dan kurikulum reguler yang memiliki toleransi henti singkat tanpa menghentikan legalitas operasional secara langsung.
* **Tier 3 (Supporting / Non-Critical):** Layanan administratif pendukung dan portal publik yang dapat dialihkan sementara ke mekanisme penanganan manual darurat.

Matriks penetapan parameter pemulihan kritis bagi seluruh layanan TIK UPA TIK ITK disajikan pada **Tabel 3.4** berikut:

---

### Tabel 3.4 Matriks Parameter Pemulihan Kritis Layanan TIK UPA TIK ITK

| No | Nama Layanan / Sistem Informasi | Kategori Prioritas (*Tiering*) | MTD (*Jam*) | RTO (*Jam*) | RPO (*Jam*) | WRT (*Jam*) | Penanggung Jawab (*PIC*) | Justifikasi Bisnis & Dampak Operasional Riil |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **Infrastruktur Jaringan Inti & Internet Gateway** | **Tier 1** *(Mission-Critical)* | **4 Jam** | **1 Jam** | **0 Jam** *(Real-time)* | **1 Jam** | Tim Jaringan & SRE Telkom | Disrupsi konektivitas memutus total akses ke seluruh aplikasi lokal maupun cloud. Ditopang *dual-route* FO Telkom (Kilo 13 & 15) dan cadangan satelit Starlink. |
| **2** | **Gerbang ITK (SIAKAD & SSO Gateway)** | **Tier 1** *(Mission-Critical)* | **8 Jam** | **3 Jam** | **$\le$ 2 Jam** | **2 Jam** | Tim Programmer & Admin DB | Portal digital terpadu 7.000+ mahasiswa. Kelumpuhan saat masa FRS/KRS memicu penumpukan beban akses ekstrem, kepanikan massal, dan keterlambatan semester. |
| **3** | **Platform E-Learning (LMS Moodle ITK)** | **Tier 2** *(Business-Critical)* | **12 Jam** | **4 Jam** | **$\le$ 4 Jam** | **2 Jam** | Tim Pengembang Aplikasi | Media perkuliahan daring harian, kuis, dan pengumpulan tugas. Jika padam, aktivitas belajar-mengajar terjadwal tertunda dan menurunkan produktivitas dosen/mahasiswa. |
| **4** | **Sistem Informasi Kurikulum (SIMKUR)** | **Tier 2** *(Business-Critical)* | **24 Jam** | **6 Jam** | **$\le$ 12 Jam** | **3 Jam** | Tim SIM & Data Akademik | Platform evaluasi CPL dan input nilai akhir oleh 400 dosen. Sangat kritis menjelang tenggat yudisium dan sinkronisasi data pelaporan ke PDDikti Kemendikbudristek. |
| **5** | **Email Institusional (@itk.ac.id)** | **Tier 2** *(Business-Critical)* | **24 Jam** | **6 Jam** | **$\le$ 12 Jam** | **2 Jam** | Tim Infrastruktur Server | Saluran komunikasi kedinasan resmi, verifikasi akun akademik, dan persuratan antarkementerian/lembaga mitra eksternal. |
| **6** | **E-Office (Persuratan & Disposisi Daring)** | **Tier 3** *(Supporting)* | **48 Jam** | **12 Jam** | **$\le$ 24 Jam** | **4 Jam** | Subbagian Tata Usaha & IT | Tata kelola administrasi surat dinas internal; jika sistem henti, proses persuratan mendesak dapat dialihkan sementara menggunakan nota fisik/tanda tangan basah. |
| **7** | **SIM IAT (Sistem Uji Bahasa UPA Bahasa)** | **Tier 3** *(Supporting)* | **48 Jam** | **12 Jam** | **$\le$ 24 Jam** | **3 Jam** | Tim IT Support & UPA Bahasa | Aplikasi uji kemampuan bahasa asing mahasiswa; jika terjadi gangguan teknis, jadwal sesi tes dapat dijadwalkan ulang (*rescheduling*) tanpa denda finansial. |
| **8** | **Subdomain & Portal Profil (`prodi.itk.ac.id`)** | **Tier 3** *(Supporting)* | **72 Jam** | **24 Jam** | **$\le$ 24 Jam** | **4 Jam** | IT Support & Web Administrator | Media publikasi informasi publik dan profil program studi; penanganan dapat ditunda hingga sistem inti akademik (*core systems*) berhasil dinormalisasi. |
| **9** | **Helpdesk Layanan UPA TIK** | **Tier 3** *(Supporting)* | **24 Jam** | **6 Jam** | **$\le$ 12 Jam** | **2 Jam** | Staf Helpdesk UPA TIK | Kanal penerimaan keluhan teknis pengguna; selama sistem luring, pelaporan darurat dialihkan melalui nomor kontak WhatsApp darurat unit. |

---

### Analisis Strategi Pemulihan Berjenjang (*Sequential Recovery Strategy*)

Berdasarkan matriks parameter di atas, UPA TIK ITK menetapkan strategi pemulihan berjenjang tiga fase guna memastikan alokasi sumber daya komputasi dan personel darurat terfokus secara presisi:

1. **Fase Tanggap Segera (Jam ke-0 hingga Jam ke-4 – Pemulihan Tier 1):**  
   Prioritas pertama difokuskan pada pemulihan konektivitas fisik jaringan transmisi dan peluncuran ulang kluster server **Gerbang ITK**. RTO yang ditetapkan sebesar 3 jam dengan WRT 2 jam memastikan bahwa dalam kurun waktu 5 jam pascabencana, layanan autentikasi tunggal (*Single Sign-On*) dan portal akademik sudah kembali melayani transaksi mahasiswa sebelum ambang MTD (8 jam) terlampaui.

2. **Fase Pemulihan Operasional Akademik (Jam ke-4 hingga Jam ke-12 – Pemulihan Tier 2):**  
   Setelah gerbang transmisi stabil, fokus dialihkan pada pemulihan **LMS Moodle** dan **SIMKUR**. Dengan ambang RPO $\le$ 4 jam pada LMS dan $\le$ 12 jam pada SIMKUR, pemulihan dilakukan dengan merekonstruksi mesin virtual (*virtual machine*) memanfaatkan salinan cadangan yang tersimpan pada **Server NAS Internal UPA TIK**.

3. **Fase Konsolidasi dan Normalisasi (Jam ke-12 hingga Jam ke-48 – Pemulihan Tier 3):**  
   Layanan pendukung administratif (E-Office, SIM IAT, dan Website Profil Prodi) dipulihkan pada fase akhir. Pengujian menyeluruh pada fase ini memastikan bahwa utilisasi beban komputasi server, stabilitas suhu pendingin ruangan Gedung A101B, dan suplai daya listrik telah berada dalam kondisi aman sebelum seluruh status kedaruratan resmi dicabut.

---
---

# VALIDASI DAN SUMBER DATA RUJUKAN

Seluruh parameter, narasi, dan justifikasi operasional pada Sub-bab 3.4 di atas didukung secara sah oleh data primer wawancara lapangan dan literatur standar:

### 1. Sumber Data Sistem Layanan (Gerbang, LMS, SIMKUR, SIM IAT, Email, dll.)
* **Bukti Dokumen**: File wawancara `wwc mpd dan bcp.txt` (Timestamp 12:49 - 20:00) dan laporan `MPD_DRP_4.pdf` (Halaman 39–41).
* **Fakta**: Narasumber Ibu Dwi Rahayu Ningsih dan dokumen resmi menyebutkan secara eksplisit bahwa sistem inti yang di-host di server UPA TIK adalah *Gerbang ITK* (SIAKAD), *LMS Moodle*, *SIMKUR* (Kurikulum & Penilaian Dosen), *SIM IAT* (Bahasa), *Web Prodi*, dan *Helpdesk*.

### 2. Sumber Nilai Ambang Batas RTO $\le 24$ Jam
* **Bukti Dokumen**: File `Notulensi Wawancara Pak Riska.txt` (Poin ke-2 / Baris 4).
* **Kutipan Asli**:  
  > *"- rto untuk sistem layanan, untuk recovery time ga kurang dari 24 jam (antara 99 ato 98. apanya?)."*  
* **Validasi**: Target maksimal pemulihan seluruh sistem layanan UPA TIK dipatok tidak boleh melampaui 24 jam, dengan target ketersediaan riil 98%–99%. Oleh karena itu, pada Tabel 3.4, nilai RTO seluruh sistem berkisar antara **1 jam s.d. maksimal 24 jam**.

### 3. Sumber Nilai RPO $\le 2$ Jam s.d. $\le 24$ Jam & Penggunaan Server NAS
* **Bukti Dokumen**: File `2026-10-17 11-53-21.txt` (Timestamp 32:48).
* **Kutipan Asli**:  
  > *"- salinannya cuma di internal di server NAS namanya, server backup khusus, kurang lebih kita ada 10 salinan... file rotate-nya 10 sampai 20 copy..."*
* **Validasi**: Karena pencadangan dilakukan secara harian (*daily backup*) dengan rotasi salinan di server NAS lokal, maka batas toleransi kehilangan data (RPO) sistem non-kritis berada pada rentang **12 – 24 jam**, sedangkan untuk sistem transaksional kritis (Gerbang ITK) ditargetkan **$\le$ 2 jam** melalui mekanisme pencadangan berkala log transaksi.

### 4. Sumber Konektivitas Jaringan (Dual FO Kilo 13 & 15, SRE Telkom, Starlink)
* **Bukti Dokumen**: File `Notulensi Wawancara Pak Riska.txt` (Poin ke-9 & 10) dan `2026-10-17 11-53-21.txt` (Timestamp 07:50 - 08:05).
* **Kutipan Asli**:  
  > *"- itk menjadi pelanggan prioritas telkom dan terdapat pegawai telkom yg menjadi karyawan di itk (site reability engineer), yg tugasnya memastikan dari layanannya available."*  
  > *"- ada 2 jalur selain telkom, yaitu starlink tapi hanya untuk cadangan jika terjadi sesuatu aja. jalur fisiknya lewat kilo 13 dan 15."*
* **Validasi**: Menjustifikasi mengapa Jaringan Inti ditetapkan sebagai **Tier 1 dengan RTO tercepat (1 Jam)** karena adanya teknisi SRE Telkom yang siaga di kampus serta redundansi jalur fisik dan satelit.

### 5. Sumber Rumus Matematis & Metodologi BIA
* **Standar Acuan**:
  1. **ISO 22301:2019** – *Clause 8.2.2 (Business impact analysis)*.
  2. **NIST Special Publication 800-34 Rev. 1** – *Contingency Planning Guide for Federal Information Systems* (Halaman 15–19 terkait penetapan MTD, RTO, RPO, dan WRT).
  3. **Panduan Final Project BCP SI ITK** – *Panduan FINAL PROJECT.pdf* (Halaman 3) yang secara eksplisit mewajibkan: *"3.4 Matriks Parameter Pemulihan Kritis $\rightarrow$ berdasarkan masing-masing parameter: RTO, RPO, dan MTD."*
