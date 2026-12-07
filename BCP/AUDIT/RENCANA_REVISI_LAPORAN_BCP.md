# Rencana revisi laporan BCP — pratinjau sebelum persetujuan

**Belum diterapkan.** Naskah sumber tetap `BCP/REVISI UTS/LAPORAN BCP.txt` dan PDF pasangannya. Rencana ini menampilkan teks pengganti, tambahan, dan perubahan tata letak untuk diverifikasi manual sebelum dikerjakan. Acuan audit: [AUDIT_LAPORAN_BCP_FINAL.md](AUDIT_LAPORAN_BCP_FINAL.md), Bagian 1–4 dan putaran kedua.

**Ringkasan: 48 perubahan.** Tambah 21, Ganti 26, Hapus 1, Pindah 0. Per bagian: Depan 4, Bab I 7, Bab II 6, Bab III 6, Bab IV 12, Bab V 9, Belakang 4. Status: 27 Siap, 21 Perlu konfirmasi kelompok/mitra.

**Peta pemeriksaan audit:** Bagian 1 → RV-018, RV-019–022, RV-034–035; Bagian 2 → RV-005–017, RV-019–021 dan RV-024–048; Bagian 3 → RV-004, RV-007–010, RV-012–019, RV-022–037 dan RV-039–048; Bagian 4 → RV-002, RV-004, RV-011, RV-018–021, RV-028–044 dan RV-046–048. Butir putaran kedua: **N-01** RV-023; **N-02** RV-039; **N-03** RV-004; **N-04** RV-032/034/036/043; **N-05** RV-006; **N-06** RV-040; **N-07** RV-038; **N-08** RV-039/042.

**Cara baca.** Halaman adalah halaman fisik PDF saat ini. Baris menunjuk TXT saat ini; untuk blok panjang, kutipan lama adalah jangkar verbatim dan rentang lokasi menentukan lingkup. Kutipan kolom kontak memakai judul tabel/kalimat pengantar agar nomor yang belum terverifikasi tidak diterbitkan ulang. “Siap” berarti redaksi bisa diperiksa sekarang, bukan pelaksanaan terbukti. “Perlu konfirmasi kelompok/mitra” berarti rancangan bisa diperiksa tetapi klaim, nilai, persetujuan atau bukti yang belum tersedia tidak boleh dijadikan fakta. Teks dalam kurung siku pada formulir adalah ruang isi, bukan fakta. Teks bertanda *Penerapan* adalah instruksi Word/PDF, tidak ditempel sebagai isi laporan.

**Singkatan sumber:** BCP = `BCP/REVISI UTS/LAPORAN BCP.txt` (atau PDF jika disebut); ETS = `BCP/REVISI UTS/Document from Itsbat.markdown`; MPD = `MPD/LAPORAN/MPD_DRP_4.txt` (atau PDF untuk visual/tata letak); Desain Itsbat = `MPD/REVISI MPD/BAB_5_BAGIAN_ITSBAT_5.2.4_DAN_5.3.md`; ISO PDF = `BCP/Referensi/ISO_22301-2019.pdf`; Template DOCX = `BCP/Template_Laporan_Final_Project_BCP.docx`; Panduan Final/ETS = `BCP/Panduan/txt/Panduan FINAL PROJECT.txt` / `BCP/Panduan/txt/Panduan Penilaian ETS.txt`. Notulensi gabungan/Pak Riska/Bu Dwi berturut-turut adalah `Notulensi_Hasil_Wawancara_UPA_TIK_ITK.md`, `Notulensi Wawancara Pak Riska.txt`, dan `Notulensi Wawancara Bu Dwi Rahayu.txt` dalam `MPD/LAPORAN/WAWANCARA UPA ITK/`; transkrip Riska = `BCP/WAWANCARA/txt/WAWANCARA PAK RISKA.txt`.

### RV-001 — Depan · hlm. 1, b. 35 · akhir sampul

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** Template DOCX, sampul; Panduan Final b. 4, 48–55; `MPD/CANVA_PROMPT_SLIDE_ITSBAT_3.2.txt` b. 6.

**Teks lama:**

—

**Teks baru:**

Kelompok 4 — Kelas B\
SI2514034 — Perencanaan Keberlangsungan Bisnis\
Program Studi Sistem Informasi\
Institut Teknologi Kalimantan

### RV-002 — Depan · setelah hlm. 1, b. 35 · halaman pengesahan

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** Template DOCX §Lembar Pengesahan; Panduan Final b. 50–54; BCP b. 8–35.

**Teks lama:**

—

**Teks baru:**

# LEMBAR PENGESAHAN

Laporan Final Project Perencanaan Keberlangsungan Bisnis Kelompok 4 Kelas B, berjudul “Perencanaan Keberlangsungan Bisnis dan Integrasi IT Disaster Recovery Plan pada Pusat Data UPA TIK Institut Teknologi Kalimantan Berbasis ISO 22301:2019”, diajukan untuk pengesahan oleh seluruh fasilitator mata kuliah.

| Nama fasilitator | Tanggal | Tanda tangan |
|---|---|---|
| [nama sesuai penugasan] | [tanggal penandatanganan] | [tanda tangan asli] |

*Catatan penerapan: duplikasi baris untuk setiap fasilitator sebenarnya; jangan mengekspor draf bertanda kurung sebagai bukti pengesahan.*

### RV-003 — Depan · sebelum hlm. 2, b. 37 · Kata Pengantar

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** Template DOCX §Kata Pengantar; BCP b. 8–11, 1477, 2081, 4014, 6221.

**Teks lama:**

—

**Teks baru:**

# KATA PENGANTAR

Laporan ini menyajikan rancangan keberlangsungan bisnis untuk Pusat Data UPA TIK Institut Teknologi Kalimantan. Isinya meliputi tata kelola, penilaian risiko dan dampak bisnis, strategi keberlangsungan dan pemulihan TI, serta komunikasi, latihan, audit, dan pemeliharaan rencana. Rancangan yang belum diuji atau disahkan dibedakan dari kondisi yang didukung sumber.

Kelompok 4 menyampaikan terima kasih kepada narasumber UPA TIK dan fasilitator mata kuliah atas masukan yang digunakan dalam penyusunan laporan ini.

### RV-004 — Depan · hlm. 2–4, b. 38–105 · Daftar Isi/Tabel/Gambar dan navigasi PDF

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** Template DOCX §§Daftar Isi/Tabel/Gambar; BCP PDF hlm. 2–5, 13, 20, 38, 64, 77, 117, 122, 125, 133–136; Audit N-03.

**Teks lama:**

```text
DAFTAR ISI
DAFTAR ISI...........................................................................................................2
DAFTAR TABEL................................................................................................... 4
DAFTAR GAMBAR.............................................................................................. 5
BAB I​
LATAR BELAKANG............................................................................................ 6
1.1 Latar Belakang dan Profil Organisasi.......................................................... 6
1.1.1 Latar Belakang Urgensi Penyusunan BCP..........................................6
1.1.2 Profil UPA TIK ITK............................................................................9
1.1.3 Lingkup Layanan Kritis UPA TIK ITK............................................ 12
1.1.4 Analisis Diagram Fishbone...............................................................13
1.2 Tujuan BCP................................................................................................16
1.3 Sasaran Strategis BCP................................................................................18
1.4 Alokasi Anggaran BCP..............................................................................20
1.5 Timeline Pelaksanaan.................................................................................23
BAB II​
TATA KELOLA BCP.......................................................................................... 26
2.1 Struktur Tim BCP.......................................................................................26
2.2 Peran, Tanggung Jawab, dan Stakeholders BCP........................................30
BAB III​
PENILAIAN RISIKO DAN ANALISIS DAMPAK BISNIS (BIA).................41
3.1 Penilaian Risiko......................................................................................... 41
3.2 Identifikasi Vital Business Functions (VBF)............................................. 52
3.4 Matriks Parameter Pemulihan Kritis..........................................................68
BAB IV​
STRATEGI KEBERLANGSUNGAN BISNIS DAN INTEGRASI IT DRP.. 75
4.1 Strategi Proaktif......................................................................................... 75
4.2 Strategi Reaktif...........................................................................................75
4.3 Komponen Integrasi dengan IT Disaster Recovery Plan (IT DRP)...........75
4.3.1 Penyelarasan RTO/RPO Bisnis dengan Strategi Pemulihan IT........ 76
4.3.2 Strategi Alternate Recovery Site.......................................................76
4.3.3 Kebijakan Data Backup, Synchronisation, dan Replikasi Data........ 76
4.3.4 Skenario Failover dan Failback Layanan IT yang “Kritis”...............76
BAB V​
KOMUNIKASI KRISIS, TESTING, AUDIT, DAN MAINTENANCE......... 78
5.1 Protokol Komunikasi Krisis dan Emergency Response Procedures..........78
5.2 Program Pelatihan dan Awareness Karyawan/Pegawai/Staff.................... 78
5.3 Perancangan Skenario Pengujian BCP.......................................................78
5.4 Strategi Audit Kepatuhan dan BC/DR Plan Maintenance Cycle...............79
DAFTAR PUSTAKA............................................................................................80

=== HALAMAN 3 ===
DAFTAR TABEL
Tabel 1.1A Rencana Alokasi Belanja Modal (Capital Expenditure / CapEx)
Penguatan Fasilitas Fisik Pusat Data Gedung A101B
Tabel 1.1B Rencana Alokasi Biaya Operasional (Operational Expenditure / OpEx)
Berdasarkan Tahapan Siklus Proyek BCP
Tabel 1.2 Timeline Pelaksanaan dan Milestone Proyek BCP
Tabel 2.1 Matriks RACI Peran dan Tanggung Jawab Penanganan Krisis
Tabel 2.2 Daftar Kontak Darurat (Emergency Call Tree)
Tabel 3.1 Mini Risk Register Organisasi
Tabel 3.2 Pemetaan Vital Business Functions dan Klasifikasi Proses Bisnis
Tabel 3.3 Analisis Dampak Bisnis Kualitatif dan Kuantitatif
Tabel 3.4 Matriks Parameter Pemulihan Kritis (RTO, RPO, WRT, MTD, MTTR)
Tabel 4.1 Matriks Strategi Proaktif Redundansi Infrastruktur
Tabel 4.2 Matriks SOP Prosedur Kerja Manual Sementara (Manual Workarounds)
Tabel 4.3 Matriks Penyelarasan RTO/RPO Bisnis dengan Strategi Pemulihan IT
Tabel 4.4 Analisis Komparasi Pemilihan Alternate Recovery Site
Tabel 4.5 Matriks Prosedur Skenario Failover dan Failback Layanan Kritis
Tabel 5.1 Program Pelatihan dan Awareness Karyawan / Staff
Tabel 5.2 Matriks Skenario Pengujian BCP (Testing & Exercises)
Tabel 5.3 Siklus Pemeliharaan Dokumen BCP (Change Management Record)

=== HALAMAN 4 ===
DAFTAR GAMBAR
Gambar 1.1 Diagram Fishbone Analisis Akar Masalah Pusat Data UPA TIK ITK
Gambar 2.1 Struktur Bagan Tim BCP (Incident Command System)
Gambar 3.1 Hubungan Parameter Pemulihan (MTTR, WRT, RTO, MTD)
```

**Teks baru:**

**Daftar Isi:** pertahankan tiga judul daftar dan semua subbab yang tetap dipakai. Tambahkan entri **LEMBAR PENGESAHAN**, **KATA PENGANTAR**, **2.1.1 Struktur Kedinasan UPA TIK**, **3.1.1 Landasan Empiris Penentuan L dan C**, **3.3 Analisis Dampak Bisnis Kualitatif dan Kuantitatif**, dan **LAMPIRAN PENDUKUNG**. Ganti judul entri 3.4 dengan **Matriks Parameter Pemulihan Kritis** dan 4.3.4 dengan **Skenario Failover dan Failback Layanan TI Kritis**.

**Daftar Tabel:** pertahankan caption tabel yang tidak diganti, gunakan caption badan terbaru (Tabel 1.1A berakhir dengan **Pusat Data Gedung A**), tambahkan **Tabel 2.3 Matriks Transformasi Peran Kedinasan Normal Menuju Peran Komando BCP**, ganti entri Tabel 3.2 dengan **Tabel 3.2A Pemetaan Vital Business Functions dan Klasifikasi Proses Bisnis** dan **Tabel 3.2B Matriks Parameter Pemulihan dan Dependensi Infrastruktur**, hapus entri Tabel 3.4 yang isinya digantikan Tabel 3.2B, pertahankan nomor Tabel 4.1–4.5, dan tambahkan **Tabel C.1 Logbook Catatan Asistensi Resmi Kelompok BCP**.

**Daftar Gambar:** pertahankan Gambar 1.1; gunakan caption baru Gambar 2.1, 3.1, 4.1, 4.2, 5.1 dan 5.2 persis seperti pada RV-014, RV-023, RV-032, RV-034, RV-036, dan RV-043.

*Penerapan Word, bukan teks laporan: jadikan judul bab Heading 1, subbab Heading 2 dan turunannya Heading 3; gunakan field daftar isi dan daftar caption dengan nomor halaman. Perbarui semua field setelah paginasi, buang heading kosong, dan periksa tautan PDF serta header tabel berulang dan kata yang terpotong. Nomor halaman akhir tidak bisa diprakunci sebelum layout; contoh halaman lama yang benar secara fisik: Bab I–V 5/37/49/82/125, §3.3 64, Tabel 1.1A/4.5/5.3 20/122/133, dan Gambar 1.1/2.1/3.1 13/38/77.*

