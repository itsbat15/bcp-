# BAB II: TINJAUAN PUSTAKA

---

## 2.3 Disaster Recovery Plan (DRP)

### 2.3.1 Definisi dan Konsep Dasar DRP
*Disaster Recovery Plan* (DRP) merupakan dokumen formal yang memuat kebijakan terstruktur, prosedur operasional terstandar, dan instruksi teknis pemulihan yang dirancang untuk melindungi serta mengembalikan infrastruktur teknologi informasi dan komunikasi (TIK) suatu organisasi pasca terjadinya gangguan katastropik atau bencana (Gregory, 2008). Menurut *National Institute of Standards and Technology* melalui publikasi NIST SP 800-34 Revisi 1 (*Contingency Planning Guide for Federal Information Systems*), DRP didefinisikan sebagai rencana kedaruratan teknis yang berfokus pada pemulihan sistem informasi spesifik pada fasilitas pemrosesan alternatif atau lokasi operasional cadangan setelah fasilitas utama mengalami kegagalan fungsi (NIST, 2010).

Dalam paradigma tata kelola teknologi informasi modern, DRP tidak boleh dipandang secara sempit sebatas aktivitas pencadangan data (*data backup*). Pencadangan berkala hanyalah salah satu komponen teknis pendukung, sedangkan DRP merupakan kerangka operasional yang utuh: mencakup struktur komando tanggap darurat, protokol pengalihan beban kerja (*failover*), prosedur mobilisasi sumber daya manusia, urutan restorasi sistem operasi dan basis data, hingga mekanisme verifikasi integritas data sebelum sistem dinyatakan siap melayani pengguna kembali (*reconstitution*). Ketiadaan panduan DRP tertulis sering kali menyebabkan tim teknis mengalami disorientasi penanganan di tengah kepanikan situasi darurat, yang pada akhirnya memperpanjang waktu henti sistem (*system downtime*).

---

### 2.3.2 Kedudukan DRP dalam Kerangka Ketahanan Organisasi
Untuk memahami batasan fungsionalnya, DRP harus ditempatkan secara proporsional dalam kerangka ketahanan organisasi (*organizational resilience*). Dalam praktiknya, kerap terjadi kerancuan antara instrumen *Incident Response Plan* (IRP), *Disaster Recovery Plan* (DRP), dan *Business Continuity Plan* (BCP). Ketiganya memiliki domain kerja, fokus waktu, serta target penanganan yang berbeda namun berkesinambungan, sebagaimana disajikan pada Tabel 2.1.

**Tabel 2.1 Perbandingan Karakteristik IRP, DRP, dan BCP**

| Parameter | *Incident Response Plan* (IRP) | *Disaster Recovery Plan* (DRP) | *Business Continuity Plan* (BCP) |
| :--- | :--- | :--- | :--- |
| **Fokus Utama** | Penanganan, investigasi, dan penahanan insiden operasional jangka pendek | Pemulihan teknis fasilitas infrastruktur TIK, perangkat keras, dan integritas data | Keberlangsungan fungsi operasional dan proses bisnis esensial organisasi secara menyeluruh |
| **Skala Dampak** | Gangguan lokal atau terbatas (misal: serangan *malware* terisolasi, kegagalan port *switch*) | Kegagalan fatal pada fasilitas pemrosesan data (misal: kebakaran pusat data, kerusakan *storage cluster*) | Gangguan menyeluruh yang melumpuhkan kemampuan organisasi dalam melayani para pemangku kepentingan |
| **Pelaksana** | Tim respons insiden teknis (*IT Helpdesk* / *Security Operations Center*) | Tim Pemulihan Bencana (*DR Team*) bersama Administrator Sistem dan Jaringan | Manajemen Puncak, Pimpinan Unit Kerja Bisnis, dan Satuan Tugas Kelangsungan Bisnis |
| **Standar Acuan** | NIST SP 800-61 Rev. 2 | NIST SP 800-34 Rev. 1 / SNI 8799 | Pedoman *Business Continuity Planning* (BCP) |

Merujuk pada kerangka kerja sistem manajemen kelangsungan bisnis (*Business Continuity Management*), arsitektur ketahanan organisasi ditopang oleh empat pilar yang saling berkaitan:
1. *Risk Management:* Identifikasi dini terhadap ancaman lingkungan fisik maupun siber serta analisis kerentanan aset organisasi.
2. *Crisis Management:* Tata kelola komunikasi strategis, pengambilan keputusan pimpinan eksekutif, dan koordinasi logistik dalam situasi krisis.
3. *Business Recovery:* Penyelamatan kelangsungan operasional fungsi kerja non-teknis agar proses bisnis inti organisasi tetap dapat berjalan meskipun dalam kapasitas terbatas.
4. *IT Disaster Recovery:* Pemulihan ketersediaan infrastruktur komputasi, perangkat penyimpanan, jaringan komunikasi, dan basis data yang berfungsi sebagai tulang punggung penopang proses bisnis tersebut.

