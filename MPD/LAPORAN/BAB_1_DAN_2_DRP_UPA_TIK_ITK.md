# LAPORAN FINAL PROJECT

## MANAJEMEN PUSAT DATA (SI2514032)

### Semester Gasal 2026/2027

---

## DOKUMEN DISASTER RECOVERY PLAN (DRP)

### DATA CENTER UPA TIK INSTITUT TEKNOLOGI KALIMANTAN

---

**Disusun Oleh:**
Kelompok - Kelas B, Angkatan 2023
Program Studi S1 Sistem Informasi
Jurusan Matematika dan Teknologi Informasi
Institut Teknologi Kalimantan (ITK)

| No  | Nama Anggota            |
| --- | ----------------------- |
| 1   | Ariel Itsbat Nurhaq     |
| 2   | Dzakwan Fatih Fadhilah  |
| 3   | Risky Nur Fatimah Bahar |

**Dosen Pengampu:** Ir. I Putu Deny Arthawan S. P., S.Kom., M.Kom.
**Mitra Organisasi:** Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK) Institut Teknologi Kalimantan (ITK)

---

# BAB 1

# PENDAHULUAN

---

## 1.1 Profil Organisasi dan Lingkup Layanan TIK

### 1.1.1 Gambaran Umum Organisasi

Institut Teknologi Kalimantan (ITK) merupakan perguruan tinggi negeri yang berlokasi di Balikpapan, Kalimantan Timur. Sebagai institusi pendidikan tinggi yang terus berkembang, ITK bergantung secara kritis pada infrastruktur Teknologi Informasi dan Komunikasi (TIK) untuk mendukung seluruh proses bisnis akademik dan operasional kampus.

**Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK)** adalah unit kerja yang bertanggung jawab atas perencanaan, pengelolaan, pengoperasian, dan pemeliharaan seluruh infrastruktur TIK di lingkungan ITK. Unit ini merupakan tulang punggung layanan digital kampus yang melayani lebih dari **7.000 mahasiswa aktif** serta sekitar **400 dosen dan tenaga kependidikan** setiap harinya.

Secara historis, unit ini awalnya berdiri dengan nomenklatur **UPT TIK (Unit Pelaksana Teknis TIK)** sejak awal berdirinya ITK, kemudian disesuaikan menjadi **UPA TIK (Unit Penunjang Akademik TIK)** mengikuti perkembangan regulasi tata kelola perguruan tinggi negeri. Hingga saat ini, UPA TIK telah mengalami tiga kali pergantian kepemimpinan:

| Periode              | Kepala UPA TIK |
| -------------------- | -------------- |
| Periode 1            | Bapak Samsul   |
| Periode 2            | Bapak Tegar    |
| Periode 3 (Saat Ini) | Bapak Rizka    |

Dasar hukum pembentukan dan tata kerja UPA TIK mengacu pada dokumen **Struktur Organisasi dan Tata Kerja (SOTK) ITK** yang dapat diakses melalui portal resmi PPID ITK (ppid.itk.ac.id).

> **Sumber Data Primer:** Wawancara dengan Ibu Dwi Rahayu Ningsih (Penata Kelola STI/IT Support, UPA TIK ITK), dilaksanakan secara daring pada Semester Gasal 2026/2027. Durasi rekaman: 00:47:24.
>
> _"Kalau UPA TIK itu kalau sejauh yang saya tahu itu udah tiga kali kepengurusan si kepalanya berganti. Jadi dari awal itu Pak Samsul, terus kemudian Pak Tegar, dan juga sekarang itu ke Pak Rizka... Tapi mungkin namanya masih belum UPA, tapi sebelumnya itu UPT TIK."_
> -- Ibu Dwi Rahayu [Timestamp 06:12 - 06:38]

---

### 1.1.2 Visi, Misi, dan Tujuan Strategis

Visi, misi, dan tujuan strategis UPA TIK ITK diacu secara formal dari dokumen SOTK ITK yang dapat diakses melalui portal PPID ITK. Secara substantif, orientasi strategis UPA TIK mencakup:

**Visi:** Mewujudkan layanan TIK kampus yang andal, aman, dan berkelanjutan untuk mendukung proses akademik dan administratif ITK secara optimal.

**Misi:**

1. Menyediakan infrastruktur jaringan dan komputasi yang stabil dan berkualitas tinggi bagi seluruh sivitas akademika ITK.
2. Mengembangkan dan memelihara sistem informasi akademik yang terintegrasi, responsif, dan mudah diakses.
3. Memberikan layanan helpdesk dan dukungan teknis yang cepat dan profesional kepada pengguna.
4. Memastikan keamanan data dan keberlangsungan layanan TIK melalui penerapan tata kelola IT yang baik.

