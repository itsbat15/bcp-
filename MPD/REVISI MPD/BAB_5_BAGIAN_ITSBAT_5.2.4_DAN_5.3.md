# BAB V: PERANCANGAN INFRASTRUKTUR DAN STRATEGI PEMULIHAN BENCANA

---

## 5.2.4 Redundansi Jaringan Data dan Infrastruktur IT

Infrastruktur jaringan data dan transmisi merupakan urat nadi utama bagi keberlangsungan seluruh layanan komputasi pada Pusat Data UPA TIK Institut Teknologi Kalimantan (ITK). Mengacu pada hasil identifikasi risiko pada Bab III (kode risiko R08 dengan tingkat risiko Tinggi) serta Analisis Dampak Bisnis (BIA) pada Bab IV, jaringan data dinilai sebagai komponen yang memiliki derajat kekritisan paling tinggi (*highest criticality*). Kegagalan pada lapisan jaringan secara seketika melumpuhkan akses lebih dari 7.000 mahasiswa aktif dan sekitar 400 dosen serta tenaga kependidikan menuju seluruh sistem informasi kampus, meskipun perangkat server komputasi dan basis data di Ruang A101B berada dalam kondisi normal.

Oleh karena itu, perancangan redundansi jaringan data diarahkan untuk mengeliminasi titik kegagalan tunggal (*Single Point of Failure* / SPOF), meningkatkan toleransi kesalahan (*fault tolerance*), serta mengimplementasikan penyeimbang beban (*load balancing*) otomatis. Perancangan ini mengacu secara komprehensif pada standar nasional **SNI 8799-1:2023** (Pasal 6 tentang Infrastruktur Telekomunikasi Pusat Data Strata 2) dan standar internasional **ANSI/TIA-942** (*Telecommunications Infrastructure Standard for Data Centers*), dengan tetap mempertimbangkan karakteristik geografis kampus ITK di Karang Joang, Balikpapan Utara.

---

### 5.2.4.1 Analisis Kondisi Eksisting dan Identifikasi SPOF Jaringan

Berdasarkan hasil observasi fasilitas fisik Ruang Server A101B Gedung A serta wawancara mendalam bersama Kepala UPA TIK (Bapak Riska Kurniyanto Abdullah) dan staf administrasi teknis (Ibu Dwi Rahayu Ningsih), arsitektur jaringan data eksisting UPA TIK ITK memiliki profil dan kerentanan sebagai berikut:

1. **Ketergantungan Jalur Masuk Eksternal pada Satu Operator (*Single-Carrier Dependency*):**  
   Saat ini, konektivitas internet utama kampus ITK bergantung 100% pada satu penyedia layanan internet (ISP), yaitu PT Telkom Indonesia. Meskipun telah tersedia dua rute fisik serat optik (*dual-route fiber optic*), yaitu rute Kilo 13 dan rute Kilo 15, kedua kabel tersebut bermuara pada entitas jaringan penyedia yang sama (*single autonomous system*).
2. **Kerentanan Jalur Fisik Kabel Serat Optik (*Physical Pathway Vulnerability*):**  
   Kedua jalur serat optik Telkom ditarik di sepanjang tepi jalan poros Balikpapan-Samarinda (Jalan Soekarno-Hatta). Jalur ini berada di kawasan rawan gangguan fisik proyek galian pelebaran jalan, perbaikan gorong-gorong drainase, tanah longsor, dan aktivitas alat berat proyek. Riwayat insiden terputusnya kabel optik akibat aktivitas ekskavator proyek pernah terjadi di area Laboratorium Terpadu (Labter), yang memutus akses kampus selama beberapa hari.
3. **Keterbatasan Jalur Cadangan Satelit Starlink:**  
   UPA TIK telah mengoperasikan satu terminal satelit Starlink orbit rendah (*Low Earth Orbit* / LEO) sebagai koneksi darurat (*backup failover*). Namun demikian, kapasitas lebar pita (*bandwidth*) dan kestabilan latensi Starlink sangat terbatas, sehingga hanya sanggup melayani lalu lintas pertukaran pesan teks dasar (seperti koordinasi staf via WhatsApp) dan tidak mampu menopang beban puncak transaksi web Gerbang ITK, SIAKAD, maupun LMS Moodle saat periode FRS/KRS berlangsung.
