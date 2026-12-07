# CHEATSHEET MASTER EVALUASI TENGAH SEMESTER (ETS)

**Mata Kuliah:** Manajemen Pusat Data (SI2514032) — Semester Gasal 2026/2027  
**Penyusun:** Ariel Itsbat Nurhaq (NIM: 10231018) | **Dosen:** Ir. I Putu Deny Arthawan S., M.Eng. & Praktisi MEP  
**Sifat Ujian:** Semi Ujian Tulis, Open Book Terbatas (Maksimal 2 Halaman Cheatsheet + Kalkulator Scientific)

---

## BAGIAN 1: PERHITUNGAN AVAILABILITY & DOWNTIME (SUB-CPMK 2 — BOBOT 35)

### 1. Konstanta Waktu Acuan 1 Tahun (Wajib Hafal)

* **1 Tahun** = 365 Hari
* **Jam per Tahun** = 365 x 24 jam = **8.760 Jam/tahun**
* **Menit per Tahun** = 8.760 x 60 = **525.600 Menit/tahun**
* **Detik per Tahun** = 525.600 x 60 = **31.536.000 Detik/tahun**

> **Alur Logika Menghitung Downtime Tahunan:**
> 1. Cari porsi mati (Unavailability / U): `U = 100% - Total Availability (%)` *(ubah ke desimal dengan bagi 100)*
> 2. `Downtime (Jam)` = `U (desimal) x 8.760 jam`
> 3. `Downtime (Hari)` = `Downtime (Jam) / 24`
> 4. `Downtime (Menit)` = `Downtime (Jam) x 60`

---

### 2. Tabel Standar Downtime Industri (Uptime Institute SLA)

| Tingkat SLA | Persentase | Downtime per Tahun | Downtime per Bulan | Downtime per Minggu |
| :--- | :---: | :--- | :--- | :--- |
| **One Nine** | **90,0%** | 36 hari 12 jam (876 jam) | 72 jam | 16,8 jam |
| - | **95,0%** | 18 hari 6 jam (438 jam) | 36 jam | 8,4 jam |
| **Two Nines** | **99,0%** | 87 jam 36 menit | 7 jam 12 menit | 1 jam 41 menit |
| - | **99,5%** | 43 jam 48 menit | 3 jam 39 menit | 50,4 menit |
| **Three Nines** | **99,9%** | 8 jam 45 menit 36 detik | 43 menit 48 detik | 10 menit 5 detik |
| **Four Nines** | **99,99%** | 52 menit 33 detik | 4 menit 23 detik | 1 menit 1 detik |
| **Five Nines** | **99,999%** | 5 menit 15 detik *(Eliminasi SPOF)* | 26 detik | 6 detik |
| **Six Nines** | **99,9999%** | 31,5 detik | 2,6 detik | 0,6 detik |

---

### 3. Rumus Konfigurasi Sistem

#### A. Sistem Seri (Single Point of Failure / Komponen Wajib Hidup Bersama)
* **Karakteristik:** Tidak ada cadangan. Jika satu mati, seluruh sistem padam.
* **Rumus:**  
  `A_seri = A1 x A2 x A3 x ... x An`  
  *(Ubah semua persen ke desimal terlebih dahulu).*
* **Sifat Hasil:** Nilai akhir selalu **lebih kecil** dari komponen yang paling rendah.

#### B. Sistem Paralel (Redundansi / Ada Komponen Cadangan / Backup)
* **Karakteristik:** Sistem tetap hidup selama minimal ada satu komponen yang aktif.
* **Rumus Papan Tulis Pak Deny (Metode Sisa):**  
  `A_gabungan = A_utama + (100% - A_utama) x A_backup`
* **Rumus Alternatif Kalkulator:**  
  `A_paralel = 1 - [(1 - A1) x (1 - A2) x ... x (1 - An)]`
* **Sifat Hasil:** Nilai akhir selalu **lebih besar** dari komponen terkuatnya.

---

### 4. Contoh Soal Kuis Gerbang ITK (Foto Papan Tulis 1.jpeg & 5.jpeg)

**Soal Asli:**
* Web Version = 95%
* Mobile App Version = 90%
* DB Gerbang = 95%
* Primary Server = 95% *(Infrastruktur Fisik)*
* Backup Server = 90% *(Infrastruktur Fisik)*
* *Pertanyaan: Berapa lama waktu downtime semestinya dalam setahun?*

**Penyelesaian Resmi Kelas (Kunci Jawaban Foto 5.jpeg):**

