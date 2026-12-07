# BAB III: ANALISIS ASET KRITIS DAN MANAJEMEN RISIKO

---

## 3.2 Identifikasi Ancaman dan Kerentanan

Identifikasi ancaman (*threats*) dan kerentanan (*vulnerabilities*) merupakan tahapan fundamental dalam manajemen risiko pusat data sebelum dilakukan penilaian probabilitas dan tingkat dampak pada Sub-bab 3.3. Mengacu pada pedoman NIST SP 800-30 Revisi 1 (*Guide for Conducting Risk Assessments*), ancaman didefinisikan sebagai setiap peristiwa atau kondisi potensial yang dapat mengeksploitasi kelemahan sistem dan menimbulkan kerugian terhadap kerahasiaan, integritas, maupun ketersediaan aset TIK. Sementara itu, kerentanan adalah kelemahan internal pada kontrol keamanan, prosedur operasional, desain infrastruktur fisik, maupun tata kelola internal yang memungkinkan ancaman tersebut terjadi.

Data ancaman dan kerentanan pada pusat data UPA TIK ITK ini diidentifikasi melalui triangulasi data primer hasil wawancara mendalam bersama Kepala UPA TIK (Bapak Riska Abdullah) dan staf IT Support & Administrasi (Ibu Dwi Rahayu Ningsih), observasi kondisi fisik fasilitas ruang server di Lantai Dasar Gedung A (Ruang A101B), serta penelaahan terhadap Standar Nasional Indonesia untuk Pusat Data (SNI 8799-1:2023).

---

### 3.2.1 Identifikasi dan Taksonomi Ancaman (Threats)
Mengacu pada taksonomi ancaman NIST SP 800-30 Revisi 1, potensi ancaman yang dihadapi oleh pusat data UPA TIK ITK dirumuskan ke dalam 12 skenario ancaman spesifik (kode T-01 sampai T-12) yang selaras dengan 12 peristiwa risiko (R01 sampai R12) pada Sub-bab 3.3:

#### 1. Ancaman Kelistrikan dan Mekanikal (MEP Threats)
* **[T-01] Pemadaman Listrik Massal PLN dan Kegagalan Pasokan Generator Set Kampus:** Gangguan pasokan daya listrik utama dari jaringan transmisi PLN dengan frekuensi tinggi di wilayah Balikpapan Utara, disertai risiko keterlambatan penyalaan genset darurat kampus yang berada di bawah kendali teknis Bagian Sarpras ITK, ketiadaan sakelar transfer otomatis (*Automatic Transfer Switch* / ATS ganda), serta keterbatasan pasokan bahan bakar saat pemadaman berlangsung melebihi kapasitas cadangan baterai UPS.
* **[T-03] Akumulasi Panas dan Kegagalan Tata Udara Ruang Server (*Cooling Failure*):** Malfungsi pada salah satu atau kedua unit pendingin AC split rumahan yang menyebabkan lonjakan suhu ruang server secara drastis, sehingga memicu *thermal shutdown* otomatis pada prosesor server guna mencegah kerusakan sirkuit permanen.

#### 2. Ancaman Perlindungan Data dan Media Penyimpanan (Data & Storage Threats)
* **[T-02] Kehilangan Data Permanen Akibat Ketiadaan Salinan Cadangan Eksternal (*Off-Site Backup*) dan DRC:** Ancaman kerusakan logis atau fisik pada media penyimpanan lokal saat seluruh pencadangan data otomatis harian masih terpusat di Server NAS dalam ruangan yang sama tanpa adanya replikasi data ke lokasi geografis terpisah (*Disaster Recovery Center*).
* **[T-09] Kerusakan Perangkat Keras Komputasi (*Hardware Failure*) dan Kompleksitas Multi-Basis Data:** Risiko keausan atau kerusakan komponen fisik server komputasi (prosesor, memori, pengontrol penyimpanan) akibat beban kerja tanpa henti 24/7, serta potensi korupsi struktur data akibat pengelolaan berbagai mesin basis data yang berbeda (MSSQL, MySQL, MariaDB) pada lingkungan kluster yang sama.

#### 3. Ancaman Sumber Daya Manusia dan Tata Kelola Operasional (Governance & Operational Threats)
* **[T-04] Keterlambatan Respon Insiden di Luar Jam Kerja dan Ketiadaan Dokumen DRP Teruji:** Keterbatasan alokasi personel teknis infrastruktur, ketiadaan jadwal pemantauan bergilir 24/7, pemusatan keahlian operasional hanya pada segelintir personel (*single point of knowledge*), serta ketiadaan SOP dan dokumen DRP formal yang telah diuji melalui simulasi tanggap darurat.
* **[T-10] Ketiadaan Log Pencatatan Pemeliharaan Fasilitas dan Baseline Metrik SLA:** Ketiadaan pencatatan log pemeliharaan preventif resmi secara berkala terhadap kondisi baterai UPS, fluktuasi pendingin, dan densitas perangkat, serta belum adanya baseline pengukuran *uptime* SLA yang terstandarisasi.