**Tujuan/Sasaran Strategis:**

- Menjaga _uptime_ layanan TIK kampus di atas 99% pada jam operasional aktif.
- Meminimalkan waktu pemulihan (_recovery time_) saat terjadi insiden atau bencana.
- Meningkatkan kompetensi SDM TIK melalui pelatihan dan sertifikasi berkelanjutan.

---

### 1.1.3 Struktur Organisasi UPA TIK ITK

UPA TIK ITK diperkuat oleh total **13 orang personel** termasuk Kepala UPA TIK, yang terbagi ke dalam **4 (empat) bidang/divisi** fungsional:

| No  | Bidang / Divisi                             | Fungsi Utama                                                                                                                                                                   | Jumlah SDM (Estimasi)            |
| --- | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------- |
| 1   | **Bidang Jaringan & Infrastruktur**         | Mengelola konektivitas jaringan kampus (Wifi tiap gedung, kabel LAN, switch, router), pemeliharaan fisik ruang server/data center, koordinasi teknisi ISP (PT Telkom) on-site. | ~3-4 orang                       |
| 2   | **Bidang Programmer / Pengembangan Sistem** | Merancang, mengodekan, dan memelihara aplikasi sistem informasi internal kampus.                                                                                               | **6 orang**                      |
| 3   | **Bidang Helpdesk**                         | Mengelola portal tiket IT (helpdesk.itk.ac.id), menangani reset password, pembuatan akun email resmi, dan aduan teknis sivitas akademika.                                      | ~1-2 orang                       |
| 4   | **Bidang IT Support & Administrasi**        | Mengurus administrasi surat-menyurat, pengadaan perangkat TI, dan pengelolaan anggaran keuangan UPA TIK.                                                                       | ~1-2 orang (termasuk narasumber) |

> _"Jadi kalau di UPA TIK itu ada 4 bagian, 4 bidang... yang menangani jaringan atau infrastruktur... bagian programmer atau yang pengembangan... Helpdesk... IT support... administrasi dan juga pengadaan."_
> -- Ibu Dwi Rahayu [Timestamp 10:24 - 11:23]

Kualifikasi SDM mayoritas berlatar belakang pendidikan S1 Sistem Informasi atau Teknik Informatika. Pelatihan terkini yang diikuti seluruh staf adalah **workshop pemanfaatan tools Artificial Intelligence** untuk optimalisasi pengembangan layanan kampus, atas arahan Wakil Rektor ITK.

---

### 1.1.4 Ketergantungan Operasional terhadap TIK

Seluruh proses bisnis utama ITK memiliki ketergantungan yang sangat tinggi terhadap infrastruktur TIK yang dikelola UPA TIK. Berikut adalah pemetaan layanan TIK kritis beserta proses bisnis akademik yang bergantung padanya:

| No  | Layanan TIK                         | Sistem/Aplikasi              | Proses Bisnis Kritis                           | Pengguna Utama            | Tingkat Kekritisan |
| --- | ----------------------------------- | ---------------------------- | ---------------------------------------------- | ------------------------- | ------------------ |
| 1   | Jaringan Internet & Intranet Kampus | Wifi/LAN seluruh gedung      | Akses internet untuk semua layanan             | Seluruh sivitas akademika | TERTINGGI          |
| 2   | Portal Gerbang & SIAKAD             | Gerbang ITK, SIAKAD          | FRS/KRS, absensi, data akademik                | Mahasiswa & Dosen         | SANGAT TINGGI      |
| 3   | SIMKUR                              | Sistem Informasi Kurikulum   | Penilaian akhir semester, rekapitulasi nilai   | Dosen & Akademik          | SANGAT TINGGI      |
| 4   | LMS                                 | Learning Management System   | Perkuliahan daring, tugas kuliah, ujian online | Mahasiswa & Dosen         | TINGGI             |
| 5   | SIM IAT                             | Sistem Tes Bahasa UPA Bahasa | Tes kemampuan bahasa mahasiswa                 | Mahasiswa                 | SEDANG             |
| 6   | Helpdesk Portal                     | helpdesk.itk.ac.id           | Pelaporan tiket gangguan IT (~30 tiket/bulan)  | Seluruh sivitas akademika | SEDANG             |
| 7   | Email Institusi                     | Email @itk.ac.id             | Komunikasi resmi kampus                        | Seluruh sivitas akademika | SEDANG             |

> _"Jaringan sih kalau menurut saya ya... paling kritis mungkin jaringan sih, kalau jaringan kan dipakai ke seluruh gedung dan itu kalau misalnya satu mati aja pasti udah langsung ada aduan masuk."_
> -- Ibu Dwi Rahayu [Timestamp 14:50 - 15:29]