4. **Kepadatan dan Percampuran Tray Kabel (*Cable Tray Congestion*):**  
   Di dalam Ruang Server A101B, kepadatan jalur kabel pada tray bawah lantai (*raised floor*) maupun tray gantung telah mencapai estimasi 90% hingga 95%. Kabel daya listrik bertegangan tinggi (*power cables*) terpasang berdekatan dengan kabel transmisi data (*twisted-pair Cat6 / fiber optic patch cord*) tanpa sekat pemisah fisik memadai, yang berisiko menimbulkan interferensi elektromagnetik (*Electromagnetic Interference* / EMI) serta meningkatkan bahaya perambatan api saat terjadi korsleting listrik.
5. **Ketiadaan Redundansi Perangkat Pengalih Utama (*Core Switch SPOF*):**  
   Distribusi paket data dari gateway ISP menuju 13 unit server komputasi masih melewati unit *Core Switch* tunggal tanpa adanya konfigurasi perangkat kembar (*clustering / active-standby switch*) yang terhubung melalui protokol redundansi tautan otomatis.

---

### 5.2.4.2 Desain Arsitektur Jaringan Redundan Menuju Strata 2

Guna meningkatkan ketahanan fasilitas dari Strata 1 (fasilitas dasar) menuju **Strata 2 (fasilitas dengan komponen redundan / *Redundant Components*)** sesuai SNI 8799-1:2023 dan Rated 2 ANSI/TIA-942, dirancang arsitektur jaringan data baru yang menerapkan prinsip redundansi berlapis (*defense-in-depth networking*), sebagaimana dirangkum pada Tabel 5.1 berikut:

**Tabel 5.1 Matriks Perbandingan Arsitektur Jaringan Eksisting (Strata 1) vs Rekomendasi (Strata 2)**

| Komponen Arsitektur | Kondisi Eksisting (Strata 1) | Rekomendasi Perancangan (Strata 2) | Standar Acuan |
| :--- | :--- | :--- | :--- |
| **Konektivitas WAN (ISP)** | Jalur ganda dari 1 vendor (PT Telkom rute Kilo 13 & Kilo 15) | *Multi-Homing Carrier Diversity* (PT Telkom + ISP Sekunder Independen non-Telkom) | ANSI/TIA-942 (Klausul 6.2) & SNI 8799-1 |
| **Jalur Masuk Fisik (*Entrance*)** | 1 titik masuk kabel (*Single Entrance Facility*) di Gedung A | *Dual Entrance Facility* dari dua sisi gedung yang terpisah secara fisik minimal 20 meter | ANSI/TIA-942 & SNI 8799-1 Pasal 6.1 |
| **Failover Darurat Satelit** | Terminal Starlink tunggal tanpa pembatasan bandwidth (QoS manual) | Starlink terintegrasi SD-WAN dengan aturan QoS otomatis (*priority packet shaping*) | NIST SP 800-34 Rev. 1 (Klausul 3.4.2) |
| **Perangkat Core Switch** | 1 unit Core Switch utama (SPOF perangkat) | Pasangan Core Switch redundan (*Dual Core Switch Active-Active* via MLAG / vPC) | SNI 8799-1 (Tabel Spesifikasi Strata 2) |
| **Koneksi Server Fisik** | 1 kabel LAN (Single NIC) per server komputasi | *Dual NIC Teaming / Bonding* (Mode 802.3ad LACP) terhubung ke switch berbeda | ANSI/TIA-942 (Spesifikasi EDA / HDA) |
| **Penataan Tray Kabel** | Kepadatan 90%-95%, kabel data dan power bercampur | Pemisahan fisik tray data dan power dengan jarak bebas (*clearance*) $\ge 130$ mm | SNI 8799-1 Pasal 6.3 & TIA-569 |

---

### 5.2.4.3 Mekanisme Fault Tolerance dan Failover Otomatis

Untuk memastikan target *Recovery Time Objective* (RTO) jaringan data sebesar $\le 1$ jam (sesuai hasil BIA Bab IV) dapat terpenuhi, mekanisme peralihan kegagalan otomatis dirancang pada tiga tingkatan:

