# PANDUAN DAN PEMBAGIAN OUTLINE PPT PRESENTASI ETS
## MATA KULIAH PERENCANAAN KEBERLANGSUNGAN BISNIS (BCP - SI2514034)
**Program Studi Sistem Informasi — Institut Teknologi Kalimantan (ITK)**  
**Semester Gasal 2026/2027**

---

### INFORMASI PROYEK & TIM PENYUSUN

* **Judul Dokumen Resmi**:  
  > **"PERENCANAAN KEBERLANGSUNGAN BISNIS DAN INTEGRASI IT DISASTER RECOVERY PLAN PADA PUSAT DATA UPA TIK INSTITUT TEKNOLOGI KALIMANTAN BERBASIS ISO 22301:2019"**

* **Lokus Studi Kasus**: Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK) ITK, Ruang Server Gedung A101B.
* **Fasilitator / Dosen Pengampu**:
  1. Ir. I Putu Deny Arthawan Sugih Prabowo, S.Kom., M.Eng.
  2. Dian Ari Setia, ST., MBA. (Praktisi)
* **Susunan Tim Proyek (5 Anggota)**:
  1. **Dzakwan Fatih Fadhilah** (NIM: 10231034) — *Penanggung Jawab Bab I*
  2. **Muhammad Ariel Rayhan** (NIM: 10231058) — *Penanggung Jawab Bab II*
  3. **Risky Nur Fatimah Bahar** (NIM: 10231084) — *Penanggung Jawab Bab III (Sub-bab 3.1 & 3.2)*
  4. **Raditya Yudianto** (NIM: 10231076) — *Penanggung Jawab Bab III (Sub-bab 3.3)*
  5. **Ariel Itsbat Nurhaq** (NIM: 10231018) — *Project Leader, Penanggung Jawab Bab III (Sub-bab 3.4 & Integrasi)*

* **Sumber Validasi Data Empiris**:
  1. Wawancara Kepala UPA TIK ITK: **Bapak Riska Abdullah** (30 September 2026).
  2. Wawancara Penata Kelola STI, Administrasi Keuangan & Pengadaan: **Ibu Dwi Rahayu Ningsih** (25 September 2026).
  3. Transkrip Audio OpenAI Whisper Verbatim: Berkas `2026-10-17 11-53-21.txt` dan `WAWANCARA BU DWI.txt`.

---

### ATURAN UTAMA PRESENTASI ETS (PANDUAN RESMI DOSEN)

1. **Batas Durasi Presentasi**: **MAKSIMAL 10 MENIT**. Rata-rata 1 slide berdurasi 50–60 detik. Total slide dibatasi **11 Slide**.
2. **Sistem 1 Speaker**: Kelompok wajib menunjuk 1 orang presenter utama. Speaker otomatis bebas dari pertanyaan acak wajib (namun mendapat nilai tambah jika membantu menjawab).
3. **Ujian Lisan / Tanya Jawab Kritis (35–50 Menit)**: Keempat anggota non-speaker akan diuji pemahamannya secara acak oleh Pak Deny dan Pak Dian. Respon yang lambat (*delay*) akan dikenakan penalti pengurangan nilai individu.

---

### TABEL PEMETAAN PEMBAGIAN SLIDE KELOMPOK

