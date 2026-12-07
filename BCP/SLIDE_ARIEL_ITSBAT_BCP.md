# SLIDE PRESENTASI ETS — BAGIAN KHUSUS ARIEL ITSBAT NURHAQ (NIM: 10231018)
## MATA KULIAH PERENCANAAN KEBERLANGSUNGAN BISNIS (BCP - SI2514034)
**Program Studi Sistem Informasi — Institut Teknologi Kalimantan**

---

## 1. TRANSPARANSI DATA: APAKAH TABEL PARAMETER INI SESUAI DATA ATAU HANYA ASUMSI?

Pertanyaan ini sangat tepat dan kritis secara akademis. Jawaban jujur dan ilmiahnya:
**Tabel parameter ini adalah hasil "SINTESIS ANALITIS AKADEMIS" yang diturunkan dari batasan empiris hasil wawancara, BUKAN angka karangan bebas dan BUKAN PULA tabel yang sudah jadi dari UPA TIK.**

### Mengapa Harus Dirumuskan oleh Mahasiswa?
1. **Fakta Wawancara Langsung**:  
   Kepala UPA TIK (**Bapak Riska Abdullah**) dalam transkrip wawancara 30 September 2026 secara eksplisit menyatakan:
   > *"Dokumen MRTI atau MLTI baru mau dibuat dan masih di progres... SOP juga masih dalam proses pembuatan... RTO untuk sistem layanan penanganan berkisar 6-12 jam dan recovery time tidak kurang dari 24 jam... Standar tertentu belum ada, kemungkinan tahun depan baru menerapkan standar ISO yang sesuai."*
   *(Artinya: UPA TIK saat ini **memang belum memiliki dokumen resmi yang mencantumkan tabel RTO/RPO/MTD per aplikasi**).*

2. **Tuntutan Mata Kuliah (Slide Dosen Pak Deny - BIA Part-01 Hal. 3)**:
   > *"Risiko tanpa BIA -> penentuan Disaster Recovery berbasis 'asumsi teknis (IT guessing)' yang memicu pemborosan anggaran atau kegagalan pemulihan... Fungsi Utama BIA adalah mengidentifikasi dan memeringkatkan Critical Business Process (CBP)."*  
   Jika UPA TIK sudah memiliki tabel parameter ini, maka proyek BCP ini tidak memiliki urgensi. **Tugas mahasiswa sistem informasi adalah menganalisis fakta operasional lapangan, lalu menetapkan parameter pemulihan target yang rasional, terukur, dan teruji secara matematis.**

### Jejak Asal-Usul Setiap Parameter pada Tabel:
* **Daftar 9 Layanan TIK**: Diambil 100% dari wawancara Ibu Dwi Rahayu dan Pak Riska (Core Network, SSO Gerbang ITK, LMS, SIMKUR, Webmail @itk.ac.id, E-Office, SIM IAT, Web Prodi, dan Helpdesk).
* **Batas Atas Toleransi 24 Jam**: Diambil dari pernyataan Pak Riska bahwa penanganan insiden paling lama berkisar 6–12 jam hingga batas toleransi maksimal 24 jam.
* **Penetapan Tier 1 (Mission-Critical: RTO <= 2 Jam, MTD <= 4 Jam)**: Diturunkan dari fakta beban 7.000 mahasiswa aktif. Jika portal Gerbang ITK dan LMS mati > 4 jam saat masa FRS atau ujian tengah semester, terjadi kegagalan operasional total (*academic paralysis*).
* **Penetapan Tier 3 (Non-Essential: RTO 24 Jam, MTD 48 Jam)**: Diturunkan dari fakta riil wawancara bahwa insiden peretasan judi online pada Web Prodi membutuhkan waktu pemulihan 1 hari atau lebih tanpa menghentikan perkuliahan.
* **Formulasi Nilai MTTR, WRT, RTO, MTD**: Disusun agar memenuhi kaidah matematis silabus BCP:
  $$\text{RPO} \le \text{RTO} < \text{MTD} \quad \text{dan} \quad \text{Downtime Total} = \text{MTTR} + \text{WRT} \le \text{RTO}$$

---

## 2. KONTEN SLIDE PPT SIAP PAKAI (BAGIAN ARIEL ITSBAT)

---

### [SLIDE 01] — COVER PROYEK & IDENTITAS TIM
* **Alokasi Waktu**: 30 Detik
* **Peran**: Pembuka Presentasi Kelompok