1. **Infrastruktur Fisik Server (Primary 95% + Backup 90%):**  
   `Server = 95% + ((100% - 95%) x 90%) = 95% + 4,5% = 99,5%` (Desimal: **0,995**)
2. **Web Version:**  
   `Web = 0,95 + (1 - 0,95) x 0,95 = 0,95 + 0,0475 = 0,9975 = 99,75%` (Desimal: **0,9975**)
3. **Mobile App + Backup:**  
   `Mobile = 90% + ((100% - 90%) x 90%) = 0,9 + 0,09 = 99%` (Desimal: **0,99**)
4. **Database Gerbang (DB):**  
   `DB = 99,75%` (Desimal: **0,9975**, disamakan dengan hasil Web Version)
5. **Total Availability (Hubungan Seri 4 Blok):**  
   `A_total = 0,9975 x 0,99 x 0,9975 x 0,995 = 0,980131 = 98,0131%`
6. **Downtime Tahunan (1 Tahun = 8.760 Jam):**  
   * `U = 100% - 98,0131% = 1,9869% = 0,019869`
   * `Downtime (Jam) = 0,019869 x 8.760 jam = 174,052 jam/tahun`
   * `Downtime (Hari) = 174,052 / 24 = 7,252 hari/tahun (~7 hari 6 jam)`
   * `Downtime (Menit) = 174,052 x 60 = 10.443,15 menit/tahun`

---

### 5. Contoh Soal Kuis 2, 3, 4 & Tugas Mandiri (MPD-B 10231018.pdf)

**Soal Asli:**
* DB Server = 1 Primary (85%) + 4 Backup (90%, 95%, 85%, 90%)
* LMS Server = 1 Primary (90%) + 1 Backup (88%)
* Switch Gedung F = 90% *(Tanpa cadangan)*

**Penyelesaian Berantai:**

1. **DB Server (5 Mesin Paralel Berantai):**  
   * Gabungan 1: `85% + (15% x 90%) = 85% + 13,5% = 98,5%`
   * Gabungan 2: `98,5% + (1,5% x 95%) = 98,5% + 1,425% = 99,925%`
   * Gabungan 3: `99,925% + (0,075% x 85%) = 99,925% + 0,06375% = 99,98875%`
   * Gabungan 4: `99,98875% + (0,01125% x 90%) = 99,98875% + 0,010125% = 99,998875%`  
     *(Hasil DB Server = 0,99998875)*
2. **LMS Server (2 Mesin Paralel):**  
   `A_LMS = 90% + (10% x 88%) = 90% + 8,8% = 98,8%` (Desimal: **0,988**)
3. **Switch Gedung F (Single Component):**  
   `A_switch = 90%` (Desimal: **0,90**)
4. **Total Availability Sistem (Hubungan Seri):**  
   `A_total = 0,99998875 x 0,988 x 0,90 = 0,8891899965 = 88,91899965%`
5. **Downtime Tahunan:**  
   `U = 100% - 88,91899965% = 11,08100035% = 0,1108100035`  
   `Downtime = 0,1108100035 x 8.760 jam = 970,696 jam/tahun (~40,45 hari/tahun)`

---

### 6. Batas Resmi Ketersediaan Tier I s.d. IV (ANSI/TIA-942 & SNI 8799)

| Tingkatan | Konsep Desain | Batas Min. Availability | Maks. Downtime per Tahun |
| :--- | :--- | :---: | :---: |
| **Tier I (Rated 1 / Strata 1)** | Basic Capacity (Tanpa Redundansi) | **99,671%** | **28,8 Jam** |
| **Tier II (Rated 2 / Strata 2)** | Redundant Components (N+1) | **99,741%** | **22,0 Jam** |
| **Tier III (Rated 3 / Strata 3)** | Concurrently Maintainable | **99,982%** | **1,6 Jam** |
| **Tier IV (Rated 4 / Strata 4)** | Fault Tolerant (2N / 2(N+1)) | **99,995%** | **26,3 Menit** (0,44 jam) |

> **Peringatan Soal Jebakan:**  
> Jika sistem data center menghasilkan availability **99,850%**, statusnya **MASIH TIER II**, karena syarat minimal Tier III adalah **99,982%**!

---

### 7. Perhitungan Sizing Kapasitas Redundansi (N, N+1, 2N, 2(N+1))