### RV-005 — Bab I · hlm. 11–12, b. 309–373 · §1.1.3, sebelum fishbone

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** BCP b. 309–363, 2777–2940, 3679–3979; ETS b. 239–275; Notulensi gabungan b. 88–92.

**Teks lama:**

—

**Teks baru:**

Empat aplikasi yang diuraikan pada bagian ini merupakan contoh layanan dalam lingkup pusat data, bukan daftar lengkap fungsi vital. Tabel 3.2A mencakup sembilan VBF: jaringan inti, Gerbang/SIAKAD/SSO, LMS, SIMKUR, email institusional, Helpdesk, E-Office, SIM IAET, dan web publik/prodi. Jumlah sivitas adalah perkiraan populasi pengguna, bukan jumlah pengguna serentak. CMT, Sarpras, penyedia jaringan, dan penyedia layanan eksternal dicatat sebagai dependensi organisasi, bukan tambahan personel UPA TIK.

### RV-006 — Bab I · hlm. 13, b. 376–377 · Gambar 1.1

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP PDF hlm. 13 dan TXT b. 382–456; Audit N-05.

**Teks lama:**

```text
Gambar 1.1 Diagram Fishbone Analisis Akar Masalah Pusat Data UPA TIK
ITK
```

**Teks baru:**

**Gambar 1.1 Diagram Fishbone Analisis Akar Masalah Pusat Data UPA TIK ITK**

```text
SDM             : non-shift; ketergantungan pengetahuan; kesiapan latihan
Mesin           : pendinginan non-presisi; sumber daya dan penyimpanan setempat
Metode          : prosedur respons dan pemulihan belum teruji
Data/cadangan   : salinan setempat; kebutuhan salinan luar lokasi dan uji restore
Lingkungan      : padam PLN; dependensi genset/Sarpras dan kesiapan fasilitas
Pengukuran      : inspeksi visual; baseline, log dan gambar teknis belum tervalidasi
                  → risiko disrupsi operasional dan ketidaksiapan pemulihan
```

*Penerapan gambar: tata ulang enam cabang ini dalam diagram vektor selebar halaman; tampilkan pada halaman lanskap bila label masih kecil. Jangan menambah angka ke label.*

### RV-007 — Bab I · hlm. 13–16, b. 382–459 · baseline SDM, fasilitas, jaringan

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** Notulensi gabungan b. 65–82, 192–208; Notulensi Pak Riska b. 7–14; transkrip Riska b. 902, 948–954, 974, 1020–1036; MPD hlm. 7–8, 114–117, 124–126.

**Teks lama:**

—

**Teks baru:**

Kondisi awal yang didukung sumber adalah 13 personel termasuk Kepala UPA TIK, jam kerja reguler 08.00–16.30 WITA tanpa shift 24/7, dua rute serat optik dari satu operator, UPS, genset kampus yang dikelola Sarpras, APAR manual, serta 13 unit server fisik menurut wawancara. Jumlah rak dan jenis media APAR belum terverifikasi. Luas Ruang A101B dihitung sekitar 50 m² dari dimensi rencana 10 m × 5 m. Perkiraan 13 unit × 750 W = 9,75 kW hanya beban server untuk desain, bukan daya fasilitas terukur. Inventaris rak, pembacaan daya dan konfigurasi dua AC split 2 PK diperiksa sebelum pengadaan atau perubahan operasi. Catatan wawancara menyebut UPS 8 jam operasional dan cadangan sekitar 24 jam; perkiraan 24–48 jam di transkrip tidak menyebut beban. Gunakan 8–24 jam sebagai asumsi perencanaan, bukan jaminan, sampai ada hasil ukur.

### RV-008 — Bab I · hlm. 18, b. 538–561 · §1.3 sasaran SLA/RTO/RPO/notifikasi

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP b. 538–561, 6257–6269; ETS b. 267–275; Audit Bagian 3.

**Teks lama:**

```text
1.​ Target Ketersediaan Sistem (Availability SLA)​
Menjamin tingkat ketersediaan layanan (availability SLA) untuk sistem
informasi akademik kritis (Gerbang ITK, LMS, dan SIMKUR) minimal
pada rentang 98,5% hingga 99,0% selama jam kerja operasional aktif
kampus.
2.​ Target Waktu Pemulihan Layanan (Recovery Time Objective / RTO)​
Membatasi batas waktu pemulihan operasional sistem tidak melebihi 4
jam untuk disrupsi skala sedang seperti gangguan peladen tunggal atau
pemadaman listrik lokal, serta maksimal 12 hingga 24 jam untuk skenario
bencana berat yang merusak fasilitas fisik pusat data Gedung A.
3.​ Target Toleransi Kehilangan Data (Recovery Point Objective / RPO)​
Menjamin batas toleransi kehilangan data transaksi akademik penting
(nilai mahasiswa, data registrasi FRS/KRS, dan presensi perkuliahan) ≤2
jam pada periode krusial kalender akademik. Sementara untuk operasional
umum harian, toleransi kehilangan data dibatasi  ≤24 jam melalui eksekusi
pencadangan otomatis harian (snapshot NAS) setiap pukul 02.00 dini hari,
dengan jaminan nol toleransi kehilangan data permanen (zero permanent
data loss) untuk data master dan catatan nilai kelulusan mahasiswa.
4.​ Target Kecepatan Komunikasi Krisis​
Mendiseminasikan notifikasi resmi mengenai status gangguan dan
estimasi waktu pemulihan kepada seluruh sivitas akademika dalam waktu
maksimal 30 menit setelah status darurat dideklarasikan oleh pimpinan
tim, guna menjamin transparansi informasi dan mencegah disinformasi di
kalangan pengguna.
```

**Teks baru:**

1. **Ketersediaan:** sasaran rancangan ketersediaan Gerbang ITK, LMS dan SIMKUR adalah 98,5%–99,0% selama jam kerja aktif; ukur per layanan dan catat periode serta gangguan, bukan menyatakan angka telah tercapai.
2. **Waktu pemulihan (RTO):** gunakan batas per VBF pada Tabel 3.2B sejak T+0 gangguan; tingkat keparahan mengarahkan eskalasi dan tidak menggantikan batas per layanan.
3. **Toleransi kehilangan data (RPO):** gunakan batas pada Tabel 3.2B; setiap target lebih ketat untuk masa puncak harus dicatat terpisah setelah disetujui pemilik proses. Snapshot harian bukan bukti pencapaian RPO atau jaminan kehilangan data nol.
4. **Komunikasi krisis:** kirim pemberitahuan pertama paling lambat 60 menit dari deteksi dan, jika status darurat dideklarasikan, paling lambat 30 menit dari deklarasi; patuhi batas yang jatuh lebih dahulu apabila keduanya berlaku.

### RV-009 — Bab I · hlm. 20, b. 599 · §1.4.1 kapasitas dan target

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** Notulensi Pak Riska b. 14; BCP b. 598–648; ETS b. 46.

**Teks lama:**

```text
ITK (dimensi 10 m×5 m, menampung 13 rak server aktif). Seluruh komponen CapEx dirancang sebagai investasi aset satu kali
```

**Teks baru:**

ITK (dimensi rancangan 10 m × 5 m; wawancara menyebut 13 unit server fisik, bukan 13 rak). Seluruh CapEx merupakan investasi aset satu kali yang direncanakan; Rated 2 adalah sasaran desain, bukan hasil penilaian fasilitas.

### RV-010 — Bab I · hlm. 25–33, b. 859–1294 · subtotal dan catatan Tabel 1.1B

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP Tabel 1.1A/1.1B b. 604–1294, 4623; ETS BAGIAN 1.

**Teks lama:**

```text
101.000.000
/ tahun
```

**Teks baru:**

Ganti label subtotal b. 1275–1287 dengan **Total rencana OpEx — Rp101.000.000 (biaya awal dan pos berulang)**. Setelah tabel:

CapEx yang direncanakan adalah Rp91.000.000. Total rencana OpEx sebesar Rp101.000.000 mencakup Rp22.000.000 untuk item 1–5 (biaya awal) dan Rp79.000.000 untuk item 6–10 (pos berulang). Jika biaya awal tidak berulang, Rp79.000.000 merupakan asumsi tahun berikutnya, bukan pagu yang ditetapkan. Paket pelatihan Rp22.000.000 per tahun, dua tabletop Rp10.000.000 per tahun, dan audit Rp5.000.000 per tahun termasuk pos berulang. Rp36.000.000 per tahun adalah rencana penyimpanan luar lokasi; compute/egress darurat belum dicakup. Standar biaya dan penawaran pengadaan perlu ditelusuri sebelum angka rancangan disebut harga pasar atau biaya aktual.

### RV-011 — Bab I · hlm. 34–36, b. 1297–1469 · §1.5 sesudah Tabel 1.2

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** BCP b. 1297–1315 dan Tabel 1.2; Panduan Final hlm. 5–6.

**Teks lama:**

—

**Teks baru:**

Tabel 1.2 adalah linimasa implementasi mitra selama enam bulan, bukan tenggat mata kuliah. Untuk penyerahan akademik: minggu 14 menyiapkan draf dan bukti verifikasi, minggu 15 mempertahankan hasil dan menuntaskan koreksi, dan minggu 16 menyerahkan laporan final beserta pengesahan dan lampiran. Persetujuan akademik tidak menggantikan penetapan kebijakan atau uji implementasi oleh institusi.

### RV-012 — Bab II · hlm. 37–38, b. 1477–1498 · §2.1.1 sebelum Gambar 2.1

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** ETS b. 127–167; Notulensi gabungan b. 65–82, 260.

**Teks lama:**

—

**Teks baru:**

### 2.1.1 Struktur Kedinasan UPA TIK

Kepala UPA TIK membawahi empat bidang kerja: **Jaringan dan Infrastruktur** (konektivitas serta fasilitas pusat data); **Programmer/Pengembangan Sistem** (pengembangan dan pemeliharaan aplikasi); **Helpdesk** (akun dan tiket bantuan); serta **IT Support dan Administrasi** (dukungan, persuratan, pengadaan, dan anggaran). Total 13 orang sudah termasuk Kepala UPA. Wawancara menyebut enam orang mampu melakukan pemrograman; kemampuan tersebut tidak otomatis berarti enam jabatan programmer primer. Peran kedinasan dan peran insiden dipetakan terpisah pada Tabel 2.3.

**Bagan kedinasan:** Kepala UPA TIK → Jaringan dan Infrastruktur; Programmer/Pengembangan Sistem; Helpdesk; IT Support dan Administrasi. Bagan ini menampilkan empat bidang, bukan surat penetapan nama atau pelapis.

### RV-013 — Bab II · hlm. 38–39, b. 1498–1529 · uraian kewenangan §2.1

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** BCP b. 1498–1529; ETS b. 149–167; Audit Bagian 1.

**Teks lama:**

—

**Teks baru:**

CMT/Rektorat menetapkan dan mengakhiri status darurat institusional serta mengesahkan keputusan strategis. Incident Commander mengotorisasi tindakan taktis, failover aplikasi, failback, dan penutupan keadaan darurat operasional. Tindakan keselamatan dan pemulihan jaringan rutin dapat dimulai tanpa menunggu deklarasi institusional. Koordinator dan deputi mencatat keputusan; rilis keluar dilakukan melalui Humas atas otorisasi Rektorat.

### RV-014 — Bab II · hlm. 38, b. 1498 · Gambar 2.1

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP PDF hlm. 38; ETS b. 127–167; Notulensi gabungan b. 65–79.

**Teks lama:**

```text
Gambar 2.1 Struktur Bagan Tim BCP (Incident Command System)
```

**Teks baru:**

**Gambar 2.1 Struktur Komando Insiden BCP**

```text
CMT/Rektorat (otorisasi strategis dan darurat institusional)
  ↓ Incident Commander (komando taktis)
  ↓ BC Coordinator / Deputi (waktu, keputusan, bukti)
  ├─ Pemulihan TI: jaringan, server/basis data, aplikasi
  └─ Kontinuitas layanan: Helpdesk, IT Support, pemilik proses
Dukungan eksternal: Sarpras dan Dedicated SRE Telkom; rilis resmi: Humas ITK.
```

*Penerapan gambar: buat bagan ICS dari alur ini; letakkan bagan kedinasan yang terpisah pada §2.1.1.*

### RV-015 — Bab II · hlm. 40, b. 1582 · volume Helpdesk

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** MPD/LAPORAN/WAWANCARA UPA ITK/WAWANCARA BU DWI.txt b. 514–545; Notulensi Bu Dwi b. 8.

**Teks lama:**

```text
menampung rata-rata 30 tiket harian, khususnya permohonan
```

**Teks baru:**

menangani sekitar 30 tiket per bulan menurut estimasi wawancara, terutama permohonan

### RV-016 — Bab II · hlm. 45–48, b. 1760–2078 · Tabel 2.2, ganti seluruh kolom nomor

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 1760–2078; Notulensi gabungan b. 192–208; MPD/LAPORAN/Website UPA ITK.txt b. 1–4; Audit Bagian 2 dan putaran kedua §3.

**Teks lama:**

```text
Tabel 2.2 Daftar Kontak Darurat (Emergency Call Tree)
```

**Teks baru:**

Nama kolom: **Kanal kontak (daftar terkendali)**

Isi untuk setiap baris: **Nomor belum terverifikasi; gunakan daftar kontak yang disahkan dan disimpan oleh BC Coordinator.**

Koreksi label b. 2034–2035 menjadi **4. PLN & Damkar Balikpapan**.