#### 4. Ancaman Kapasitas Beban dan Keamanan Siber (Cyber & System Load Threats)
* **[T-05] Lonjakan Trafik Ekstrem Beban Puncak (*Traffic Congestion / Peak Load*):** Lonjakan akses pengguna secara simultan oleh ribuan mahasiswa saat periode Formulir Rencana Studi (FRS/KRS), yang membebani kapasitas pemrosesan server aplikasi web Gerbang ITK dan SIAKAD hingga sistem tidak responsif atau mengalami *service outage*.
* **[T-06] Serangan Siber Injeksi Kode dan Peretasan Web (*Cyber Attacks / Defacement*):** Eksploitasi celah keamanan aplikasi web oleh pihak luar, seperti riwayat insiden penyusupan tautan dan konten situs judi daring (*judol*) pada subdomain website program studi (`prodi.itk.ac.id`).

#### 5. Ancaman Jaringan dan Transmisi Data (Network Infrastructure Threats)
* **[T-08] Terputusnya Kabel Serat Optik Utama dan Limitasi Kapasitas Jalur Cadangan Starlink:** Terputusnya kabel transmisi serat optik utama Telkom (jalur Kilo 13 dan Kilo 15) akibat aktivitas galian proyek pembangunan jalan, di mana sambungan cadangan darurat berbasis satelit Starlink memiliki keterbatasan lebar pita (*bandwidth*) yang hanya mampu menopang komunikasi teks esensial.

#### 6. Ancaman Fasilitas Fisik dan Bencana Lingkungan (Physical & Environmental Threats)
* **[T-07] Bahaya Kebakaran Ruang Server (*Fire Hazard*):** Hubungan arus pendek (*korsleting*) kelistrikan pada panel daya atau rak server di dalam ruang server berukuran 10 × 5 meter yang belum dilengkapi sistem pemadam api gas otomatis ramah sirkuit.
* **[T-11] Akses Fisik Tanpa Otorisasi dan Kesalahan Operasional Manusia (*Physical Security Breach*):** Risiko masuknya pihak tidak berwenang atau kelalaian teknis operasional di dalam ruang server A101B karena pintu akses masih menggunakan kunci konvensional tanpa sistem otentikasi biometrik atau kartu pintar berlog otomatis.
* **[T-12] Dampak Bencana Alam Skala Makro (*Natural Disasters*):** Gangguan fisik berskala luas akibat bencana alam (sambaran petir berkekuatan ekstrem, pergerakan tanah atau gempa, rembesan cuaca ekstrem) yang berpotensi melumpuhkan utilitas fisik Gedung A secara keseluruhan.

---

### 3.2.2 Identifikasi Kerentanan Eksisting (Vulnerabilities)
Berdasarkan hasil asesmen terhadap kondisi operasional aktual fasilitas ruang server Gedung A (Ruang A101B) UPA TIK ITK, ditemukan sejumlah kerentanan internal yang signifikan, antara lain:

1. **Jalur Pasokan Catu Daya Tunggal (*Single-Fed Electrical Path*):**  
   Mengacu pada SNI 8799-1:2023, ruang server UPA TIK masih berada pada level **Strata 1 (fasilitas dasar tanpa komponen redundan)**. Sistem kelistrikan belum memiliki jalur ganda independen (jalur A dan B) dan belum terhubung dengan sakelar transfer otomatis (*Automatic Transfer Switch* / ATS ganda), sehingga panel distribusi utama menjadi titik kegagalan tunggal (*Single Point of Failure* / SPOF).
2. **Ketiadaan Salinan Cadangan di Luar Lokasi (*Off-Site Storage*) dan DRC:**  
   Seluruh pencadangan basis data dan mesin virtual tersimpan secara terpusat di Server NAS pada ruang server fisik yang sama tanpa adanya replikasi data ke fasilitas luar kampus atau komputasi awan. Kerusakan fisik pada Ruang A101B berisiko memusnahkan data produksi sekaligus data cadangan.
3. **Penggunaan Sistem Pendingin Non-Presisi (AC Split Konvensional):**  
   Ruang server hanya mengandalkan dua unit pendingin AC split rumahan (*comfort cooling*) tanpa kemampuan regulasi kelembaban relatif (*Relative Humidity*) otomatis sesuai standar ASHRAE TC 9.9, belum menerapkan zonasi lorong panas dan dingin (*hot/cold aisle containment*), serta kepadatan isi kabel pada tray telah melampaui batas ideal.