Dengan demikian, DRP berkedudukan sebagai instrumen teknis di bawah naungan BCP. Apabila BCP menetapkan strategi agar organisasi tetap dapat memberikan pelayanan kepada pemangku kepentingan saat krisis berlangsung, maka DRP bertugas menjamin infrastruktur TIK dapat dipulihkan tepat waktu guna menopang keberlangsungan layanan tersebut.

---

### 2.3.3 Tujuan dan Manfaat Penyusunan DRP
Penyusunan DRP bertujuan menjamin kesiapan organisasi dalam menghadapi skenario terburuk melalui pemenuhan prinsip kesiapsiagaan terukur. Secara garis besar, manfaat strategis perumusan DRP mencakup:

1. **Meminimalkan Kerugian Finansial dan Operasional**  
   Setiap detik waktu henti (*downtime*) pada infrastruktur kritikal menimbulkan dampak berantai, mulai dari gangguan transaksi layanan, penurunan produktivitas kerja, hingga potensi hilangnya data penting. DRP memangkas waktu pemulihan melalui panduan teknis yang telah teruji sebelumnya.

2. **Menghilangkan Ketergantungan Individu (*Single Point of Knowledge*)**  
   Pada organisasi yang belum memiliki tata kelola formal, prosedur pemulihan teknis sering kali hanya dikuasai oleh satu atau dua personel senior. DRP mendokumentasikan topologi, kata sandi darurat, dan langkah restorasi secara tertulis sehingga siapapun staf teknis yang bertugas dapat menjalankan prosedur pemulihan secara konsisten.

3. **Menetapkan Rantai Komando dan Kejelasan Koordinasi**  
   Ketiadaan prosedur formal saat bencana sering memicu kepanikan dan tumpang tindih keputusan. DRP mengatur secara rinci matriks tanggung jawab personel, hierarki eskalasi krisis, serta alur pelaporan internal maupun eksternal.

4. **Memenuhi Kepatuhan terhadap Regulasi dan Standar Industri**  
   Bagi instansi penyelenggara sistem elektronik publik, kepemilikan rencana pemulihan bencana merupakan kewajiban hukum yang diatur dalam regulasi nasional, seperti Peraturan Pemerintah Nomor 71 Tahun 2019 tentang Penyelenggaraan Sistem dan Transaksi Elektronik (PSTE) Pasal 17, serta mengacu pada panduan audit pusat data SNI 8799-3:2019.

---

### 2.3.4 Parameter dan Metrik Kritis Pemulihan Sistem (*Recovery Metrics*)
Keberhasilan perencanaan kontinjensi diukur melalui metrik pemulihan kuantitatif yang ditetapkan melalui proses *Business Impact Analysis* (BIA). Parameter waktu dan data ini menjadi tolok ukur utama dalam menentukan teknologi replikasi data, frekuensi pencadangan, dan desain fasilitas pemulihan (NIST, 2010):

1. **Recovery Time Objective (RTO)**  
   RTO adalah target durasi waktu maksimum yang diizinkan untuk memulihkan sistem informasi dan infrastruktur pendukung ke kondisi operasional setelah terjadi gangguan, sebelum organisasi mengalami dampak kerugian yang tidak dapat ditoleransi. Nilai RTO menentukan seberapa cepat sistem pemulihan cadangan harus mengambil alih beban kerja (*failover*).

2. **Recovery Point Objective (RPO)**  
   RPO adalah batas toleransi kehilangan data maksimum yang dapat diterima oleh organisasi, diukur dalam satuan waktu ke belakang dari saat insiden terjadi hingga titik pencadangan data terakhir yang berhasil diselamatkan. Sebagai contoh, sistem dengan RPO dua jam mengindikasikan bahwa organisasi siap menoleransi kehilangan data transaksi maksimal selama dua jam terakhir sebelum insiden, sehingga frekuensi pencadangan atau replikasi data harus dilakukan setidaknya setiap dua jam sekali.