> _"Gerbang sama LMS, tapi kalau misalnya udah masuk ke penilaian itu kan sekarang SIMKUR ya. Di SIMKUR untuk penilaian dosen itu juga termasuk yang krusial sih... kalau sistemnya down kan menghambat penilaian mahasiswa oleh dosen-dosen."_
> -- Ibu Dwi Rahayu [Timestamp 31:23 - 31:51]

UPA TIK juga berperan sebagai penyedia layanan untuk unit-unit lain di lingkungan ITK:

- **UPA Bahasa:** Sistem SIM IAT (Tes Bahasa) dibangun dan di-host di server UPA TIK.
- **Perpustakaan ITK:** Koordinasi pengelolaan sistem perpustakaan digital.
- **Program Studi & Fakultas:** Hosting website prodi (prodi.itk.ac.id) di bawah domain dan server UPA TIK.

Mekanisme pengajuan layanan sistem baru dari unit lain dilakukan melalui **surat permohonan dinas resmi** kepada Kepala UPA TIK, yang kemudian menilai kelayakan berdasarkan kapasitas _workload_ tim programmer.

---

### 1.1.5 Infrastruktur Fisik Data Center

**Lokasi Pusat Data:** Ruang server fisik UPA TIK ITK berlokasi di **Gedung A ITK**, menempati ruangan terpisah yang bersebelahan langsung dengan kantor UPA TIK (di depan gedung Perpustakaan ITK).

**Karakteristik Fisik:**

- Dilengkapi sistem pendingin udara (AC presisi) yang menjaga suhu operasional perangkat server tetap dalam rentang optimal.
- Skala ruangan saat ini bertaraf **menengah** (_on-premise server room_), masih di bawah skala data center komersial provider Tier-3/4 komersial.
- Akses fisik dikelola secara ketat dan eksklusif oleh **Divisi Jaringan & Infrastruktur** UPA TIK.

> _"Ada ruang sendiri di Gedung A... ya dingin sih, dingin cuman belum terlalu besar juga."_
> -- Ibu Dwi Rahayu [Timestamp 13:23 - 13:52]

**Sistem Redundansi Daya (Power Continuity Hierarchy):**

| Level   | Waktu Aktivasi                 | Mekanisme                                                                     | Pengelola                        |
| ------- | ------------------------------ | ----------------------------------------------------------------------------- | -------------------------------- |
| Level 1 | Saat PLN padam (0 - ~30 menit) | UPS (Uninterruptible Power Supply) Baterai -- mencegah _hard shutdown_ server | UPA TIK (Divisi Infrastruktur)   |
| Level 2 | ~30 menit ke atas              | Genset Kampus ITK                                                             | Sarana & Prasarana (Sarpras) ITK |
| Level 3 | Pemadaman Berkepanjangan       | Koordinasi eskalasi dengan PLN untuk estimasi _recovery time_                 | UPA TIK + PLN                    |

**Kemitraan Vendor ISP (PT Telkom):**
PT Telkom menempatkan **1 (satu) teknisi khusus** yang bertugas _standby on-site_ di kantor UPA TIK setiap hari kerja, untuk mempercepat diagnosis sumber gangguan (internal ITK vs. transmisi Telkom).

---

## 1.2 Pemilihan Taksonomi/Model Arsitektur Data Center

### 1.2.1 Tinjauan Jenis Arsitektur Data Center

Dalam konteks perencanaan infrastruktur TIK, terdapat empat model arsitektur data center yang lazim digunakan:

1. **On-Premise Data Center:** Fasilitas komputasi dan penyimpanan yang dibangun, dimiliki, dan dioperasikan sepenuhnya di dalam lingkungan fisik organisasi sendiri.
2. **Colocation Data Center:** Organisasi menyewa ruang rack/cage di fasilitas data center milik pihak ketiga (vendor), sementara perangkat keras tetap milik organisasi.
3. **Cloud Data Center:** Infrastruktur komputasi, penyimpanan, dan jaringan disewa berbasis layanan (_as-a-service_) dari penyedia cloud publik (AWS, Azure, GCP) atau private cloud.
4. **Edge Data Center:** Infrastruktur komputasi skala kecil yang ditempatkan mendekati lokasi pengguna akhir (_edge of network_) untuk meminimalkan latensi.

### 1.2.2 Analisis dan Justifikasi Pemilihan Model Arsitektur

Berdasarkan hasil observasi lapangan dan wawancara mendalam dengan UPA TIK ITK, **model arsitektur yang saat ini diimplementasikan adalah On-Premise Data Center**. Berikut adalah analisis komparatif keempat model:

| Kriteria Analisis               | On-Premise (TERPILIH)                   | Colocation        | Cloud              | Edge          |
| ------------------------------- | --------------------------------------- | ----------------- | ------------------ | ------------- |
| Kontrol & Kedaulatan Data       | PENUH -- semua data di server milik ITK | Sebagian          | Rendah             | Sebagian      |
| Biaya Investasi Awal (CapEx)    | Tinggi                                  | Sedang            | Rendah             | Sedang        |
| Biaya Operasional (OpEx)        | Sedang                                  | Sedang-Tinggi     | Bisa sangat tinggi | Sedang        |
| Skalabilitas                    | Terbatas kapasitas fisik                | Fleksibel         | Sangat fleksibel   | Terbatas      |
| Kepatuhan Regulasi Data Privasi | Sangat Baik                             | Baik              | Bergantung vendor  | Baik          |
| Ketersediaan SDM Pengelola      | Ada (13 staf UPA TIK)                   | Bergantung vendor | Bergantung vendor  | Ada           |
| Latensi Akses Aplikasi Lokal    | Sangat Rendah                           | Rendah            | Sedang-Tinggi      | Sangat Rendah |
| Kesesuaian Konteks PTN          | **SANGAT SESUAI**                       | Sesuai            | Cukup Sesuai       | Kurang Sesuai |

**Justifikasi Pemilihan On-Premise:**

Pemilihan model **On-Premise Data Center** oleh UPA TIK ITK sangat tepat berdasarkan lima pertimbangan strategis berikut:

1. **Kedaulatan Data Akademik Nasional:** Sebagai Perguruan Tinggi Negeri (PTN), ITK memiliki kewajiban menjaga data mahasiswa, nilai akademik, dan data institusional sesuai regulasi perlindungan data negara. Model on-premise memberikan kontrol penuh atas seluruh lapisan data tanpa ketergantungan pihak ketiga.

2. **Keandalan Latensi untuk Aplikasi Kritikal:** Sistem akademik seperti SIAKAD, SIMKUR, Gerbang, dan LMS memerlukan latensi sangat rendah, terutama saat _peak load_ (masa FRS/KRS). Infrastruktur lokal on-premise memberikan respons terbaik bagi 7.000+ pengguna dalam jaringan kampus.

3. **Ekosistem Pengembangan Mandiri:** UPA TIK membangun dan memelihara sendiri hampir seluruh aplikasi sistem informasi kampus. Model on-premise memudahkan tim programmer dalam pengembangan, _testing_, _deployment_, dan _debugging_ langsung pada infrastruktur produksi.

4. **Ketersediaan SDM Teknis:** UPA TIK memiliki 13 personel terlatih, termasuk 6 programmer dan tim infrastruktur yang dedicated -- kapasitas ini memadai untuk mengelola infrastruktur on-premise.

5. **Aspek Finansial PTN:** Penggunaan layanan cloud berbasis langganan (_subscription_) menimbulkan beban anggaran yang fluktuatif, tidak sesuai dengan pola penganggaran pemerintah (DIPA) yang bersifat tahunan dan periodik.

---

## 1.3 Tujuan dan Ruang Lingkup Penyusunan Disaster Recovery Plan (DRP)

### 1.3.1 Latar Belakang Penyusunan DRP

Keberlangsungan layanan TIK UPA TIK ITK sangat krusial mengingat seluruh proses akademik kampus bergantung padanya. Berdasarkan data wawancara, UPA TIK telah mengalami beberapa insiden nyata yang berpotensi mengganggu operasional kampus:

| No  | Jenis Insiden                                  | Frekuensi                          | Dampak                                                               | Status Penanganan                                           |
| --- | ---------------------------------------------- | ---------------------------------- | -------------------------------------------------------------------- | ----------------------------------------------------------- |
| 1   | **Pemadaman Listrik PLN (Power Outage)**       | TERTINGGI                          | Mematikan seluruh jaringan dan server secara sistemik                | Ditangani bertingkat: UPS Baterai kemudian Genset Sarpras   |
| 2   | **Putusnya Kabel Jaringan Fisik**              | Pernah terjadi (di luar jam kerja) | Memutus akses jaringan satu atau lebih gedung kampus                 | Respons darurat oleh Divisi Infrastruktur di luar jam kerja |
| 3   | **Serangan Siber -- Injeksi/Defacement Judol** | Pernah terjadi                     | Penyusupan konten judi online pada website subdomain prodi.itk.ac.id | Ditangani tim programmer dalam 1 hingga beberapa hari kerja |

Fakta bahwa UPA TIK **belum memiliki dokumen Risk Register formal maupun Service Catalog berstandar SLA** (berdasarkan keterangan narasumber) menjadi urgensi utama penyusunan dokumen DRP ini. DRP ini dirancang untuk mengisi _gap_ dokumentasi tersebut dan menjadi acuan resmi prosedur penanganan bencana/insiden TIK di UPA TIK ITK.