#### 1. Implementasi BGP Multi-Homing dan SD-WAN pada Lapisan WAN
Pada lapisan gerbang eksternal (*External Gateway*), UPA TIK ITK direkomendasikan mengadopsi mekanisme *Border Gateway Protocol* (BGP) *Multi-Homing* dengan menghubungkan router perbatasan (*Edge Router*) ke dua penyedia layanan terpisah:
- **Tautan Utama (Primary Link):** PT Telkom Indonesia (kapasitas 1 Gbps) melalui jalur transmisi kabel optik bawah tanah (*underground conduit*).
- **Tautan Sekunder (Secondary Link):** ISP alternatif berbasis fiber optik nasional lain (seperti Icon+ / PLN Iconnet atau Indosat Business kapasitas 500 Mbps) yang masuk melalui jalur geografis berbeda.

Kedua router *edge* dikonfigurasi menggunakan protokol *Virtual Router Redundancy Protocol* (VRRP) atau *Hot Standby Router Protocol* (HSRP). Apabila tautan optik Telkom terputus akibat insiden galian jalan raya, perangkat lunak penyeimbang beban (*Software-Defined WAN* / SD-WAN) secara otomatis mengalihkan seluruh rute lalu lintas data menuju ISP sekunder dalam waktu transisi kurang dari 5 detik (*zero perceptible session loss*) tanpa memerlukan intervensi manual dari staf teknis.

#### 2. Kebijakan Manajemen Bandwidth (QoS) pada Tautan Satelit Starlink
Apabila terjadi skenario bencana berskala luas di mana kedua infrastruktur kabel serat optik darat (Telkom dan ISP sekunder) putus secara simultan, tautan satelit Starlink diaktifkan sebagai benteng komunikasi terakhir (*survivability link*). Untuk mengatasi keterbatasan bandwidth satelit, router gerbang secara otomatis menerapkan kebijakan *Quality of Service* (QoS) darurat:
- **Prioritas 1 (High Priority - Guaranteed Bandwidth):** Port lalu lintas HTTPS basis data akademik (Gerbang ITK, SIAKAD, dan sinkronisasi log transaksi SIMKUR).
- **Prioritas 2 (Medium Priority):** Portal pelaporan Helpdesk (`helpdesk.itk.ac.id`) dan Webmail dinas pejabat kampus.
- **Prioritas 3 (Blocked / Dropped):** Seluruh akses konten hiburan, pemutar media streaming (YouTube, video sosial), pengunduhan file berukuran besar, dan trafik pembaruan sistem operasi non-kritis secara otomatis diblokir hingga koneksi serat optik darat kembali normal.

#### 3. Redundansi Lapisan Inti Data Center (Core & Distribution Layer)
Di dalam Ruang Server A101B, sistem pengalih inti dirancang menggunakan dua unit switch bertaraf *enterprise* yang dikonfigurasi dalam skema *Multi-Chassis Link Aggregation Group* (MLAG). Ke-13 server fisik Proxmox masing-masing dilengkapi dengan kartu jaringan ganda (*Dual-Port NIC*). Port pertama dihubungkan ke Core Switch A, sedangkan port kedua dihubungkan ke Core Switch B menggunakan tautan agregasi LACP (802.3ad). Dengan skema ini, apabila salah satu port, kabel *patch cord*, atau salah satu unit switch mengalami kerusakan mendadak (*hardware failure*), beban kerja komputasi tetap berjalan tanpa henti (*failover hitless*).

---

### 5.2.4.4 Standar Penataan dan Pemisahan Jalur Kabel (Cable Pathway)

Mengacu pada ketentuan SNI 8799-1:2023 Pasal 6.3 serta standar penataan kabel ANSI/TIA-569, perancangan jalur kabel (*pathway*) di Ruang A101B menetapkan aturan teknis pemisahan fisik guna meminimalkan risiko termal dan induksi elektromagnetik:

1. **Zonasi Pemisahan Fisik Bertingkat:**  
   Jalur kabel daya listrik bertegangan 220V/380V ditempatkan secara eksklusif pada tray logam tertutup di bawah lantai akses (*underfloor cable tray*). Sebaliknya, seluruh kabel transmisi data (serat optik dan tembaga UTP Cat6A) ditempatkan pada sistem rak keranjang gantung (*overhead cable basket*) di atas deretan lemari rak server.