* **N (Base Capacity):** `Beban Total / Kapasitas per 1 Unit` *(Jumlah unit minimum untuk operasional normal)*
* **Tier II & Tier III (N+1):** Butuh `N + 1` unit.
* **Tier IV (2N):** Butuh `2 x N` unit *(Dua jalur terpisah fisik penuh)*.
* **Tier IV Kompleks (2(N+1)):** Butuh `2 x (N + 1)` unit.

> **Contoh Soal:** Beban IT = 60 kW. Kapasitas 1 unit UPS = 20 kW.  
> * Nilai N = `60 kW / 20 kW = 3 unit UPS`.  
> * Kebutuhan Tier III (N+1) = `3 + 1 = 4 unit UPS`.  
> * Kebutuhan Tier IV (2N) = `2 x 3 = 6 unit UPS` (3 di Jalur A, 3 di Jalur B).  
> 
> **Peringatan Turun Kelas Diam-diam (Slide 30):** Jika server AI ditambahkan sehingga beban naik menjadi 80 kW, maka 4 unit UPS tadi otomatis menjadi pas-pasan (N = 4 unit). Kualifikasi Tier III gugur!

---

### 8. Rumus Klasik Availability: MTBF dan MTTR

Jika soal memberikan data jam kerusakan (bukan persentase):
* **MTBF (*Mean Time Between Failures*):** Rata-rata jam sistem hidup normal di antara dua kerusakan.
* **MTTR (*Mean Time to Repair*):** Rata-rata jam teknisi memperbaiki sistem hingga menyala kembali.

> **Rumus:**  
> `Availability = MTBF / (MTBF + MTTR)`  
> atau  
> `Availability = Total Jam Normal (Uptime) / Total Jam Keseluruhan`  
> 
> **Contoh:** Dalam setahun (8.760 jam), server padam total selama 43,8 jam.  
> `Uptime = 8.760 - 43,8 = 8.716,2 jam`  
> `Availability = 8.716,2 / 8.760 = 0,995 = 99,5%`

---

### 9. Rumus Efisiensi Daya Fasilitas MEP: PUE (Power Usage Effectiveness)

> **Rumus:**  
> `PUE = Total Seluruh Daya Listrik Gedung Data Center (kW) / Daya Khusus Beban IT Server (kW)`  
> 
> * **Total Daya Gedung** = Beban IT + AC Pendingin (PAC) + Rugi Trafo/UPS + Lampu.  
> * **Nilai PUE Ideal** = **1,0** *(Rata-rata industri efisien = 1,2 sampai 1,5)*.  
> * **Contoh:** Total listrik gedung = 150 kW, beban server IT = 100 kW.  
>   `PUE = 150 / 100 = 1,5`.

---

### 10. Trik Penggunaan Kalkulator Scientific (Casio fx-991, dll.)

1. **Gunakan Tombol Memori (`STO`):** Jangan membulatkan angka di tengah jalan. Tekan `SHIFT` -> `RCL (STO)` -> `A / B / C`.
2. **Konversi Jam Desimal ke Hari-Jam-Menit-Detik:**
   * Contoh: `521,01195 jam`
   * Hari: `521,01195 / 24 = 21,7088` -> Catat **21 Hari**
   * Jam: `0,7088 x 24 = 17,011` -> Catat **17 Jam**
   * Menit: `0,011 x 60 = 0,66` -> Catat **0 Menit**
   * Detik: `0,66 x 60 = 39,6` -> Catat **40 Detik**
   * *(Di kalkulator Casio, bisa langsung tekan tombol derajat/menit/detik `[ ° ' " ]`)*.

---

## BAGIAN 2: KONSEP FUNDAMENTAL & TIER CLASSIFICATION (SUB-CPMK 1 — BOBOT 35)

### 1. 5 Penyebab Utama Downtime Data Center
1. **Human Error (Kesalahan Manusia):** Menyumbang ~70% insiden (salah cabut kabel/PDU, kelalaian prosedur).
2. **Kegagalan Infrastruktur Fisik / MEP:** Baterai UPS drop, ATS macet, chiller bocor, genset mogok.
3. **Kehilangan Pasokan Listrik Utama:** Pemadaman grid PLN berkepanjangan.
4. **Kejahatan Siber & Malware:** Serangan ransomware (contoh insiden Maersk NotPetya 2017 menghapus 150 Domain Controller).
5. **Bencana Alam & Lingkungan:** Gempa bumi, banjir bandang, sambaran petir ke instalasi trafo.