### 1.3.2 Tujuan DRP

Dokumen Disaster Recovery Plan (DRP) ini disusun dengan tujuan:

1. **Meminimalkan Dampak Gangguan:** Memberikan panduan prosedural terstruktur untuk meminimalkan dampak insiden/bencana terhadap keberlangsungan layanan akademik ITK.
2. **Memastikan Pemulihan Cepat:** Menetapkan target waktu dan titik pemulihan (RTO/RPO/MTD) yang realistis dan terukur untuk setiap layanan TIK kritis.
3. **Meningkatkan Kesiapsiagaan:** Membangun kapabilitas dan kesiapsiagaan tim UPA TIK dalam menghadapi berbagai skenario bencana dan insiden TIK.
4. **Memenuhi Standar Tata Kelola:** Menjadi instrumen kepatuhan UPA TIK terhadap standar nasional (SNI 8799) dan internasional (ANSI/TIA-942, ISO 27001) dalam pengelolaan pusat data.
5. **Menjadi Referensi Perbaikan Berkelanjutan:** Menjadi dasar evaluasi dan peningkatan infrastruktur TIK ITK secara sistematis dan terdokumentasi.

### 1.3.3 Ruang Lingkup DRP

**Ruang Lingkup Yang Dicakup (In-Scope):**

- Seluruh infrastruktur fisik Ruang Server UPA TIK di Gedung A ITK.
- Sistem kelistrikan cadangan (UPS dan Genset) yang mendukung operasional data center.
- Infrastruktur jaringan kampus (core switch, router, AP Wifi antar gedung) yang dikelola Divisi Infrastruktur UPA TIK.
- Layanan aplikasi kritis: Gerbang ITK, SIAKAD, SIMKUR, LMS, dan SIM IAT.
- Layanan Helpdesk (portal helpdesk.itk.ac.id).
- Layanan email institusi (@itk.ac.id).
- Prosedur penanganan insiden keamanan siber (defacement, injeksi konten berbahaya) pada domain itk.ac.id.

**Ruang Lingkup Yang Tidak Dicakup (Out-of-Scope):**

- Infrastruktur listrik utama kampus (di bawah kendali Sarpras ITK).
- Pengelolaan konten website program studi (konten dikelola masing-masing prodi).
- Infrastruktur jaringan transmisi ISP (jaringan Telkom di luar kampus ITK).
- Sistem informasi yang di-host di luar server UPA TIK.

---

---

# BAB 2

# ACUAN / STANDAR TEKNIS TERKAIT

---

## 2.1 Pendahuluan

Dokumen Disaster Recovery Plan (DRP) Data Center UPA TIK Institut Teknologi Kalimantan ini disusun mengacu pada serangkaian standar teknis nasional dan internasional, regulasi, serta panduan industri yang relevan. Penyusunan berdasarkan acuan standar bertujuan untuk memastikan dokumen DRP ini memenuhi kriteria kualitas, kelengkapan, dan keabsahan teknis yang dapat dipertanggungjawabkan secara akademis maupun praktis.

Standar dan acuan yang digunakan dalam dokumen ini tidak terbatas pada ANSI/TIA-942 dan SNI 8799, melainkan juga mencakup standar manajemen risiko, keamanan informasi, sistem MEP (Mekanikal-Elektrikal-Plambing), serta referensi teknis lokal yang relevan dengan konteks UPA TIK ITK.

---

## 2.2 Standar Infrastruktur Data Center

### 2.2.1 ANSI/TIA-942

**Judul Lengkap:** ANSI/TIA-942 - Telecommunications Infrastructure Standard for Data Centers
**Penerbit:** Telecommunications Industry Association (TIA)
**Tahun Terbit:** 2005 (diperbarui secara berkala)
**Status Penggunaan:** Acuan Primer - Wajib

ANSI/TIA-942 merupakan standar infrastruktur telekomunikasi yang paling banyak digunakan secara global sebagai acuan perancangan, pembangunan, dan operasional data center. Standar ini mendefinisikan klasifikasi **Tier (Tier I hingga Tier IV)** berdasarkan tingkat redundansi dan ketersediaan (_availability_) sistem, meliputi:

- **Arsitektur Ruang Data Center:** Tata letak ruang, _hot/cold aisle containment_, sistem penomoran rack.
- **Sistem Kelistrikan:** Skema distribusi daya ganda, UPS, Genset, PDU (Power Distribution Unit), kapasitas cadangan (N+1, 2N).
- **Sistem Pendinginan:** Kapasitas Computer Room Air Conditioning (CRAC/CRAH), redundansi pendingin.
- **Sistem Kabel:** Topologi kabel terstruktur, _pathway_ kabel horizontal dan vertikal.
- **Sistem Proteksi Kebakaran dan Keamanan Fisik.**