2. **Jarak Bebas Minimum (*Clearance Distance*):**  
   Pada area di mana kabel data dan kabel daya harus melintas secara paralel, diwajibkan menjaga jarak pemisah bebas (*clearance*) minimal **130 mm** untuk kabel daya berpelindung pipa konduit logam, dan minimal **300 mm** untuk kabel daya tanpa pelindung logam. Apabila kedua jenis kabel harus bersilangan, titik persilangan wajib membentuk sudut tegak lurus (90 derajat) guna meredam efek kopling elektromagnetik.
3. **Kerapian dan Kapasitas Maksimum Tray (*Fill Ratio*):**  
   Tingkat kepadatan isi tray kabel dibatasi maksimal **40% pada instalasi baru**, dan tidak boleh melampaui **50% untuk penambahan di masa depan** (*future growth*). Ketentuan ini bertujuan menjaga kelancaran sirkulasi udara dingin di bawah lantai akses serta mempermudah identifikasi penelusuran kabel (*troubleshooting*) saat terjadi gangguan koneksi.
4. **Pelabelan dan Penandaan Terstandarisasi:**  
   Setiap kabel data wajib dipasangi cincin label terstandarisasi ANSI/TIA-606 pada kedua ujung terminasi (sisi panel patch dan sisi port server) yang memuat informasi kode rak, nomor port switch, dan alamat IP server tujuan.

---

## 5.3 Strategi Fasilitas Pemulihan dan Strategi Replikasi Data

Strategi fasilitas pemulihan bencana (*Disaster Recovery Facility Strategy*) dan kebijakan replikasi data merupakan komponen pilar dalam perancangan DRP UPA TIK ITK. Meskipun fasilitas fisik Ruang Server A101B Gedung A telah diperkuat dengan kontrol preventif kelistrikan, tata udara, proteksi kebakaran, dan redundansi jaringan, kemungkinan terjadinya insiden berskala katastropik (*catastrophic disaster*) tetap tidak dapat diabaikan. Insiden seperti kebakaran hebat pada struktur Gedung A, gempa tektonik regional, sambaran petir berkekuatan ekstrem yang menghanguskan panel distribusi, atau serangan siber berskala nasional (*cyber warfare / zero-day ransomware*) memerlukan ketersediaan fasilitas pemulihan alternatif di luar lokasi kampus utama.

Mengacu pada kerangka kerja **NIST SP 800-34 Revisi 1** (Bagian 3.4 tentang *Alternate Processing Sites* dan *Data Backup Strategies*), **SNI 8799-2:2023** (Tata Kelola Operasional Pusat Data), serta ketentuan **Peraturan Presiden No. 82 Tahun 2023** dan **Perpres No. 95 Tahun 2018 tentang Sistem Pemerintahan Berbasis Elektronik (SPBE)**, strategi pemulihan dan replikasi data dirancang untuk menjamin kelangsungan operasional akademik dan integritas data institusi.

---

### 5.3.1 Evaluasi dan Pemilihan Fasilitas Pemulihan Alternatif (Alternate Recovery Site)

NIST SP 800-34 Rev. 1 mengklasifikasikan fasilitas pemulihan alternatif ke dalam empat model arsitektur pemrosesan darurat: *Cold Site*, *Warm Site*, *Hot Site*, dan *Cloud-Based Recovery Site*. Pemilihan opsi fasilitas pemulihan bagi UPA TIK ITK dilakukan melalui evaluasi komparatif parameter teknis dan finansial, sebagaimana disajikan pada Tabel 5.2 berikut:

**Tabel 5.2 Matriks Evaluasi Pemilihan Fasilitas Pemulihan Alternatif (NIST SP 800-34)**

