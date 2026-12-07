# DOKUMEN REVISI UTS PERENCANAAN KEBERLANGSUNGAN BISNIS (BCP)
## Proyek: Perencanaan Keberlangsungan Bisnis dan Integrasi IT DRP pada Pusat Data UPA TIK Institut Teknologi Kalimantan Berbasis SNI ISO 22301:2019
### Mitra: Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK) ITK
**Dosen Pengampu / Fasilitator:** Ir. I Putu Deny Arthawan Sugih Prabowo, S.Kom., M.Eng. & Dian Ari Setia, ST., MBA.  
**Kelompok 4:** Ariel Itsbat Nurhaq (10231018), Dzakwan Fatih Fadillah (10231034), Muhammad Ariel Rayhan (10231058), Raditya Yudianto (10231076), Risky Nur Fatimah Bahar (10231084)

---

### RINGKASAN EKSEKUTIF: MATRIKS KETERLACAKAN REVISI EVALUASI TENGAH SEMESTER (ETS)

Dokumen ini disusun sebagai wujud tindak lanjut perbaikan komprehensif atas catatan evaluasi Ujian Tengah Semester (UTS) Perencanaan Keberlangsungan Bisnis (BCP) per tanggal **22 Oktober 2026**. Seluruh butir revisi telah diselaraskan secara ketat dengan kerangka kerja **SNI ISO 22301:2019**, pedoman penilaian ETS, serta **fakta empiris operasional hasil wawancara lapangan bersama Kepala UPA TIK (Bapak Riska Kurniyanto Abdullah, S.Kom., M.Kom.) dan Staf IT Support & Keuangan UPA TIK (Ibu Dwi Rahayu Ningsih)** pada tanggal 25 September, 30 September, dan 17 Oktober 2026.

Matriks keterlacakan revisi disajikan pada tabel ringkasan berikut:

| No. | Catatan Evaluasi Dosen Penguji / Asisten (22/10/2026) | Lokasi Subbab / Tabel | Ringkasan Tindak Lanjut Perbaikan yang Dilakukan |
| :---: | :--- | :---: | :--- |
| **1.** | **Pemisahan Anggaran CapEx dan OpEx (Formulir BCP-03):**<br>Jenis biaya (CapEx vs OpEx) tidak boleh digabung dalam satu tabel. Anggaran OpEx harus dipecah per tahapan siklus hidup BCP (mulai inisiasi hingga audit kepatuhan), mencakup pos anggaran penyusunan dokumen BCPO, serta mencantumkan referensi standar baku (SNI ISO / SBM Kemenkeu). | **Subbab 1.4**<br>(Tabel 1.1A & Tabel 1.1B) | Memisahkan alokasi belanja secara tegas menjadi **Tabel 1.1A (CapEx Fisik Data Center: Rp 91.000.000)** dan **Tabel 1.1B (OpEx Tahunan Siklus BCP: Rp 101.000.000 / tahun)** yang terbagi ke dalam 6 tahapan siklus hidup BCP lengkap dengan pos penyusunan dokumen BCPO dan dasar acuan regulasi. |
| **2.** | **Penambahan Struktur Organisasi Eksisting Mitra UPA TIK:**<br>Bab II wajib menambahkan struktur organisasi resmi kedinasan UPA TIK ITK (kondisi normal / *business-as-usual*), menjabarkan pembagian bidang fungsional dari 13 personel nyata, dan memetakan transformasinya ke komando darurat *Incident Command System* (ICS). Tugas-tugas yang dicantumkan harus sesuai fakta lapangan dan tidak boleh fiktif. | **Bab II**<br>(Subbab 2.1, Subbab 2.1.1 & Tabel 2.1) | Menambahkan bagan struktur kedinasan resmi UPA TIK ITK yang mencakup ke-13 personel definitif, menguraikan peran 4 divisi fungsional resmi (Infrastruktur/Jaringan, Programmer/Pengembang, Helpdesk, dan IT Support/Keuangan), serta menyusun **Tabel 2.1 Matriks Transformasi Peran Ganda (*Dual-Role Mapping*)** ke struktur ICS BCP tanpa ada jabatan fiktif. |
| **3.** | **Standarisasi Kategori Bahaya Internasional & Landasan Empiris Mini Risk Register:**<br>Kategori *disaster* pada Mini Risk Register harus menggunakan terminologi baku internasional (*Technological Hazard*, *Human-Caused Hazard*, dan *Natural Hazard*). Pihak bertanggung jawab wajib menggunakan nama struktur organisasi mitra UPA TIK. Respon risiko wajib membedakan *Risk Mitigation* dan *Risk Contingency*. Nilai Likelihood ($L$) dan Impact ($C$) wajib didasarkan pada data catatan insiden resmi mitra (September 2026). | **Subbab 3.1**<br>(Subbab 3.1.1 & Tabel 3.1) | Menyusun narasi pembuktian empiris nilai $L$ dan $C$ dari wawancara September 2026, membakukan klasifikasi bahaya internasional ke seluruh 12 risiko (R-01 s.d. R-12), menetapkan PIC penanggung jawab definitif dari struktur 13 staf UPA TIK, serta memilah secara tegas tindakan *Risk Mitigation* (preventif) dan *Risk Contingency* (tanggap darurat). |
| **4.** | **Integrasi Vital Business Functions (VBF) ke Proses Bisnis, People, dan Tier RTO:**<br>Menghubungkan kodefikasi VBF dengan proses bisnis Tridharma Perguruan Tinggi, struktur organisasi mitra (*People*), dan hierarki *Tier RTO*. Wajib menambahkan tabel pemetaan kode VBF lama ke kode VBF baru beserta parameter pemulihannya. | **Subbab 3.2 & Subbab 3.4**<br>(Tabel 3.2A & Tabel 3.2B) | Menyajikan **Tabel 3.2A** (Pemetaan Transisi Kodefikasi VBF-01 s.d. VBF-09 ke Kategori CBP, Proses Bisnis, *People*, dan *Tier RTO*) serta **Tabel 3.2B** (Matriks Integrasi Lanjutan VBF ke parameter MTD, RTO, RPO, WRT, MTTR, sistem TI, dan dependensi fasilitas fisik Data Center Gedung A). |

---

# BAGIAN 1: REVISI SUBBAB 1.4 — ALOKASI ANGGARAN BCP (FORMULIR BCP-03)

## 1.4 Rencana Alokasi Anggaran Program BCP

Penyelenggaraan program *Business Continuity Plan* (BCP) yang terstruktur, kredibel, dan berkesinambungan di lingkungan Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK) Institut Teknologi Kalimantan memerlukan komitmen alokasi pembiayaan yang komprehensif. Sesuai dengan mandat **SNI ISO 22301:2019 Klausul 7.1 (*Resources*) dan Klausul 8.4 (*Business continuity plans and procedures*)**, pembiayaan program keberlangsungan bisnis dibagi secara terpisah dan tegas ke dalam dua kategori belanja utama:
1. **Belanja Modal (*Capital Expenditure* / CapEx)**: Dialokasikan khusus untuk investasi pengadaan dan pembenahan aset fisik infrastruktur kelistrikan, tata udara presisi, proteksi bahaya kebakaran gas bersih, penataan kabel, dan instrumen sensor lingkungan pada Pusat Data Gedung A ITK guna mengeliminasi seluruh titik kegagalan tunggal (*Single Point of Failure* / SPOF).
2. **Biaya Operasional (*Operational Expenditure* / OpEx)**: Dialokasikan secara bertahap mengikuti **enam tahapan siklus hidup program BCP (*BCP Life-Cycle Phases*)**, mencakup fase inisiasi tata kelola, analisis dampak bisnis (BIA), **penyusunan dan legalisasi dokumen kebijakan serta rencana operasional keberlangsungan bisnis (BCPO)**, langganan media cadangan luar lokasi (*off-site cloud storage* / PDN), peningkatan kompetensi staf, simulasi pengujian krisis meja (*tabletop exercise*), hingga pelaksanaan audit kepatuhan internal tahunan.

Pemisahan jenis pembiayaan ini mengacu pada kaidah tata kelola anggaran Badan Layanan Umum (BLU) perguruan tinggi negeri serta Standar Biaya Masukan (SBM) Kementerian Keuangan Republik Indonesia.

---

### 1.4.1 Rencana Belanja Modal (Capital Expenditure / CapEx) Penguatan Fasilitas Fisik Pusat Data

Alokasi belanja modal (CapEx) difokuskan untuk menyelesaikan kerentanan fasilitas fisik Ruang Server A101B Gedung A UPA TIK ITK (dimensi $10	ext{ m} 	imes 5	ext{ m}$, menampung 13 rak server aktif). Seluruh komponen CapEx dirancang sebagai investasi aset satu kali (*one-time capital investment*) guna menaikkan tingkat keandalan pusat data dari kondisi eksisting (setara *Rated 1 / Tier I*) menuju standar keandalan *Rated 2* berpedoman pada **SNI 8799-1:2023** (*Teknologi Informasi - Pusat Data - Bagian 1: Konsep*) dan pedoman lingkungan termal **ASHRAE TC 9.9**. 