**Relevansi terhadap DRP UPA TIK ITK:**
Standar ANSI/TIA-942 digunakan sebagai dasar analisis klasifikasi Tier data center UPA TIK ITK (Bab 5), serta menjadi referensi dalam evaluasi kondisi eksisting (_before_) dan rekomendasi perbaikan (_after_) infrastruktur fisik.

---

### 2.2.2 SNI 8799 - Standar Nasional Indonesia untuk Pusat Data

**Judul Lengkap:** SNI 8799 - Pusat Data
**Penerbit:** Badan Standardisasi Nasional (BSN) Republik Indonesia
**Tahun Terbit:** Seri 2019-2023
**Status Penggunaan:** Acuan Primer - Wajib (Konteks Nasional)

SNI 8799 merupakan standar nasional Indonesia yang mengadopsi dan mengadaptasi ANSI/TIA-942 untuk konteks regulasi dan kondisi di Indonesia. SNI 8799 terdiri dari:

| Seri SNI                               | Judul                                               | Relevansi dalam DRP                                                                    |
| -------------------------------------- | --------------------------------------------------- | -------------------------------------------------------------------------------------- |
| **SNI 8799-1:2023**                    | Pusat Data - Bagian 1: Umum                         | Definisi, terminologi, dan persyaratan umum pusat data di Indonesia.                   |
| **SNI 8799-2:2023**                    | Pusat Data - Bagian 2: Infrastruktur Telekomunikasi | Persyaratan sistem kabel dan infrastruktur jaringan data center.                       |
| **SNI 8799-3:2019 & Amandemen 1:2020** | Pusat Data - Bagian 3: Panduan Audit Pusat Data     | Kerangka dan _checklist_ audit pusat data -- digunakan dalam Bab 8 (Pemeliharaan DRP). |

**Relevansi terhadap DRP UPA TIK ITK:**
SNI 8799 dijadikan referensi wajib dalam konteks regulasi nasional. SNI 8799-3 khususnya digunakan sebagai panduan audit dan pemeliharaan berkala dokumen DRP pada Bab 8.

---

## 2.3 Standar Manajemen Keamanan Informasi

### 2.3.1 ISO/IEC 27001:2022 - Information Security Management Systems

**Judul Lengkap:** ISO/IEC 27001:2022 - Information Security Management Systems (ISMS) - Requirements
**Penerbit:** ISO/IEC (International Organization for Standardization / International Electrotechnical Commission)
**Tahun Terbit:** 2022
**Status Penggunaan:** Acuan Primer - Manajemen Keamanan Informasi

ISO/IEC 27001 adalah standar internasional yang menetapkan persyaratan Sistem Manajemen Keamanan Informasi (SMKI). Standar ini mencakup:

- **Penilaian Risiko Keamanan Informasi:** Metodologi identifikasi, analisis, dan evaluasi risiko sebagai dasar Risk Register (Bab 3).
- **Kontrol Keamanan (Annex A):** Katalog 93 kontrol keamanan mencakup keamanan fisik, jaringan, kriptografi, kepatuhan, dan manajemen insiden.
- **Kesinambungan Bisnis:** Persyaratan perencanaan keberlangsungan TIK yang relevan dengan DRP ini.

**Relevansi terhadap DRP UPA TIK ITK:**
ISO/IEC 27001 menjadi kerangka acuan Matriks Penilaian Risiko (Bab 3), khususnya terkait ancaman keamanan siber yang telah terbukti terjadi di lingkungan UPA TIK ITK (insiden injeksi/defacement Judol).

---

### 2.3.2 ISO 31000:2018 - Risk Management

**Judul Lengkap:** ISO 31000:2018 - Risk Management - Guidelines
**Penerbit:** International Organization for Standardization (ISO)
**Tahun Terbit:** 2018
**Status Penggunaan:** Acuan Pendukung - Kerangka Manajemen Risiko

ISO 31000 menyediakan panduan prinsip dan kerangka umum manajemen risiko yang berlaku untuk semua jenis organisasi. Standar ini mendefinisikan proses manajemen risiko secara sistematis:

_Penetapan Konteks -> Identifikasi Risiko -> Analisis Risiko -> Evaluasi Risiko -> Penanganan Risiko -> Pemantauan dan Review_

**Relevansi terhadap DRP UPA TIK ITK:**
ISO 31000 digunakan sebagai panduan metodologi dalam Risk Assessment dan strategi mitigasi pada Bab 3 dan Bab 4 (Business Impact Analysis).

---

## 2.4 Standar Sistem MEP (Mekanikal-Elektrikal-Plambing) Data Center

### 2.4.1 ASHRAE Handbook: Fundamentals (2021)