Catatan di bawah tabel: **Koordinator memvalidasi nomor bersama masing-masing penanggung jawab dan menguji jalur utama serta jalur pengganti saat walkthrough. Daftar lengkap hanya dibagikan kepada personel berwenang.**

### RV-017 — Bab II · hlm. 48, b. 2078 · setelah Tabel 2.2

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** ETS Tabel 2.1 dan matriks transformasi b. 127–167; BCP b. 1498–1614; Notulensi gabungan b. 65–82.

**Teks lama:**

—

**Teks baru:**

**Tabel 2.3 Matriks Transformasi Peran Kedinasan Normal Menuju Peran Komando BCP**\
Pemetaan berikut adalah rancangan berdasarkan revisi ETS, bukan penetapan jabatan darurat; konfirmasi semua pasangan peran dan pelapis dengan mitra.

| No. | Nama dalam rancangan ETS | Jabatan Kedinasan Harian (Normal) | Posisi Komando BCP (Incident Command System) | Peran & Tanggung Jawab Kritis Saat Terjadi Disrupsi Bencana |
| :---: | :--- | :--- | :--- | :--- |
| 1. | **Riska Kurniyanto Abdullah, S.Kom., M.Kom.** | Kepala UPA TIK ITK | **Incident Commander (Ketua Tim Penanggulangan Bencana BCP)** | Memimpin komando taktis darurat, mengotorisasi aktivasi operasional (deklarasi institusional oleh CMT/Rektorat), otorisasi tindakan isolasi server/jaringan, pelaporan berkala ke Rektorat, dan menyatakan pengembalian sistem (*failback*). |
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

CMT/Rektorat dan Humas berada di luar hitungan 13 staf; SRE Telkom dan Sarpras adalah dukungan eksternal. Pelapis tidak dicatat sebagai aktif sebelum tersedia roster yang disahkan.

### RV-018 — Bab III · hlm. 49–59, b. 2081–2766 · ganti §3.1 dan Tabel 3.1 utuh

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** ETS b. 177–217; Audit Bagian 1 (dasar wawancara per risiko pada §3.1.1); ISO PDF hlm. 27.

**Teks lama:**

```text
3.1 Penilaian Risiko
Tabel 3.1 Mini Risk Register Organisasi
```

**Teks baru:**

#### 3.1 Penilaian Risiko

Penilaian risiko gangguan Pusat Data Gedung A UPA TIK ITK mengacu pada ISO 22301:2019 Klausul 8.2.3. Tim mengidentifikasi ancaman dan kerentanan terhadap layanan prioritas, menilai dampak, dan menentukan risiko yang memerlukan perlakuan. Taksonomi yang digunakan dalam penilaian ini ialah **Technological Hazard** (kegagalan perangkat, listrik, pendinginan, penyimpanan atau transmisi), **Human-Caused Hazard** (tindakan sengaja, kesalahan atau kelemahan tata kelola manusia), dan **Natural Hazard** (kejadian alam seperti petir dan gempa). Kategori mengikuti penyebab atau mekanisme utama skenario yang dinilai.

Likelihood (L) dan Consequence (C) diberi skala ordinal 1–5. L meningkat dari kejadian sangat jarang (1) sampai sangat sering (5); C meningkat dari gangguan singkat dengan dampak terbatas (1) sampai kehilangan data berat atau layanan lumpuh berkepanjangan (5). Skor = L × C: Rendah 1–3, Sedang 4–9, Tinggi 10–14 dan Kritis 15–25 (ambang revisi ETS; perlu pengesahan sebelum diberlakukan). Risk Mitigation mengurangi kemungkinan atau dampak sebelum kejadian; Risk Contingency mengatur respons ketika kejadian berlangsung atau setelahnya. Kontrol yang direncanakan bukan fasilitas yang sudah tersedia.

#### 3.1.1 Landasan Empiris Penentuan L dan C

Revisi ETS menggunakan konteks September 2026. Nilai di bawah adalah penilaian ordinal tim berdasarkan wawancara Riska Kurniyanto Abdullah dan Dwi Rahayu Ningsih, kondisi terdokumentasi, dan skenario dampak; belum tersedia log insiden September yang membuktikan seluruh frekuensi. Transkrip Riska berlabel berkas 17 Oktober 2026; jangan menyebutnya bukti tanggal setiap kejadian. Kalibrasikan skor dengan log insiden dan pemilik proses sebelum pengesahan.

| Risiko | Alasan L | Alasan C dan batas bukti |
|---|---|---|
| R-01 | 5: listrik disebut gangguan paling sering (Notulensi Bu Dwi b. 5, 16; Notulensi Pak Riska b. 7) | 4: sumber daya tunggal dan operasi genset Gedung A manual memperpanjang gangguan jika UPS habis (transkrip Riska b. 1026–1030). |
| R-02 | 4: salinan NAS hanya di lokasi yang sama (transkrip Riska b. 1036) | 5: kehilangan lokasi dapat menghilangkan data produksi dan cadangan sekaligus; ini skenario, bukan insiden historis (transkrip Riska b. 948–952). |
| R-03 | 4: dua AC split non-presisi dan keterbatasan tata udara (BCP hlm. 53) | 4: beberapa layanan berbagi ruang dan dapat memerlukan penghentian beban; tidak ada log suhu insiden yang dilampirkan (ETS b. 189). |
| R-04 | 4: tidak ada shift 24/7, ketergantungan pengetahuan (transkrip Riska b. 974, 1020; ETS b. 147, 190) | 4: keterlambatan eskalasi dapat memperpanjang gangguan beberapa layanan. |
| R-05 | 4: beban Gerbang naik saat FRS (Notulensi Bu Dwi b. 21) | 4: penundaan registrasi atau nilai berdampak akademik; tidak diasumsikan semua pengguna akses serentak (BCP Tabel 3.3). |
| R-06 | 4: ada riwayat defacement (Notulensi gabungan b. 30–33, 166) | 4: gangguan autentikasi/data dapat meluas; ransomware adalah skenario, bukan kejadian terkonfirmasi. |
| R-07 | 3: estimasi untuk kerusakan sekunder saat pemadaman api; kejadian kebakaran disebut jarang (Notulensi Bu Dwi b. 16) | 5: satu ruang menampung perangkat produksi/NAS dan hanya APAR manual terdokumentasi; komposisi APAR perlu inventaris (Notulensi Pak Riska b. 9, 14; ETS b. 193). |
| R-08 | 3: dua rute Telkom masih satu vendor dan ada riwayat kabel putus (transkrip Riska b. 204–205; Notulensi gabungan b. 168–175) | 4: Starlink terutama untuk koordinasi dasar, bukan trafik akademik penuh (MPD hlm. 134–135). |
| R-09 | 3: tiga engine dan perangkat on-premise menambah kerentanan operasional (ETS b. 195; BCP hlm. 58) | 4: restore aplikasi/data tidak seragam dan dapat memanjangkan gangguan. |
| R-10 | 4: pemeriksaan visual belum didukung log resmi menurut asesmen tim (BCP hlm. 58; ETS b. 196) | 3: degradasi bisa terlambat terlihat; validasi dengan logbook dan gambar terpasang. |
| R-11 | 2: jejak akses digital belum terkonfirmasi; ada pengawasan lokal (BCP hlm. 59; ETS b. 197) | 4: akses salah dapat mengganggu beberapa sistem; tidak mengasumsikan insiden penyusupan tercatat. |
| R-12 | 3: asumsi ETS untuk risiko residu petir/gempa, bukan frekuensi terukur (ETS b. 198; transkrip Riska b. 948) | 4: kerusakan komponen dapat memerlukan pemindahan beban; proteksi petir/banjir gedung dilaporkan, tetapi tidak membuktikan kelaikan setiap panel. |

PIC dalam tabel adalah usulan penugasan, bukan roster yang telah disahkan. R-07 mengikuti skenario kerusakan sekunder ETS; skor 15 diklasifikasikan Kritis agar konsisten dengan ambang ETS. R-12 memakai 3 × 4 = 12 sebagai penilaian ordinal, bukan frekuensi kejadian terukur.

**Tabel 3.1 Mini Risk Register Organisasi UPA TIK ITK**

| ID | Kategori bahaya | Skenario | Kerentanan | L | C | Skor | Tingkat | PIC | Tipe respons | Rencana kontrol |
|---|---|---|---|---:|---:|---:|---|---|---|---|
| R-01 | Technological Hazard | Listrik padam; genset terlambat | Jalur tunggal, genset manual | 5 | 4 | 20 | Kritis | Muh. Yunus; Sarpras ITK (eksternal) | Risk Mitigation & Risk Contingency | Mitigasi: target Dual ATS 100 A dan monitor daya. Kontinjensi: ukur sisa UPS, hubungi Sarpras, mulai genset bila aman atau pindahkan beban sesuai 4.3.4. |
| R-02 | Technological Hazard | Produksi dan cadangan hilang | NAS di lokasi sama | 4 | 5 | 20 | Kritis | Danu Fajar Hendarto, Wahyudi Andrian | Risk Mitigation & Risk Contingency | Mitigasi: cadangan off-site terenkripsi/immutable dan uji restore (4.3.3). Kontinjensi: pilih titik pulih bersih, lakukan PITR dan ukur kehilangan data. |
| R-03 | Technological Hazard | Pendinginan gagal | Dua AC split tanpa tata udara presisi | 4 | 4 | 16 | Kritis | Muh. Yunus | Risk Mitigation & Risk Contingency | Mitigasi: tata aliran udara, pemantauan suhu/kelembapan. Kontinjensi: hentikan beban non-prioritas secara terkendali dan alihkan layanan bila ruang tidak aman. |
| R-04 | Human-Caused Hazard | Respons luar jam kerja terlambat | 13 staf non-shift, pengetahuan terpusat | 4 | 4 | 16 | Kritis | Riska Kurniyanto Abdullah; Danu Fajar Hendarto | Risk Mitigation & Risk Contingency | Mitigasi: BCPO, runbook, dan penugasan on-call untuk disahkan. Kontinjensi: aktifkan Call Tree dan VPN darurat yang telah disetujui. |
| R-05 | Technological Hazard | Overload FRS/KRS/nilai | Kapasitas tertekan saat puncak | 4 | 4 | 16 | Kritis | Danu Fajar Hendarto, Wahyudi Andrian, Alief Firdaus Marsyah | Risk Mitigation & Risk Contingency | Mitigasi: uji kapasitas dan pembagian jadwal. Kontinjensi: pembatasan trafik dan antrean jika tersedia; aktifkan prosedur manual bila target terancam. |
| R-06 | Human-Caused Hazard | Serangan siber/penyalahgunaan akun | SSO terpusat; ada riwayat defacement | 4 | 4 | 16 | Kritis | Barry, Wahyudi Andrian, Alief Firdaus Marsyah | Risk Mitigation & Risk Contingency | Mitigasi: WAF, patching, segmentasi dan jalur eskalasi. Kontinjensi: isolasi sistem terdampak, amankan bukti, aktifkan kanal alternatif atau read-only dari lingkungan bersih yang tervalidasi. |
| R-07 | Human-Caused Hazard | Kerusakan sekunder saat respons kebakaran | APAR manual; jenis media belum diverifikasi | 3 | 5 | 15 | Kritis | Muh. Yunus | Risk Mitigation & Risk Contingency | Mitigasi: verifikasi media, usulkan clean agent/deteksi asap dan latih evakuasi. Kontinjensi: evakuasi, laporkan, isolasi area; hanya personel berwenang boleh menangani api bila aman. |
| R-08 | Technological Hazard | Dua FO putus; kapasitas satelit terbatas | Satu vendor dan daya tampung Starlink rendah | 3 | 4 | 12 | Tinggi | Barry, Satrio Putra Wibowo; Dedicated SRE Telkom (eksternal) | Risk Mitigation & Risk Contingency | Mitigasi: uji jalur dan QoS. Kontinjensi: alihkan jalur, eskalasi ke SRE dan prioritaskan Starlink untuk posko. |
| R-09 | Technological Hazard | Server rusak; restore multi-DBMS | Beban on-premise dan tiga engine | 3 | 4 | 12 | Tinggi | Danu Fajar Hendarto, Achmad Fadhil Pratama, Wahyudi Andrian | Risk Mitigation & Risk Contingency | Mitigasi: uji cadangan setiap engine dan siapkan komponen/host standby. Kontinjensi: rekonstruksi di host sehat, uji titik pulih dan layanan sesuai tenggat VBF. |
| R-10 | Human-Caused Hazard | Degradasi tak terdeteksi | Pemeriksaan visual; log dan baseline perlu pembuktian | 4 | 3 | 12 | Tinggi | Dwi Rahayu Ningsih, Muh. Yunus | Risk Mitigation | Mitigasi: checklist, logbook UPS/suhu/penyimpanan, evaluasi tren dan baseline layanan. |
| R-11 | Human-Caused Hazard | Akses tidak sah atau kelalaian | Kunci mekanik dan jejak akses manual | 2 | 4 | 8 | Sedang | Dwi Rahayu Ningsih, Barry | Risk Mitigation | Mitigasi: pendampingan tamu, log akses, tinjau CCTV, usulkan akses elektronik dengan audit trail. |
| R-12 | Natural Hazard | Petir atau gempa merusak perangkat | Proteksi gedung dilaporkan; proteksi per panel dan pemulihan off-site belum teruji | 3 | 4 | 12 | Tinggi | Muh. Yunus, Barry | Risk Mitigation & Risk Contingency | Mitigasi: inspeksi proteksi lonjakan/pembumian oleh petugas berwenang. Kontinjensi: verifikasi keselamatan, ganti komponen jika aman atau aktifkan salinan off-site. |