| No. Slide | Judul Slide / Topik Bahasan | Durasi | Sub-Bab Laporan | Penanggung Jawab Materi |
| :---: | :--- | :---: | :---: | :--- |
| **01** | Cover Judul & Identitas Tim Proyek | 30 detik | Cover | Bersama (Lead: Ariel Itsbat) |
| **02** | Profil Organisasi & Konteks Layanan UPA TIK | 60 detik | Bab 1.1 | **Dzakwan Fatih Fadhilah** |
| **03** | Ruang Lingkup Layanan Kritis & Timeline BCP | 60 detik | Bab 1.1 & 1.5 | **Dzakwan Fatih Fadhilah** |
| **04** | Tujuan, Sasaran Strategis, & Anggaran BCP | 60 detik | Bab 1.2, 1.3, 1.4 | **Dzakwan Fatih Fadhilah** |
| **05** | Struktur Organisasi Tim Penanggulangan Krisis | 60 detik | Bab 2.1 | **Muhammad Ariel Rayhan** |
| **06** | Matriks Peran RACI & Emergency Call Tree | 60 detik | Bab 2.2 | **Muhammad Ariel Rayhan** |
| **07** | Penilaian Risiko: Mini Risk Register UPA TIK | 60 detik | Bab 3.1 | **Risky Nur Fatimah Bahar** |
| **08** | Identifikasi Vital Business Functions (4 Level CBP) | 60 detik | Bab 3.2 | **Risky Nur Fatimah Bahar** |
| **09** | Analisis Dampak Bisnis (BIA) Kualitatif & Kuantitatif | 60 detik | Bab 3.3 | **Raditya Yudianto** |
| **10** | Matriks Parameter Pemulihan Kritis (MTD, RTO, RPO, WRT) | 90 detik | Bab 3.4 | **Ariel Itsbat Nurhaq** |
| **11** | Kesimpulan Progres ETS & Roadmap Menuju Bab IV-V | 30 detik | Penutup | **Ariel Itsbat Nurhaq** |

---

### RINCIAN DETAIL ISI KONTEN PER SLIDE

```
================================================================================
SLIDE 01: COVER LAPORAN & IDENTITAS TIM PROYEK
================================================================================
Penanggung Jawab : Bersama (Lead: Ariel Itsbat Nurhaq)
Alokasi Waktu    : 30 Detik
Sumber Laporan   : Halaman Judul & Lembar Pengesahan

[Konten Visual & Poin Teks Slide]
- Judul Lengkap: Perencanaan Keberlangsungan Bisnis dan Integrasi IT Disaster 
  Recovery Plan pada Pusat Data UPA TIK Institut Teknologi Kalimantan Berbasis ISO 22301:2019.
- Logo ITK & Identitas Lengkap 5 Anggota (Nama & NIM).
- Dosen Fasilitator: Ir. I Putu Deny Arthawan Sugih Prabowo, M.Eng. & Dian Ari Setia, ST., MBA.
- Status Dokumen: Laporan Progres Evaluasi Tengah Semester (ETS) - Sub-CPMK 1 & Sub-CPMK 2.

[Poin Penyampaian Speaker (Script Ringkas)]
"Selamat pagi Bapak Dosen Fasilitator dan rekan-rekan. Hari ini Kelompok kami 
mempresentasikan progres penyusunan dokumen BCP untuk UPA TIK ITK berbasis standar 
internasional ISO 22301:2019, mencakup inisiasi tata kelola hingga penilaian dampak 
bisnis dan parameter pemulihan kritis."
```

```
================================================================================
SLIDE 02: PROFIL ORGANISASI & KONTEKS OPERASIONAL UPA TIK
================================================================================
Penanggung Jawab : Dzakwan Fatih Fadhilah (NIM: 10231034)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB I - Sub-bab 1.1

[Konten Visual & Poin Teks Slide]
- Profil Entitas: UPA TIK ITK dipimpin oleh Kepala Unit (Bapak Riska Abdullah), 
  bertanggung jawab penuh atas ketersediaan seluruh ekosistem digital kampus.
- Skala Basis Pengguna Riil:
  * Mahasiswa Aktif: ~7.000 orang (pengguna utama Gerbang ITK & LMS).
  * Tenaga Pendidik & Kependidikan: ~400 orang (pengguna SIMKUR, Webmail, E-Office).
- Keterbatasan SDM Teknis Internal:
  * Total Personel: 13 orang (termasuk Kepala UPA TIK).
  * Tim Programmer/Pengembang: 6 orang.
  * 4 Bidang Layanan: Jaringan & Infrastruktur, Sistem/Programmer, Helpdesk (30 tiket/hari), 
    serta IT Support & Administrasi Keuangan (Ibu Dwi Rahayu).
- Fakta Infrastruktur Ruang Server Gedung A101B (50 m²):
  * Mengoperasikan 13 unit enterprise computing server fisik dan 1 storage backup NAS.
  * Single power feed PLN Balikpapan Utara, ditopang baterai UPS (8-24 jam) dan Genset Sarpras.
  * Dual-path FO Telkom (rute Kilo 13 & 15) dengan teknisi Telkom SRE on-site, plus backup Starlink.

[Poin Kunci Penguasaan Ujian Lisan Dzakwan]
"Mengapa BCP mutlak diperlukan bagi UPA TIK ITK?"
Jawaban: Karena rasio ketergantungan layanan sangat ekstrem (7.400 pengguna dilayani 
hanya oleh 13 personel TIK). Jika terjadi bencana tanpa panduan BCP baku, proses pemulihan 
akan bergantung pada memori individu teknisi dan berisiko lumpuh berkepanjangan.
```