**Judul Lengkap:** ASHRAE Handbook: Fundamentals (2021)
**Penerbit:** American Society of Heating, Refrigerating and Air-Conditioning Engineers (ASHRAE)
**Tahun Terbit:** 2021
**Status Penggunaan:** Acuan Primer - Sistem Pendinginan Data Center

ASHRAE Handbook Fundamentals menyediakan panduan ilmu dasar dan aplikasi praktis sistem HVAC (_Heating, Ventilation, and Air Conditioning_) yang sangat kritis dalam perencanaan tata udara (_thermal management_) ruang data center. Panduan ASHRAE mendefinisikan:

- **Zona Termal Data Center:** _Hot aisle/cold aisle containment_ untuk efisiensi pendinginan.
- **Rentang Suhu dan Kelembaban:** Kelas A1-A4 untuk perangkat IT sesuai kondisi lingkungan operasional.
- **Power Usage Effectiveness (PUE):** Metrik efisiensi energi data center.
- **Perhitungan Beban Panas (_Thermal Load_):** Kapasitas pendinginan berdasarkan _heat dissipation_ perangkat server.

**Relevansi terhadap DRP UPA TIK ITK:**
ASHRAE 2021 digunakan sebagai acuan dalam analisis sistem pendinginan presisi (Precision Air Cooling/PAC) ruang server UPA TIK ITK pada Bab 5.

---

### 2.4.2 NFPA 72, NFPA 75, dan NFPA 76 - Sistem Proteksi Kebakaran

**Penerbit:** National Fire Protection Association (NFPA)
**Status Penggunaan:** Acuan Pendukung - Proteksi Kebakaran

| Kode NFPA   | Judul                                                                | Relevansi                                                                   |
| ----------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| **NFPA 72** | National Fire Alarm and Signaling Code                               | Persyaratan sistem deteksi dan sinyal alarm kebakaran di ruang data center. |
| **NFPA 75** | Standard for the Fire Protection of Information Technology Equipment | Standar proteksi perangkat IT dari bahaya kebakaran.                        |
| **NFPA 76** | Standard for the Fire Protection of Telecommunications Facilities    | Proteksi kebakaran khusus untuk fasilitas telekomunikasi dan data center.   |

Ketiga kode NFPA ini digunakan sebagai referensi dalam analisis sistem proteksi kebakaran (_fire suppression system_) ruang server UPA TIK ITK pada Bab 5.

---

## 2.5 Referensi Teknis Spesifik Konteks Lokal ITK

### 2.5.1 Rencana Pemulihan Bencana UPA TIK ITK (2026)

**Judul:** Rencana Pemulihan Bencana (Disaster Recovery Plan) dan Justifikasi Teknis UPA TIK Institut Teknologi Kalimantan
**Penulis:** I Putu Deny Arthawan Sugih Prabowo, Riska Kurniyanto Abdullah, Yesi Destri Seppang
**Nomor Hak Cipta:** EC002026017708
**Tahun:** 2026
**Status Penggunaan:** Acuan Primer - Konteks Lokal ITK

Referensi ini merupakan dokumen paling langsung relevan karena membahas kondisi nyata pusat data UPA TIK ITK. Dijadikan acuan utama dalam memahami kondisi eksisting infrastruktur dan peta risiko UPA TIK ITK di seluruh bab.

---

### 2.5.2 Justifikasi Teknis untuk Desain dan Pengembangan Data Center (ITK Press, 2026)

**Judul:** Justifikasi Teknis untuk Desain dan Pengembangan Data Center (Kasus: Sektor Perbankan)
**Penulis:** I Putu Deny Arthawan Sugih Prabowo & I Nengah Suweden
**Penerbit:** ITK Press, 2026
**Status Penggunaan:** Acuan Primer - Metodologi Justifikasi Teknis

Menyediakan kerangka metodologi justifikasi teknis keputusan desain data center yang diadaptasi dalam konteks perguruan tinggi (UPA TIK ITK) pada laporan ini.

---

### 2.5.3 Publikasi Ilmiah - ScitePress (2025)

**Judul:** Technical Justification for the Development of XYZ Bank Province's Data Center
**Penulis:** I Putu Deny Arthawan Sugih Prabowo, I Nengah Suweden, Adiek A. C. Sudarni, dkk.
**DOI:** 10.5220/0013224500004605
**Publikasi:** ScitePress (Prosiding ICEIS 2025)
**Status Penggunaan:** Acuan Pendukung - Contoh Penerapan Metodologi

Memberikan contoh aplikasi metodologi justifikasi teknis data center dalam konteks nyata yang menjadi referensi metodologi penelitian dalam dokumen ini.

---

## 2.6 Referensi Buku Teknis Pendukung

### 2.6.1 Administering Data Center: Servers, Storage, and Voice Over IP