### RV-019 — Bab III · hlm. 60–63, b. 2768–2941 · §3.2 dan Tabel 3.2

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** ETS b. 239–275; BCP b. 2768–2941, 3679–3979; MPD Tabel 4.1 dan 4.6; Audit Bagian 1–3 dan putaran kedua §4.

**Teks lama:**

```text
3.2 Identifikasi Vital Business Functions (VBF)
Tabel 3.2 Pemetaan Vital Business Functions dan Klasifikasi Proses Bisnis
```

**Teks baru:**

### 3.2 Identifikasi Vital Business Functions (VBF)

Kode VBF menghubungkan proses bisnis, pemilik fungsi, dependensi teknis dan target pemulihan. Tier menunjukkan prioritas, bukan pengganti batas waktu per layanan. Penanggung jawab di bawah adalah rancangan peran yang harus konsisten dengan Tabel 2.3.

**Tabel 3.2A Pemetaan Vital Business Functions dan Klasifikasi Proses Bisnis**

| VBF | Layanan | CBP | Proses/kontribusi | People (rancangan) | Tier | Alasan |
|---|---|---|---|---|---|---|
| 01 | Jaringan inti dan internet | Mission-Critical | Akses kampus, riset dan layanan eksternal | Barry dan Satrio; dukungan SRE Telkom | 1 | Dependensi konektivitas semua layanan |
| 02 | Gerbang ITK/SIAKAD/SSO | Mission-Critical | Registrasi, FRS/KRS, jadwal dan identitas | Danu Fajar Hendarto dan Wahyudi Andrian | 1 | Registrasi dan akses terpusat |
| 03 | LMS Moodle | Essential | Pembelajaran, materi, tugas dan kuis | Alief Firdaus Marsyah dan M. Iqbal Al-Haswan | 2 | Perkuliahan dapat dijadwalkan ulang sementara |
| 04 | SIMKUR | Essential | Kurikulum, nilai, yudisium dan pelaporan pendidikan | Danu Fajar Hendarto dan Achmad Fadhil Pratama | 2 | Puncak input nilai/yudisium |
| 05 | Email institusional | Essential | Korespondensi kedinasan dan notifikasi | Barry dan Dwi Rahayu Ningsih | 2 | Pesan mendesak dapat memakai kanal dinas lain |
| 06 | Helpdesk | Necessary | Penerimaan laporan teknis, akun dan tiket | Hemy Octantia | 3 | Aduan dapat diterima lewat kanal alternatif |
| 07 | E-Office | Necessary | Persuratan dan disposisi | Dwi Rahayu Ningsih | 3 | Nota manual sementara |
| 08 | SIM IAET | Necessary | Tes bahasa untuk kelulusan | Satrio Putra Wibowo dan UPA Bahasa | 3 | Sesi dapat dijadwalkan ulang |
| 09 | Web publik/prodi | Non-Essential | Informasi publik dan profil prodi | Muhammad Yudha dan M. Izzah Ramadhan | 4 | Publikasi dapat ditunda sementara |

**Tabel 3.2B Matriks Parameter Pemulihan dan Dependensi Infrastruktur**

| VBF | Tier | MTD | RTO | RPO | WRT | MTTR estimasi desain ETS | Sistem dan dependensi yang diperiksa |
|---|---:|---:|---:|---:|---:|---:|---|
| 01 | 1 | 4 | 1 | 0* | 1 | 0,5 | FO Telkom/Starlink, router/switch/firewall, daya dan inti jaringan |
| 02 | 1 | 8 | 3 | ≤2 | 2 | 1,5 | Gerbang/SSO, basis data, virtualisasi, NAS dan UPS |
| 03 | 2 | 12 | 4 | ≤4 | 2 | 2 | Moodle, MariaDB, VM, berkas materi dan jaringan kampus |
| 04 | 2 | 24 | 6 | ≤4 | 3 | 2,5 | SIMKUR, basis data akademik, penyimpanan nilai dan sinkronisasi PDDikti |
| 05 | 2 | 24 | 6 | ≤8 | 2 | 2 | Email, DNS, akses penyedia dan direktori/SSO |
| 06 | 3 | 24 | 6 | ≤12 | 2 | 2 | Portal Helpdesk, basis data tiket dan jaringan |
| 07 | 3 | 48 | 12 | ≤24 | 4 | 4 | Aplikasi persuratan, dokumen, TTE dan penyimpanan |
| 08 | 3 | 48 | 12 | ≤24 | 3 | 3 | Portal SIM IAET, bank soal, basis data skor dan jaringan lab |
| 09 | 4 | 72 | 24 | ≤24 | 4 | 6 | Situs publik/prodi, penyimpanan konten dan DNS |

Semua angka waktu dalam jam. *RPO 0 untuk VBF-01 berarti memulihkan konfigurasi terakhir yang disahkan, bukan kehilangan paket nol. Angka mengikuti ETS sebagai default, termasuk RPO VBF-05–08 ≤8/12/24/24 jam dan SIMKUR ≤4 jam. Angka ≤6/6/12/12 jam yang muncul dalam audit adalah alternatif penguatan, bukan keputusan. RPO dan RTO mengukur hal berbeda; empat target tersebut melampaui RTO dan harus ditinjau jika kelompok mempertahankan aturan internal RPO ≤ RTO. Tidak ada klaim bahwa target telah tercapai. Nama SIM IAET mengikuti ETS; validasi inventaris, penyedia email dan penetapan pemilik sebelum implementasi.

### RV-020 — Bab III · hlm. 64–75, b. 2943–3615 · §3.3/Tabel 3.3, penafsiran dampak

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 2943–3615; MPD Tabel 4.3–4.6 hlm. 88–108; Panduan Final b. 88–93.

**Teks lama:**

—

**Teks baru:**

**Dasar dan batas interpretasi BIA.** Tabel 3.3 adalah skenario penilaian, bukan catatan kerugian aktual. Proyeksi rupiah, termasuk Gerbang Rp0–2,5 juta untuk gangguan di bawah dua jam dan Rp5–15 juta untuk dua hingga empat jam, belum tervalidasi. Isi Form BIA pada Lampiran A menggunakan volume terdampak, jam-orang × tarif resmi dan biaya langsung yang terdokumentasi tanpa hitung ganda. Pisahkan periode normal, FRS/KRS dan yudisium. Sebutan eksponensial, sanksi atau lebih dari 50 tiket adalah asumsi skenario sampai ada bukti. Penilaian hukum membutuhkan dasar dan kondisi yang berlaku, bukan konsekuensi otomatis dari downtime.

Gunakan skala dampak dan pemetaan proses MPD sebagai metode, bukan sebagai nilai pemulihan per VBF. Pemilik proses mendokumentasikan titik dampak menjadi tidak tertoleransi sebagai dasar MTD, RTO untuk pemulihan layanan minimum, RPO untuk kehilangan data, dan WRT untuk rekonsiliasi. MBCO dicatat dalam satuan operasional terukur: fungsi minimum, satuan/kapasitas yang disetujui, kondisi pengukuran dan bukti uji. Nilai kapasitas tidak diisi tanpa persetujuan.

### RV-021 — Bab III · hlm. 76–77, b. 3617–3673 · narasi §3.4 sebelum Gambar 3.1

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** ETS b. 263–289; BCP b. 3617–3979; MPD Tabel 4.6; Audit Bagian 3 dan putaran kedua §4.

**Teks lama:**

```text
3.4 Matriks Parameter Pemulihan Kritis
RPO ≤ RTO < MTD
RTO + WRT ≤ MTD
Tabel 3.4 Matriks Parameter Pemulihan Kritis (RTO, RPO, WRT, MTD,
MTTR)
```

**Teks baru:**

### 3.4 Matriks Parameter Pemulihan Kritis

Tabel 3.2B merupakan sumber tunggal target VBF. Tier 1 memprioritaskan konektivitas dan akses akademik inti; Tier 2 fungsi penting pembelajaran, kurikulum dan email; Tier 3 layanan administrasi dan dukungan; Tier 4 publikasi. Tier tidak mengubah tenggat spesifik.

RTO diukur sejak awal gangguan sampai kemampuan minimum tervalidasi. WRT berjalan setelah kesiapan teknis hingga operasi penuh dan rekonsiliasi selesai. MTD merupakan batas toleransi gangguan dan RPO adalah umur titik data yang dapat dipulihkan. MTTR adalah rata-rata terukur dari insiden atau uji dengan metode dan sampel yang dicatat; angka estimasi ETS tidak dilaporkan sebagai hasil ukur.

Periksa RTO < MTD dan RTO + WRT ≤ MTD pada tiap VBF. RPO ≤ RTO merupakan aturan desain internal draf lama, bukan kewajiban ISO. Pada nilai ETS sementara, VBF-05–08 merupakan pengecualian yang belum disahkan; pemilik proses harus mengesahkan target atau perubahan aturan internal. Target bisnis dan capaian teknis dilaporkan terpisah.

### RV-022 — Bab III · hlm. 77–81, b. 3675–3979 · tabel duplikat dan rujukan

- **Aksi:** Hapus
- **Status:** Siap
- **Sumber repo:** ETS b. 259–275; BCP b. 3675–3979; RV-019 dan RV-021.

**Teks lama:**

```text
Tabel 3.4 Matriks Parameter Pemulihan Kritis (RTO, RPO, WRT, MTD,
MTTR)
```

**Teks baru:**

Hapus kalimat pengantar Tabel 3.4 lama beserta tabelnya; angka hanya dimuat di Tabel 3.2B. Di seluruh naskah, rujukan **Tabel 3.4** yang menunjuk angka lama diganti menjadi **Tabel 3.2B** (termasuk b. 4314, 4370, 5294 dan Daftar Tabel). Jangan menghapus subbab §3.4.

### RV-023 — Bab III · hlm. 77, b. 3674 · caption Gambar 3.1

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP PDF hlm. 77 dan TXT b. 105, 3674; Audit N-01.

**Teks lama:**

```text
Gambar 3.1 Hubungan Parameter Pemulihan (MTTR, WRT, RTO, MTD)
```

**Teks baru:**

**Gambar 3.1 Hubungan Parameter Pemulihan (RPO, RTO, WRT, MTD)**

### RV-024 — Bab IV · hlm. 81–84, b. 4005–4080 · akhir Bab III dan §4.1.1

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP b. 4005–4080; ETS b. 247–275; ISO PDF hlm. 26–28.

**Teks lama:**

```text
Layanan pendukung administratif (E-Office, SIM IAT, dan Website
Perumusan strategi mengacu pada SNI ISO 22301:2019. Klausul 8.2
```

**Teks baru:**

Di seluruh naskah gunakan **SIM IAET** untuk sistem tes bahasa; ganti ejaan “SIM IAT” dan “IAT/IAET”, termasuk b. 3907, 4005, 5043, 5049, 5080, 5305, 5583 dan 5873 bila segmen tidak diganti utuh. Jika naskah menunjuk referensi repo, gunakan **ISO 22301:2019** (termasuk b. 575, 909, 949, 993, 1195, 1224, 1272 dan 4024); jangan menyebutnya salinan SNI. Dasar prioritas teknis: **Strategi diprioritaskan dari risiko pada Tabel 3.1 dan target VBF pada Tabel 3.2B. Target pemulihan per VBF berlaku untuk penilaian uji dan eskalasi, bukan estimasi tier atau tingkat disrupsi.**

### RV-025 — Bab IV · hlm. 85–92, b. 4081–4536 · §4.1.2/Tabel 4.1, setelah tabel

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP Tabel 1.1A/1.1B dan b. 4102–4536; MPD §5.2.1–5.2.3 hlm. 113–133 dan Tabel 5.1; ETS b. 46, 74, 167.

**Teks lama:**

—

**Teks baru:**

**Kondisi awal, pengadaan dan target fasilitas.** Genset dikelola Sarpras. UPS beroperasi sesuai runtime terukur; desain menguji perilaku UPS, kegagalan ATS dan kegagalan genset secara terpisah. Angka transfer UPS dan target Dual ATS ≤10 detik bukan metrik yang sama. Dual ATS 100 A, solar sasaran 200 L, tirai cold aisle, sensor, detektor optik/sirene dan clean agent portabel adalah rencana atau sasaran. PAC, VESDA dan pemadam otomatis adalah desain lanjutan, bukan paket yang telah disetujui. Cold aisle memperbaiki aliran udara tetapi tidak membuktikan redundansi pendinginan. Pada b. 4169–4171, gunakan “Menata kabel dan memasang penyekat lorong dingin di area perangkat berdasarkan inventaris rak yang diverifikasi. Empat sensor lingkungan”. Jumlah 13 merujuk unit server, bukan rak.

Evaluasi fasilitas terhadap **Strata 1 → Strata 2 (SNI)** atau **Rated 1 → Rated 2 (TIA)** menurut kerangka yang disebut; jangan memakai istilah Tier untuk menyatakan penilaian yang sama. Periksa gap daya, tata udara, alarm, carrier, entrance dan jalur inti. Dua rute Telkom bukan keragaman operator; Starlink dibatasi untuk posko; SLA satu jam adalah waktu tanggapan SRE, bukan ETA perbaikan. Catat ETA terpisah. Uji beban puncak, penerimaan alarm, ambang sensor berdasarkan ruang/perangkat dan perpindahan daya bersama Sarpras; rujuk ASHRAE TC 9.9 untuk parameter termal, bukan hasil ukur yang belum tersedia.