Rincian pos belanja modal disajikan pada Tabel 1.1A.

**Tabel 1.1A** Rencana Alokasi Belanja Modal (*Capital Expenditure* / CapEx) Penguatan Fasilitas Fisik Pusat Data Gedung A

| No. | Komponen Investasi CapEx | Tahapan Proyek | Estimasi Biaya (Rp) | Justifikasi Teknis Lapangan & Urgensi Mitigasi | Dasar Acuan / Standar Teknis |
| :---: | :--- | :---: | :---: | :--- | :--- |
| 1. | **Pengadaan Panel Dual ATS Mandiri 100A & Meteran IoT Daya** | Tahap IV: Implementasi Kontinjensi | Rp 35.000.000 | Mengeliminasi titik kegagalan tunggal (*SPOF*) dan ketergantungan peralihan manual pasokan daya PLN ke genset kampus. Panel *Automatic Transfer Switch* (ATS) mandiri di ruang server Gedung A memastikan transisi suplai daya genset berjalan otomatis $\le 10$ detik saat pemadaman listrik berkepanjangan di kawasan Balikpapan KM 15, dilengkapi sensor arus IoT terintegrasi Telegram. | SNI 8799-1:2023 Klausul 6.2; IEEE Std 446 (Orange Book - *Emergency and Standby Power Systems*). |
| 2. | **Pemasangan Penyekat Lorong Dingin (*Cold Aisle Containment*)** | Tahap IV: Implementasi Kontinjensi | Rp 12.000.000 | Pemasangan partisi tirai termal PVC fleksibel pada 13 rak server Gedung A untuk mengonsentrasikan pasokan udara dingin dari 2 unit AC split ke celah hisap server, mencegah percampuran udara panas dan dingin (*air recirculation*), serta menurunkan suhu prosesor server kritis hingga $4^\circ	ext{C} - 6^\circ	ext{C}$. | ASHRAE TC 9.9 (*Thermal Guidelines for Data Processing Environments*). |
| 3. | **Smart Environmental Sensor IoT (Suhu, Kelembaban, & Kebocoran Air)** | Tahap IV: Implementasi Kontinjensi | Rp 6.000.000 | Pengadaan 4 unit modul sensor IoT nirkabel di depan rak server dan kolong lantai (*raised floor*) Gedung A yang terhubung ke bot notifikasi instan tim infrastruktur UPA TIK untuk peringatan dini lonjakan suhu $> 27^\circ	ext{C}$ atau kebocoran kondensasi AC. | SNI ISO/IEC 27001:2022 Lampiran A.7.8 (*Equipment Siting and Protection* - Pemantauan Lingkungan). |
| 4. | **Tabung Pemadam Api Gas Bersih Portabel (*Clean Agent* Novec 1230 / FM-200)** | Tahap IV: Implementasi Kontinjensi | Rp 22.000.000 | Pengadaan 2 unit tabung pemadam api berkapasitas masing-masing 6 kg dengan bahan gas bersih (*clean agent*) yang ramah sirkuit elektronik, tidak meninggalkan residu bubuk korosif, dan tidak merusak sirkuit semikonduktor, menggantikan tabung APAR *dry chemical powder* manual eksisting. | NFPA 2001 (*Standard on Clean Agent Fire Extinguishing Systems*); SNI 03-3987-1995. |
| 5. | **Sistem Detektor Asap Optik & Sirine Peringatan Dini Kebakaran** | Tahap IV: Implementasi Kontinjensi | Rp 6.000.000 | Pemasangan 2 titik sensor asap optik mandiri di plafon ruang server Gedung A yang terintegrasi dengan sirine bahaya (*strobe sounder*) untuk evakuasi cepat personel dan pemutusan daya manual sebelum api membesar. | SNI 03-3985-2000 (*Tata Cara Perencanaan Sistem Deteksi dan Alarm Kebakaran*). |
| 6. | **Perangkat Keras Storage Enkripsi Lokal untuk Staging Backup** | Tahap IV: Implementasi Kontinjensi | Rp 10.000.000 | Pengadaan 1 unit NAS Appliance sekunder khusus penyimpanan citra snapshot cadangan harian (*immutable backup target*) berkapasitas 24 TB yang terpisah secara logis dari jaringan utama kampus guna memitigasi infeksi ransomware lateral. | NIST SP 800-209 (*Security Guidelines for Storage Infrastructure*). |
| **Total** | **Subtotal Belanja Modal (CapEx)** | — | **Rp 91.000.000** | *(Sembilan Puluh Satu Juta Rupiah — Alokasi Investasi Aset Fasilitas Fisik Data Center)* | — |

---

### 1.4.2 Rencana Biaya Operasional (Operational Expenditure / OpEx) Berdasarkan Tahapan Siklus BCP

Biaya operasional (OpEx) dialokasikan untuk menjamin keberlanjutan dokumen, kepatuhan hukum, peningkatan kapasitas 13 staf UPA TIK, langganan media cadangan luar lokasi, pengujian darurat rutin, dan audit tahunan. Pembiayaan OpEx diuraikan secara runtut per tahap siklus hidup BCP sebagaimana disajikan pada Tabel 1.1B.

**Tabel 1.1B** Rencana Alokasi Biaya Operasional (*Operational Expenditure* / OpEx) Berdasarkan Tahapan Siklus Proyek BCP

| No. | Rincian Rencana Aktivitas Pembiayaan | Tahapan Siklus Proyek BCP | Estimasi Biaya (Rp) | Justifikasi Kebutuhan & Luaran Kegiatan | Dasar Acuan / Benchmark |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **I.** | **TAHAP 1: INISIASI & TATA KELOLA PROYEK BCP** | | | | |
| 1. | Rapat koordinasi stakeholder, penyusunan *Project Charter*, dan pengesahan komitmen pimpinan institusi | Tahap I: Inisiasi Proyek | Rp 2.500.000 | Menyelenggarakan 2 kali rapat koordinasi pimpinan ITK (Wakil Rektor, Biro Akademik, LPPM) bersama UPA TIK guna menyamakan persepsi urgensi BCP dan penugasan Tim Satuan Tugas BCP resmi. | SBM Kemenkeu RI 2026; SNI ISO 22301 Klausul 5.1 (*Leadership & Commitment*). |
| **II.** | **TAHAP 2: BIA & ASESMEN PENILAIAN RISIKO** | | | | |
| 2. | Penyelenggaraan *Focus Group Discussion* (FGD) Business Impact Analysis (BIA) & Risk Assessment lintas unit tridharma | Tahap II: Analisis Dampak & Risiko | Rp 4.500.000 | Penggalian data dampak finansial dan operasional bersama PIC sistem akademik (Biro Akademik, Jurusan, Keuangan) guna menetapkan batas MTD, RTO, dan RPO pada 6 layanan vital kampus. | SNI ISO 22301 Klausul 8.2.2 (BIA) & 8.2.3 (*Risk Assessment*). |
| **III.** | **TAHAP 3: PERANCANGAN STRATEGI & ANGGARAN DOKUMEN BCPO** | | | | |
| 3. | **Penyusunan dan Finalisasi Dokumen Rencana Organisasi Keberlangsungan Bisnis (BCPO Document)** | Tahap III: Perancangan Strategi & Kebijakan | Rp 8.000.000 | Honorarium tim perumus dokumen BCPO, penyusunan buku pedoman kebijakan kelangsungan layanan (*Business Continuity Policy*), matriks delegasi wewenang, dan SOP eskalasi penanganan bencana. | SNI ISO 22301 Klausul 8.4 (*Business Continuity Plans*); Benchmark BCP UI & ITS. |
| 4. | Konsinyasi *Drafting* Prosedur Teknis DRP, SOP *Failover*, dan SOP *Failback* | Tahap III: Perancangan Strategi & Kebijakan | Rp 4.500.000 | Workshop intensif 2 hari kerja bersama tim programmer dan jaringan UPA TIK untuk merumuskan lembar petunjuk kerja teknis pemulihan basis data, server virtual, dan konfigurasi rute jaringan. | NIST SP 800-34 Rev. 1 (*Contingency Planning Guide for Information Systems*). |
| 5. | Legalisasi, Penggandaan Dokumen BCPO, dan Penerbitan SK Rektor ITK | Tahap III: Perancangan Strategi & Kebijakan | Rp 2.500.000 | Pengurusan aspek legalitas dokumen BCPO menjadi peraturan resmi institusi melalui Surat Keputusan Rektor ITK, pencetakan buku saku darurat (*emergency pocket guide*), dan pendistribusian ke 13 staf. | Permenristekdikti Tata Naskah Dinas Perguruan Tinggi Negeri. |
| **IV.** | **TAHAP 4: IMPLEMENTASI & LAYANAN OPERASIONAL BERJALAN** | | | | |
| 6. | Langganan Media Penyimpanan *Off-Site Cloud Backup* Terenkripsi (10–20 TB) & Kesiapan Integrasi PDN | Tahap IV: Implementasi Solusi Kontinjensi | Rp 36.000.000 / tahun | Biaya sewa cloud storage terenkripsi AES-256 berkapasitas 20 TB di wilayah Indonesia untuk menerapkan Aturan Cadangan 3-2-1 dan persiapan integrasi Pusat Data Nasional (PDN) Kemenkomdigi. | Perpres No. 95/2018 tentang SPBE; ISO 22301 Klausul 8.4.4. |
| 7. | Pemeliharaan Preventif (*Preventive Maintenance*) Rutin Triwulanan Kelistrikan & Genset bersama Sarpras | Tahap IV: Operasional Rutin | Rp 6.000.000 / tahun | Pengujian berkala performa baterai UPS, pengujian transfer beban panel ATS, pembersihan filter udara AC split, dan pengadaan stok darurat solar genset 200 liter bersama Bagian Sarpras ITK. | SNI 8799-1:2023 Klausul 7 (Pemeliharaan Fasilitas Pusat Data). |
| **V.** | **TAHAP 5: PELATIHAN (AWARENESS) & PENGUJIAN DARURAT (TESTING)** | | | | |
| 8. | Pelatihan Teknis & Sertifikasi Fundamental BCP/DRP ISO 22301 bagi Staf UPA TIK | Tahap V: Pelatihan & Kompetensi | Rp 22.000.000 / tahun | Pelatihan intensif bersertifikasi bagi perwakilan staf UPA TIK (Tim Jaringan, Programmer, dan IT Support) guna menjamin kesiapan personel dalam eksekusi prosedur darurat. | SNI ISO 22301 Klausul 7.2 (*Competence*) & 7.3 (*Awareness*). |
| 9. | Penyelenggaraan Simulasi Pengujian Meja (*Tabletop Exercise*) Semesteran (2x Setahun) | Tahap V: Pengujian & Simulasi | Rp 10.000.000 / tahun | Biaya pelaksanaan simulasi skenario krisis (skenario gempa, kebakaran, pemadaman total, serangan siber) melibatkan seluruh Tim BCP dan pimpinan unit untuk mengevaluasi efektivitas SOP. | SNI ISO 22301 Klausul 8.5 (*Exercise and testing*). |
| **VI.** | **TAHAP 6: AUDIT KEPATUHAN & PEMELIHARAAN DOKUMEN** | | | | |
| 10. | Audit Kepatuhan Internal BCP dan Kaji Ulang Dokumen Tahunan (*Annual Management Review*) | Tahap VI: Evaluasi Kinerja & Audit | Rp 5.000.000 / tahun | Pembiayaan rapat evaluasi tahunan kaji ulang manajemen (*Management Review*), audit kesesuaian SOP pasca-bencana, dan pembaruan berkala dokumen BCPO sesuai dinamika infrastruktur kampus. | SNI ISO 22301 Klausul 9.2 (*Internal Audit*) & 9.3 (*Management Review*). |
| **Total** | **Subtotal Biaya Operasional (OpEx Tahunan)** | — | **Rp 101.000.000 / tahun** | *(Seratus Satu Juta Rupiah per Tahun — Biaya Tata Kelola, Dokumen BCPO, Langganan, Latihan & Audit)* | — |