**Penulis:** K. Jayaswal
**Penerbit:** Wiley Publishing, 2026
**Status Penggunaan:** Acuan Primer - Administrasi dan Operasional DC

Menyediakan panduan operasional komprehensif terkait administrasi server, penyimpanan (_storage_), dan jaringan dalam lingkungan data center. Digunakan sebagai referensi dalam penyusunan prosedur operasional pemulihan (Bab 7).

---

### 2.6.2 The Edge Data Center: Building the Connected Future

**Penulis:** H. Taylor
**Penerbit:** BEP Press, 2023
**Status Penggunaan:** Acuan Pendukung - Wawasan Arsitektur DC

Memberikan wawasan terkait tren arsitektur Edge Data Center yang dipertimbangkan dalam analisis alternatif arsitektur pada Bab 1 (Sub-bab 1.2).

---

### 2.6.3 Building a Modern Data Center: Principles and Strategies of Design

**Penulis:** S. D. Lowe, J. Green, & D. Davis
**Penerbit:** ActualTech Media, Bluffton, Edisi ke-1, 2016
**Status Penggunaan:** Acuan Pendukung - Desain Teknis DC

Menyediakan prinsip-prinsip dasar desain data center modern yang mendukung analisis desain teknis pada Bab 5.

---

### 2.6.4 IT Disaster Recovery Planning for Dummies

**Penulis:** P. Gregory
**Penerbit:** Wiley Publishing, 2008
**Status Penggunaan:** Acuan Pendukung - Kerangka DRP

Buku panduan praktis ini menyediakan kerangka penyusunan dokumen IT Disaster Recovery Plan yang mudah diimplementasikan. Digunakan sebagai referensi dalam struktur dan metodologi penyusunan dokumen ini secara keseluruhan.

---

## 2.7 Rekapitulasi Matriks Acuan Standar per Bab DRP

Tabel berikut merangkum keterkaitan antara standar/acuan teknis yang digunakan dengan setiap bab dalam dokumen DRP ini:

| Acuan / Standar                           | Bab 1 | Bab 2 | Bab 3 | Bab 4 | Bab 5 | Bab 6 | Bab 7 | Bab 8 |
| ----------------------------------------- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ANSI/TIA-942                              |   V   |   V   |   V   |   -   |   V   |   -   |   V   |   V   |
| SNI 8799 (1, 2, 3)                        |   V   |   V   |   V   |   -   |   V   |   -   |   V   |   V   |
| ISO/IEC 27001:2022                        |   -   |   V   |   V   |   V   |   -   |   V   |   -   |   V   |
| ISO 31000:2018                            |   -   |   V   |   V   |   V   |   -   |   -   |   -   |   -   |
| ASHRAE Handbook 2021                      |   -   |   V   |   -   |   -   |   V   |   -   |   -   |   V   |
| NFPA 72/75/76                             |   -   |   V   |   -   |   -   |   V   |   -   |   -   |   -   |
| DRP & Justifikasi Teknis UPA TIK ITK 2026 |   V   |   V   |   V   |   V   |   V   |   V   |   V   |   V   |
| Justifikasi Teknis DC -- ITK Press 2026   |   V   |   V   |   V   |   V   |   V   |   -   |   -   |   -   |
| Jayaswal -- Administering DC 2026         |   -   |   V   |   V   |   V   |   V   |   V   |   V   |   -   |
| H. Taylor -- Edge DC 2023                 |   V   |   V   |   -   |   -   |   -   |   -   |   -   |   -   |
| Lowe et al. -- Modern DC Design 2016      |   V   |   V   |   -   |   -   |   V   |   -   |   -   |   -   |
| Gregory -- IT DRP for Dummies 2008        |   V   |   V   |   V   |   V   |   -   |   V   |   V   |   V   |
| ScitePress -- Publikasi Ilmiah 2025       |   V   |   V   |   V   |   -   |   V   |   -   |   -   |   -   |

**Keterangan:** V = Digunakan sebagai acuan pada bab tersebut; - = Tidak digunakan secara langsung.

---

_--- Akhir BAB 1 dan BAB 2 ---_

---

> **Catatan Penyusun:**
> Seluruh data dan fakta yang disajikan pada BAB 1 bersumber dari data primer wawancara langsung dengan Ibu Dwi Rahayu Ningsih (Penata Kelola STI/IT Support UPA TIK ITK), dikuatkan dengan bukti percakapan verbatim dari file transkrip audio `wwc mpd dan bcp.txt` (1.024 segmen, durasi 00:47:24) dan Notulensi Resmi Hasil Wawancara UPA TIK ITK yang telah disusun oleh tim pewawancara. Seluruh referensi timestamp merujuk pada file transkrip tersebut.