#### [Teks Slide]
```text
PERENCANAAN KEBERLANGSUNGAN BISNIS DAN INTEGRASI IT DISASTER RECOVERY PLAN 
PADA PUSAT DATA UPA TIK INSTITUT TEKNOLOGI KALIMANTAN 
BERBASIS ISO 22301:2019

Laporan Progres Evaluasi Tengah Semester (ETS) — Sub-CPMK 1 & Sub-CPMK 2

Disusun Oleh Kelompok 2:
1. Dzakwan Fatih Fadhilah    (10231034)
2. Ariel Itsbat Nurhaq       (10231018)  [Project Leader / Speaker]
3. Muhammad Ariel Rayhan     (10231058)
4. Raditya Yudianto          (10231076)
5. Risky Nur Fatimah Bahar   (10231084)

Dosen Fasilitator:
1. Ir. I Putu Deny Arthawan Sugih Prabowo, S.Kom., M.Eng.
2. Dian Ari Setia, ST., MBA.

PROGRAM STUDI SISTEM INFORMASI — INSTITUT TEKNOLOGI KALIMANTAN
BALIKPAPAN — 2026
```

#### [Speaker Script / Narasi Ariel]
> *"Selamat pagi Bapak Dosen Fasilitator, Pak Deny dan Pak Dian, serta rekan-rekan sekalian. Pada presentasi Evaluasi Tengah Semester ini, kelompok kami memaparkan progres perancangan Business Continuity Plan pada UPA TIK Institut Teknologi Kalimantan berbasis ISO 22301:2019. Laporan ini mencakup inisiasi tata kelola, penilaian risiko riil lapangan, hingga penguncian parameter pemulihan kritis teknologi informasi kampus."*

---

### [SLIDE 10] — MATRIKS PARAMETER PEMULIHAN KRITIS (SUB-BAB 3.4)
* **Alokasi Waktu**: 90 Detik (1.5 Menit)
* **Peran**: Slide Inti Teknis Kelompok (Bobot Penilaian Tertinggi)

#### [Teks Slide]
```text
MATRIKS PARAMETER PEMULIHAN KRITIS LAYANAN TIK (SUB-BAB 3.4)
Landasan Klausul 8.2.2 ISO 22301:2019 & Sintesis Empiris Wawancara UPA TIK

1. Matriks Parameter Pemulihan 9 Layanan TIK Utama:
+------------------------+------------------+---------+---------+---------+---------+-------------+
| Layanan TIK            | Kategori CBP     |   MTD   |   RTO   |   RPO   |   WRT   | MTTR Target |
+------------------------+------------------+---------+---------+---------+---------+-------------+
| Core Network Intranet  | Mission-Critical |  4 Jam  |  1 Jam  |  0 Jam  | 0.5 Jam |  <= 0.5 Jam |
| SSO Gerbang ITK        | Mission-Critical |  8 Jam  |  3 Jam  |  2 Jam  | 1.0 Jam |  <= 2.0 Jam |
| LMS ITK (Kuliah/Ujian) | Essential        | 12 Jam  |  4 Jam  |  4 Jam  | 1.5 Jam |  <= 2.5 Jam |
| SIMKUR (Penilaian)     | Essential        | 24 Jam  |  6 Jam  |  4 Jam  | 2.0 Jam |  <= 4.0 Jam |
| Webmail Resmi ITK      | Essential        | 24 Jam  |  6 Jam  |  6 Jam  | 2.0 Jam |  <= 4.0 Jam |
| E-Office Persuratan    | Necessary        | 48 Jam  | 12 Jam  | 12 Jam  | 4.0 Jam |  <= 8.0 Jam |
| SIM IAT (Uji Bahasa)   | Necessary        | 48 Jam  | 12 Jam  | 12 Jam  | 3.0 Jam |  <= 9.0 Jam |
| Helpdesk Tiket         | Necessary        | 24 Jam  |  6 Jam  |  6 Jam  | 2.0 Jam |  <= 4.0 Jam |
| Web Profil Prodi       | Non-Essential    | 72 Jam  | 24 Jam  | 24 Jam  | 4.0 Jam | <= 20.0 Jam |
+------------------------+------------------+---------+---------+---------+---------+-------------+

2. Pembuktian Validasi Matematis Kontinjensi:
* RPO <= RTO < MTD
  Contoh Gerbang ITK: 2 Jam <= 3 Jam < 8 Jam  -> [TERVALIDASI]
* Total Downtime = MTTR + WRT <= RTO
  Contoh Gerbang ITK: 2.0 Jam (Teknis) + 1.0 Jam (Verifikasi Data) = 3.0 Jam <= 3.0 Jam -> [TERVALIDASI]

3. Justifikasi Batasan Lapangan (Wawancara Kepala UPA TIK Pak Riska):
* Menyelaraskan kapasitas tim teknis (13 personel, tanpa shift 24 jam) dan ketiadaan DRC Hot-Site 
  dengan realitas penanganan insiden lapangan (rata-rata 6-12 jam hingga batas toleransi 24 jam).
```