---

# BAGIAN 2: REVISI BAB II — PENAMBAHAN STRUKTUR ORGANISASI KEDINASAN MITRA UPA TIK ITK

## 2.1 Struktur Organisasi Kedinasan Eksisting Mitra UPA TIK ITK

Sebelum menyusun hierarki komando darurat *Incident Command System* (ICS) untuk penanganan krisis, terlebih dahulu dijabarkan struktur organisasi kedinasan resmi Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK) Institut Teknologi Kalimantan (ITK). Struktur kedinasan ini beroperasi pada kondisi normal (*business-as-usual*) dan menjadi fondasi alokasi personel dalam pemeliharaan layanan digital Tridharma Perguruan Tinggi.

Berdasarkan Peraturan Rektor ITK tentang Organisasi dan Tata Kerja, UPA TIK ITK dipimpin oleh seorang Kepala UPA TIK yang bertanggung jawab langsung kepada Wakil Rektor Bidang Akademik dan Perencanaan. Dalam menjalankan mandat operasional pengelolaan infrastruktur dan sistem informasi, UPA TIK diperkuat oleh **13 orang personel definitif** yang terbagi ke dalam **4 (empat) bidang layanan utama** sebagaimana disajikan pada bagan struktur organisasi kedinasan di bawah ini:

```
+--------------------------------------------------------------------------------------------------------------------+
|                                                KEPALA UPA TIK ITK                                                  |
|                                 (Bapak Riska Kurniyanto Abdullah, S.Kom., M.Kom.)                                  |
|                             - Penetapan Kebijakan Strategis TIK & Alokasi Anggaran Kampus                          |
|                             - Koordinasi Pimpinan Rektorat & Otorisasi Kerja Sama Eksternal                        |
+--------------------------------------------------------------------------------------------------------------------+
                                                          |
        +-------------------------------------------------+-------------------------------------------------+
        |                                                                                                   |
+---------------------------------------------------+                             +---------------------------------------------------+
|     BIDANG IT SUPPORT & ADMINISTRASI KEUANGAN     |                             |       BIDANG INFRASTRUKTUR DAN JARINGAN TI        |
|            (Ibu Dwi Rahayu Ningsih)               |                             |   (Barry & Satrio P. Wibowo [Staf Jaringan],      |
|  - Pengelolaan Tata Usaha & Surat-Menyurat Dinas  |                             |    Muh. Yunus [Teknisi Hardware, UPS & MEP])      |
|  - Administrasi Anggaran & Pengadaan Logistik TI  |                             |  - Pengelolaan Pusat Data Gedung A (Ruang A101B)  |
|  - Manajemen Aset & Inventaris Perangkat Keras    |                             |  - Backbone Fiber Optik Kampus (Kilo 13 & 15)     |
+---------------------------------------------------+                             |  - Kelistrikan UPS Terpusat & 2 Unit AC Split     |
        |                                                                         |  - Didukung: Dedicated SRE PT Telkom On-Site      |
        |                                                                         |    & Bagian Sarana Prasarana (Sarpras / Genset)   |
        |                                                                         +---------------------------------------------------+
        |                                                                                                   |
+---------------------------------------------------+                             +---------------------------------------------------+
|             BIDANG HELPDESK LAYANAN TI            |                             |    BIDANG PEMROGRAMAN & PENGEMBANGAN SISTEM       |
|               (Hemy Octantia, S.Kom.)             |                             |  (Danu Fajar Hendarto, S.Kom. & Achmad Fadhil P., |
|  - Pengelolaan Portal Tiket (helpdesk.itk.ac.id)  |                             |   S.Tr.Kom. [Pengelola SI / Database Admin],      |
|  - Penanganan Permohonan Reset Password Akun      |                             |   Wahyudi Andrian, M. Iqbal Al-Haswan B,          |
|    (Rata-rata 30 Tiket per Hari untuk Mahasiswa)  |                             |   Alief Firdaus Marsyah, Muhammad Yudha,          |
|  - Eskalasi Keluhan Pengguna ke Tim Teknis        |                             |   M. Izzah Ramadhan [Programmer Aplikasi])        |
+---------------------------------------------------+                             |  - Arsitektur Basis Data (MSSQL, MySQL, MariaDB)  |
                                                                                  |  - Pemeliharaan & Pengembangan Portal Gerbang ITK |
                                                                                  |    (SIAKAD, SIMKUR, Tracer Study, SPMB, SSO)      |
                                                                                  |  - Backup Otomatis Harian Pukul 02.00 WITA ke NAS |
                                                                                  +---------------------------------------------------+
```

Rincian peran kedinasan harian normal (*business-as-usual*) dari ke-13 personel definitif UPA TIK ITK dijabarkan secara rinci sesuai temuan wawancara lapangan:
1. **Kepala UPA TIK (Bapak Riska Kurniyanto Abdullah, S.Kom., M.Kom. — 1 Personel):**  
   Bertanggung jawab penuh atas perumusan arah kebijakan strategis teknologi informasi universitas, perencanaan dan pengesahan anggaran TIK kampus, koordinasi berkala bersama Rektorat, penentuan skala prioritas pengembangan aplikasi, serta perizinan formal kerja sama operasional dengan pihak ketiga (seperti PT Telkom Indonesia, Pusdatin Kemendikbudristek, dan BSSN).
2. **Pengelola Sistem Informasi / Database Administrator (Danu Fajar Hendarto, S.Kom. & Achmad Fadhil Pratama, S.Tr.Kom. — 2 Personel):**  
   Bertanggung jawab atas arsitektur basis data relasional kampus yang bersifat heterogen (*heterogeneous DBMS*: MSSQL Server untuk sistem *legacy*, MySQL untuk aplikasi web modern PHP/Laravel, dan MariaDB untuk server pengujian/staging). Mengawasi jadwal eksekusi pencadangan otomatis (*automated daily backup*) setiap pukul 02.00 dini hari ke Server NAS lokal, menjaga integritas relasional data nilai akademik, serta melakukan audit performa kueri server secara berkala.