```
================================================================================
SLIDE 03: RUANG LINGKUP LAYANAN KRITIS & TIMELINE BCP
================================================================================
Penanggung Jawab : Dzakwan Fatih Fadhilah (NIM: 10231034)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB I - Sub-bab 1.1 & 1.5

[Konten Visual & Poin Teks Slide]
- Batasan Ruang Lingkup BCP (Scope Boundaries):
  * Melindungi kontinuitas proses bisnis tridharma: Perkuliahan daring, evaluasi nilai semester, 
    registrasi FRS/KRS, persuratan ijazah/kedinasan, serta transaksi operasional kampus.
  * Ruang lingkup teknis: 13 unit server fisik, jaringan intranet kampus, dan database terpusat.
- Gantt Chart Timeline Pelaksanaan BCP:
  * Minggu 1–3  : Inisiasi Proyek, Wawancara Mitra (Pak Riska & Bu Dwi), dan Profil Organisasi.
  * Minggu 4–7  : Risk Assessment (Mini Risk Register) & BIA (Kuantitatif/Kualitatif) -> [ETS].
  * Minggu 8–12 : Perumusan Strategi Proaktif/Reaktif & Integrasi IT DRP Data Center A101B.
  * Minggu 13–16: Pengujian Rencana (Tabletop & Walkthrough), Audit Kepatuhan, dan Final Submission.

[Poin Penyampaian Speaker (Script Ringkas)]
"Ruang lingkup BCP difokuskan pada layanan yang dampaknya fatal terhadap tridharma 
jika terhenti. Progres saat ini telah menyelesaikan 100% target tahapan ETS pada Minggu ke-7."
```

```
================================================================================
SLIDE 04: TUJUAN, SASARAN STRATEGIS, & ALOKASI ANGGARAN BCP
================================================================================
Penanggung Jawab : Dzakwan Fatih Fadhilah (NIM: 10231034)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB I - Sub-bab 1.2, 1.3, & 1.4

[Konten Visual & Poin Teks Slide]
- Tujuan Formal Penyusunan BCP:
  * Menjamin keberlangsungan tridharma perguruan tinggi saat terjadi kedaruratan atau bencana.
  * Meminimalkan kerugian finansial langsung dan menjaga reputasi institusi ITK di tingkat nasional.
  * Memenuhi standar kepatuhan SPBE (Sistem Pemerintahan Berbasis Elektronik) & ISO 22301:2019.
- Sasaran Strategis Terukur (Measurable Targets):
  * MTD layanan Mission-Critical tidak melampaui toleransi 4 jam.
  * Zero permanent data loss untuk data transaksi akademik dan keuangan (RPO <= 1 jam).
  * Waktu tanggap insiden darurat di bawah 60 menit saat hari kerja.
- Alokasi Anggaran BCP (Proporsi CapEx vs OpEx):
  * CapEx (Investasi Awal): Pengadaan modul UPS redundan N+1 dan inisiasi storage off-site (PDN).
  * OpEx (Operasional Berjalan): Pemeliharaan preventif genset, simulasi tabletop tahunan, 
    dan pelatihan sertifikasi kesadaran bencana bagi staf UPA TIK.

[Poin Kunci Penguasaan Ujian Lisan Dzakwan]
"Bagaimana menjustifikasi biaya BCP bagi perguruan tinggi negeri satker/BLU?"
Jawaban: BCP bukan pos pengeluaran pasif, melainkan asuransi operasional untuk menghindari 
potensi kerugian reputasi, sanksi PDDikti, dan pemborosan biaya pemulihan darurat ad-hoc.
```