| Kriteria Evaluasi | Opsi 1: Cold Site | Opsi 2: Warm Site | Opsi 3: Hot Site Fisik | Opsi 4: Cloud DR / PDN (Rekomendasi) |
| :--- | :--- | :--- | :--- | :--- |
| **Kesiapan Perangkat Keras** | Ruangan kosong tanpa server; hanya utilitas dasar | Server tersedia tetapi belum tersinkronisasi berkala | Server identik beroperasi penuh secara *real-time* | Sumber daya komputasi virtual elastis (*on-demand*) |
| **Kemampuan Capaian RTO** | 3 hari hingga 2 minggu | 12 jam hingga 48 jam | Kurang dari 1 jam | **1 jam hingga 4 jam** (Sesuai Target Bab IV) |
| **Kemampuan Capaian RPO** | 24 jam hingga beberapa hari | 6 jam hingga 24 jam | Mendekati 0 (real-time) | **$\le$ 1 jam hingga 2 jam** (Sesuai Target Bab IV) |
| **Beban Investasi (CapEx)** | Rendah (hanya sewa ruangan) | Sedang (pengadaan sebagian server) | Sangat Tinggi (duplikasi 100% server & gedung) | **Nol / Sangat Rendah** (Memanfaatkan aset komputasi awan) |
| **Biaya Operasional (OpEx)** | Rendah | Sedang | Sangat Tinggi (daya, pendingin, dan staf 24/7) | Efisien (skema langganan / fasilitas gratis pemerintah) |
| **Kepatuhan Regulasi SPBE** | Kurang patuh | Cukup patuh | Cukup patuh | **100% Patuh (Perpres 95/2018 & Perpres 82/2023)** |

Berdasarkan analisis trade-off pada Tabel 5.2 di atas:
- **Opsi Cold Site dan Warm Site ditolak** karena waktu pemulihan (RTO) yang lambat melebihi batas *Maximum Tolerable Downtime* (MTD) layanan kritis akademik kampus (MTD Gerbang ITK dan SIAKAD adalah 8 jam).
- **Opsi Hot Site Fisik Mandiri ditolak** karena keterbatasan alokasi anggaran belanja modal (CapEx) dan keterbatasan jumlah personel teknis UPA TIK (total 13 personel) yang tidak memungkinkan untuk mengoperasikan dua fasilitas data center fisik secara paralel 24/7.
- **Opsi Cloud DR Terintegrasi Pusat Data Nasional (PDN) dipilih sebagai rekomendasi terbaik**. Model ini memberikan titik temu optimal antara pemenuhan target metrik pemulihan yang ketat (RTO $\le$ 3 jam, RPO $\le$ 1 jam) dengan efisiensi anggaran belanja institusi pendidikan tinggi negeri.

---

### 5.3.2 Arsitektur Pemulihan Bencana Hibrida (Hybrid Cloud Disaster Recovery)

Menindaklanjuti rencana strategis Kepala UPA TIK ITK (Bapak Riska Abdullah) terkait pemanfaatan Pusat Data Nasional (PDN) yang dikelola oleh Kementerian Komunikasi dan Digital bersama Badan Siber dan Sandi Negara (BSSN), perancangan arsitektur pemulihan menetapkan model Hybrid Cloud Disaster Recovery. Pembagian zona operasional, alur replikasi data, serta mekanisme keterhubungan antar-fasilitas disajikan pada Gambar 5.1 berikut:

![Gambar 5.1 Arsitektur Hybrid DRP UPA TIK ITK](arsitektur_hybrid_drp_itk.png)  
**Gambar 5.1 Arsitektur Hybrid DRP UPA TIK ITK**

Berdasarkan perancangan arsitektur pada Gambar 5.1 di atas, operasional infrastruktur TIK kampus dibagi secara sistematis ke dalam dua zona pemrosesan utama yang saling melengkapi. Situs Primer (Primary Site) berlokasi di Ruang Server A101B Lantai Dasar Gedung A ITK yang bertugas menjalankan seluruh beban kerja produksi harian (daily operational workload) di atas kluster 13 unit server fisik berbasis Proxmox VE. Penempatan beban kerja secara lokal pada situs primer ini bertujuan untuk memperoleh performa latensi akses serendah mungkin bagi lebih dari 7.000 mahasiswa aktif dan sekitar 400 dosen serta tenaga kependidikan di dalam jaringan kampus. Di sisi lain, Situs Pemulihan Bencana (Disaster Recovery Site) ditempatkan di Pusat Data Nasional (PDN) berbasis komputasi awan yang berfungsi sebagai lingkungan siaga hangat (Warm Standby Environment) dengan model Infrastructure as a Service (IaaS). Pada fasilitas PDN ini, mesin virtual (Virtual Machine / VM) untuk layanan berkategori Mission-Critical (Gerbang ITK dan SIAKAD) telah dikonfigurasi dalam keadaan dorman (stopped instance) yang siap diaktifkan seketika (spin-up) apabila situs primer mengalami insiden katastropik dan status deklarasi bencana (Disaster Declaration) telah diterbitkan secara resmi.