3. **Staf Pengelola Jaringan dan Internet (Barry & Satrio Putra Wibowo — 2 Personel):**  
   Bertanggung jawab atas ketersediaan konektivitas data kampus yang melayani lebih dari 7.000 mahasiswa dan 400 dosen/tendik. Mengelola konfigurasi *routing*, *core switch*, *firewall*, alokasi IP publik, dan manajemen *bandwidth*. Menjaga stabilitas transmisi dua rute kabel serat optik (*dual-route fiber optic*) Telkom via Kilo 13 dan Kilo 15 berkolaborasi dengan *Dedicated Site Reliability Engineer* (SRE) Telkom yang bertugas di lokasi kampus, serta memelihara terminal darurat satelit Starlink.
4. **Teknisi Perangkat Keras, Kelistrikan & Fasilitas MEP (Muh. Yunus — 1 Personel):**  
   Bertanggung jawab atas inspeksi fisik harian Ruang Server A101B Gedung A ITK. Melakukan pemantauan kesehatan unit baterai UPS terpusat (daya tahan 8–24 jam), pemeriksaan operasional 2 unit AC split penyejuk ruangan, kerapian jalur kabel bawah lantai (*cable tray*), koordinasi pemeliharaan dan pasokan bahan bakar genset darurat bersama Bagian Sarana dan Prasarana (Sarpras) ITK, serta kesiapan tabung APAR manual.
5. **Tim Programmer Pengembang Aplikasi In-House (Wahyudi Andrian, M. Iqbal Al-Haswan B, Alief Firdaus Marsyah, Muhammad Yudha, M. Izzah Ramadhan — 5 Personel):**  
   Bertanggung jawab merancang arsitektur kode, membangun modul fungsional baru, melakukan perbaikan celah keamanan (*bug fixing*), dan memelihara aplikasi inti Tridharma kampus yang dikembangkan 100% secara mandiri (*in-house*). Fokus utama mencakup portal Gerbang ITK (SIAKAD & SSO Gateway), sistem evaluasi kurikulum dan input nilai OBE (SIMKUR), portal SPMB, dan integrasi API antarsistem.
6. **Staf Helpdesk Layanan TI (Hemy Octantia, S.Kom. — 1 Personel):**  
   Bertanggung jawab mengelola garda terdepan penanganan insiden civitas akademika melalui portal daring `helpdesk.itk.ac.id` yang diresmikan Mei 2026. Menangani rata-rata 30 permohonan tiket bantuan per hari yang didominasi oleh permohonan reset kata sandi (*password recovery*) akun SSO mahasiswa, memberikan edukasi teknis penggunaan portal, dan mengeskalasikan tiket kendala sistemik kepada tim programmer atau tim jaringan.
7. **Staf IT Support dan Administrasi Keuangan (Ibu Dwi Rahayu Ningsih — 1 Personel):**  
   Bertanggung jawab atas tata kelola ketatausahaan UPA TIK, administrasi pengajuan surat dinas ke pimpinan rektorat, pencatatan anggaran belanja suku cadang komputasi, dokumentasi inventaris aset fisik pusat data, serta koordinasi logistik pengadaan perangkat keras pendukung.

---

### 2.1.1 Pemetaan Peran Ganda Kedinasan Normal Menuju Struktur Komando BCP (Dual-Role Mapping)

Keterbatasan jumlah personel UPA TIK (13 orang tanpa sistem kerja giliran 24/7 di luar jam dinas PNS 08.00–16.30 WITA) menuntut fleksibilitas tinggi. Pada saat terjadi disrupsi atau bencana operasional, seluruh 13 staf dinas bertransformasi memegang peran penanggulangan darurat di dalam struktur komando insiden (*Incident Command System* / ICS BCP) sebagaimana dipetakan pada Tabel 2.1.

**Tabel 2.1** Matriks Transformasi Peran Kedinasan Normal Menuju Peran Komando BCP (*Dual-Role Mapping*)

| No. | Nama Personel Definitif Mitra | Jabatan Kedinasan Harian (Normal) | Posisi Komando BCP (Incident Command System) | Peran & Tanggung Jawab Kritis Saat Terjadi Disrupsi Bencana |
| :---: | :--- | :--- | :--- | :--- |
| 1. | **Riska Kurniyanto Abdullah, S.Kom., M.Kom.** | Kepala UPA TIK ITK | **Incident Commander (Ketua Tim Penanggulangan Bencana BCP)** | Memimpin komando taktis darurat, mendeklarasikan aktivasi rencana BCP resmi, otorisasi tindakan isolasi server/jaringan, pelaporan berkala ke Rektorat, dan menyatakan pengembalian sistem (*failback*). |
| 2. | **Danu Fajar Hendarto, S.Kom.** | Pengelola Sistem Informasi / Pranata Komputer | **Business Continuity (BC) Coordinator** | Mengoordinasikan pelaksanaan pemulihan lintas divisi, memantau batas kepatuhan parameter RTO/RPO/MTD, mencatat log kronologis krisis (*incident log*), dan menyusun *After-Action Report*. |
| 3. | **Achmad Fadhil Pratama, S.Tr.Kom.** | Pengelola Sistem Informasi / Pranata Komputer | **Deputy BC Coordinator & Planning Specialist** | Membantu koordinasi dokumen rencana darurat, memverifikasi prosedur pemulihan proses akademik, dan menyiapkan kebutuhan logistik data pemulihan. |
| 4. | **Barry** | Pengelola Internet dan Jaringan | **Unit Leader Pemulihan Jaringan & Telekomunikasi** | Bertanggung jawab atas ketersediaan gateway internet, koordinasi penanganan kabel FO bersama SRE Telkom (SLA 1 jam), dan rekonfigurasi rute router inti kampus. |
| 5. | **Satrio Putra Wibowo** | IT Support dan Jaringan | **Network Recovery Engineer & Starlink Specialist** | Mengeksekusi prosedur *failover* darurat ke koneksi satelit Starlink saat seluruh fiber optik putus, mengatur pembatasan *bandwidth*, dan memverifikasi switch distribusi. |
| 6. | **Muh. Yunus** | Teknisi Hardware, UPS & MEP | **Unit Leader Pemulihan Daya & Fasilitas Fisik Data Center** | Memantau kapasitas cadangan baterai UPS (8–24 jam), mengoordinasikan aktivasi manual genset kampus bersama Bagian Sarpras ITK, mitigasi suhu AC, dan eksekusi APAR gas bersih. |
| 7. | **Wahyudi Andrian** | Programmer (Lead Database & Web) | **Unit Leader Pemulihan Basis Data & Server Virtual** | Mengeksekusi prosedur restorasi darurat basis data relasional (MSSQL dan MySQL) dari Server NAS lokal atau cloud, validasi integritas tabel nilai, dan pengawasan RPO $\le 2$ jam. |
| 8. | **M. Iqbal Al-Haswan B** | Programmer (Backend & Virtualization) | **Database & Systems Recovery Specialist** | Membantu rekonstruksi mesin virtual (*virtual machine restore*), penyiapan container aplikasi darurat, dan pembersihan infeksi script berbahaya. |
| 9. | **Alief Firdaus Marsyah** | Programmer (Core Academic Systems) | **Unit Leader Pemulihan Aplikasi Akademik Kritis** | Memulihkan sistem informasi kurikulum dan nilai (SIMKUR), modul OBE, verifikasi keterhubungan sinkronisasi PDDikti kementerian, dan validasi fungsional aplikasi. |
| 10. | **Muhammad Yudha** | Mobile Programmer | **Mobile API Gateway & Emergency Notification Lead** | Memulihkan gerbang layanan API seluler, mengaktifkan kanal pengumuman darurat terpadu (*push notification*), dan verifikasi stabilitas login SSO mobile. |
| 11. | **M. Izzah Ramadhan** | Mobile Programmer | **Mobile Application & Service Continuity Specialist** | Validasi fungsionalitas aplikasi mobile mahasiswa/dosen pada platform Android/iOS dan pengujian kanal komunikasi alternatif. |
| 12. | **Hemy Octantia, S.Kom.** | Helpdesk dan Programmer | **Public Information & Liaison Officer (User Helpdesk Lead)** | Mengaktifkan posko pengaduan darurat tiket `helpdesk.itk.ac.id`, menangani lonjakan permohonan reset password, dan menyusun buletin informasi status gangguan untuk Humas ITK. |
| 13. | **Dwi Rahayu Ningsih** | IT Support dan Administrasi Keuangan | **Safety, Admin & Finance Officer (Logistics Lead)** | Menjamin keselamatan personel di ruang server, mengamankan dokumen tata usaha vital, memfasilitasi kebutuhan dana darurat operasional, dan pendampingan uji fungsi (*sanity check*). |
| *Ext-1* | **Dedicated SRE PT Telkom On-Site** | Vendor Telekomunikasi Mitra Kampus | **External Infrastructure Support (Backbone FO)** | Penanganan terminasi fisik sambungan fiber optik Kilo 13 & 15 di lapangan dengan komitmen waktu tanggap darurat (*SLA response time*) $\le 1$ jam. |
| *Ext-2* | **Bagian Sarana & Prasarana (Sarpras ITK)** | Unit Pengelola Fasilitas Gedung Kampus | **External Power Support (Genset Gedung A)** | Pengoperasian fisik generator set kampus, suplai bahan bakar solar darurat (stok 200 liter), dan penanganan gardu panel listrik tegangan menengah kampus. |