```
================================================================================
SLIDE 05: STRUKTUR ORGANISASI TIM PENANGGULANGAN KRISIS BCP
================================================================================
Penanggung Jawab : Muhammad Ariel Rayhan (NIM: 10231058)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB II - Sub-bab 2.1

[Konten Visual & Poin Teks Slide]
- Bagan Struktur Komando Darurat (Terpisah Tegas dari Hirarki Harian):
  1. Crisis Management Team (CMT):
     - Leader: Rektorat / Kepala UPA TIK (Bapak Riska Abdullah).
     - Wewenang: Otoritas tertinggi deklarasi aktivasi bencana BCP dan perizinan alokasi dana krisis.
  2. Incident Commander (IC):
     - Koordinator Lapangan: Penanggung Jawab Infrastruktur TIK.
     - Tugas: Mengoordinasikan penanganan teknis dan logistik di lokasi ruang server A101B.
  3. IT Disaster Recovery (IT DR) Team:
     - Tim Server & Storage (13 Server + NAS), Tim Jaringan (Telkom SRE & FO), Tim Database/Aplikasi.
  4. Business Recovery Team:
     - Tim Operasional Akademik (Akademik & Tendik untuk prosedur administrasi manual).
  5. Crisis Communication Officer:
     - Humas ITK & Supervisor Helpdesk (satu pintu informasi resmi ke mahasiswa & dosen).

[Poin Kunci Penguasaan Ujian Lisan M. Ariel Rayhan]
"Siapa yang berwenang menyatakan kondisi bencana (Disaster Declaration)?"
Jawaban: Wewenang tunggal berada di tangan Kepala UPA TIK bersama Tim CMT Rektorat berdasarkan 
laporan eskalasi dari Incident Commander di lapangan.
```

```
================================================================================
SLIDE 06: MATRIKS PERAN RACI & EMERGENCY CALL TREE
================================================================================
Penanggung Jawab : Muhammad Ariel Rayhan (NIM: 10231058)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB II - Sub-bab 2.2

[Konten Visual & Poin Teks Slide]
- Cuplikan Matriks RACI (Responsible, Accountable, Consulted, Informed):
  * Triage & Isolasi Insiden : Tim Infrastruktur (R), IC (A), Helpdesk (C), Sivitas (I).
  * Deklarasi Krisis/Bencana : Incident Commander (R), CMT/Kepala UPA (A), Humas (C), Sivitas (I).
  * Eksekusi Failover/Restore : IT DR Team & Programmer (R), IC (A), Vendor Telkom (C).
  * Pengumuman Status Pulih  : Crisis Communication (R), CMT (A), Sivitas Kampus (I).
- Skema Diagram Emergency Call Tree:
  * Tingkat 1: Deteksi insiden oleh Sistem Monitoring NOC / Tiket Helpdesk darurat.
  * Tingkat 2: Verifikasi insiden dalam 15 menit ke Incident Commander.
  * Tingkat 3: Rapat kilat CMT dalam 30 menit untuk evaluasi ambang batas MTD.
- Protokol Call-Back Verification (Materi Dosen Pertemuan 2):
  * Setiap instruksi darurat berdampak kritis (seperti shutdown server atau cut-off data) 
    wajib diverifikasi ulang melalui panggilan telepon kedua ke nomor resmi pejabat bersangkutan.

[Poin Kunci Penguasaan Ujian Lisan M. Ariel Rayhan]
"Mengapa butuh prosedur Call-back Verification?"
Jawaban: Untuk mencegah sabotase, miskomunikasi, atau pesan panik palsu di tengah situasi krisis.
```