4. **Keterbatasan Jumlah Personel Teknis dan Pemusatan Pengetahuan:**  
   UPA TIK diperkuat oleh total 13 personel untuk melayani kebutuhan komputasi seluruh civitas akademika. Dengan alokasi tim programmer sebanyak 6 orang dan staf jaringan terbatas, belum tersedia jadwal piket pemantauan sistem secara bergilir selama 24 jam sehari dan 7 hari seminggu (24/7), di mana pengetahuan arsitektur server terpusat pada satu atau dua staf senior (*single point of knowledge*).
5. **Keterbatasan Kapasitas Komputasi pada Jam Beban Puncak:**  
   Infrastruktur peladen aplikasi web belum menerapkan mekanisme penyeimbang beban (*load balancer*) yang elastis, sehingga rawan mengalami degradasi performa drastis saat terjadi akses serentak pada periode FRS/KRS.
6. **Celah Keamanan Aplikasi Web dan Ketiadaan WAF:**  
   Pengelolaan portal web yang tersebar pada subdomain program studi belum sepenuhnya terlindungi oleh *Web Application Firewall* (WAF) terpadu, membuka celah injeksi kode berbahaya dan *defacement*.
7. **Proteksi Kebakaran Masih Manual Menggunakan Tabung APAR:**  
   Ruang server belum memiliki sensor pendeteksi asap presisi tinggi (*Very Early Smoke Detection Apparatus* / VESDA) dan sistem pemadam api gas bersih otomatis (*clean agent* seperti FM-200 atau Novec 1230). Proteksi yang tersedia hanya berupa tabung APAR manual berbasis serbuk kimia kering yang justru berpotensi merusak perangkat elektronik jika disemprotkan.
8. **Ketergantungan Jalur Transmisi Serat Optik pada Satu Operator:**  
   Meskipun memiliki dua rute fisik (Kilo 13 dan Kilo 15), kedua jalur transmisi kabel serat optik tersebut dikelola oleh satu penyedia layanan yang sama (PT Telkom) dan berada di tepi jalan raya yang rentan terputus akibat pekerjaan galian konstruksi.
9. **Beban Operasional Komputasi Non-Stop pada Kluster Multi-Database:**  
   13 server fisik beroperasi secara berkelanjutan tanpa jadwal pemeliharaan berkala yang terisolasi, di mana berbagai mesin basis data berbeda berjalan berdampingan pada kluster Proxmox yang sama.
10. **Ketiadaan Prosedur Pencatatan Log Pemeliharaan Fasilitas Rutin:**  
    Pemeriksaan fisik harian terhadap kesehatan baterai UPS, suhu ruang, dan pemakaian sumber daya masih dilakukan secara visual tanpa adanya dokumentasi formulir log pemeliharaan berkala terstandarisasi.
11. **Sistem Pintu Ruang Server Tanpa Pengamanan Biometrik:**  
    Akses masuk ke Ruang A101B masih menggunakan pintu berengsel dengan kunci fisik biasa tanpa integrasi pembaca kartu RFID atau sidik jari, sehingga tidak terdapat rekaman log digital mengenai siapa personel yang mengakses ruangan tersebut secara *real-time*.
12. **Ketiadaan Dokumen DRP Formal dan Belum Pernah Dilakukan Pengujian:**  
    Belum disahkannya dokumen DRP operasional dan belum pernah diselenggarakannya simulasi uji pemulihan (*disaster recovery exercise*) secara periodik, sehingga kesiapan institusi dalam merespons bencana skala luas belum teruji secara objektif.

---

### 3.2.3 Matriks Pemetaan Ancaman, Kerentanan, dan Aset Kritis
Untuk memberikan dasar keterlacakan yang terstruktur bagi tahapan penilaian risiko pada Sub-bab 3.3, hubungan antara 12 sumber ancaman (T-01 sampai T-12), kerentanan internal yang dieksploitasi, aset TIK terdampak, serta keterkaitannya dengan 12 kode risiko pada Sub-bab 3.3 (R01 sampai R12) disajikan dalam Tabel 3.1 berikut:

**Tabel 3.1 Matriks Pemetaan Hubungan Ancaman, Kerentanan, dan Aset Kritis UPA TIK ITK**