### RV-026 — Bab IV · hlm. 92–93, b. 4537–4658 · §§4.1.3–4.1.5, jadwal dan kesiapan

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP b. 4537–4658, 1195–1254; MPD Tabel 5.3 b. 6649–6719; Desain Itsbat b. 142.

**Teks lama:**

```text
nilai. RPO operasional LMS paling lama empat jam dan SIMKUR paling lama
dua belas jam mengikuti Tabel 3.4. Selama periode krusial, perlindungan transaksi
```

**Teks baru:**

Ganti paragraf b. 4553–4558: **Untuk SIMKUR, tim memeriksa kemampuan menyimpan dan membaca kembali nilai. RPO LMS dan SIMKUR masing-masing paling lama empat jam menurut Tabel 3.2B. Target masa puncak yang lebih ketat hanya berlaku setelah disetujui terpisah dan diuji.**

Ganti kalimat anggaran b. 4619–4624 sebelum “Pengembangan jangka panjang”: **Dukungan operasional mengikuti total rencana OpEx Rp101.000.000 pada Tabel 1.1B, yang mencakup biaya awal dan pos berulang. Pos berulang untuk strategi proaktif mencakup Rp36.000.000 per tahun untuk penyimpanan cadangan luar lokasi, Rp6.000.000 per tahun untuk pemeliharaan preventif bersama Sarpras, Rp22.000.000 per tahun untuk pelatihan dan sertifikasi sesuai cakupan, serta Rp10.000.000 per tahun untuk dua tabletop.**

Tambahkan pada akhir §4.1.5: **Angka RTO dan RPO strategi proaktif mengikuti Tabel 3.2B. Snapshot NAS setempat bukan jaminan titik pulih pada lokasi alternatif. Latihan mencakup call-back, verifikasi dua orang dan pengujian instruksi palsu. Gunakan jadwal verifikasi §4.3.3: checksum setiap backup, dry-run akhir pekan bila otomatisasi tervalidasi, restore bulanan, serta drill terstruktur minimal triwulanan. Anggaran Rp22 juta untuk pelatihan/sertifikasi sesuai cakupan Tabel 1.1B dan Rp10 juta per tahun untuk dua tabletop; biaya ini tidak membuktikan kegiatan sudah dilaksanakan.**

### RV-027 — Bab IV · hlm. 95–105, b. 4694–5119 · §4.2.1/Tabel 4.2, setelah tabel

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** MPD Tabel 4.1 b. 3445–3610, hlm. 76–79; BCP b. 4694–5119, 5286–5369; ETS b. 247–275.

**Teks lama:**

—

**Teks baru:**

**Pemetaan proses, layanan, workaround dan rekonsiliasi**

| PB | VBF | Workaround dan titik rekonsiliasi |
|---|---|---|
| PB-01 Administrasi akademik | 02, 04 | Form FRS/KRS dan nilai disahkan Bagian Akademik; periksa kuota, identitas, duplikasi, nilai dan persetujuan; WRT 2/3 jam. |
| PB-02 Pembelajaran | 03 | Pemberitahuan kelas, materi dan serah tugas melalui kanal yang disetujui; unggah ulang presensi, materi dan tugas; WRT 2 jam. |
| PB-03 Konektivitas/komputasi/backup | 01 | Posko Starlink/seluler dan pelaporan ke SRE; verifikasi kembali rute, VPN dan layanan minimum; WRT 1 jam. |
| PB-04 Dukungan/pelaporan/surel | 05, 06 | Kanal komunikasi resmi alternatif dan log tiket; rekonsiliasi surat/tiket dengan nomor unik; WRT masing-masing 2 jam. |
| PB-05 Penunjang/administrasi/publikasi | 07, 08, 09 | Nota manual, penjadwalan ulang tes, kanal publik resmi; sinkronkan dokumen, sesi/hasil dan konten; WRT 4/3/4 jam. |

Gunakan formulir daring hanya jika aksesnya independen dari SSO terdampak dan disetujui; jika tidak tersedia, gunakan formulir luring bernomor. Grup WhatsApp hanya untuk instruksi dan status, bukan pengiriman nilai atau data pribadi.

### RV-028 — Bab IV · hlm. 106–108, b. 5120–5210 · §4.2.2, akhir uraian WAR

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 5120–5210; Notulensi gabungan b. 65–79, 192–208; Audit §§4.2.2–4.2.3.

**Teks lama:**

—

**Teks baru:**

Ruang B/C/Labter dan WFH adalah opsi WAR. Sebelum aktivasi, konfirmasi ketersediaan ruang, daya, perlengkapan, jaringan/VPN, kapasitas minimum dan PIC Sarpras. Roster on-call adalah rancangan, bukan shift yang sudah berjalan. Uji penerimaan pesan setiap peran; bila gagal, gunakan panggilan melalui daftar terkendali lalu eskalasi ke koordinator dan catat penerimanya.

### RV-029 — Bab IV · hlm. 108–109, b. 5211–5282 · §4.2.3, bagian kontak dan tenggat

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 5211–5282, 6257–6269; Notulensi gabungan b. 192–208; RV-016 dan RV-036.

**Teks lama:**

```text
4.2.3 Jalur Komunikasi Darurat dan Koordinasi Operasional (Grup WA
Dosen, Tendik & Kanal Cadangan)
```

**Teks baru:**

### 4.2.3 Jalur Komunikasi Darurat dan Koordinasi Operasional

Aktifkan Call Tree Tabel 2.2 melalui daftar kontak terkendali. Hubungi Dedicated SRE Telkom untuk gangguan jaringan dan Sarpras untuk daya/fasilitas; gunakan Helpdesk untuk menerima, mencatat dan menindaklanjuti laporan. Nomor yang belum dikonfirmasi tidak dicantumkan. Catat deteksi, deklarasi, pemberitahuan dan penerimaan secara terpisah. Kirim notifikasi awal ≤60 menit dari deteksi dan ≤30 menit dari deklarasi jika berlaku; gunakan batas yang jatuh lebih dahulu. Perbarui status Tier 1 setiap 60 menit dan layanan lainnya setiap dua jam hingga status dinyatakan normal atau jadwal baru diumumkan. Saat jalur utama gagal, gunakan kanal alternatif yang sudah diuji; catat kegagalan penerimaan dan eskalasinya.

### RV-030 — Bab IV · hlm. 110–112, b. 5286–5371 · §4.2.4, setelah uraian rekonsiliasi

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** BCP b. 5286–5369; ETS b. 267–275; MPD hlm. 150.

**Teks lama:**

—

**Teks baru:**

Setiap formulir dan log memuat ID unik, waktu, VBF, pencatat, pemilik proses, status persetujuan dan jejak perubahan. Cocokkan jumlah diterima, terimpor, duplikat, gagal dan pengecualian. Uji batch pada sampel; jangan buka operasi penuh sampai pemilik proses menyetujui hasil atau mencatat pengecualian dengan penanggung jawab. WRT mengikuti Tabel 3.2B per VBF sejak pulih teknis, bukan satu batas seragam. Simpan bukti rekonsiliasi sebelum status all-clear.

### RV-031 — Bab IV · hlm. 112–117, b. 5372–5627 · §4.3, §4.3.1 dan Tabel 4.3

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP b. 598–603, 5372–5627; ETS b. 245–275; MPD Tabel 4.1 dan 5.3; Audit Bagian 2–3.

**Teks lama:**

```text
serta keterbatasan riil fasilitas eksisting UPA TIK (13 rak server aktif pada ruang
server berukuran 10 m×5 m dan 13 personel tanpa regu piket 24/7), komponen IT
4.3.1 Penyelarasan RTO/RPO Bisnis dengan Strategi Pemulihan IT
Sembilan layanan sistem informasi kritis pada lima proses bisnis utama (PB-01 hingga PB-05) diikat oleh prinsip matematis
kontinjensi:
RPO ≤ RTO < MTD dan RTO + WRT ≤ MTD
Untuk memenuhi target tersebut tanpa membebani kapasitas 13 peladen secara serentak, Tim IT DR UPA TIK menerapkan
urutan pemulihan berjenjang (Recovery Priority Tiering & Boot Sequence) yang dimulai dari lapisan konektivitas jaringan dan
autentikasi terpadu sebelum layanan aplikasi pengguna akhir diaktifkan, sebagaimana disajikan pada Tabel 4.3.

Tabel 4.3 Matriks Penyelarasan RTO/RPO Bisnis dengan Strategi Pemulihan IT
```

**Teks baru:**

Pada pengantar §4.3, gunakan **13 unit server fisik menurut wawancara; jumlah rak belum terverifikasi.**

### 4.3.1 Penyelarasan RTO/RPO Bisnis dengan Strategi Pemulihan IT

Selaraskan pemulihan dengan target **Rated 2** pada §1.4 sebagai sasaran desain, bukan klasifikasi yang sudah dicapai. Tabel 3.2B memuat satu-satunya target bisnis. Tim memulai dari konektivitas dan identitas, menjalankan pekerjaan paralel bila aman, dan membuktikan pemulihan tiap VBF pada kemampuan minimum yang disetujui.

**Tabel 4.3 Matriks Penyelarasan RTO/RPO Bisnis dengan Strategi Pemulihan IT**

| VBF / PB | Strategi dan bukti yang diperiksa | Status kemampuan saat penyusunan |
|---|---|---|
| 01 / PB-03 | Uji rute Kilo 13/15, jalur posko dan konfigurasi terakhir disahkan | Belum terverifikasi |
| 02 / PB-01 | Uji login SSO, transaksi Gerbang, pemulihan cadangan dan log pada situs tujuan | Belum terverifikasi |
| 03 / PB-02 | Uji login, materi dan transaksi LMS; uji umur checkpoint dengan margin | Belum terverifikasi |
| 04 / PB-01 | Uji nilai, integritas, titik pulih dan dependensi PDDikti | Belum terverifikasi |
| 05 / PB-04 | Uji DNS, identitas, penyedia dan kirim/terima pesan | Belum terverifikasi |
| 06 / PB-04 | Uji tiket dan rekonsiliasi log alternatif | Belum terverifikasi |
| 07 / PB-05 | Uji akses dokumen, persuratan dan jejak persetujuan | Belum terverifikasi |
| 08 / PB-05 | Uji data sesi/skor dengan pemilik proses UPA Bahasa | Belum terverifikasi |
| 09 / PB-05 | Uji DNS, konten dan publikasi dasar | Belum terverifikasi |

Untuk tiap uji, catat interval transfer, lag, umur checkpoint terakhir yang lulus restore, versi, waktu layanan minimum, waktu operasi penuh dan hasil terhadap Tabel 3.2B. Catat MTTR dari kumpulan durasi terukur; HTTP 200 saja tidak membuktikan fungsi minimum. Gunakan label “degradasi/layanan minimum” bila layanan belum sepenuhnya pulih.

*Penerapan Word: hilangkan halaman kosong lama hlm. 117 bila berasal dari pemisah yang tidak diperlukan.*

### RV-032 — Bab IV · hlm. 118–120, b. 5629–5834 · §4.3.2 dan Tabel 4.4

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** MPD Tabel 5.2 hlm. 141–142, arsitektur hlm. 143/b. 6524; BCP Tabel 1.1B/4.4; transkrip Riska b. 948–952; Audit N-04.

**Teks lama:**

```text
4.3.2 Strategi Alternate Recovery Site (Hot Site, Warm Site, Cold Site, atau
Cloud DR)
Berdasarkan evaluasi perbandingan pada Tabel 4.4, UPA TIK menetapkan
Strategi Pemulihan Hibrida (Local Warm-Standby di lingkungan kampus +
Cloud DR / Integrasi PDN Kemenkomdigi). Untuk gangguan parsial perangkat di
Ruang A101B, pemulihan dilakukan secara lokal melalui Network Attached
Storage (NAS) dan host standby agar RTO 1–3 jam tercapai. Namun, apabila
Gedung A lumpuh total akibat kebakaran atau bencana kawasan, tim beralih ke
Cloud DR / PDN di wilayah Indonesia (sesuai Perpres No. 95/2018 tentang
SPBE) yang dapat diakses langsung oleh pengembang dalam skema kerja jarak
jauh (WFH).
Tabel 4.4 Analisis Komparasi Pemilihan Alternate Recovery Site
```

**Teks baru:**

### 4.3.2 Strategi Alternate Recovery Site (Hot Site, Warm Site, Cold Site, atau Cloud DR)

Rancangan hibrida membedakan pemulihan lokal untuk kegagalan parsial dari pemulihan geografis saat Gedung A tidak laik. NAS dan host lokal bukan DRC geografis. Cloud DR/PDN masih rancangan; tidak digunakan sebelum akses, fasilitas, lokasi, kapasitas, SLA, kontrak dan kontrol data disetujui serta diuji, termasuk uji Gerbang tiga jam dan LMS empat jam. Rp36 juta/tahun adalah rencana penyimpanan luar lokasi, bukan komitmen compute/egress atau bukti kesiapan PDN.

**Tabel 4.4 Analisis Komparasi Pemilihan Alternate Recovery Site**

| Opsi | Angka desain pembanding | Perlakuan |
|---|---|---|
| Cold site | RTO BCP 24–72 jam; MPD 3 hari–2 minggu | Bukan jalur untuk tenggat layanan kritis; angka bukan hasil uji |
| Warm lokal / warm alternatif | BCP lokal RTO 1–6 jam/RPO ≤2–4 jam; MPD lokasi alternatif 12–48 jam/6–24 jam | Dua skenario berbeda; gunakan lokal untuk kegagalan parsial, bukan bencana situs |
| Hot site | Opsi pembanding MPD Tabel 5.2 | Tidak diasumsikan telah diadakan |
| Cloud DR/PDN | BCP RTO 3–6 jam/RPO ≤2–12 jam; MPD 1–4 jam/≤1–2 jam | Rancangan; bandingkan hasil restore aktual dengan Tabel 3.2B per VBF sebelum dipilih sebagai jalur siap |