```
================================================================================
SLIDE 07: PENILAIAN RISIKO: MINI RISK REGISTER UPA TIK
================================================================================
Penanggung Jawab : Risky Nur Fatimah Bahar (NIM: 10231084)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB III - Sub-bab 3.1 (Sesuai Template Dosen)

[Konten Visual & Poin Teks Slide]
- Tabel Mini Risk Register (Data Riil Lapangan UPA TIK):
  | Ancaman (Disaster) | Kategori Bencana | Insiden Terkait | P x I | Skor | Strategi Mitigasi / Respon |
  | :--- | :--- | :--- | :---: | :---: | :--- |
  | Padam Total Listrik PLN | Technological | Server & Jaringan Mati | 4 x 5 | 20 | Contingency: UPS baterai + Genset Sarpras |
  | Putus Jalur Kabel FO | Human-Caused | Akses Kampus Terputus | 3 x 4 | 12 | Mitigation: SLA Kontraktor & Dual FO Kilo 13/15 |
  | Overheat Ruang Server | Environmental | Server Auto-Shutdown | 3 x 4 | 12 | Mitigation: Redundansi 2 AC Split & Sensor Suhu |
  | Peretasan Web / Judi Online| Human-Caused | Deface Web Prodi | 3 x 3 | 9 | Mitigation: Hardening Direktori, Patching, WAF |
  | Server Hardware Crash | Technological | Database Corrupt | 2 x 4 | 8 | Contingency: Daily NAS Backup & Replikasi DB |

[Poin Kunci Penguasaan Ujian Lisan Risky (Kiky)]
"Mengapa insiden putus FO dikategorikan Human-Caused Hazard?"
Jawaban: Berdasarkan notulensi wawancara Pak Riska, insiden nyata di area Gedung Lab Terpadu 
disebabkan oleh kelalaian operator ekskavator proyek pihak ketiga yang memutus kabel FO bawah tanah.
```

```
================================================================================
SLIDE 08: IDENTIFIKASI VITAL BUSINESS FUNCTIONS (4 LEVEL CBP)
================================================================================
Penanggung Jawab : Risky Nur Fatimah Bahar (NIM: 10231084)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB III - Sub-bab 3.2 (Materi Dosen: BIA Part-01)

[Konten Visual & Poin Teks Slide]
- Pemetaan Proses Bisnis Kritis ke dalam 4 Kategori CBP:
  1. Mission-Critical Process (Toleransi < 2 Jam):
     - Penyediaan Jaringan Intranet/Internet Kampus (Ketergantungan tertinggi).
     - Sistem Single Sign-On (Portal Gerbang ITK) - Akses FRS, perkuliahan, dan login akun.
     - Learning Management System (LMS) - Tempat ujian, presensi, dan perkuliahan daring.
  2. Essential Process (Toleransi 2 - 8 Jam):
     - Sistem Kurikulum Baru (SIMKUR) - Input nilai kelulusan dan kurikulum oleh dosen.
     - Layanan Webmail Resmi Kampus (@itk.ac.id) - Komunikasi kedinasan dan kementerian.
  3. Necessary Process (Toleransi 8 - 24 Jam):
     - Sistem Persuratan Digital (E-Office ITK) - Disposisi administrasi internal.
     - Portal SIM IAT - Layanan tracer study dan administrasi pendukung.
  4. Non-Essential Process (Toleransi > 24 Jam):
     - Website Informasi Profil Program Studi.
     - Sistem Pengajuan Tiket Helpdesk (dapat dialihkan sementara ke hotline WhatsApp darurat).

[Poin Kunci Penguasaan Ujian Lisan Risky (Kiky)]
"Apa pembeda utama antara Mission-Critical dan Essential?"
Jawaban: Mission-Critical jika mati berdampak fatal seketika terhadap operasional utama (seperti 
ujian terhenti), sedangkan Essential berdampak signifikan namun masih memiliki jendela toleransi 
beberapa jam sebelum memicu kerugian permanen.
```