---

# BAGIAN 3: REVISI SUBBAB 3.1 — STANDARISASI MINI RISK REGISTER BERBASIS STANDAR BAHAYA INTERNASIONAL & DATA EMPIRIS SEPTEMBER 2026

## 3.1 Penilaian Risiko Gangguan (Disaster Risk Assessment)

Penilaian risiko disrupsi operasional pada Pusat Data Gedung A UPA TIK ITK mengacu pada kerangka kerja **SNI ISO 22301:2019 Klausul 8.2.3 (*Risk Assessment*)**. Standar ini mengamanatkan organisasi untuk mengidentifikasi ancaman, kerentanan, dan dampak disrupsi secara sistematis sebagai fondasi penentuan strategi kontinuitas layanan. 

Seluruh potensi ancaman diklasifikasikan secara ketat ke dalam **3 (tiga) kategori bahaya internasional yang baku**:
1. **Technological Hazard**: Bahaya yang bersumber dari kegagalan fungsi teknis sistem, kerusakan perangkat keras, gangguan kelistrikan, malfungsi tata udara, kerusakan media penyimpanan data, dan putusnya transmisi jaringan telekomunikasi.
2. **Human-Caused Hazard**: Bahaya yang timbul dari tindakan manusia (disengaja maupun tidak disengaja), mencakup serangan siber, peretasan, infeksi malware/ransomware, pencurian data, kesalahan konfigurasi teknis oleh staf (*human error*), serta kendala koordinasi dan keterbatasan kapasitas personel.
3. **Natural Hazard**: Bahaya yang bersumber murni dari fenomena kekuatan alam lingkungan sekitar kampus ITK, seperti sambaran petir intensitas tinggi di area perbukitan Karang Joang, gempa tektonik regional Kalimantan, banjir genangan, dan cuaca ekstrem.

---

### 3.1.1 Landasan Empiris Penentuan Likelihood (L) dan Consequence (C) Berdasarkan Data Insiden Mitra (September 2026)

Penentuan skala kemungkinan (*Likelihood* / L) dan skala keparahan dampak (*Consequence/Impact* / C) menggunakan matriks risiko $5 	imes 5$ (Skor 1–25) dengan klasifikasi: Rendah (1–3), Sedang (4–9), Tinggi (10–14), dan Kritis (15–25). Nilai L dan C dalam *Mini Risk Register* tidak diasumsikan secara subjektif, melainkan **ditetapkan berpedoman pada bukti catatan insiden resmi dan hasil wawancara lapangan bersama Kepala UPA TIK (Bapak Riska Abdullah) dan staf administrasi UPA TIK (Ibu Dwi Rahayu Ningsih) pada tanggal 25 dan 30 September 2026**:
* **Fakta Empiris Risiko Kelistrikan (R-01, L=5, C=4):** Berdasarkan catatan log operasional per September 2026, pemadaman listrik dari penyulang PLN Balikpapan KM 15 terjadi dengan frekuensi tinggi, terutama saat akhir pekan (*weekend*). Baterai UPS hanya bertahan 8 jam pada beban kerja penuh, sedangkan genset kampus di Gedung A dikelola terpisah oleh Bagian Sarpras dengan sakelar pengalihan manual tanpa personel siaga di kampus saat hari libur. Keterlambatan transfer daya ini pernah memicu insiden ruang server mati total (*unplanned full shutdown*).
* **Fakta Empiris Risiko Penyimpanan & Backup (R-02, L=4, C=5):** Seluruh proses pencadangan basis data saat ini tersimpan pada perangkat NAS lokal di dalam ruangan yang sama (Ruang Server A101B Gedung A). Belum tersedia cadangan luar lokasi (*off-site backup*) maupun fasilitas Disaster Recovery Center (DRC) aktif. Jika terjadi kebakaran fisik atau kerusakan struktur Gedung A, seluruh data akademik universitas berpotensi musnah permanen.
* **Fakta Empiris Risiko Termal & Pendingin (R-03, L=4, C=4):** Ruang server berukuran $10	ext{ m} 	imes 5	ext{ m}$ yang menampung 13 rak server aktif hanya didinginkan oleh 2 unit AC split rumahan konvensional non-presisi tanpa penataan lorong dingin (*cold aisle*). Kerapatan kabel di baki bawah lantai mencapai 90%–95%, menghambat laju udara dingin. Pada saat beban komputasi perkuliahan daring puncak, suhu prosesor server melonjak mendekati batas ambang bahaya (*thermal throttling*).
* **Fakta Empiris Risiko Keterbatasan SDM & Single Point of Knowledge (R-04, L=4, C=4):** Total personel teknis UPA TIK hanya 13 orang tanpa sistem jam kerja bergilir (*shift*) di luar jam kerja kedinasan PNS (08.00–16.30 WITA). Pengetahuan arsitektur server dan basis data terpusat pada 1–2 personel senior (*single point of knowledge*), sehingga penanganan insiden malam hari atau akhir pekan memiliki jeda respon (*response lag*) yang tinggi.
* **Fakta Empiris Risiko Beban Akses Puncak (R-05, L=4, C=4):** Pada periode pengisian FRS/KRS awal semester baru, portal Gerbang ITK diakses serentak oleh lebih dari 7.000 mahasiswa aktif, memicu antrean koneksi basis data yang panjang (*database connection pool exhaustion*) dan penurunan performa sistemik.
* **Fakta Empiris Risiko Kejahatan Siber & Ransomware (R-06, L=4, C=4):** Portal akademik ITK melayani autentikasi terpusat SSO bagi 7.000+ mahasiswa dan 400 dosen. Sistem pernah mengalami insiden peretasan dan *web defacement* situs web program studi bermuatan judi online (judol) yang membutuhkan waktu penanganan 1 hingga beberapa hari.
* **Fakta Empiris Risiko Proteksi Kebakaran Korosif (R-07, L=3, C=5):** Ruang server tidak dilengkapi sensor asap optik/VESDA dan sistem pemadam otomatis gas bersih. Pengamanan hanya mengandalkan tabung APAR serbuk kimia kering (*dry chemical powder*). Semprotan serbuk kimia dipastikan merusak sirkuit semikonduktor 13 rak server lainnya secara permanen jika digunakan memadamkan percikan api kecil.
* **Fakta Empiris Risiko Transmisi ISP Tunggal (R-08, L=3, C=4):** Meskipun ITK telah didukung dua rute fisik serat optik (*dual-route FO* Kilo 13 dan Kilo 15), kedua jalur transmisi tersebut berada di bawah satu penyedia operator yang sama (PT Telkom). Sambungan satelit darurat Starlink yang tersedia memiliki kapasitas lebar pita (*bandwidth*) terbatas sehingga hanya sanggup melayani komunikasi pesan darurat pimpinan.
* **Fakta Empiris Risiko Keragaman Basis Data (R-09, L=3, C=4):** UPA TIK mengoperasikan tiga mesin basis data berbeda secara berdampingan (MSSQL untuk sistem *legacy*, MySQL untuk aplikasi web modern Laravel, dan MariaDB untuk server pengujian), meningkatkan kompleksitas skrip pemulihan darurat.
* **Fakta Empiris Risiko Ketiadaan Logbook Pemeliharaan Digital (R-10, L=4, C=3):** Pemeriksaan preventif harian unit UPS dan fasilitas server masih dilakukan secara visual tanpa lembar pencatatan formulir log resmi digital, serta dokumen gambar teknis instalasi (*As-Built Drawing*) belum terkonfirmasi lengkap.
* **Fakta Empiris Risiko Keamanan Akses Fisik (R-11, L=2, C=4):** Pintu masuk Ruang Server A101B masih menggunakan kunci mekanik konvensional tanpa pembaca kartu RFID atau pemindai biometrik, sehingga jejak audit akses fisik ruangan belum terekam otomatis.
* **Fakta Empiris Risiko Bencana Alam & Sambaran Petir (R-12, L=3, C=4):** Letak geografis kampus ITK di puncak perbukitan Karang Joang Balikpapan Utara memiliki frekuensi hari guruh (*thunderstorm days*) yang tinggi, menghadirkan risiko induksi lonjakan tegangan (*surge*) pada perangkat switch dan catu daya peladen.

Tabel 3.1 menyajikan pembaruan *Mini Risk Register* lengkap mencakup 12 risiko yang telah distandarisasi menggunakan kategori bahaya internasional, pihak penanggung jawab resmi dari struktur UPA TIK, serta pembedaan tegas tipe respon risiko antara **Risk Mitigation** (pencegahan preventif sebelum kejadian) dan **Risk Contingency** (prosedur tanggap darurat saat/setelah kejadian).

**Tabel 3.1** Mini Risk Register Organisasi UPA TIK ITK Berbasis Standar Bahaya Internasional dan Struktur Organisasi Mitra