**Gambar 4.1 Topologi Integrasi Data Center Utama dan Alternate Site DRC (Rancangan)**

```text
A101B: aplikasi/DB → NAS dan host warm lokal (pemulihan parsial)
A101B: artefak terenkripsi → situs luar lokasi (kandidat Cloud DR/PDN)
Situs aktif → pengguna melalui gateway/DNS setelah otorisasi dan validasi
Starlink/seluler → komunikasi posko; bukan lokasi eksekusi aplikasi
```

*Penerapan gambar: gambar ulang berdasarkan MPD hlm. 143; labeli jalur sebagai rancangan dan jangan tandai kandidat PDN sebagai aktif.*

### RV-033 — Bab IV · hlm. 120–121, b. 5835–5876 · §4.3.3 seluruh kebijakan backup

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 2265, 4635, 5835–5876; MPD Tabel 5.3 b. 6649–6719; Desain Itsbat b. 129–160.

**Teks lama:**

```text
4.3.3 Kebijakan Data Backup, Synchronisation, dan Replikasi Data
1.​ Jaringan Inti (RPO = 0 Jam): Konfigurasi router, core switch, dan
firewall diekspor otomatis setiap kali terjadi perubahan (change-triggered)
ke repositori konfigurasi internal dan salinan terenkripsi di cloud.
2.​ Layanan Tier 1 — Gerbang ITK / SIAKAD & SSO (RPO <= 2 Jam):
Replikasi asinkron transaction log / incremental backup setiap 1–2 jam ke
NAS lokal, diikuti sinkronisasi terenkripsi ke Off-Site Cloud tiap 2 jam
serta full backup harian pukul 00.00 WITA.
3.​ Layanan Tier 2 — LMS Moodle, SIMKUR, & Email (RPO <= 4–12
Jam): Incremental DB & VM snapshot setiap 4 jam untuk LMS Moodle
(RPO <= 4 jam), serta differential/incremental backup setiap 12 jam
(pukul 12.00 dan 00.00 WITA) untuk SIMKUR dan Email (RPO <= 12
jam), dilengkapi full backup mingguan setiap hari Minggu pukul 01.00
WITA.
4.​ Layanan Tier 3 — Helpdesk, E-Office, SIM IAT, & Web Prodi (RPO
<= 12–24 Jam): Daily incremental backup terjadwal pukul 02.00 WITA
setiap malam ke NAS lokal dan disinkronkan secara asinkron ke off-site
cloud dengan masa retensi 14–30 hari.
```

**Teks baru:**

### 4.3.3 Kebijakan Data Backup, Synchronisation, dan Replikasi Data

Gunakan 3-2-1-1-0 sebagai kebijakan rancangan: data produksi dan dua salinan pada dua media terpisah (misalnya SSD/NVMe produksi dan disk NAS), satu di luar lokasi, satu salinan immutable/WORM terisolasi dengan retensi sasaran minimum 30 hari, dan nol galat pada uji yang dilaporkan. NAS 24 TB adalah usulan pengadaan; kapasitas luar lokasi 10–20 TB adalah rentang rancangan, bukan kapasitas compute. Enkripsi salinan dan batasi akses serta pengelolaan kunci.

| Lapisan | Jadwal rancangan dan bukti |
|---|---|
| Baseline yang dilaporkan | NAS lokal sekitar 02.00 WITA; tidak membuktikan salinan off-site atau pencapaian RPO |
| Rancangan MPD Tabel 5.3 | Full dump NAS 02.00; delta off-site 03.30 WITA; log asinkron setiap jam, atau 15 menit saat FRS/KRS untuk DB yang didukung; jadwal bukan hasil implementasi |
| Kontrol konfigurasi | Ekspor konfigurasi terakhir yang disahkan setiap perubahan; verifikasi versi yang bisa dipulihkan |
| Verifikasi | Checksum setiap backup; dry-run restore otomatis akhir pekan setelah lulus validasi; uji pemulihan bulanan dan drill terstruktur minimal triwulanan, masing-masing dengan bukti tersendiri |

Jadwal full harian Tier 1 pukul 00.00, full mingguan Tier 2 Minggu 01.00 dan incremental harian Tier 3 pukul 02.00 dari draf lama tidak dianggap jadwal yang sudah berjalan. Untuk RPO ketat, ukur interval, lag, serta umur checkpoint valid di lokasi tujuan dan eskalasi sebelum batas Tabel 3.2B terlampaui. Uji transaction log MSSQL dan binlog MySQL/MariaDB sesuai inventaris; metode untuk satu DB tidak otomatis berlaku ke DB lain. Replikasi sinkron lokal hanya digunakan bila diperlukan, tersedia dan lulus uji latensi. Simpan hasil checksum, restore, umur titik pulih, layanan uji, galat dan tindakan korektif.

### RV-034 — Bab IV · hlm. 121, setelah b. 5876 · Gambar 4.2 sebelum §4.3.4

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** MPD hlm. 145/b. 6570, Tabel 5.3; MPD/REVISI MPD/aturan_pencadangan_321_itk.drawio; Audit N-04.

**Teks lama:**

—

**Teks baru:**

**Gambar 4.2 Skema Kebijakan Backup 3-2-1-1-0 (Rancangan)**

```text
Produksi → salinan NAS lokal (media terpisah) → salinan terenkripsi luar lokasi
           └─ salinan immutable terisolasi sesuai kebijakan retensi
Checksum tiap backup → dry-run akhir pekan → restore bulanan → drill triwulanan
Nol galat hanya dinyatakan untuk uji yang lulus dan terdokumentasi.
```

### RV-035 — Bab IV · hlm. 121–124, b. 5877–6217 · ganti §4.3.4 dan Tabel 4.5 utuh

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 5877–6217; ETS b. 149–167, 267–275; MPD hlm. 149–150/b. 6847–6858; Desain Itsbat b. 148–174; Audit Bagian 1.

**Teks lama:**

```text
4.3.4 Skenario Failover dan Failback Layanan IT yang “Kritis”
Tabel 4.5 Matriks Prosedur Skenario Failover dan Failback Layanan Kritis
window
(22.00–04.00
WITA).
```

**Teks baru:**

#### 4.3.4 Skenario Failover dan Failback Layanan TI Kritis

T+0 adalah awal gangguan yang dicatat, bukan waktu deklarasi. Incident Commander (Riska Kurniyanto Abdullah) mengotorisasi failover aplikasi, failback, dan penutupan status darurat operasional. Untuk deklarasi atau penutupan darurat institusional, CMT/Rektorat mengesahkan sesuai Bab II; prosedur keselamatan dan pemulihan jaringan rutin tetap dapat dimulai tanpa menunggu pengesahan. BC Coordinator (Danu Fajar Hendarto) dan Deputi (Achmad Fadhil Pratama) mencatat waktu, dampak per VBF, target, PIC, otorisasi, nomor tiket, lokasi aktif, bukti uji, penyimpangan dan keputusan. Pemulihan konektivitas dan penilaian daya dapat berjalan paralel; evakuasi tidak menunggu keputusan migrasi. Bila pemulihan lokal tidak diperkirakan aman atau tidak memenuhi RTO minimum layanan terdampak, putuskan eskalasi segera, bukan menunggu MTD habis.

Ruang A101B merupakan lokasi utama. FO Kilo 13/15 adalah dua rute dari satu operator; Starlink menyediakan kanal koordinasi berkapasitas terbatas, bukan hosting atau pengganti kapasitas kampus. PDN/Cloud DR warm standby, kanal VPN IPsec, instans cadangan, pemantauan, dan redundansi otomatis adalah rancangan. Gunakan hanya bila akses, instans/citra, checkpoint, jalur enkripsi, perubahan DNS dan uji pemulihan sudah dibuktikan. Jika belum tersedia atau gagal uji, pertahankan kanal darurat dan workaround Bab IV, eskalasi ke IC, serta catat target yang tidak tercapai; jangan mengumumkan layanan pulih.

Target per VBF mengikuti Tabel 3.2B sebagai satu-satunya matriks target bisnis. Peran dan pelapis di bawah mengikuti usulan Tabel 2.3 dan memerlukan konfirmasi. Jendela lama 22.00–04.00 WITA adalah enam jam, bukan 2–4 jam. Jam pengganti belum ditetapkan; target freeze 15–30 menit berasal dari MPD, bukan durasi seluruh kegiatan.

**Tabel 4.5 Matriks Prosedur Skenario Failover dan Failback Layanan Kritis**

| Tahapan | Langkah prosedur teknis | Pelaksana | Batas waktu | Indikator verifikasi |
|---|---|---|---|---|
| 1. Deteksi dan failover jaringan | Periksa status interface/neighbor serta koneksi dari dua titik. Saat Kilo 13 gagal, gunakan Kilo 15 melalui kebijakan rute teruji (BGP di edge/OSPF internal hanya jika dikonfigurasi; jika tidak, alihkan menurut runbook lokal), dan buka tiket Dedicated SRE Telkom. Jika kedua FO dipastikan tidak menyediakan konektivitas yang dibutuhkan posko, aktifkan Starlink teruji tanpa menunggu 30 menit dan QoS/throttling untuk posko; hentikan trafik non-kritis. Desain berikutnya: ISP independen, BGP multi-homing/SD-WAN, bukan nama lain bagi Kilo 15. | Barry dan Satrio Putra Wibowo; Dedicated SRE Telkom | T+0 mulai; Starlink segera setelah dual putus terverifikasi dan jalur dinyatakan siap; T+60 menit VBF-01; SLA respons SRE ≤1 jam dari eskalasi, bukan jaminan perbaikan | Log waktu, ping dan rute/neighbor aktif, jalur keluar dan pesan posko diuji, tiket terbuka. Jika hanya posko terhubung, laporkan layanan minimum/degradasi; jangan catat seluruh kampus pulih. |
| 2. Daya, termal dan keselamatan | Pantau beban serta runtime UPS (baseline rencana 8–24 jam, sekitar 8 jam beban penuh, konfirmasi meter), koordinasi genset Gedung A dan verifikasi ketersediaan stok solar sasaran 200 L dengan Sarpras. Gunakan Dual ATS dengan target transfer ≤10 detik hanya setelah terpasang dan lulus uji; jika belum, ikuti operasi manual petugas Sarpras. Bila ruang tidak laik akibat asap/kebakaran/suhu ekstrem, evakuasi dan isolasi oleh petugas berwenang; jangan menunggu UPS habis untuk menilai pemindahan layanan. | Muh. Yunus, Dwi Rahayu Ningsih, Sarpras ITK; IC menerima status | T+0 secara paralel; keputusan daya sebelum cadangan habis atau saat RTO terancam; ≤10 detik hanya target perpindahan ATS | Log sumber, beban, runtime, hasil uji ATS jika tersedia, status bahan bakar dan konfirmasi aman/larangan akses. |
| 3. Otorisasi dan provisioning | IC memilih pemulihan lokal/standby untuk gangguan parsial atau PDN/Cloud DR siap uji untuk kegagalan total. Isolasi host yang rusak dan blokir penulisan di lokasi lama; pastikan satu lokasi penulis. Untuk cloud, verifikasi VPN terenkripsi, penyimpanan dan akses; nyalakan VM atau container sesuai inventaris yang disahkan dari citra bersih; muat konfigurasi dan dependensi. Jika tidak siap, aktifkan workaround dan eskalasi. | Riska Kurniyanto Abdullah; Danu Fajar Hendarto dan Achmad Fadhil Pratama; Wahyudi Andrian, M. Iqbal Al-Haswan B, Barry | Mulai pada deteksi; sasaran provisioning T+60 menit untuk menjaga RTO Tier 1 | Otorisasi tercatat, akses dan dependensi diuji, lokasi penulis tunggal, instans sehat dan dapat mengakses salinan bersih. |
| 4. Restorasi dan cutover | Mulai dari jaringan/identitas lalu Gerbang, LMS, SIMKUR dan layanan lain sesuai dependensi/jam target (jalankan paralel jika aman). Pulihkan full backup bersih dan terapkan log berurutan sampai titik aman (transaction log MSSQL; binlog MySQL/MariaDB bila aktif dan tervalidasi). Catat titik terakhir yang diterapkan dan transaksi yang hilang. Uji dari jaringan luar; perbarui record DNS yang berlaku (A/AAAA/CNAME atau MX sesuai inventaris), reverse proxy dan endpoint API. Gunakan TTL 60–300 detik yang dipersiapkan dan diuji sebelumnya; cache lama dapat bertahan hingga TTL sebelumnya. Jangan buka tulis sebelum lulus verifikasi. | Wahyudi Andrian, M. Iqbal Al-Haswan B, Alief Firdaus Marsyah, Muhammad Yudha, M. Izzah Ramadhan; Barry dan Satrio Putra Wibowo | T+1/3/4/6/6/6/12/12/24 jam per VBF-01…09; beberapa pekerjaan dapat dimulai sebelum T+60 | Lag/titik pulih dalam RPO; validasi checksum cadangan, row count kritis dan konsistensi; lookup dari resolver eksternal, HTTP 200 pada endpoint uji, login SSO dan transaksi uji sesuai layanan. |
| 5. Rekonsiliasi dan buka operasi penuh | Hemy dan Dwi serahkan log manual FRS/nilai/presensi/tiket kepada pemilik proses. Cocokkan ID unik/timestamp, tinjau duplikasi/konflik, uji batch, masukkan data dengan persetujuan pemilik, simpan daftar pengecualian dan bukti transaksi; umumkan status lewat jalur Bab V. | Hemy Octantia, Dwi Rahayu Ningsih, Alief Firdaus Marsyah; Danu Fajar Hendarto dan pemilik proses | WRT per VBF sejak kesiapan teknis, dengan total RTO+WRT tidak melampaui MTD; eskalasi jika proyeksi terlampaui | Selisih log diselesaikan atau didaftarkan dengan pemilik dan tindak lanjut; tidak ada duplikasi/orphan yang belum ditangani pada data uji; persetujuan proses dicatat. |
| 6. Kesiapan failback dan reverse sync | Muh. Yunus dan Sarpras memverifikasi ruang laik: daya PLN/genset/UPS, AC, APAR dan fungsi sensor yang tersedia; uji kesehatan host Proxmox/jaringan. Salin baseline dari PDN tanpa mengubah penulis produksi. Pada jam sepi yang disetujui, umumkan maintenance, bekukan penulisan PDN, catat checkpoint akhir, terapkan delta ke Proxmox dan validasi. Bila delta/validasi gagal, batalkan switchback dan buka kembali penulisan PDN, tanpa mengaktifkan penulisan di A101B. | Muh. Yunus, Sarpras ITK, Dwi Rahayu Ningsih; Wahyudi Andrian, M. Iqbal Al-Haswan B, Danu Fajar Hendarto, Achmad Fadhil Pratama; otorisasi Riska Kurniyanto Abdullah | Persiapan sebelum jendela; target freeze 15–30 menit, bukan seluruh waktu pemeliharaan. Jika tak cukup, jadwal ulang | Checklist laik tercatat; checkpoint akhir cocok, checksum artefak dan row count tabel kritis sesuai, tidak ada transaksi akademik belum diterapkan pada titik pembekuan. |
| 7. DNS balik, hypercare dan penutupan | Arahkan DNS/reverse proxy ke A101B setelah uji; buka tulis di A101B saja. Pertahankan cloud standby selama hypercare. Jika uji gagal sebelum tulis, kembalikan DNS ke PDN; jika A101B sudah menerima tulis, bekukan dan rekonsiliasi delta baru sebelum mengaktifkan kembali PDN. Setelah stabil, IC mengakhiri status darurat, Humas menyampaikan pernyataan resmi, Danu/Achmad mengarsipkan AAR dan temuan. | Barry, Satrio Putra Wibowo, Alief Firdaus Marsyah, Muhammad Yudha, M. Izzah Ramadhan; Hemy Octantia; Danu Fajar Hendarto, Achmad Fadhil Pratama, Riska Kurniyanto Abdullah dan Humas ITK | Switchback dalam jendela yang disetujui; hypercare 1×24 jam sejak switchback sesuai BCP hlm. 124 | Resolusi ke kampus dari jaringan luar, login dan transaksi uji lulus, log serta metrik stabil, titik standby tersimpan, perintah pencabutan dan AAR tercatat. |