```
================================================================================
SLIDE 09: ANALISIS DAMPAK BISNIS (BIA) KUALITATIF & KUANTITATIF
================================================================================
Penanggung Jawab : Raditya Yudianto (NIM: 10231076)
Alokasi Waktu    : 60 Detik
Sumber Laporan   : BAB III - Sub-bab 3.3

[Konten Visual & Poin Teks Slide]
- Matriks Eskalasi Kerugian pada 5 Rentang Waktu (Time-Brackets):
  * < 2 Jam   : Dampak finansial minim; antrean tiket Helpdesk meningkat (~30 tiket); komplain ringan.
  * 2 - 4 Jam : Beban stres sivitas meningkat tajam; keterlambatan pengisian FRS/KRS mahasiswa.
  * 4 - 8 Jam [Critical Threshold]: Ujian di LMS gagal total; dosen terhambat input nilai kelulusan; 
                muncul eskalasi keluhan massal di media sosial publik.
  * 8 - 24 Jam: Risiko gagal lapor data semester ke PDDikti Kemendiktisaintek; potensi sanksi akreditasi.
  * > 24 Jam  : Kelumpuhan total tridharma; pelanggaran kontrak vendor Telkom; kerusakan reputasi parah.
- Analisis Kuantitatif Kerugian Finansial & Operasional:
  * Jam kerja produktivitas hilang (400 dosen/staf x jam henti operasional).
  * Potensi denda administrasi keterlambatan pelaporan dan biaya pemulihan darurat teknis.
- Analisis Kualitatif: Penurunan indeks kepuasan mahasiswa dan hilangnya kredibilitas digital ITK.

[Poin Kunci Penguasaan Ujian Lisan Raditya]
"Kapan titik kritis (critical threshold) dampak bisnis UPA TIK terjadi?"
Jawaban: Titik kritis terjadi pada jam ke-4 hingga jam ke-8. Di rentang waktu inilah dampak yang 
tadinya hanya berupa ketidaknyamanan operasional berubah menjadi kerusakan reputasi publik 
dan pelanggaran kepatuhan akademik nasional.
```

```
================================================================================
SLIDE 10: MATRIKS PARAMETER PEMULIHAN KRITIS (MTD, RTO, RPO, WRT)
================================================================================
Penanggung Jawab : Ariel Itsbat Nurhaq (NIM: 10231018)
Alokasi Waktu    : 90 Detik
Sumber Laporan   : BAB III - Sub-bab 3.4 (Tabel 3.4 & Formula Matematis)

[Konten Visual & Poin Teks Slide]
- Tabel Ringkasan Parameter 9 Layanan TIK Kritis UPA TIK:
  | Layanan TIK | Kategori CBP | MTD | RTO | RPO | WRT | MTTR Target |
  | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  | Core Network Intranet | Mission-Critical | 2 Jam | 1 Jam | 0 Jam | 0.5 Jam | <= 0.5 Jam |
  | SSO Gerbang ITK | Mission-Critical | 4 Jam | 2 Jam | 1 Jam | 1.0 Jam | <= 1.0 Jam |
  | LMS ITK (Kuliah/Ujian)| Mission-Critical | 4 Jam | 2 Jam | 2 Jam | 1.0 Jam | <= 1.0 Jam |
  | SIMKUR (Penilaian) | Essential | 8 Jam | 4 Jam | 2 Jam | 2.0 Jam | <= 2.0 Jam |
  | Webmail Resmi | Essential | 8 Jam | 4 Jam | 4 Jam | 2.0 Jam | <= 2.0 Jam |
  | E-Office Persuratan | Necessary | 24 Jam | 8 Jam | 6 Jam | 4.0 Jam | <= 4.0 Jam |
  | Web Profil Prodi | Non-Essential | 48 Jam | 24 Jam | 24 Jam | 4.0 Jam | <= 20.0 Jam |

- Pembuktian Formula Validasi Ketidaksamaan Kontinjensi:
  [1] RPO <= RTO < MTD      -> Contoh Gerbang ITK: 1 Jam <= 2 Jam < 4 Jam  (VALID)
  [2] MTTR + WRT <= RTO     -> Contoh Gerbang ITK: 1.0 Jam + 1.0 Jam = 2.0 Jam <= 2.0 Jam (VALID)

[Poin Kunci Penguasaan Ujian Lisan Ariel Itsbat]
"Apa perbedaan mendasar antara RTO dengan MTTR?"
Jawaban: RTO adalah batas waktu maksimal yang ditetapkan oleh pemilik bisnis agar layanan kembali 
aktif. Sedangkan MTTR adalah durasi teknis murni yang dibutuhkan tim IT untuk mendiagnosis dan 
memperbaiki komponen hardware/software hingga siap diserahkan untuk proses verifikasi data (WRT).
```