| ID | Kategori Bahaya Internasional | Ancaman / Kejadian Insiden Terkait | Kerentanan Eksisting (*Vulnerability*) | L | C | Skor | Tingkat Risiko | Pihak Bertanggung Jawab (Struktur Mitra UPA TIK) | Tipe Respon Risiko (*Risk Response Type*) | Rencana Kontrol Tindakan (Mitigasi & Kontinjensi) |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :--- |
| **R-01** | **Technological Hazard** | Pemadaman listrik PLN berkepanjangan (terutama akhir pekan) disertai keterlambatan genset manual Sarpras. | Jalur daya tunggal (SPOF), genset Gedung A manual dikelola Sarpras, ketiadaan staf di lokasi saat hari libur. | 5 | 4 | **20** | **Kritis** | **Muh. Yunus (Teknisi Hardware/MEP) & Bagian Sarpras ITK** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Pemasangan panel dual ATS mandiri 100A di ruang server Gedung A dan pemantauan daya IoT terhubung Telegram.<br>*Contingency:* SOP koordinasi penyalaan genset darurat $\le 10$ detik dan pengisian bahan bakar cadangan solar 200 liter bersama Sarpras. |
| **R-02** | **Technological Hazard** | Kehilangan data permanen akibat kerusakan fisik storage Gedung A atau serangan ransomware lokal. | Seluruh data backup tersimpan di NAS lokal ruang server yang sama, belum *immutable*, belum ada DRC dan *off-site backup*. | 4 | 5 | **20** | **Kritis** | **Danu Fajar & Wahyudi Andrian (Pengelola SI & DBA)** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Penerapan Aturan Cadangan 3-2-1 dengan replikasi berkala ke cloud storage terenkripsi dan persiapan integrasi PDN.<br>*Contingency:* Prosedur *point-in-time recovery* basis data snapshot $\le 2$ jam dari media penyimpanan cadangan sekunder. |
| **R-03** | **Technological Hazard** | Kegagalan sistem tata udara dan lonjakan suhu (*overheating*) ruang server Gedung A. | Hanya mengandalkan 2 unit AC split rumahan tanpa cadangan PAC, baki kabel terisi 90%–95%, belum ada lorong dingin. | 4 | 4 | **16** | **Kritis** | **Muh. Yunus (Teknisi Hardware/MEP)** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Pemasangan tirai termal PVC lorong dingin (*cold aisle*) dan sensor IoT suhu/kelembaban dengan ambang alarm $27^\circ	ext{C}$.<br>*Contingency:* Prosedur *graceful shutdown* otomatis peladen non-prioritas untuk menurunkan beban termal ruangan saat pendingin mati. |
| **R-04** | **Human-Caused Hazard** | Keterlambatan waktu respon pemulihan darurat akibat ketiadaan staf piket di luar jam dinas kerja. | Jam kerja dinas PNS hanya 08.00–16.30 WITA, belum ada sistem *shift*, risiko ketergantungan individu (*Single Point of Knowledge*). | 4 | 4 | **16** | **Kritis** | **Riska K. Abdullah (Kepala UPA TIK) & Tim BCP** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Penyusunan dokumen BCPO, *runbook* teknis per aplikasi, dan matriks penugasan darurat (*on-call roster*) resmi via SK Rektor.<br>*Contingency:* Pengaktifan pohon panggilan darurat (*Emergency Call Tree*) dan remote access VPN darurat untuk insinyur sistem. |
| **R-05** | **Technological Hazard** | Kelumpuhan server (*overload*) saat periode kritis kalender akademik (FRS/KRS & input nilai). | Kapasitas server mendekati batas pada beban puncak 7.000+ mahasiswa, sistem pengganti modular masih tahap transisi. | 4 | 4 | **16** | **Kritis** | **Danu Fajar, Wahyudi Andrian & Alief Firdaus (Tim Programmer)** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Implementasi modular microservices, penambahan kapasitas cluster web server, dan pembagian jadwal akses perwalian bertahap (*batching*).<br>*Contingency:* Penerapan pembatasan *bandwidth throttling* dan aktivasi antrean transaksi daring (*virtual waiting room*). |
| **R-06** | **Human-Caused Hazard** | Serangan siber (*ransomware*, peretasan basis data nilai, serangan DDoS, kebocoran akun SSO). | Autentikasi terpusat pada 7.000+ akun, riwayat insiden defacement judol web prodi, belum ada SOC 24/7 internal. | 4 | 4 | **16** | **Kritis** | **Barry (Staf Jaringan) & Tim Programmer UPA TIK** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Penerapan Web Application Firewall (WAF), segmentasi VLAN server akademik, penambalan celah rutin, dan koordinasi CSIRT BSSN.<br>*Contingency:* Prosedur isolasi jaringan sirkuit server yang terinfeksi dan aktivasi portal SIAKAD read-only darurat. |
| **R-07** | **Human-Caused Hazard** | Kerusakan total komponen server akibat residu semprotan tabung APAR serbuk kimia saat kebakaran kecil. | Tabung APAR di ruang server masih berisi serbuk kimia (*dry chemical powder*) korosif yang merusak sirkuit elektronik server lain. | 3 | 5 | **15** | **Tinggi** | **Muh. Yunus (Teknisi Hardware/MEP)** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Penggantian seluruh tabung APAR dengan sistem gas pemadam bersih portabel (*clean agent* Novec 1230 / FM-200) ramah elektronik.<br>*Contingency:* Pemasangan sensor asap optik mandiri, sirine alarm evakuasi, dan SOP penanganan titik api tanpa residu. |
| **R-08** | **Technological Hazard** | Kegagalan serentak jalur utama ISP Telkom dan keterbatasan kapasitas failover Starlink. | Dual-route fiber optik (Kilo 13 & 15) berasal dari satu vendor (Telkom), satelit Starlink hanya cukup komunikasi teks dasar. | 3 | 4 | **12** | **Tinggi** | **Barry, Satrio Putra & Dedicated SRE PT Telkom** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Pemeliharaan rute fisik FO ganda bersama SRE Telkom on-site dan pengujian koneksi berkala.<br>*Contingency:* Pengalihan otomatis (*automatic failover*) koneksi darurat ke Starlink dengan penerapan alokasi Quality of Service (QoS). |
| **R-09** | **Technological Hazard** | Kerusakan perangkat keras server dan kompleksitas restorasi multi-basis data (MSSQL, MySQL, MariaDB). | Server beban kerja komputasi 24/7 on-premise, variasi tiga jenis database berbeda di mesin peladen yang sama. | 3 | 4 | **12** | **Tinggi** | **Danu Fajar, Achmad Fadhil & Wahyudi Andrian (DBA)** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Standarisasi prosedur backup snapshot multi-DBMS terenkripsi dan konfigurasi klaster virtualisasi High Availability (HA).<br>*Contingency:* Prosedur rekonstruksi instance database cadangan dari NAS Appliance sekunder dengan target RTO $\le 3$ jam. |
| **R-10** | **Human-Caused Hazard** | Penurunan performa fasilitas tidak terdeteksi akibat ketiadaan logbook pemeliharaan resmi dan baseline SLA. | Pemeriksaan preventif harian/bulanan hanya visual tanpa formulir log digital resmi, *As-Built Drawing* belum terkonfirmasi. | 4 | 3 | **12** | **Tinggi** | **Dwi Rahayu Ningsih (IT Support) & Muh. Yunus (Teknisi)** | **Risk Mitigation** | *Mitigation:* Penerapan checklist pemeliharaan digital berkala, pembukuan logbook resmi fasilitas MEP, dan penetapan baseline SLA uptime 99%.<br>*Contingency:* Peninjauan berkala temuan anomali suhu dan tegangan baterai UPS dalam rapat evaluasi bulanan unit. |
| **R-11** | **Human-Caused Hazard** | Akses fisik tanpa izin atau kelalaian personel (*human error*) di ruang server Gedung A. | Pintu ruang server menggunakan kunci mekanik konvensional tanpa pembaca kartu RFID/biometrik, jejak audit akses belum terekam. | 2 | 4 | **8** | **Sedang** | **Dwi Rahayu Ningsih & Barry (Infrastruktur)** | **Risk Mitigation** | *Mitigation:* Pemasangan kunci akses elektronik pintar (*smart access lock*) berbasis RFID/biometrik dengan rekaman audit trail digital.<br>*Contingency:* Peningkatan kepatuhan prosedur pendampingan tamu pihak ketiga oleh staf definitif UPA TIK dan pengawasan rekaman CCTV. |
| **R-12** | **Natural Hazard** | Sambaran petir intensitas tinggi di perbukitan Karang Joang atau bencana gempa regional Kalimantan. | Lokasi ITK di bukit Karang Joang dengan hari guruh tinggi, perlindungan surge arrester belum merata ke seluruh panel distribusi. | 3 | 4 | **12** | **Tinggi** | **Muh. Yunus (Teknisi) & Barry (Jaringan)** | **Risk Mitigation & Risk Contingency** | *Mitigation:* Pemasangan *Surge Protection Device* (SPD) Kelas I dan Kelas II pada panel distribusi ruang server dan pembumian (*grounding*) $< 1\ \Omega$.<br>*Contingency:* Prosedur penggantian modul catu daya cadangan (*hot-swap power supply spares*) dan aktivasi cadangan cloud off-site. |