3. **Maximum Tolerable Downtime (MTD)**  
   MTD, yang kerap disebut juga sebagai *Maximum Allowable Outage* (MAO), merupakan batas waktu mutlak sebuah proses bisnis atau sistem informasi dapat terhenti secara total sebelum kelangsungan hidup organisasi terancam secara fatal. Nilai MTD selalu merupakan batas atas dari akumulasi RTO dan waktu pemulihan fungsi kerja operasional (*Work Recovery Time* / WRT), sehingga dirumuskan:
   $$\text{MTD} \ge \text{RTO} + \text{WRT}$$

4. **Work Recovery Time (WRT)**  
   WRT adalah rentang waktu yang dibutuhkan oleh personel operasional untuk melakukan verifikasi integritas data, pengujian fungsi aplikasi bersama pengguna akhir, rekonsiliasi data transaksi manual selama masa henti, dan sinkronisasi sistem sebelum layanan dibuka kembali secara penuh untuk umum.

---

## 2.4 Struktur dan Rencana DRP

Dokumen DRP yang efektif harus disusun dengan struktur modular, sistematis, dan berorientasi tindakan (*action-oriented*) agar mudah dipahami serta dieksekusi secara cepat oleh personel teknis di bawah tekanan situasi krisis. Mengacu pada panduan standar NIST SP 800-34 Revisi 1 dan literatur manajemen kontinjensi industri (Gregory, 2008), arsitektur dokumen rencana pemulihan bencana mencakup komponen-komponen utama sebagai berikut:

### 2.4.1 Ruang Lingkup dan Batasan Sistem (*Scope and Boundaries*)
Komponen ini memberikan batasan formal mengenai seluruh komponen infrastruktur yang dilindungi serta menetapkan batasan tanggung jawab operasional:
- **Cakupan Pemulihan (*In-Scope*):** Mencakup seluruh fasilitas fisik pusat data, perangkat keras komputasi (server fisik dan lingkungan mesin virtual), sistem penyimpanan data (*storage*), perangkat jaringan inti (*core router*, *distribution switch*), jalur komunikasi data, sistem operasi, basis data relasional, serta aplikasi layanan pengguna dengan tingkat prioritas tinggi.
- **Di Luar Cakupan (*Out-of-Scope*):** Menetapkan batasan terhadap infrastruktur utilitas eksternal di luar kendali organisasi (seperti gardu transmisi daya hulu milik penyedia listrik negara, jaringan kabel telekomunikasi publik milik operator penyedia jasa internet di luar area organisasi), sistem eksternal mitra yang terhubung via antarmuka pemrograman aplikasi (API), serta pemeliharaan aset non-TIK.

---

### 2.4.2 Kriteria Aktivasi dan Otoritas Deklarasi Bencana
Tidak semua insiden operasional otomatis memicu aktivasi DRP skala penuh. Dokumen rencana harus mendefinisikan ambang batas (*escalation threshold*) dan mekanisme deklarasi secara tegas:
- **Kriteria Aktivasi Bencana:** DRP diaktifkan apabila terjadi kondisi kedaruratan yang melampaui kemampuan mitigasi operasional harian, seperti kegagalan total catu daya utama yang melampaui daya tahan cadangan baterai, kerusakan fisik mayor pada ruang server akibat kebakaran atau kebocoran air, kerusakan integritas data masif akibat serangan siber tingkat lanjut, atau perkiraan waktu perbaikan sistem produksi yang melebihi batas RTO yang telah ditetapkan.
- **Otoritas Deklarasi Bencana (*Disaster Declaration Authority*):** Menetapkan rantai komando tunggal mengenai siapa pejabat yang berwenang menyatakan kondisi darurat secara resmi. Kewenangan ini umumnya dipegang oleh *Incident Commander* atau Koordinator Tim Pemulihan (*Disaster Recovery Lead*) setelah menerima laporan penilaian kerusakan (*damage assessment*) awal dari tim teknis, dengan koordinasi bersama pimpinan eksekutif organisasi.

---