Keterhubungan antara Ruang Server A101B Gedung A dengan Pusat Data Nasional dijamin melalui kanal komunikasi terenkripsi (Secure Tunneling) berbasis Virtual Private Network (VPN) IPsec IKEv2 dengan algoritma enkripsi AES-256 GCM. Terowongan privat ini dibangun di atas tautan kabel serat optik Telkom rute Kilo 13 dan Kilo 15, sehingga pertukaran paket data transaksional maupun pengiriman citra cadangan berlangsung aman melalui jalur publik tanpa risiko kebocoran data. Selain itu, ketersediaan transmisi darurat tetap didukung oleh failover otomatis berbasis satelit Starlink yang diprioritaskan melalui alokasi Quality of Service (QoS) untuk paket sinkronisasi basis data, memastikan target Recovery Point Objective (RPO) $\le$ 1 jam dan Recovery Time Objective (RTO) $\le$ 3 jam tetap tercapai secara andal.

---

### 5.3.3 Kebijakan dan Strategi Pencadangan Data Berbasis Aturan 3-2-1

Untuk mengatasi kelemahan eksisting di mana salinan data cadangan hanya tersimpan secara lokal pada Server NAS di dalam ruangan yang sama (kode ancaman T-02 dan kode risiko R02 dengan skor risiko tertinggi 20), UPA TIK ITK mengadopsi standar industri Aturan Pencadangan 3-2-1 (The 3-2-1 Backup Rule) yang diperketat menjadi prinsip Aturan 3-2-1-1-0. Alur skema pencadangan dan tata kelola retensi data tersebut digambarkan secara terstruktur pada Gambar 5.2 berikut:

![Gambar 5.2 Aturan Pencadangan 3-2-1 UPA TIK ITK](aturan_pencadangan_321_itk.png)  
**Gambar 5.2 Aturan Pencadangan 3-2-1 UPA TIK ITK**

Mengacu pada skema yang disajikan pada Gambar 5.2, implementasi kebijakan pencadangan data di lingkungan UPA TIK ITK diwujudkan melalui lima pilar tata kelola teknis yang saling mengunci. Pertama, organisasi mewajibkan pemeliharaan minimal tiga salinan data terverifikasi (Three Copies of Data), yang mencakup satu salinan data produksi aktif yang berjalan pada kluster server basis data, satu salinan cadangan harian pada media penyimpanan lokal di Ruang Server A101B, serta satu salinan cadangan sekunder yang ditempatkan di luar lingkungan fisik kampus. Ketiga salinan ini menjamin bahwa kegagalan pada salah satu instans data tidak akan memusnahkan riwayat transaksi akademik yang telah dihimpun.

Kedua, untuk mencegah titik kegagalan tunggal pada lapisan fisik media penyimpanan, seluruh pencadangan didistribusikan ke dalam dua jenis media yang berbeda (Two Different Media). Salinan pertama tersimpan pada larik penyimpanan internal berkecepatan tinggi (SSD/NVMe array) di server Proxmox situs produksi, sedangkan salinan kedua diisolasi ke dalam Server NAS mandiri yang dikonfigurasi dengan arsitektur toleransi kesalahan RAID-6 (Redundant Array of Independent Disks) sehingga mampu bertahan terhadap kerusakan fisik hingga dua unit hard disk mekanis secara bersamaan.

Ketiga, salinan cadangan ketiga wajib ditransmisikan dan disimpan di lokasi yang berada di luar batas fisik kampus (One Off-Site Copy). Salinan ini dikirimkan secara terjadwal menuju penyimpanan objek awan terenkripsi (Encrypted Cloud Object Storage) di Pusat Data Nasional (PDN) yang terpisah secara geografis lebih dari 100 kilometer dari Balikpapan. Pemisahan jarak geografis ini memberikan proteksi mutlak apabila terjadi bencana alam skala makro, seperti kebakaran besar atau gempa bumi tektonik yang melumpuhkan utilitas fisik Gedung A secara keseluruhan.