### 2. Distingsi HAKI dan Nomenklatur Standar
* **Uptime Institute:** Pemilik HAKI resmi istilah **"Tier"** (Tier I sampai Tier IV).
* **ANSI/TIA-942:** Menggunakan istilah resmi **"Rated"** (Rated 1 sampai Rated 4).
* **SNI 8799:** Standar Nasional Indonesia menggunakan istilah **"Strata"** (Strata 1 sampai Strata 4).
  * *SNI 8799-1:2023:* Pedoman spesifikasi teknis desain pusat data.
  * *SNI 8799-2:2023:* Tata kelola dan sistem manajemen operasional.
  * *SNI 8799-3:2019/Amd 1:2020:* Pedoman audit dan evaluasi kepatuhan.

### 3. Matriks Komparasi 4 Tingkatan Data Center

| Parameter | Tier I (Rated 1) | Tier II (Rated 2) | Tier III (Rated 3) | Tier IV (Rated 4) |
| :--- | :--- | :--- | :--- | :--- |
| **Konsep Desain** | **Basic Capacity** | **Redundant Components** | **Concurrently Maintainable** | **Fault Tolerant** |
| **Availability** | **99,671%** | **99,741%** | **99,982%** | **99,995%** |
| **Maks. Downtime/Thn** | $\le$ 28,8 Jam | $\le$ 22,0 Jam | $\le$ 1,6 Jam | $\le$ 26,3 Menit |
| **Jalur Kelistrikan** | 1 Jalur Tunggal | 1 Jalur Tunggal | **1 Aktif + 1 Siaga** | **2 Jalur Aktif (2N)** |
| **Redundansi** | **N** (Tanpa Cadangan) | **N+1** | **N+1** | **2N atau 2(N+1)** |
| **Perawatan Rutin** | Harus Padam Total | Harus Padam Total | **Zero Downtime (Tanpa Padam)** | **Zero Downtime (Tanpa Padam)** |
| **Ketahanan Gangguan** | Rentan semua gangguan | Rentan gangguan distribusi | Tahan gangguan terencana | **Tahan gangguan terencana & insiden terburuk** |
| **Analogi Ban Mobil** | Mobil tanpa ban serep | Mobil bawa ban serep | Ban diganti saat mobil jalan | Pesawat mesin ganda |

### 4. Hirarki Media Penyimpanan Data (Storage Hierarchy)
* **DAS (*Direct-Attached Storage*):** Harddisk terhubung langsung ke motherboard server via kabel SAS/SATA (cepat, kapasitas terbatas, tidak bisa dibagi).
* **NAS (*Network-Attached Storage*):** Penyimpanan berbasis jaringan TCP/IP dengan akses *file-level* (NFS, SMB/CIFS). Sangat ideal untuk server *backup* rotasi.
* **SAN (*Storage Area Network*):** Jaringan penyimpanan dedicated berkecepatan tinggi dengan akses *block-level* via Fibre Channel (FC) atau iSCSI (wajib untuk database transaksi berat).
* **All-Flash Array & NVMe:** Solid-state latensi ultra-rendah untuk throughput IOPS masif pada sistem pemrosesan transaksi online (OLTP).

---

## BAGIAN 3: INTEGRASI KOMPONEN VITAL MEP / MEPIT (SUB-CPMK 3 — BOBOT 30)

### 1. Struktur Sipil & Arsitektur Ruang Server
* **Kelayakan Lahan:** Bebas banjir 100 tahunan, jauh dari rel kereta api, bandara, dan pabrik kimia/limbah berbahaya.
* **Kekuatan Beban Lantai:** Lantai gedung wajib menahan beban minimal **1.200 kg/m²** (beban rak server padat & baterai UPS).
* **Raised Floor (Lantai Panggung):**
  * Ketinggian ideal: **60 cm – 90 cm** *(minimal 30 cm untuk ruangan kecil)*.
  * Berfungsi sebagai ruang plenum penyalur udara dingin PAC ke bawah rak dan pemisah jalur kabel daya vs kabel data.
  * Ubin berlubang (*perforated tiles*) diletakkan khusus di lorong dingin (*Cold Aisle*).
* **Dinding Partisi & Plafon:**
  * Bahan kedap debu (*non-shedding*).
  * Memiliki ketahanan api (*fire-rated*) **minimal 2 jam** *(standar NFPA 75)*.
  * **Tanpa jendela kaca langsung ke luar gedung** *(mencegah radiasi panas matahari & intrusi fisik)*.
  * Bebas dari pipa air basah utilitas gedung di atas deretan rak server.