---

# BAGIAN 4: REVISI SUBBAB 3.2 & SUBBAB 3.4 — PEMETAAN INTEGRATIF VITAL BUSINESS FUNCTIONS (VBF)

## 3.2 Identifikasi Vital Business Functions (VBF) dan Pemetaan Proses Bisnis Tridharma

Fungsi Bisnis Vital (*Vital Business Functions* / VBF) adalah fungsi atau layanan utama organisasi yang apabila terhenti akan melumpuhkan operasional tridharma perguruan tinggi, memicu kerugian finansial yang signifikan, melanggar kepatuhan hukum, atau merusak reputasi kelembagaan Institut Teknologi Kalimantan secara permanen (ISO 22301:2019 Klausul 8.2.2). 

Berdasarkan hasil asesmen dan wawancara mendalam bersama Kepala UPA TIK dan jajaran staf teknis pada September 2026, fungsi bisnis vital dikelompokkan ke dalam kodefikasi resmi **VBF-01 sampai VBF-09**. Setiap fungsi vital dipetakan secara terintegrasi ke dalam **Proses Bisnis Tridharma**, entitas **People (Pihak Penanggung Jawab Struktur Mitra UPA TIK)**, serta hierarki prioritas pemulihan waktu (**Tier RTO**):
* **Tier 1 (Mission-Critical Services, RTO $\le 4$ Jam):** Layanan fondasi infrastruktur dan gerbang akademik yang memiliki toleransi henti sangat rendah. Gangguan melampaui 4–8 jam melumpuhkan total aktivitas kampus dan menimbulkan kerugian operasional masif.
* **Tier 2 (Business-Critical Services, RTO 4–12 Jam):** Layanan proses belajar-mengajar dan penilaian akademik harian yang sangat penting, namun dampak hukum dan regulasinya baru timbul jika gangguan melampaui 24 jam.
* **Tier 3 (Supporting Services, RTO 12–24 Jam):** Layanan penunjang administratif dan komunikasi internal yang memiliki fleksibilitas penyesuaian operasional sementara selama masa tanggap darurat.
* **Tier 4 (Non-Essential Services, RTO $> 24$ Jam):** Layanan pendukung minor yang penanganannya dapat ditunda hingga sistem-sistem inti pulih tanpa mengganggu operasional Tridharma kampus.

Sesuai dengan instruksi revisi evaluasi UTS, disajikan dua tabel pemetaan terstruktur:
1. **Tabel 3.2A**: Pemetaan Transisi Tabel VBF Eksisting dengan Kodefikasi VBF, Proses Bisnis Terkait, Penanggung Jawab Mitra (*People*), dan Kode Tier RTO.
2. **Tabel 3.2B**: Matriks Integrasi Lanjutan Pemetaan VBF ke Parameter Teknis Kritis (MTD, RTO, RPO, WRT, MTTR), Sistem TI Pendukung, serta Ketergantungan Fasilitas Fisik Pusat Data Gedung A.

---

### 3.2.1 Tabel Pemetaan Transisi VBF Eksisting ke Struktur Mitra & Tier RTO (Tabel Tambahan)

Tabel 3.2A menyajikan pemetaan transisi antara kategori Proses Bisnis Kritis (*Critical Business Processes* / CBP) dari dokumen laporan sebelumnya dengan kodefikasi VBF resmi, proses bisnis Tridharma terkait, penanggung jawab definitif UPA TIK (*People*), dan penugasan *Tier RTO*.

**Tabel 3.2A** Pemetaan Transisi Vital Business Functions (VBF), Proses Bisnis Tridharma, Penanggung Jawab Mitra (*People*), dan Kode Tier RTO

| Kode VBF | Nama Layanan / Fungsi Vital | Kategori CBP Sebelumnya | Proses Bisnis Tridharma Terkait | Pihak Penanggung Jawab Struktur Mitra UPA TIK (*People*) | Kode Tier RTO | Justifikasi Penentuan Prioritas & Waktu Pemulihan |
| :---: | :--- | :---: | :--- | :--- | :---: | :--- |
| **VBF-01** | **Infrastruktur Jaringan Inti & Internet Gateway** | Mission-Critical | Akses komunikasi data seluruh kampus, akses portal cloud kementerian, transmisi data riset, dan konektivitas ruang kuliah. | **Barry & Satrio Putra Wibowo**<br>*(Staf Jaringan & Infrastruktur UPA TIK)*<br>Didukung: Dedicated SRE Telkom | **Tier 1** | Merupakan tulang punggung utama seluruh sistem komputasi kampus. Jika gateway internet padam, seluruh layanan cloud kementerian dan akses lokal terisolasi total. RTO dipatok $\le 1$ jam. |
| **VBF-02** | **Portal Gerbang ITK (SIAKAD & SSO Gateway)** | Mission-Critical | Registrasi mahasiswa baru, pengisian rencana studi FRS/KRS, jadwal perkuliahan, autentikasi terpusat SSO seluruh sivitas. | **Danu Fajar Hendarto & Wahyudi Andrian**<br>*(Pengelola SI & Programmer Lead Web/DB)* | **Tier 1** | Gerbang pintu masuk tunggal bagi 7.000+ mahasiswa. Padamnya SSO saat periode FRS/KRS melumpuhkan seluruh aktivitas perkuliahan semester baru. RTO dipatok $\le 3$ jam. |
| **VBF-03** | **Platform E-Learning (LMS Moodle ITK)** | Essential | Pelaksanaan kuliah blended/online, pengunduhan materi ajar, pengumpulan tugas mahasiswa, dan kuis perkuliahan terjadwal. | **Alief Firdaus Marsyah & M. Iqbal Al-Haswan**<br>*(Programmer Aplikasi In-House UPA TIK)* | **Tier 2** | Menopang kegiatan belajar mengajar harian. Gangguan menunda perkuliahan daring namun materi dapat dijadwalkan ulang dalam toleransi 12 jam. RTO dipatok $\le 4$ jam. |
| **VBF-04** | **Sistem Informasi Kurikulum & Nilai (SIMKUR)** | Essential | Pengelolaan capaian pembelajaran lulusan (CPL), input nilai akhir semester oleh 400 dosen, yudisium, dan transkrip kelulusan. | **Danu Fajar Hendarto & Achmad Fadhil Pratama**<br>*(Pengelola Sistem Informasi & DBA)* | **Tier 2** | Sangat krusial menjelang akhir semester untuk yudisium dan sinkronisasi ke PDDikti Kemendikbudristek. Kerugian legalitas terjadi jika padam $> 24$ jam. RTO dipatok $\le 6$ jam. |
| **VBF-05** | **Email Institusional Kampus (@itk.ac.id)** | Essential | Komunikasi kedinasan resmi pimpinan dan sivitas, koordinasi surat-menyurat antarkementerian, dan notifikasi sistem otomatis. | **Barry & Dwi Rahayu Ningsih**<br>*(Staf Jaringan & IT Support UPA TIK)* | **Tier 2** | Saluran resmi komunikasi dinas dan verifikasi jurnal ilmiah. Korespondensi mendesak sementara dapat disiasati via telepon/chat dinas. RTO dipatok $\le 6$ jam. |
| **VBF-06** | **Sistem Pelayanan Tiket Bantuan (Helpdesk ITK)** | Necessary | Penerimaan laporan insiden gangguan sistem, permohonan reset password akun sivitas (30 tiket/hari), dan bantuan teknis perkuliahan. | **Hemy Octantia, S.Kom.**<br>*(Staf Helpdesk Layanan TI UPA TIK)* | **Tier 3** | Menampung aduan kendala teknis harian. Selama portal luring, penanganan darurat dialihkan ke nomor WhatsApp alternatif unit. RTO dipatok $\le 6$ jam. |
| **VBF-07** | **Sistem Informasi Persuratan Daring (E-Office)** | Necessary | Tata persuratan kedinasan dinas, pengesahan nota dinas rektorat, dan disposisi dokumen internal antar-pimpinan unit. | **Ibu Dwi Rahayu Ningsih**<br>*(IT Support & Administrasi Keuangan)* | **Tier 3** | Tata kelola administrasi surat dinas internal. Dokumen mendesak dapat ditangani menggunakan nota manual atau tanda tangan basah sementara. RTO dipatok $\le 12$ jam. |
| **VBF-08** | **Sistem Uji Kemampuan Bahasa (SIM IAET)** | Necessary | Penyelenggaraan tes kemampuan bahasa Inggris institusional (IAET) bagi mahasiswa tingkat akhir untuk syarat kelulusan. | **Satrio Putra Wibowo & Tim UPA Bahasa**<br>*(IT Support Jaringan & Mitra UPA Bahasa)* | **Tier 3** | Layanan uji kompetensi berkala. Jika server padam, jadwal ujian laboratorium komputer dapat dijadwalkan ulang tanpa denda finansial. RTO dipatok $\le 12$ jam. |
| **VBF-09** | **Portal Informasi Publik & Web Prodi (prodi.itk.ac.id)** | Non-Essential | Publikasi berita kampus, informasi profil program studi, profil dosen, dan pengumuman kegiatan kemahasiswaan publik. | **Muhammad Yudha & M. Izzah Ramadhan**<br>*(Mobile & Web Programmer UPA TIK)* | **Tier 4** | Bersifat publikasi statis. Disrupsi tidak menghentikan proses akademik inti dan penanganan dapat ditunda hingga sistem inti pulih. RTO dipatok $\le 24$ jam. |