### 2.4.3 Tim Pemulihan Bencana dan Pohon Panggilan (*Call Tree*)
Kecepatan pemulihan bergantung pada pembagian peran tim tanggap darurat yang terdefinisi secara jelas. Struktur standar Tim Pemulihan Bencana (*DR Team*) umumnya terbagi ke dalam empat unit fungsional:
1. **Koordinator Utama Pemulihan (*Disaster Recovery Lead / Incident Commander*):** Bertanggung jawab memimpin komando tanggap darurat, memutuskan aktivasi atau penghentian status DRP, mengalokasikan anggaran darurat, serta memfasilitasi kebutuhan koordinasi antar-tim.
2. **Tim Infrastruktur dan Jaringan (*Infrastructure & Network Team*):** Bertanggung jawab atas stabilitas lingkungan fisik pusat data, penanganan suplai daya darurat (UPS dan generator set), kelayakan perangkat keras server fisik, serta konfigurasi pengalihan rute jaringan (*failover routing*).
3. **Tim Aplikasi dan Basis Data (*Application & Database Team*):** Bertanggung jawab terhadap provisi ulang sistem operasi atau mesin virtual, eksekusi pemulihan citra data cadangan (*restore backup*), serta pengujian integritas basis data layanan kritikal.
4. **Tim Komunikasi Krisis dan Logistik (*Crisis Communication & Support Team*):** Bertanggung jawab menerbitkan pemberitahuan resmi (*status advisory*) secara berkala kepada pengguna layanan, mencatat kronologi penanganan insiden, serta mengoordinasikan bantuan vendor eksternal.

Struktur penugasan ini didukung oleh matriks **Pohon Panggilan (*Call Tree*)**, yaitu diagram hierarki kontak darurat yang mengatur skema komunikasi berantai. Melalui *call tree*, instruksi mobilisasi tim dapat disebarkan secara simultan ke seluruh personel kunci dalam hitungan menit tanpa membebani satu saluran komunikasi tertentu.

---

### 2.4.4 Tiga Fase Prosedur Pemulihan (*Recovery Phases*)
Inti operasional pelaksanaan DRP mengadopsi tiga tahapan siklus hidup penanganan kedaruratan sistem berdasarkan NIST SP 800-34 Revisi 1. Hubungan alur logika antar-tahap disajikan dalam bentuk diagram alir (*flowchart*) pada Gambar 2.1 berikut:

![Gambar 2.1 Diagram Alur Tiga Fase Prosedur Pemulihan Bencana](flowchart_tiga_fase_drp.png)

*Gambar 2.1 Diagram Alur Tiga Fase Prosedur Pemulihan Bencana Berdasarkan NIST SP 800-34 Rev. 1*

1. **Fase 1: Aktivasi dan Notifikasi (*Activation and Notification Phase*)**  
   Fase ini diawali dengan pendeteksian anomali sistem (melalui sistem pemantauan otomatis atau aduan teknis pengguna), dilanjutkan dengan asesmen cepat tingkat kerusakan (*outage and damage assessment*). Apabila hasil asesmen menunjukkan skala gangguan melampaui kriteria darurat, koordinator tim mengaktifkan struktur DRP, menjalankan protokol pohon panggilan (*call tree*), dan mengumumkan deklarasi bencana secara resmi kepada pemangku kepentingan terkait.

2. **Fase 2: Eksekusi Pemulihan (*Recovery Phase / Failover*)**  
   Fase ini merupakan tahap intervensi teknis aktif untuk mengembalikan fungsi komputasi dan transmisi data. Langkah-langkah operasional mencakup stabilisasi pasokan daya alternatif, pengalihan gerbang komunikasi data ke jalur transmisi cadangan (*redundant network link*), serta peluncuran kembali mesin virtual atau sistem operasi dari media pencadangan ke peladen pengganti (*standby server*) di fasilitas pemulihan.

3. **Fase 3: Rekonstitusi dan Normalisasi (*Reconstitution Phase / Failback*)**  
   Fase ini berfokus pada pengembalian sistem dari kondisi darurat ke lingkungan produksi utama (*primary site*) setelah fasilitas selesai diperbaiki dan dinyatakan aman secara operasional. Prosedur mencakup sinkronisasi data transaksi yang tercatat selama masa darurat, uji validasi integritas menyeluruh bersama pengguna akhir, penutupan resmi status bencana, serta pelaksanaan evaluasi pasca-insiden (*post-incident review*) untuk memperbarui dokumen DRP di masa depan.

---