### RV-036 — Bab V · hlm. 125–126, b. 6221–6290 · §5.1 dan Gambar 5.1

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 5180–5210, 5221–5282, 6221–6290, 6630–6632; ISO PDF hlm. 29–30; Template DOCX Daftar Gambar; Audit N-04.

**Teks lama:**

```text
5.1 Protokol Komunikasi Krisis dan Emergency Response Procedures
```

**Teks baru:**

### 5.1 Protokol Komunikasi Krisis dan Emergency Response Procedures

Prioritaskan keselamatan. Evakuasi melalui jalur dan titik kumpul yang telah diverifikasi Sarpras; lakukan pendataan personel. Hanya petugas berwenang boleh mengisolasi daya bila aman dan alat darurat tersedia. Keberadaan EPO, titik kumpul dan rute keluar belum terverifikasi. Jangan menunggu keputusan pemulihan TI untuk memulai evakuasi.

Incident Commander memverifikasi status bersama koordinator dan deputi; Hemy/Helpdesk menerima, mencatat dan menindaklanjuti laporan pengguna. Tim teknis menghubungi SRE Telkom atau Sarpras sesuai jenis gangguan. Humas ITK menyampaikan pernyataan resmi atas otorisasi Rektorat (Single Voice). Catat waktu kejadian (T+0), deteksi, deklarasi, keputusan, pihak yang dihubungi, penerimaan pesan masuk/keluar dan tindak lanjut pada incident master log.

**Gambar 5.1 Alur Komunikasi Krisis dan Protokol Pelaporan Golden Hour**

```text
Deteksi → verifikasi teknis dan laporan ke IC (sasaran 0–15 menit)
→ klasifikasi/aktivasi Call Tree terkendali (sasaran 15–30 menit)
→ pemberitahuan awal: ≤60 menit sejak deteksi dan ≤30 menit sejak deklarasi bila berlaku
→ pembaruan Tier 1 setiap 60 menit; Tier 2–4 setiap dua jam sampai all-clear
```

Jika dua batas notifikasi berlaku, patuhi batas yang jatuh lebih dahulu. Pakai kanal teruji sesuai §4.2.3; bila pesan tidak diterima, gunakan kanal cadangan, eskalasi dan catat hasil. WhatsApp hanya untuk instruksi dan status, bukan data pribadi.

**Templat internal:** “Pada [waktu], [VBF] terdampak. Status [status]. Penanggung jawab [peran]. Lakukan [tindakan]. Pembaruan berikut [waktu].”

**Templat sivitas:** “Layanan [nama] terganggu sejak [waktu]. Gunakan [workaround yang telah disahkan]. Pembaruan berikut [waktu] melalui [kanal resmi].”

**Templat notifikasi pelindungan data:** “Peristiwa [ringkasan], data terdampak [cakupan terverifikasi], waktu dan cara diketahui [fakta], langkah penanganan [tindakan], kontak resmi [kanal].” Jika kejadian memenuhi kriteria kegagalan pelindungan data pribadi, petugas berwenang memverifikasi pemicu tenggat 3 × 24 jam dan penerima yang berlaku, termasuk subjek data dan lembaga yang berwenang, sesuai UU No. 27 Tahun 2022. Batas tersebut bukan tenggat umum untuk downtime.

### RV-037 — Bab V · hlm. 126–127, b. 6291–6307 · §5.2 narasi; angka b. 6301–6302

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP b. 6291–6307, 1178–1199, 4623; Notulensi gabungan b. 71–82; ISO PDF hlm. 24–25.

**Teks lama:**

```text
5.2 Program Pelatihan dan Awareness Karyawan/Pegawai/Staff
memanfaatkan alokasi anggaran OpEx Pelatihan & Sertifikasi SDM sebesar
Rp25.000.000 per tahun (Tabel 1.1B), dirancang program pelatihan dan
```

**Teks baru:**

### 5.2 Program Pelatihan dan Awareness Karyawan/Pegawai/Staff

Wawancara menjelaskan pelatihan pengembangan sistem menggunakan AI; sumber ini belum membuktikan bahwa setiap petugas telah terlatih untuk ICS, pemulihan TI atau tanggap darurat. Paket pelatihan dan sertifikasi mengikuti Tabel 1.1B sebesar Rp22.000.000 per tahun. Seluruh personel memperoleh briefing sesuai perannya, sedangkan sertifikasi hanya untuk perwakilan sesuai paket anggaran. BC Coordinator menyimpan daftar hadir, hasil pre/post-test dan uji praktik, bukti kompetensi, kebutuhan remediasi serta hasil uji ulang. Peserta yang belum memenuhi kriteria mengikuti remediasi sebelum menjadi penanggung jawab tunggal.

### RV-038 — Bab V · hlm. 128, b. 6310–6388 · setelah Tabel 5.1

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** BCP Tabel 5.1 dan b. 6303–6306; ISO PDF hlm. 25 Klausul 7.3; Audit N-07.

**Teks lama:**

—

**Teks baru:**

Briefing bagi orang yang bekerja di bawah kendali unit mencakup kebijakan kontinuitas, kontribusi terhadap efektivitas BCMS, konsekuensi jika ketentuan tidak diikuti, serta tanggung jawab sebelum, saat dan setelah gangguan. Gunakan contoh tugas dan pelapis dari RACI/Call Tree yang disahkan. Evaluasi peserta dengan contoh keputusan eskalasi, penggunaan prosedur manual dan pencatatan bukti.

### RV-039 — Bab V · hlm. 129–131, b. 6391–6497 · §5.3 dan Tabel 5.2

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP Tabel 1.1B/5.2 dan b. 6409–6414; Notulensi gabungan b. 65–79; ISO PDF hlm. 31; Audit Bagian 2 dan N-02.

**Teks lama:**

```text
5.3 Perancangan Skenario Pengujian BCP (Walkthrough, Tabletop, dan
Simulation)
sesungguhnya terjadi (Snedaker, 2014; ISO 22301:2019 Klausul 8.5). Selaras
dengan alokasi anggaran OpEx Simulasi Tabletop Drill sebesar Rp10.000.000 per
semester (Tabel 1.1B) serta risiko prioritas tinggi pada Mini Risk Register (Tabel
3.1), UPA TIK ITK menetapkan empat tingkat pengujian bertahap dari risiko
terendah hingga pengujian operasional penuh: Walkthrough/Checklist Review,
Tabletop Exercise, Simulation/Functional Drill, dan Full Interruption Test
sebagaimana dirinci pada Tabel 5.2.
Kepala UPA TIK, 13
Staf Teknis, Sarpras,
Humas
ITK,
dan
Bagian Akademik
Semesteran (Tiap
6 Bulan — OpEx
Rp10 jt/smt)
```

**Teks baru:**

### 5.3 Perancangan Skenario Pengujian BCP (Walkthrough, Tabletop, dan Simulation)

Program latihan mengukur ketercapaian RTO, RPO, WRT, MBCO dan komunikasi. Dua tabletop memperoleh alokasi Rp10.000.000 per tahun total, bukan per semester. Peserta tabletop terdiri dari **13 personel UPA TIK termasuk Kepala UPA TIK**, serta Sarpras, Humas dan Bagian Akademik sesuai skenario. Lakukan latihan terjadwal dan uji terarah sesudah perubahan signifikan (§5.4). Tindakan fisik pada layanan produksi bukan langkah awal uji.

**Tabel 5.2 Matriks Skenario Pengujian BCP (Testing & Exercises)**

| Mode dan frekuensi | Fokus | Bukti lulus dan pemilik pemeriksaan |
|---|---|---|
| Walkthrough triwulanan | R-04/R-10/R-11: roster, Call Tree, logbook dan akses salinan luring | Danu/Achmad memeriksa versi dan penerimaan; Dwi/Yunus menunjukkan log inspeksi dan akses |
| Tabletop semester pertama | R-01/R-03/R-07/R-12: listrik, panas, api dan kerusakan alam | IC, Yunus dan Sarpras melatih evakuasi, alih daya, keputusan pemindahan dan all-clear; catat waktu/gap |
| Tabletop semester kedua | R-05/R-06/R-08: FRS, instruksi palsu dan putus dual FO | IC, Hemy, Barry, Satrio dan SRE menguji call-back, persetujuan dua orang, notifikasi, kanal posko dan workaround |
| Simulation/parallel terisolasi tahunan | R-02/R-09 dan R-08: kehilangan NAS, restore multi-DBMS dan jalur cadangan | Wahyudi, Iqbal dan pemilik proses menguji salinan, titik pulih, fungsi minimum, RTO/RPO/WRT, rollback dan selisih terhadap MTD tanpa memutus produksi |
| Full interruption terkontrol, 2–3 tahun jika disetujui | Skenario kegagalan fasilitas; tidak mengasumsikan UPS/ATS telah memenuhi target | Penilaian dan izin tertulis, uji nonproduksi lebih dulu, rencana rollback dan otorisasi keselamatan Sarpras adalah prasyarat |
| Uji terarah setelah perubahan signifikan | Lingkup yang berubah dan dependensinya | Koordinator mencatat skenario, hasil, owner dan tindak lanjut |

BC Coordinator menyusun AAR maksimal tujuh hari kerja setelah pengujian. Catat tujuan, waktu aktual terhadap target, dampak, hasil, gap, tindakan, PIC, tenggat dan bukti efektivitas tindak lanjut.

### RV-040 — Bab V · hlm. 130, b. 6424–6438 · walkthrough dan akses rencana

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 1057–1067, 6424–6438; ISO PDF hlm. 30; Audit N-06.

**Teks lama:**

—

**Teks baru:**

BC Coordinator memelihara salinan terkendali BCP, runbook dan ringkasan buku saku yang dapat diakses petugas berwenang di lokasi alternatif tanpa WAN atau SSO utama. Tentukan penyimpan, lokasi, versi, hak akses dan pembaruan setelah setiap perubahan. Dalam walkthrough, setiap PIC membuktikan dapat mengambil versi yang berlaku melalui jalur luring. Nomor kontak personal disimpan terpisah dengan akses terbatas.

### RV-041 — Bab V · hlm. 131–132, b. 6499–6515 · audit internal dan alokasi

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP b. 1237–1273, 6499–6515; ISO PDF hlm. 32 §9.2; SNI 8799-3:2019 b. 1919, 3471.

**Teks lama:**