#### [Speaker Script / Narasi Ariel]
> *"Memasuki Sub-bab 3.4, ini adalah bagian inti yang mengunci parameter pemulihan teknis BCP. Kami merumuskan nilai MTD, RTO, RPO, WRT, dan MTTR untuk 9 layanan utama yang terbagi ke dalam kategori CBP selaras dengan Slide 10.*  
> *Layanan seperti Core Network dan Gerbang ITK kami tetapkan dalam Mission-Critical dengan MTD 4 hingga 8 jam serta RTO 1 hingga 3 jam. Secara matematis, seluruh parameter ini telah kami buktikan valid melalui relasi kontinjensi: RPO selalu lebih kecil atau sama dengan RTO dan berada di bawah ambang batas kematian proses bisnis (MTD).*  
> *Selain itu, waktu perbaikan teknis atau MTTR ditambah waktu verifikasi data pasca-pulih (WRT) terbukti tidak melampaui komitmen RTO. Nilai-nilai ini realistis dan selaras dengan pernyataan Kepala UPA TIK Pak Riska, di mana jendela toleransi penanganan insiden internal berkisar antara 6 hingga 12 jam dan maksimal 24 jam."*

---

### [SLIDE 11] — KESIMPULAN & ROADMAP MENUJU BAB IV-V
* **Alokasi Waktu**: 30 Detik
* **Peran**: Penutup Presentasi & Transisi ke Ujian Lisan

#### [Teks Slide]
```text
KESIMPULAN PROGRES ETS & ROADMAP MENUJU BAB IV-V

1. Capaian Progres ETS (Minggu 1–7):
* Fondasi Tata Kelola BCP (Bab I & II):
  Profil operasional UPA TIK teridentifikasi (13 server, ~7.400 pengguna), pembentukan 
  hirarki komando darurat (CMT & Incident Commander), serta protokol verifikasi call-back.
* Analisis Dampak & Risiko Terukur (Bab III):
  Identifikasi risiko riil (padam PLN, FO putus Labter, judol), klasifikasi 4 kategori CBP, 
  dan penguncian parameter pemulihan (MTD, RTO, RPO, WRT) yang valid secara matematis.

2. Rencana Tindak Lanjut Menuju Final Submission UAS (Minggu 8–16):
* Bab IV: Strategi Keberlangsungan Bisnis & Integrasi IT DRP Data Center A101B
  - Penyelarasan RTO/RPO dengan arsitektur komputasi server.
  - Skenario Cloud DR / Off-site backup terintegrasi Pusat Data Nasional (PDN).
  - Kebijakan data backup berjenjang dengan prinsip 3-2-1-1-0.
* Bab V: Komunikasi Krisis, Skenario Testing (Tabletop Exercise), Audit, & Maintenance.
```

#### [Speaker Script / Narasi Ariel]
> *"Sebagai kesimpulan, progres BCP UPA TIK telah menuntaskan seluruh capaian Sub-CPMK 1 dan 2 secara komprehensif. Parameter pemulihan pada Bab III ini menjadi acuan mutlak bagi kami untuk menyusun integrasi teknis IT Disaster Recovery Plan dan arsitektur data center A101B pada Bab IV, serta perancangan skenario simulasi tabletop pada Bab V. Demikian pemaparan dari kelompok kami, kami membuka ruang untuk sesi diskusi dan ujian lisan. Terima kasih."*

---

## 3. PANDUAN MENGHADAPI PERTANYAAN KRITIS DOSEN PENGUJI (PAK DENY & PAK DIAN)

Jika Pak Deny atau praktisi Pak Dian menanyakan secara tajam:
> *"Dari mana kalian dapat angka RTO 2 jam untuk Gerbang ITK dan MTD 4 jam? Apakah pihak UPA TIK yang menentukan angka ini, atau kalian yang mengarang?"*

### Kunci Jawaban Ariel Itsbat (Jawaban Grade A+):
> *"Izin menjawab Bapak. Dari hasil wawancara mendalam kami dengan Kepala UPA TIK, Bapak Riska Abdullah, dokumen MRTI dan penentuan RTO/RPO formal saat ini belum dibakukan dan baru direncanakan mengadopsi ISO tahun depan. Pak Riska mengonfirmasi bahwa secara praktik di lapangan, tim teknis menangani insiden dalam rentang 6 hingga 12 jam, dengan toleransi maksimal tidak melebihi 24 jam.*  
> *Oleh karena itu, sesuai metodologi BIA pada standar ISO 22301 dan materi kuliah BCP, angka pada tabel ini adalah **target parameter yang kami rumuskan secara analitis** dengan mempertimbangkan beban 7.000 mahasiswa saat periode kritis (seperti KRS dan ujian). Jika Gerbang ITK dibiarkan mati mengikuti toleransi batas atas 24 jam, maka dampak kerugian reputasi kampus dan kegagalan tridharma sudah masuk ke kategori fatal. Angka ini juga telah kami uji secara matematis agar memenuhi kriteria $\text{RPO} \le \text{RTO} < \text{MTD}$ serta $\text{MTTR} + \text{WRT} \le \text{RTO}$."*