### 2.4.5 Strategi Cadangan Data dan Fasilitas Pemulihan Alternatif
Rencana pemulihan mensyaratkan tersedianya skema pencadangan data yang konsisten serta fasilitas pemrosesan cadangan (*alternate recovery facility*):
- **Prinsip Pencadangan Data 3-2-1:** Dokumen DRP wajib menerapkan kaidah industri 3-2-1, yaitu menyimpan minimal tiga salinan data, pada dua media penyimpanan berbeda (misal: kombinasi penyimpanan lokal dan *Network Attached Storage*), dengan sedikitnya satu salinan disimpan di lokasi fisik yang terpisah secara geografis (*off-site storage*).
- **Metode Pencadangan Data:** Pemilihan metode pencadangan mencakup *Full Backup* (pencadangan menyeluruh terhadap seluruh data), *Differential Backup* (pencadangan data yang mengalami perubahan sejak *full backup* terakhir), *Incremental Backup* (pencadangan data yang berubah sejak pencadangan terakhir dalam bentuk apapun), serta *Snapshot* berbasis mesin virtual untuk pemulihan cepat tingkat sistem operasi.
- **Klasifikasi Fasilitas Pemulihan (*Alternate Recovery Sites*):** DRP mengelompokkan fasilitas komputasi cadangan ke dalam beberapa tingkatan kesiapan:
  1. *Hot Site:* Fasilitas cadangan yang telah dilengkapi perangkat keras, jaringan, dan replikasi data secara *real-time*, sehingga dapat mengambil alih layanan dalam hitungan menit (RTO mendekati nol).
  2. *Warm Site:* Fasilitas yang telah dilengkapi perangkat keras dan jaringan siap pakai, namun memerlukan pemuatan data cadangan terkini sebelum sistem dapat beroperasi penuh (RTO hitungan jam).
  3. *Cold Site:* Ruangan fisik yang hanya menyediakan infrastruktur dasar (daya, pendingin, dan ruang rak) tanpa adanya perangkat komputasi terpasang (RTO hitungan hari atau minggu).
  4. *Cloud Disaster Recovery (DRaaS):* Pemanfaatan infrastruktur komputasi awan elastis sebagai lokasi pemulihan sekunder yang hemat biaya dan memiliki redundansi geografis tinggi.

---

### 2.4.6 Metode Pengujian, Pelatihan, dan Pemeliharaan Dokumen
Dokumen rencana pemulihan yang tidak pernah diuji coba merupakan dokumen pasif yang rentan gagal saat kondisi darurat nyata terjadi. NIST SP 800-34 menetapkan taksonomi pengujian bertingkat untuk memvalidasi efektivitas DRP:
1. *Tabletop Exercise (Diskusi Meja Bundar):* Pengujian berbasis skenario simulasi tanpa melibatkan penghentian sistem produksi, di mana seluruh anggota tim berkumpul untuk membedah langkah SOP, menguji alur komunikasi, dan mengidentifikasi potensi celah dalam dokumen.
2. *Functional / Simulation Testing:* Pengujian komponen teknis secara terisolasi pada lingkungan pengujian non-produksi, seperti uji coba failover jaringan cadangan atau simulasi restorasi basis data dari media cadangan.
3. *Full-Scale Interruption Testing:* Pengujian menyeluruh dengan mematikan sistem produksi utama secara terkendali untuk menguji kemampuan fasilitas pemulihan mengambil alih beban kerja nyata.
4. *Siklus Pemeliharaan Dokumen:* Mengacu pada klausul audit SNI 8799-3:2019, dokumen DRP wajib ditinjau ulang minimal satu tahun sekali, atau diperbarui segera apabila terjadi modifikasi signifikan pada arsitektur sistem informasi, topologi jaringan, pengadaan perangkat komputasi baru, maupun restrukturisasi personel organisasi.

---

### 2.4.7 Hubungan Komponen DRP dalam Sistematika Laporan
Seluruh kerangka teoritis dan komponen struktural DRP yang dijabarkan pada Sub-bab 2.3 dan 2.4 ini berfungsi sebagai landasan metodologis acuan dalam tahapan analisis, perancangan, dan evaluasi pada bab-bab teknis selanjutnya:
- **Analisis Manajemen Risiko:** Memanfaatkan teori identifikasi ancaman dan kerentanan aset sebagai dasar penentuan skenario darurat.
- **Analisis Dampak Bisnis (BIA):** Menerapkan metrik kuantitatif RTO, RPO, dan MTD untuk mengklasifikasikan prioritas layanan kritikal organisasi.
- **Perancangan Desain Teknis:** Menerjemahkan kebutuhan pemulihan fasilitas ke dalam spesifikasi sistem mekanikal, elektrikal, dan redundansi jaringan.
- **Penyusunan Struktur Tim dan SOP Operasional:** Menyusun rincian penugasan tim tanggap darurat, hierarki *call tree*, serta instruksi teknis prosedur tiga fase pemulihan.
- **Pengujian dan Validasi Rencana:** Mengimplementasikan simulasi *Tabletop Exercise* dan mendokumentasikan Berita Acara Pengujian sebagai bukti validasi kelayakan dokumen pemulihan bencana.