```text
5.4 Strategi Audit Kepatuhan dan BC/DR Plan Maintenance Cycle
1. Strategi Audit Kepatuhan Internal dan Eksternal
Audit kepatuhan dilaksanakan minimal satu kali setiap tahun bekerja sama
dengan Satuan Pengawasan Internal (SPI) ITK untuk memverifikasi kesesuaian
implementasi BCP terhadap ISO 22301:2019, SNI 8799-1:2023 (Pusat Data), PP
No. 71 Tahun 2019 (PSTE), Perpres No. 95 Tahun 2018 (SPBE), dan UU No. 27
Tahun 2022 (PDP). Ruang lingkup audit mencakup: (a) verifikasi log
pemeliharaan preventif harian UPS dan genset; (b) pemeriksaan integritas salinan
backup 3-2-1 dan log uji restorasi; (c) kelengkapan bukti pelatihan staf dan
dokumen After-Action Report (AAR); serta (d) pemutakhiran daftar kontak
Emergency Call Tree.
```

**Teks baru:**

### 5.4 Strategi Audit Kepatuhan dan BC/DR Plan Maintenance Cycle

Rencanakan audit internal tahunan dengan SPI ITK pada pos Tahap VI sebesar Rp5.000.000 per tahun (Tabel 1.1B). Untuk setiap audit tetapkan lingkup, kriteria, metode/sampel, tanggung jawab dan jadwal. Pilih auditor yang objektif dan tidak memeriksa pekerjaan sendiri; periksa bukti pemeliharaan, backup/restore, pelatihan, AAR dan kemutakhiran call tree. Laporkan temuan ke manajemen, simpan bukti, tugaskan tindakan dan tenggat, lalu verifikasi serta laporkan tindak lanjut. Audit eksternal atau sertifikasi tidak diklaim telah dilakukan.

### RV-042 — Bab V · hlm. 131–132, b. 6516–6535 · PDCA, management review dan pemicu

- **Aksi:** Ganti
- **Status:** Siap
- **Sumber repo:** BCP b. 6409–6414, 6516–6535; ISO PDF hlm. 31–34 §§8.5, 9.3, 10; Audit N-08.

**Teks lama:**

```text
2. Siklus Pemeliharaan Berkelanjutan (Plan-Do-Check-Act / PDCA)
Pemeliharaan dokumen BCP dijalankan secara siklikal melalui empat fase:
(a) Plan: meninjau ulang konteks organisasi, memperbarui Mini Risk Register,
dan mengkalibrasi ulang nilai RTO/RPO/MTD sesuai pertumbuhan pengguna
ITK; (b) Do: mengimplementasikan strategi mitigasi proaktif, melaksanakan
program pelatihan SDM, serta menjaga kesiapan situs pemulihan dan backup; (c)
Check: menjalankan audit kepatuhan tahunan, tinjauan manajemen (Management
Review), serta empat tingkat pengujian BCP; dan (d) Act: mengeksekusi tindakan
korektif berdasarkan temuan audit dan AAR untuk memperbarui dokumen
BCP/DRP.
3. Pemicu Perubahan Dokumen (Change Triggers)
Selain peninjauan terjadwal tahunan, pembaruan dokumen BCP wajib
segera dipicu apabila terjadi: (a) perubahan signifikan arsitektur perangkat
```

**Teks baru:**

Pimpinan meninjau BCMS pada interval terencana, dengan agenda yang dibedakan dari audit: status tindakan sebelumnya, perubahan eksternal/internal, tren uji dan audit, umpan balik, BIA, risiko, perubahan sumber daya dan pelajaran insiden/nyaris insiden. Catat keputusan, penanggung jawab, tenggat, sumber daya dan ukuran efektivitas; komunikasikan keputusan kepada pihak relevan dan simpan hasilnya.

Untuk ketidaksesuaian, kendalikan akibatnya, telusuri akar sebab dan kemungkinan muncul di tempat lain, lakukan tindakan dan verifikasi efektivitasnya. Gunakan waktu pulih aktual dan temuan berulang sebagai contoh ukuran; simpan buktinya. Perubahan signifikan pada arsitektur/jaringan, migrasi, layanan, personel, regulasi, insiden atau kegagalan target memicu peninjauan; jika memengaruhi kemampuan pemulihan atau konteks organisasi, lakukan pula uji terarah pada Tabel 5.2 dan catat AAR.

### RV-043 — Bab V · hlm. 132, setelah b. 6535 · Gambar 5.2

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** BCP b. 6516–6535; ISO PDF hlm. 32–34; Template DOCX Daftar Gambar; Audit N-04.

**Teks lama:**

—

**Teks baru:**

**Gambar 5.2 Siklus Pemeliharaan Dokumen Berkelanjutan (PDCA ISO 22301)**

```text
Plan: konteks → BIA/risiko → sasaran
  → Do: strategi, pelatihan, backup, kesiapan
  → Check: uji, audit independen dan tinjauan pimpinan
  → Act: tindakan, verifikasi efektivitas dan revisi terkendali
  → kembali ke Plan; perubahan signifikan juga memicu uji terarah.
```

### RV-044 — Bab V · hlm. 133, b. 6538–6581 · Tabel 5.3

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 6538–6581; Panduan Final b. 50–55; ISO PDF hlm. 33–34.

**Teks lama:**

```text
Tabel 5.3 Siklus Pemeliharaan Dokumen BCP (Change Management Record)
Versi
Dokumen
Tanggal
Pembaruan
Bagian yang Diubah
Alasan Pembaruan
Disahkan
Oleh
Ver 1.0
19 Oktober 2026
Draft Awal Dokumen BCP UPA TIK ITK (Bab
I–III)
Penyusunan laporan awal Evaluasi
Tengah Semester (ETS).
Tim Perumus
BCP
Kelompok 4
Ver 1.1
28 Oktober 2026
Penyempurnaan Bab I, II, dan III sesuai temuan
lapangan UPA TIK
Sinkronisasi
naskah
laporan
komprehensif
ETS
berbasis
wawancara lapangan.
Kepala
UPA
TIK ITK
Ver 2.0
3 Desember 2026
Penambahan Bab IV (Strategi BCP & Integrasi IT
DRP), Bab V (Komunikasi Krisis, Testing, Audit &
Maintenance), dan Daftar Pustaka
Penyelesaian Laporan Final Project
BCP UPA TIK ITK berbasis ISO
22301:2019 & Snedaker (2014).
Fasilitator
Mata
Kuliah
BCP
```

**Teks baru:**

**Tabel 5.3 Siklus Pemeliharaan Dokumen BCP (Change Management Record)**

| Versi | Tanggal yang tercatat pada draf | Bagian yang diubah | Status bukti pengesahan |
|---|---|---|---|
| 1.0 | 19 Oktober 2026 | Draf awal Bab I–III/ETS | Catatan tim; bukan bukti pengesahan |
| 1.1 | 28 Oktober 2026 | Penyempurnaan Bab I–III pascawawancara | Pengesahan mitra belum terverifikasi |
| 2.0 | 3 Desember 2026 | Bab IV, Bab V dan Daftar Pustaka | Pengesahan fasilitator belum terverifikasi |

Tanggal di atas adalah riwayat yang tercantum pada draf, bukan tanggal penandatanganan terverifikasi. Catat bukti otorisasi, versi, peran, tanggal dan lokasi dokumen hanya setelah bukti asli tersedia.

### RV-045 — Belakang · hlm. 134–136, b. 6584–6646 · Daftar Pustaka

- **Aksi:** Ganti
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** BCP b. 6584–6646; ISO PDF sampul; MPD/MATERI/MATERI FULL/SNI/ekstrak TXT/SNI 8799-2_2023.txt b. 173 dan SNI 8799-3 2019.txt b. 173; MPD/MATERI/MATERI FULL/REFERENSI/ekstrak TXT/ANSI_Tia-942.txt b. 4; ETS b. 32–33.

**Teks lama:**

```text
6. Gregory, P. (2008). IT Disaster Recovery Planning for Dummies. Wiley
Publishing.
```

**Teks baru:**

Pertahankan entri yang tidak diubah, termasuk ISO 22301:2019, UU PDP dan Snedaker. Ganti entri Gregory dengan: **Gregory, P., & Rothstein, P. J. (2007). *IT Disaster Recovery Planning For Dummies*. Wiley.**

Tambahkan entri berikut dan urutkan ulang daftar:
- Badan Standardisasi Nasional. (2023). *SNI 8799-2:2023: Teknologi informasi — Pusat data — Bagian 2: Sistem manajemen pusat data*.
- Badan Standardisasi Nasional. (2019). *SNI 8799-3:2019: Teknologi informasi — Pusat data — Bagian 3: Panduan audit pusat data*.
- Telecommunications Industry Association. (2005). *ANSI/TIA-942-2005: Telecommunications Infrastructure Standard for Data Centers*. (Edisi yang tersedia di repo sebagai acuan pembanding; bukan sertifikasi lokasi atau asumsi bahwa edisi ini membuktikan target Rated 2.)
- Kelompok 4. *Notulensi hasil wawancara UPA TIK ITK*, notulensi Pak Riska dan notulensi Bu Dwi, arsip proyek.
- Kelompok 4. *Transkrip wawancara Pak Riska*, arsip proyek, berkas berlabel 17 Oktober 2026. Salinan identik bukan sumber independen kedua.
- Kelompok 4. *Revisi ETS BCP*, bagian anggaran. Rujukan umum Standar Biaya Masukan tercatat pada rancangan; nomor/tahun regulasi dan dokumen penawaran belum terverifikasi sehingga tidak diisi dengan perkiraan.

### RV-046 — Belakang · sesudah hlm. 136, b. 6646 · Lampiran A: Form BIA

- **Aksi:** Tambah
- **Status:** Siap
- **Sumber repo:** Panduan Final b. 88–93; BCP Tabel 3.3; MPD Tabel 4.3–4.6.

**Teks lama:**

—

**Teks baru:**

# LAMPIRAN PENDUKUNG

## Lampiran A — Form/Tabel Kalkulasi Detail BIA

| VBF / pemilik proses | Periode normal/puncak dan skenario | Durasi | Volume terdampak | Jam-orang × tarif resmi | Biaya langsung terdokumentasi | Dampak nonmoneter / sumber | Titik tak tertoleransi (MTD) | MBCO dan satuan | RTO / RPO / WRT | Asumsi, bukti dan persetujuan |
|---|---|---|---|---|---|---|---|---|---|---|
| [kode/nama/peran] | [periode dan kondisi] | [jam] | [volume dan unit] | [jam × tarif] | [nominal dan sumber] | [operasional/reputasi/hukum] | [jam dan alasan] | [fungsi/kapasitas] | [jam/jam/jam] | [sumber, penilai, tanggal] |

Jumlahkan biaya tenaga kerja dan biaya langsung hanya bila tidak tumpang tindih. Simpan asumsi dan jangan mengisi angka yang belum didukung sumber.

### RV-047 — Belakang · sesudah hlm. 136, b. 6646 · Lampiran B: hasil uji, crosswalk dan bukti

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** Panduan Final b. 88–93; Panduan ETS b. 54–62; BCP b. 6409–6414; MPD Tabel 4.1 dan 5.3.

**Teks lama:**

—

**Teks baru:**

## Lampiran B — Bukti Pemulihan, Persilangan MPD dan Daftar Bukti

| Bukti uji | Kolom isian |
|---|---|
| Identitas | [tanggal, lokasi, versi, skenario, PB/VBF, PIC, izin] |
| Target dan hasil | [RTO/RPO/WRT/MBCO target dan aktual, umur checkpoint, waktu T+0, waktu minimum dan operasi penuh] |
| Verifikasi | [hasil restore, integritas, fungsi uji, pengecualian, rollback dan keputusan] |
| Tindak lanjut | [temuan, akar sebab, PIC, tenggat, hasil verifikasi efektivitas dan persetujuan] |

Persilangan desain: **Tabel 4.2/4.3 BCP ↔ Tabel 4.1 MPD** untuk PB; **Tabel 3.2B BCP ↔ Tabel 4.6 MPD** untuk perbedaan target per VBF dan agregat tier; **§4.3.2–4.3.4 BCP ↔ Bab V MPD** untuk situs, backup dan prosedur. Bab MPD yang belum final bukan prasyarat untuk membaca SOP ini.

Daftar bukti: transkrip Riska (satu sumber, meskipun ada dua salinan), notulensi Pak Riska, transkrip dan notulensi Bu Dwi, notulensi gabungan, inventaris, hasil uji, surat korespondensi/tanggapan mitra dan bukti asistensi yang benar-benar tersedia. Untuk bukti yang belum tersedia, tulis **belum terverifikasi**; akses ke kontak, inventaris sensitif dan rekaman uji dibatasi.

### RV-048 — Belakang · sesudah hlm. 136, b. 6646 · Lampiran C: Logbook

- **Aksi:** Tambah
- **Status:** Perlu konfirmasi kelompok/mitra
- **Sumber repo:** Template DOCX Daftar Tabel C.1; Panduan Final b. 92, 225–231.

**Teks lama:**

—

**Teks baru:**

## Lampiran C — Logbook Bimbingan Asistensi

**Tabel C.1 Logbook Catatan Asistensi Resmi Kelompok BCP**

| Tanggal | Fasilitator/asisten | Topik dan masukan | Revisi yang disepakati | Penanggung jawab | Bukti dan status |
|---|---|---|---|---|---|
| [tanggal sesi] | [nama sesuai bukti] | [catatan aktual] | [tindak lanjut] | [nama/peran] | [rujukan atau status] |

Isi dari catatan asistensi yang benar-benar tersedia, bukan dari perkiraan jadwal.