| Kode Ancaman | Kode Risiko (3.3) | Kategori Ancaman | Deskripsi Ancaman (*Threat*) | Kerentanan yang Dieksploitasi (*Vulnerability*) | Aset Kritis Terdampak | Sumber Bukti Data |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| **T-01** | **R01** | Kelistrikan & MEP | Pemadaman listrik mendadak PLN disertai kegagalan genset kampus | Pasokan daya tunggal (*single-fed power*), UPS terbatas, dan genset manual Sarpras | 13 unit server fisik, switch core, sistem pendingin | Wawancara Pak Riska & Bu Dwi; Notulensi Modul 7 |
| **T-02** | **R02** | Data & Storage | Kehilangan data permanen akibat kerusakan media penyimpanan | Salinan backup hanya tersimpan di NAS lokal tanpa replikasi off-site atau DRC | Server NAS, basis data akademik, mesin virtual | Wawancara Pak Riska (Timestamp 08:15-08:45) |
| **T-03** | **R03** | Pendingin & MEP | Suhu ruang server berlebih (*overheating*) akibat kegagalan pendingin | Menggunakan 2 unit AC split rumahan tanpa kontrol kelembaban otomatis & tray kabel padat | Perangkat keras prosesor dan media penyimpanan server | Wawancara Pak Riska (Timestamp 02:05-02:08) |
| **T-04** | **R04** | SDM & Kelola | Keterlambatan waktu respon darurat pada malam hari atau akhir pekan | Keterbatasan jumlah staf teknis, tidak ada shift 24/7, dan belum ada DRP teruji | Kelangsungan seluruh sistem layanan civitas akademika | Wawancara Bu Dwi (Timestamp 25:50-26:16) |
| **T-05** | **R05** | Aplikasi & Komputasi | Kongesti trafik ekstrem saat masa pengisian rencana studi (FRS/KRS) | Keterbatasan kapasitas pemrosesan server aplikasi web saat beban puncak | Layanan Gerbang ITK, SIAKAD, basis data akademik | Wawancara Pak Riska & Bu Dwi; Notulensi Modul 3 |
| **T-06** | **R06** | Keamanan Siber | Injeksi kode berbahaya dan peretasan web judi daring (*judol*) | Celah keamanan pada aplikasi web prodi dan belum adanya WAF terpadu | Subdomain portal web program studi (`prodi.itk.ac.id`) | Wawancara Bu Dwi (Timestamp 37:22-38:02) |
| **T-07** | **R07** | Fisik & Lingkungan | Kebakaran fisik internal akibat hubungan arus pendek kelistrikan | Belum tersedianya deteksi asap dini VESDA dan sistem pemadam gas bersih otomatis | Ruang server Gedung A, 13 rak server, perangkat jaringan | Wawancara Pak Riska (Timestamp 03:26-04:07) |
| **T-08** | **R08** | Jaringan & Transmisi | Terputusnya kabel serat optik utama (jalur Kilo 13 / Kilo 15) | Jalur kabel berada di tepi jalan raya galian dan kapasitas Starlink terbatas | Konektivitas internet seluruh kampus dan akses publik | Wawancara Bu Dwi (Timestamp 29:55-30:24) |
| **T-09** | **R09** | Infrastruktur Server | Kerusakan perangkat keras komputasi (*hardware failure*) non-stop | Pengoperasian server 24/7 terus menerus dan kompleksitas multi-database | Seluruh aplikasi basis data (LMS, SIAKAD, SIMKUR) | Wawancara Pak Riska (Timestamp 11:20-11:50) |
| **T-10** | **R10** | Tata Kelola Fasilitas | Penurunan performa komponen fisik tanpa terdeteksi sejak dini | Ketiadaan pencatatan log pemeliharaan preventif resmi dan As-Built Drawing | Baterai UPS, unit pendingin udara, kapasitas storage | Notulensi Asistensi & Wawancara Pak Riska |
| **T-11** | **R11** | Keamanan Akses Fisik | Akses fisik tanpa izin atau kesalahan operasional manusia | Pintu ruang server menggunakan kunci konvensional tanpa kontrol biometrik/RFID | Ruang Server A101B dan perangkat komputasi di rak | Wawancara Pak Riska (Timestamp 01:45-02:10) |
| **T-12** | **R12** | Bencana Makro | Dampak bencana alam skala besar pada struktur fisik bangunan | Ketiadaan fasilitas pemulihan alternatif di lokasi terpisah geografis | Keseluruhan fasilitas data center Gedung A ITK | Wawancara Pak Riska (Timestamp 35:25-35:58) |

Tabel pemetaan ancaman dan kerentanan di atas selanjutnya menjadi masukan langsung dalam penyusunan Matriks Penilaian Risiko (*Risk Assessment Matrix*) pada Sub-bab 3.3, di mana masing-masing ancaman T-01 sampai T-12 secara presisi dinilai nilai kemungkinan (*likelihood*) dan dampaknya (*impact*) ke dalam kode risiko R01 sampai R12.