```
================================================================================
SLIDE 11: KESIMPULAN PROGRES ETS & ROADMAP MENUJU BAB IV-V
================================================================================
Penanggung Jawab : Ariel Itsbat Nurhaq (NIM: 10231018)
Alokasi Waktu    : 30 Detik
Sumber Laporan   : BAB III (Penutup) & Rencana Tindak Lanjut

[Konten Visual & Poin Teks Slide]
- Ringkasan Milestone ETS (Minggu ke-7):
  * Dokumen BCP UPA TIK ITK telah memiliki landasan tata kelola, analisis risiko riil, 
    dan parameter batas pemulihan terukur berbasis standar ISO 22301:2019.
  * Seluruh kalkulasi RTO, RPO, dan MTD telah terkunci secara matematis dan selaras dengan 
    kapasitas sumber daya lapangan.
- Roadmap Pengerjaan Menuju Final Submission (UAS):
  * Bab IV: Perumusan Strategi Proaktif/Reaktif & Integrasi IT DRP Data Center A101B 
    (Konfigurasi redundansi N+1, skenario failover cloud DR/PDN, dan prinsip backup 3-2-1-1-0).
  * Bab V: Perancangan skenario pengujian (Tabletop & Walkthrough) serta siklus pemeliharaan BCP.

[Poin Penyampaian Penutup Speaker (Script Ringkas)]
"Demikian presentasi progres tengah semester kami. Kami siap untuk menerima masukan, 
arahan, dan melanjutkan ke sesi tanya jawab. Terima kasih."
```

---

### RINGKASAN PEMBAGIAN TUGAS PENDALAMAN UJIAN LISAN

Agar tidak terjadi penalti nilai karena jeda menjawab (*delay*), kuasai bidang berikut:
* **Dzakwan Fatih**: Kuasai fakta profil UPA TIK (13 server, 7.400 pengguna, 13 staf) dan justifikasi alokasi anggaran CapEx/OpEx.
* **M. Ariel Rayhan**: Kuasai fungsi Tim CMT, hak aktivasi status bencana, dan alur eskalasi Call Tree.
* **Risky Nur Fatimah (Kiky)**: Kuasai skor risiko Mini Risk Register (kenapa FO putus bernilai 12, kenapa PLN bernilai 20) dan dasar pengelompokan 4 CBP.
* **Raditya Yudianto**: Kuasai kurva kerugian jam ke-4 hingga jam ke-8 (critical threshold) dan cara menghitung kerugian kualitatif/kuantitatif kampus.
* **Ariel Itsbat Nurhaq**: Kuasai rumus ketidaksamaan kontinjensi matematis, matriks 9 layanan TIK, serta konsep arsitektur DRP Data Center.