Keempat, seluruh salinan cadangan yang diunggah ke repositori NAS maupun PDN dikunci secara permanen menggunakan mekanisme Write Once Read Many atau WORM Immutability (One Immutable Copy) dengan masa retensi terkunci minimal selama 30 hari. Fitur immutability berbasis kriptografi ini memastikan bahwa berkas cadangan bersifat kedap modifikasi dan tidak dapat dihapus, diubah, maupun dienkripsi ulang oleh pihak manapun, sehingga memberikan benteng ketahanan tertinggi terhadap ancaman serangan siber ransomware dan upaya sabotase data.

Kelima, sistem pencadangan dilengkapi dengan protokol verifikasi pemulihan otomatis berkala (Zero Errors / Automated Verification Restore). Melalui mekanisme simulasi pemulihan uji coba (automated dry-run restore) yang dijalankan secara terjadwal setiap akhir pekan, integritas struktur basis data (checksum hash) diverifikasi secara otomatis guna memastikan bahwa seluruh data cadangan terbebas dari kerusakan berkas (zero silent corruption) dan dipastikan 100 persen siap didekripsi serta dioperasikan saat situasi krisis memerlukan pemulihan seketika.

---

### 5.3.4 Skema Replikasi dan Sinkronisasi Basis Data Akademik Terdistribusi

Sistem informasi UPA TIK ITK beroperasi di atas arsitektur multi-basis data (*multi-database architecture*) yang mencakup MySQL, MariaDB, dan Microsoft SQL Server (MSSQL). Untuk menyelaraskan performa komputasi dengan pemenuhan target RPO $\le$ 1 jam, dirancang jadwal dan skema replikasi terdistribusi bertingkat sebagaimana tercantum pada Tabel 5.3:

**Tabel 5.3 Matriks Skema, Frekuensi, dan Retensi Pencadangan Data UPA TIK ITK**

| Kategori Data / Sistem | Metode Replikasi | Frekuensi Eksekusi | Media Tujuan | Batas Target RPO | Kebijakan Retensi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Log Transaksi DB (MySQL/MSSQL)** | Asynchronous Log Shipping (*Binlog / WAL*) | Setiap **1 Jam** (Periode Reguler) & Setiap **15 Menit** (Periode FRS/KRS) | NAS Internal & Cloud PDN | $\le$ 1 Jam | Disimpan selama 7 hari berjalan |
| **Dump Basis Data Penuh (Full Backup)** | Skrip dump otomatis terkompresi & terenkripsi | Setiap Hari pukul **02.00 WITA** (Off-Peak Hours) | Server NAS Lokal Ruang A101B | $\le$ 24 Jam | Rotasi 14 salinan harian (*rolling backup*) |
| **Replikasi Off-Site Basis Data** | Sinkronisasi Delta Berkas Terenkripsi (Rsync / Rclone) | Setiap Hari pukul **03.30 WITA** (Pasca Full Dump) | Cloud Storage Pusat Data Nasional (PDN) | $\le$ 24 Jam | Retensi 4 mingguan + 12 bulanan |
| **Snapshot VM Mesin Virtual** | Proxmox VE Backup Server (*Incremental Snapshot*) | Setiap Akhir Pekan (Sabtu pukul **23.00 WITA**) | NAS Dedicated Proxmox Backup Server | $\le$ 7 Hari | Disimpan 4 salinan akhir pekan |
| **Konfigurasi Jaringan & Firewall** | Skrip export konfigurasi teks (*running-config*) | Setiap terjadi perubahan konfigurasi (*Trigger-based*) | Git Repository Privat & NAS Admin | $\le$ 1 Jam | Riwayat versi tak terbatas (*version-controlled*) |

Mekanisme replikasi asinkron dipilih karena jarak geografis antara kampus ITK di Balikpapan dan DRC PDN (misalnya di Cikarang atau Surabaya) melampaui 100 kilometer, sehingga replikasi sinkron penuh (*synchronous replication*) berpotensi menimbulkan penurunan performa (*latency overhead*) yang mengganggu responsivitas sistem transaksi akademik harian.

---

### 5.3.5 Prosedur Pengalihan Operasional (Failover) dan Pemulihan Balik (Failback)