### 2. Tata Udara Presisi (HVAC) Sesuai Standar ASHRAE TC 9.9
* **Suhu Operasional Ruang Server:** **18°C sampai 27°C** *(Rekomendasi ideal ASHRAE: **20°C sampai 25°C**)*.
* **Kelembaban Relatif (*Relative Humidity*):** **40% sampai 60%**.
  * Di bawah 40% memicu pelepasan listrik statis (ESD) yang merusak chip elektronik.
  * Di atas 60% memicu kondensasi uap air dan karat/korosi pada kaki komponen tembaga.
* **PAC (*Precision Air Conditioning*) vs AC Split Biasa:**
  * Wajib memakai PAC karena beroperasi terus-menerus 24x7x365 dengan *Sensible Heat Ratio* (SHR) tinggi $>0,90$ *(fokus mendinginkan panas elektronik tanpa membuang listrik untuk mengeringkan udara)*.
  * Redundansi unit PAC minimal **N+1** *(misal 2 unit aktif + 1 unit cadangan)*.
* **Penyekatan Lorong Udara (*Containment System*):**
  * Penataan *Hot Aisle / Cold Aisle*: Bagian depan rak berhadapan menyedot udara dingin, bagian belakang rak berhadapan membuang udara panas.
  * Pasang sekat penutup (*Cold/Hot Aisle Containment*) untuk mencegah pencampuran udara dingin dan panas (*air mixing*) serta meniadakan titik panas (*hotspots*).

### 3. Sistem Kelistrikan & Daya Data Center
* **Pasokan Listrik PLN:** *Dual Incoming Feeder* dari dua gardu induk transmisi PLN yang berbeda *(untuk Tier III dan IV)*.
* **Genset Cadangan:** Tipe *prime continuous rating* dengan tangki solar lokal mandiri minimal untuk **24 sampai 72 jam** operasional beban penuh.
* **Panel ATS (*Automatic Transfer Switch*):** Memindahkan daya otomatis dari PLN ke Genset saat listrik padam dengan jeda waktu **$< 15$ detik**.
* **UPS (*Uninterruptible Power Supply*):**
  * Tipe *Online Double-Conversion* (VFI: *Voltage and Frequency Independent*).
  * Baterai cadangan minimal mampu menahan beban penuh selama **15 sampai 30 menit** *(menjembatani waktu start-up genset)*.
  * Redundansi UPS: Minimal **N+1** *(Tier II/III)* atau **2N / 2(N+1)** *(Tier IV)*.
* **Sistem Grounding (Pentanahan):**
  * Resistansi tanah wajib **$< 1$ Ohm** *(maksimal toleransi $< 5$ Ohm mengacu SNI 8799 dan IEEE Std 1100)*.
  * Dilengkapi jaring tembaga *Signal Reference Grid* (SRG) di bawah raised floor.

### 4. Sistem Proteksi Kebakaran (Fire Protection)
* **Sistem Deteksi Dini:** Wajib memasang **VESDA (*Very Early Smoke Detection Apparatus*)** yang aktif mengisap sampel udara ruangan untuk mendeteksi partikel asap mikro sebelum api membesar.
* **Media Pemadam Api Ruang Server:**
  * **DILARANG menggunakan sprinkler air basah** di area rak server aktif.
  * Wajib sistem gas padam ramah lingkungan (*Clean Agent Gas System* standar NFPA 2001): **FM-200 (HFC-227ea), NOVEC 1230, atau Inergen (IG-541)** *(tidak meninggalkan residu, tidak menghantarkan listrik, aman bagi manusia)*.
  * APAR Portabel: Clean Agent atau gas $CO_2$ Kelas C *(khusus korsleting listrik)*.

### 5. Keamanan Fisik & Kontrol Akses Berlapis (Defense-in-Depth)
* **Zonasi Akses Berlapis:** Pagar perimeter luar $\rightarrow$ Lobi resepsionis $\rightarrow$ Lorong **Mantrap** (dua pintu interlock saling kunci) $\rightarrow$ Pintu ruang server berotentikasi ganda: **Biometrik (sidik jari/retina) + Smart Card RFID**.
* **Kamera Pengawas (CCTV):** Menjangkau seluruh area tanpa sudut buta (*blind spot*) aktif 24 jam sehari, rekaman wajib disimpan di DVR/NVR **minimal 30 hari** *(disarankan 90 hari)*.
* **Fasilitas Darurat:** Tombol darurat (*Panic Button*), pintu darurat keluar dengan tuas dorong (*Crash Bar*), tangga darurat tahan api, dan lampu penunjuk arah darurat (*Exit Lamp*) mandiri bertenaga baterai.