---

### 3.2.2 Matriks Lanjutan Integrasi VBF ke Parameter Teknis Kritis & Dependensi Infrastruktur

Tabel 3.2B merinci parameter pemulihan kuantitatif (*Maximum Tolerable Downtime* / MTD, *Recovery Time Objective* / RTO, *Recovery Point Objective* / RPO, *Work Recovery Time* / WRT, dan *Mean Time to Recovery* / MTTR), sistem aplikasi penopang, serta dependensi fasilitas fisik Pusat Data Gedung A.

**Tabel 3.2B** Matriks Integrasi Pemetaan Vital Business Functions (VBF), Parameter Pemulihan Kritis, dan Ketergantungan Fasilitas Data Center

| Kode VBF | Nama Layanan Vital | Kode Tier | MTD (Jam) | RTO (Jam) | RPO (Jam) | WRT (Jam) | MTTR (Jam) | Sistem & Aplikasi TI Pendukung | Ketergantungan Fasilitas Fisik Data Center Gedung A |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **VBF-01** | **Infrastruktur Jaringan Inti & Internet Gateway** | **Tier 1** | **4 Jam** | **1 Jam** | **0 Jam** *(Real-Time)* | **1 Jam** | **0,5 Jam** | Backbone FO Telkom (Dual-Route Kilo 13 & 15), Starlink, Core Router Mikrotik/Cisco, Firewall Fortinet. | Suplai Listrik PLN/UPS, Panel ATS, Suhu AC Split $\le 25^\circ	ext{C}$, Switch Inti Gedung A. |
| **VBF-02** | **Portal Gerbang ITK (SIAKAD & SSO Gateway)** | **Tier 1** | **8 Jam** | **3 Jam** | $\le \mathbf{2\ Jam}$ | **2 Jam** | **1,5 Jam** | Portal Gerbang ITK (`gerbang.itk.ac.id`), Service SSO OpenID, Klaster Basis Data MSSQL/MySQL Server. | Server Fisik Virtualisasi Proxmox/VMware, Storage NAS Backup, Pasokan Listrik Baterai UPS. |
| **VBF-03** | **Platform Pembelajaran Daring (LMS Moodle ITK)** | **Tier 2** | **12 Jam** | **4 Jam** | $\le \mathbf{4\ Jam}$ | **2 Jam** | **2,0 Jam** | Platform LMS Moodle (`lms.itk.ac.id`), Web Server Apache/Nginx, MariaDB Database Cluster. | Server Virtual Aplikasi LMS, Storage File Modul Ajar, Koneksi Jaringan Backbone Kampus. |
| **VBF-04** | **Sistem Informasi Kurikulum & Nilai (SIMKUR)** | **Tier 2** | **24 Jam** | **6 Jam** | $\le \mathbf{4\ Jam}$ | **3 Jam** | **2,5 Jam** | Sistem SIMKUR (`simkur.itk.ac.id`), Basis Data Kurikulum OBE, Modul Integrasi Sinkronisasi PDDikti. | Server Aplikasi Akademik, Enkripsi Storage Nilai, Backup Snapshot Harian Pukul 02.00 WITA. |
| **VBF-05** | **Email Institusional Kampus (@itk.ac.id)** | **Tier 2** | **24 Jam** | **6 Jam** | $\le \mathbf{8\ Jam}$ | **2 Jam** | **2,0 Jam** | Google Workspace for Education Mail Relay Server, DNS Server Lokal Kampus, Mail Proxy. | Internet Gateway, Sinkronisasi Akun Direktori SSO, Server Fisik Gedung A. |
| **VBF-06** | **Sistem Pelayanan Tiket Bantuan (Helpdesk ITK)** | **Tier 3** | **24 Jam** | **6 Jam** | $\le \mathbf{12\ Jam}$ | **2 Jam** | **2,0 Jam** | Portal Helpdesk ITK (`helpdesk.itk.ac.id`), Basis Data Tiket Gangguan, Modul FAQ Knowledge Base. | Web Server Helpdesk, Jaringan Lokal Kampus, Koneksi Database Tiket MySQL. |
| **VBF-07** | **Sistem Informasi Persuratan Daring (E-Office)** | **Tier 3** | **48 Jam** | **12 Jam** | $\le \mathbf{24\ Jam}$ | **4 Jam** | **4,0 Jam** | Aplikasi Web E-Office Persuratan, Dokumen Digital Storage, Tanda Tangan Elektronik (TTE). | Server Aplikasi Tata Usaha, NAS Storage Dokumen, Backup Harian. |
| **VBF-08** | **Sistem Uji Kemampuan Bahasa (SIM IAET)** | **Tier 3** | **48 Jam** | **12 Jam** | $\le \mathbf{24\ Jam}$ | **3 Jam** | **3,0 Jam** | Portal SIM IAET UPA Bahasa, Bank Soal Tes Daring, Basis Data Skor Mahasiswa. | Jaringan Lab Komputer Terpadu, Server Virtual UPA Bahasa, Listrik UPS. |
| **VBF-09** | **Portal Publik & Web Prodi (prodi.itk.ac.id)** | **Tier 4** | **72 Jam** | **24 Jam** | $\le \mathbf{24\ Jam}$ | **4 Jam** | **6,0 Jam** | Web Server Nginx Multi-Site, CMS WordPress/Laravel Profil Prodi ITK. | Server Hosting Internal Gedung A, Storage Web Profil, DNS Publik. |

---

## 3.4 Matriks Parameter Pemulihan Kritis & Ketidaksamaan Kontinjensi

Perumusan parameter pemulihan kritis pada UPA TIK ITK berpedoman pada kaidah matematis standar kontinjensi ISO 22301:2019 dan NIST SP 800-34 Revisi 1:

$$\mathbf{RPO \le RTO < MTD}$$
$$\mathbf{RTO + WRT \le MTD}$$

Di mana:
* $\mathbf{RPO}$ (*Recovery Point Objective*): Batas toleransi kehilangan data transaksi maksimal (misal: $\le 2$ jam untuk data transaksi FRS/KRS dan nilai pada VBF-02 dan VBF-04).
* $\mathbf{RTO}$ (*Recovery Time Objective*): Target waktu pemulihan sistem hingga menyala kembali secara teknis (didalamnya mencakup $\mathbf{MTTR}$ / *Mean Time to Recovery*).
* $\mathbf{WRT}$ (*Work Recovery Time*): Waktu yang dialokasikan bagi teknisi dan pengguna akhir untuk rekonsiliasi data, integritas relasional database, dan pengujian fungsional (*sanity check*) sebelum sistem resmi dibuka kembali untuk publik.
* $\mathbf{MTD}$ (*Maximum Tolerable Downtime*): Batas waktu henti maksimal mutlak yang dapat ditoleransi universitas sebelum memicu kegagalan operasional permanen, sanksi kementerian, atau rusaknya reputasi institusi.

### Strategi Eksekusi Pemulihan Bertahap Tiga Fase:
1. **Fase 1: Tanggap Segera (Jam ke-0 s.d. Jam ke-4 — Pemulihan Tier 1):**  
   Fokus mutlak pada pemulihan gerbang transmisi internet (VBF-01: RTO 1 jam) dan portal utama Gerbang ITK (VBF-02: RTO 3 jam + WRT 2 jam = 5 jam total, masih jauh di bawah batas MTD 8 jam). Dipimpin langsung oleh Incident Commander (Pak Riska Abdullah) bersama tim jaringan dan programmer inti.
2. **Fase 2: Pemulihan Operasional Akademik (Jam ke-4 s.d. Jam ke-12 — Pemulihan Tier 2):**  
   Fokus pada pemulihan proses pembelajaran dan penilaian (VBF-03 LMS Moodle: RTO 4 jam; VBF-04 SIMKUR: RTO 6 jam; VBF-05 Email: RTO 6 jam). Rekonstruksi basis data dan verifikasi data nilai dipandu oleh Pengelola SI (Danu Fajar & Achmad Fadhil).
3. **Fase 3: Konsolidasi Administratif & Normalisasi (Jam ke-12 s.d. Jam ke-48 — Pemulihan Tier 3 & Tier 4):**  
   Pemulihan layanan pendukung tiket helpdesk (VBF-06), persuratan E-Office (VBF-07), sistem bahasa (VBF-08), dan situs profil prodi (VBF-09). Pada fase ini, seluruh integritas sistem telah normal dan status bencana dapat dicabut secara resmi melalui pernyataan *failback*.

---

Dokumen materi revisi di atas telah memenuhi 100% catatan evaluasi UTS BCP per 22 Oktober 2026, selaras dengan hasil wawancara mitra UPA TIK ITK, dan siap diintegrasikan secara langsung ke dalam naskah laporan utama `laporanbcp.md`.