Untuk mengoperasionalkan strategi fasilitas pemulihan secara sistematis, ditetapkan dua prosedur baku penanganan operasional darurat:

#### 1. Prosedur Pengalihan Beban Operasional Menuju DRC (*Failover Procedure*)

Prosedur pengalihan menuju fasilitas PDN dijalankan apabila Insiden Bencana dideklarasikan secara resmi oleh Tim Penanggulangan Krisis dengan merujuk pada ketentuan Bab VI. Pelaksanaan failover diawali dengan verifikasi deklarasi bencana oleh *Incident Commander* bersama Tim DRP guna memastikan bahwa tingkat kerusakan fasilitas fisik Ruang Server A101B tidak memungkinkan untuk dipulihkan dalam batas toleransi *Maximum Tolerable Downtime* (MTD), seperti estimasi perbaikan infrastruktur kelistrikan atau fisik gedung yang melampaui 8 jam. Setelah deklarasi diterbitkan secara sah, Tim Administrator Sistem segera melakukan penyalaan lingkungan komputasi awan (*spin-up instance*) dengan mengaktifkan mesin-mesin virtual cadangan pada portal IaaS PDN berdasarkan citra sistem (*system image*) mutakhir. Proses dilanjutkan dengan restorasi basis data terkini melalui pengimporan berkas cadangan penuh (*full dump*) harian terakhir yang dipadukan dengan penerapan berkas log transaksi (*incremental binlog*) secara berurutan hingga titik waktu sesaat sebelum insiden terjadi, sehingga pemulihan titik waktu (*Point-in-Time Recovery* / PITR) tercapai. Bersamaan dengan itu, Tim Jaringan mengeksekusi peralihan *Domain Name System* (*DNS switchover*) dengan memperbarui rekaman DNS publik (*A Record*) untuk domain layanan kritis seperti `gerbang.itk.ac.id`, `siakad.itk.ac.id`, dan `lms.itk.ac.id` menuju alamat IP publik elastis di fasilitas PDN, seraya menurunkan nilai *Time to Live* (TTL) menjadi 300 detik agar propagasi resolusi nama domain menyebar cepat ke seluruh penyedia internet publik. Sebelum layanan dibuka kembali secara penuh bagi civitas akademika, tim aplikasi melaksanakan verifikasi integritas sistem melalui serangkaian pengujian fungsional modul autentikasi login serta validasi integritas transaksi data, sebelum akhirnya Humas ITK mengumumkan secara resmi pemulihan akses operasional kampus melalui kanal pengumuman institusi.

#### 2. Prosedur Pemulihan Balik Menuju Data Center Kampus (*Failback Procedure*)

Setelah perbaikan fisik fasilitas Ruang Server A101B Gedung A dinyatakan tuntas serta memperoleh sertifikasi kelaikan uji keselamatan kelistrikan dan tata udara, tahapan pemulihan balik operasional (*failback*) dijalankan secara bertahap dan terukur. Langkah pertama difokuskan pada sinkronisasi balik data transaksi (*reverse data synchronization*), di mana seluruh mutasi data transaksi akademik yang terekam pada lingkungan Cloud PDN selama masa kedaruratan diekspor dan direplikasi secara konsisten menuju basis data kluster server *on-premise* di Gedung A. Guna menjamin tidak terjadinya anomali maupun inkonsistensi data transaksi baru saat masa transisi, UPA TIK menetapkan jeda pemeliharaan terencana (*planned maintenance window*) selama 15 hingga 30 menit pada periode beban rendah di malam hari untuk memutus sementara hak penulisan data pada server *cloud*. Selanjutnya, Tim Jaringan melakukan pengembalian rute DNS (*DNS reversion*) dengan mengarahkan kembali rekaman IP publik gerbang layanan kampus menuju infrastruktur serat optik Telkom di Ruang Server A101B. Seluruh rangkaian proses *failback* ini diakhiri dengan validasi akhir dan rekonstitusi sistem menyeluruh guna memastikan ke-13 unit server fisik Proxmox VE, sistem pendingin presisi, dan pasokan daya UPS beroperasi secara stabil, yang kemudian diikuti dengan penutupan resmi status kondisi darurat bencana oleh pimpinan universitas.
