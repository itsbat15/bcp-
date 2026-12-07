# Panduan Wawancara Mitra

## UPA TIK (Unit Pelaksana Teknis Teknologi Informasi dan Komunikasi)

## Institut Teknologi Kalimantan (ITK)

**Tanggal Wawancara:** 25 September 2026
**Lokasi:** UPA TIK ITK / Daring
**Pewawancara:** Kelompok 4 - Mata Kuliah Manajemen Pusat Data (MPD) & Business Continuity Planning (BCP)
**Narasumber:** [Nama Narasumber], [Jabatan]
**Notulen:** [Nama Notulen]

---

## Konteks Wawancara

Wawancara ini dilaksanakan sebagai bagian dari studi lapangan terpadu untuk dua mata kuliah:

1. Manajemen Pusat Data (MPD): Mengkaji desain, pengelolaan, dan kapasitas infrastruktur pusat data berdasarkan standar ANSI/TIA-942, SNI 8799, ISO/IEC 24762, dan ASHRAE Guidelines.
2. Business Continuity Planning (BCP): Menganalisis kesiapan organisasi dalam menghadapi gangguan atau bencana, termasuk identifikasi risiko, target pemulihan (RTO/RPO), dan strategi mitigasi.

UPA TIK ITK dipilih sebagai mitra karena berperan kritis sebagai pengelola infrastruktur jaringan, sistem informasi kampus, serta layanan digital yang menopang seluruh aktivitas akademik dan administratif ITK.

---

## BAGIAN 1 - PROFIL UMUM ORGANISASI

### 1.1 Identitas dan Sejarah Unit

1. Kapan UPA TIK resmi didirikan sebagai unit tersendiri di lingkungan ITK, dan apa yang melatarbelakangi pembentukannya?
2. Apa visi, misi, dan tujuan strategis UPA TIK dalam mendukung Tri Dharma Perguruan Tinggi di ITK?
3. Kepada siapa UPA TIK bertanggung jawab secara struktural? (misalnya: langsung di bawah Wakil Rektor bidang tertentu?)

### 1.2 Ruang Lingkup Layanan

4. Apa saja layanan utama yang saat ini dioperasikan dan dikelola oleh UPA TIK? (contoh: jaringan kampus/LAN/WiFi, SIAKAD, LMS, email institusional, sistem absensi, CCTV, helpdesk, dll.)
5. Layanan mana yang dianggap paling kritis dan vital untuk operasional harian ITK, yang jika mengalami downtime akan berdampak paling besar bagi civitas akademika?
6. Apakah UPA TIK juga mengelola layanan untuk unit lain seperti UPA Perpustakaan atau UPA Bahasa? Bagaimana pola koordinasinya?
7. Berapa jumlah pengguna aktif (mahasiswa, dosen, staf) yang saat ini dilayani secara digital oleh sistem yang dikelola UPA TIK?

### 1.3 Layanan Helpdesk & Tiket

8. Sistem helpdesk ITK di helpdesk.itk.ac.id -- kapan mulai beroperasi, dan berapa rata-rata tiket/laporan gangguan IT yang masuk per bulan?
9. Apa kategori jenis gangguan yang paling sering dilaporkan oleh pengguna melalui sistem helpdesk tersebut?
10. Berapa target waktu respons (response time) dan penyelesaian (resolution time) tiket berdasarkan SLA internal yang berlaku saat ini?

---

## BAGIAN 2 - STRUKTUR ORGANISASI

### 2.1 Hierarki dan Jabatan

11. Bagaimana struktur organisasi UPA TIK saat ini? (Mohon digambarkan: Kepala UPA, Sub-Koordinator, staf teknis, dll.)
12. Berapa total jumlah SDM (staf tetap dan honorer/kontrak) yang saat ini bertugas di UPA TIK?
13. Apakah terdapat pembagian divisi atau tim fungsional tertentu? (misalnya: Tim Jaringan, Tim Sistem Informasi, Tim Keamanan Siber, Tim Helpdesk)

### 2.2 Kompetensi dan Sertifikasi

14. Apakah staf UPA TIK memiliki sertifikasi teknis profesional di bidang jaringan, keamanan siber, atau manajemen data? (contoh: Cisco CCNA, CompTIA Security+, ISO 27001 Lead Auditor, dll.)
15. Apakah ada program pengembangan kompetensi berkelanjutan (training, workshop, atau pendidikan lanjutan) yang difasilitasi untuk staf UPA TIK?

### 2.3 Jam Operasional & Kesiapsiagaan

16. Berapa jam operasional resmi UPA TIK per hari? Apakah tersedia layanan on-call atau piket teknis di luar jam kerja untuk menangani gangguan darurat?
17. Apakah terdapat sistem rotasi tugas atau on-call duty untuk insiden yang terjadi di malam hari, akhir pekan, atau hari libur nasional?

---

## BAGIAN 3 - DAFTAR PROSES BISNIS & LAYANAN IT PALING VITAL

### 3.1 Pemetaan Proses Bisnis Kritis

18. Dari seluruh sistem yang dikelola UPA TIK, sistem atau layanan mana yang memiliki tingkat ketergantungan tertinggi dari sisi akademik? (misalnya: SIAKAD untuk input nilai, LMS untuk perkuliahan daring, sistem presensi, dll.)
19. Apakah terdapat dokumen resmi daftar prioritas layanan IT atau service catalog yang mendefinisikan tingkat kepentingan layanan secara formal?
20. Bagaimana proses bisnis akademik kritis (ujian, pendaftaran ulang, KRS, wisuda) berdampak pada tingkat kebutuhan keandalan (availability) infrastruktur IT UPA TIK?

### 3.2 Ketergantungan Antar Sistem

21. Apakah terdapat ketergantungan kritis antar sistem? (misalnya: apakah LMS bergantung pada server autentikasi SSO, atau apakah SIAKAD bergantung pada database tertentu yang jika mati akan melumpuhkan sistem lain?)
22. Apakah ada sistem yang berjalan di atas infrastruktur pihak ketiga (cloud provider atau mitra eksternal)? Jika ya, sistem apa saja dan siapa penyedia layanannya?

### 3.3 Target Ketersediaan (Availability) Layanan

23. Apakah saat ini terdapat target ketersediaan (uptime) formal yang ditetapkan untuk masing-masing layanan kritis? (misalnya target 99,9% atau "five nines" 99,999%)
24. Mengacu pada standar ANSI/TIA-942 atau SNI 8799, apakah infrastruktur data center ITK saat ini sudah memiliki klasifikasi Tier/Rating tertentu secara formal atau informal?

---

## BAGIAN 4 - DAFTAR RISIKO & RIWAYAT GANGGUAN/INSIDEN IT

### 4.1 Inventarisasi Risiko Aktif

25. Berdasarkan pengalaman operasional UPA TIK, ancaman atau risiko IT apa yang paling sering terjadi atau dianggap paling mengkhawatirkan? (contoh: pemadaman listrik, kerusakan perangkat, koneksi internet terputus, serangan siber, bencana alam, human error)
26. Apakah saat ini sudah terdapat dokumen Risk Register atau Risk Assessment formal yang mendokumentasikan ancaman, kemungkinan (probability), dan dampak (impact) dari setiap risiko?

### 4.2 Riwayat Insiden IT (Incident History)

27. Dalam 2-3 tahun terakhir, apakah pernah terjadi insiden atau gangguan IT yang signifikan? Jika ya, apa yang terjadi, berapa lama downtime terjadi, dan apa dampaknya bagi civitas akademika?
28. Apakah pernah terjadi putusnya akses jaringan kampus dalam durasi yang cukup lama? Apa penyebab utamanya? (misalnya: kabel FO terputus, gangguan ISP, konfigurasi keliru)
29. Apakah UPA TIK pernah mengalami insiden terkait keamanan siber seperti: percobaan phishing, serangan malware/ransomware, kebocoran akun, atau akses tidak sah ke sistem? Bagaimana penanganannya?
30. Apakah pernah terjadi kegagalan perangkat utama (server, switch core, UPS) yang mengakibatkan layanan lumpuh? Perangkat apa yang paling sering mengalami kerusakan?

### 4.3 Pola & Frekuensi Insiden

31. Apakah terdapat periode waktu tertentu (misalnya: masa perkuliahan aktif, periode ujian, jam puncak siang hari) di mana frekuensi gangguan meningkat secara signifikan?
32. Bagaimana sistem pencatatan insiden (incident logging) yang berlaku saat ini? Apakah menggunakan sistem helpdesk yang terintegrasi, spreadsheet, atau metode lainnya?

---

## BAGIAN 5 - TARGET BATAS PEMULIHAN & TOLERANSI KEHILANGAN DATA (RTO & RPO)

### 5.1 Recovery Time Objective (RTO)

33. Jika layanan kritis seperti SIAKAD atau LMS mengalami gangguan mendadak, berapa lama maksimal waktu yang ditoleransi sebelum layanan tersebut harus kembali beroperasi? (Nilai RTO -- misalnya: 2 jam, 4 jam, 1 hari kerja)
34. Apakah nilai toleransi waktu pemulihan tersebut sudah ditetapkan secara formal dalam dokumen kebijakan tertentu, atau masih berdasarkan perkiraan/kebiasaan?
35. Apakah RTO dibedakan berdasarkan prioritas layanan? (misalnya: SIAKAD di masa ujian memiliki RTO lebih ketat dibanding sistem absensi di hari biasa)

### 5.2 Recovery Point Objective (RPO)

36. Seberapa banyak data yang boleh hilang jika terjadi kegagalan sistem mendadak? Apakah data transaksi 1 jam terakhir, 4 jam terakhir, atau data 1 hari terakhir yang masih dapat ditoleransi hilangnya? (Nilai RPO)
37. Apakah frekuensi pencadangan data (backup frequency) saat ini sudah cukup untuk memenuhi nilai RPO yang diharapkan?

### 5.3 Alur Penanganan Gangguan (Incident Response Procedure)

38. Apakah terdapat prosedur tertulis yang mendefinisikan langkah-langkah penanganan insiden dari awal deteksi gangguan hingga pemulihan layanan? Siapa yang bertanggung jawab memimpin setiap tahapan?
39. Bagaimana alur eskalasi insiden? Kapan sebuah gangguan dianggap cukup serius untuk melibatkan pimpinan ITK (Rektor/Wakil Rektor), dan siapa yang berwenang mengumumkan status darurat IT kepada civitas akademika?
40. Apakah terdapat komunikasi proaktif kepada pengguna (mahasiswa dan dosen) saat terjadi gangguan layanan? Media apa yang digunakan? (misalnya: pengumuman di LMS, WhatsApp grup, email, atau informasi di laman helpdesk.itk.ac.id)

---

## BAGIAN 6 - DAFTAR ASET PERANGKAT KERAS & FASILITAS DATA CENTER

### 6.1 Infrastruktur Jaringan

41. Berapa jumlah total titik akses (access point) WiFi yang aktif di seluruh area kampus ITK? Teknologi WiFi generasi berapa yang digunakan saat ini? (misalnya: WiFi 5/802.11ac, atau WiFi 6/802.11ax)
42. Apakah jaringan kampus menggunakan arsitektur three-layer (core, distribution, access)? Perangkat switch core apa yang digunakan, dan apakah sudah dikonfigurasi dengan redundansi (link aggregation/LAG, spanning tree, atau stacking)?
43. Berapa kapasitas bandwidth koneksi internet yang tersedia di ITK, dan dari ISP/operator mana? Apakah terdapat koneksi internet redundan dari lebih dari satu ISP (multi-homing)?
44. Apakah infrastruktur jaringan menggunakan kabel serat optik (fiber optic) sebagai backbone antar gedung? Apakah jalur backbone tersebut memiliki jalur cadangan (redundant path) fisik yang terpisah secara rute?

### 6.2 Server dan Komputasi

45. Berapa jumlah server fisik yang aktif saat ini, dan di mana lokasi utama server tersebut berada? (apakah terpusat atau tersebar di beberapa gedung/lokasi?)
46. Apakah server menggunakan teknologi virtualisasi (hypervisor seperti VMware, Proxmox, atau Microsoft Hyper-V)? Jika ya, berapa jumlah virtual machine (VM) yang aktif?
47. Apakah ada server yang dioperasikan berbasis cloud computing (misalnya: AWS, Google Cloud, Microsoft Azure, atau layanan cloud domestik)? Jika ya, untuk kebutuhan sistem apa saja?

### 6.3 Fasilitas Ruang Data Center / Server Room

48. Di mana lokasi fisik ruang server utama ITK? Apakah sudah memiliki ruang yang dirancang khusus dengan kendali lingkungan (environmental control)?
49. Sistem pendingin apa yang digunakan di ruang server? (misalnya: AC presisi/CRAC unit, AC konvensional) Apakah memiliki unit cadangan (N+1 redundancy)?
50. Apakah ruang server dilengkapi dengan sistem UPS (Uninterruptible Power Supply)? Berapa kapasitas dan lama daya tahan UPS tersebut?
51. Apakah terdapat genset cadangan untuk menjamin pasokan daya saat listrik PLN padam? Berapa kapasitas genset dan stok bahan bakar yang tersedia?
52. Apakah ruang server dilengkapi dengan sistem pemadam kebakaran otomatis? Jenis apa yang digunakan? (misalnya: gas FM200/clean agent, sistem sprinkler, atau lainnya)
53. Apakah terdapat sistem pemantauan lingkungan (environmental monitoring) secara real-time di ruang server? (misalnya: sensor suhu, kelembaban, sensor asap, atau sensor banjir)
54. Apakah ruang server memiliki sistem akses kontrol fisik yang ketat? (misalnya: kartu akses, biometrik, atau kunci PIN) Siapa saja yang berwenang memasuki ruang server?

### 6.4 Penyimpanan Data (Storage)

55. Teknologi penyimpanan (storage) apa yang digunakan? (DAS, NAS, SAN, atau kombinasi) Berapa total kapasitas penyimpanan yang tersedia dan berapa yang sudah terpakai?
56. Apakah terdapat sistem RAID atau mekanisme replikasi data antar media penyimpanan untuk mencegah kehilangan data akibat kerusakan disk?

---

## BAGIAN 7 - KEBIJAKAN PENCADANGAN DATA, REPLIKASI & KETERSEDIAAN PEMULIHAN

### 7.1 Kebijakan Pencadangan Data (Backup Policy)

57. Apakah terdapat kebijakan pencadangan data formal (backup policy) yang didokumentasikan secara resmi? Apa saja poin utama yang diatur di dalamnya?
58. Seberapa sering pencadangan data dilakukan? (misalnya: backup harian, mingguan, bulanan, atau kombinasi -- full backup, incremental backup, differential backup)
59. Di mana lokasi penyimpanan backup data? Apakah backup disimpan di lokasi yang terpisah secara fisik dari server utama (off-site backup)? Apakah menggunakan cloud backup?
60. Apakah backup yang telah dibuat pernah diuji pemulihannya (restore testing) secara berkala untuk memastikan data dapat benar-benar dipulihkan saat dibutuhkan?

### 7.2 Replikasi & Ketersediaan Tinggi (High Availability)

61. Apakah terdapat mekanisme replikasi data secara real-time antara server utama dengan server cadangan (secondary) untuk layanan kritis tertentu?
62. Apakah UPA TIK memiliki atau berencana memiliki Disaster Recovery Site (DRS) -- yaitu lokasi fisik atau cloud alternatif yang siap mengambil alih operasional jika data center utama lumpuh total?
63. Apakah konfigurasi failover otomatis (automatic failover) sudah diterapkan pada layanan kritis? Jika belum, apakah failover dilakukan secara manual?

### 7.3 Klasifikasi Data

64. Apakah UPA TIK sudah melakukan klasifikasi data berdasarkan tingkat kerahasiaan dan kepentingannya? (misalnya: data rahasia -- rekam akademik; data internal -- keuangan; data publik -- informasi umum kampus)
65. Apakah pengelolaan data di ITK sudah mengacu pada UU No. 27 Tahun 2022 tentang Perlindungan Data Pribadi (UU PDP)? Langkah apa yang sudah diambil untuk memastikan kepatuhan?

---

## BAGIAN 8 - JADWAL PENGUJIAN & AUDIT BERKALA

### 8.1 Pengujian Sistem & Infrastruktur

66. Apakah UPA TIK secara rutin melakukan pengujian pemulihan sistem (DR Drill atau Tabletop Exercise) untuk mensimulasikan skenario bencana? Jika ya, seberapa sering dan apa skenario yang pernah diuji?
67. Apakah dilakukan Penetration Testing (Uji Penetrasi) atau Vulnerability Assessment secara berkala terhadap sistem dan jaringan ITK untuk mengidentifikasi celah keamanan?
68. Apakah UPS dan genset cadangan diuji secara berkala (misalnya: load test bulanan atau triwulanan) untuk memastikan kesiapan operasionalnya saat dibutuhkan?
69. Apakah perangkat-perangkat utama seperti server, switch core, firewall, dan router memiliki jadwal pemeliharaan preventif (preventive maintenance) yang terjadwal?

### 8.2 Audit & Kepatuhan

70. Apakah UPA TIK pernah diaudit oleh pihak eksternal terkait keamanan sistem informasi atau pengelolaan data? Standar apa yang menjadi acuan? (misalnya: ISO 27001, COBIT, atau audit internal ITK)
71. Apakah ITK berencana atau sedang dalam proses menuju sertifikasi formal tertentu terkait keamanan informasi atau manajemen layanan TI? (misalnya: ISO 27001 ISMS, atau ISO 20000 IT Service Management)

### 8.3 Perencanaan Keberlanjutan

72. Apakah saat ini UPA TIK sudah memiliki atau sedang menyusun dokumen Business Continuity Plan (BCP) atau Disaster Recovery Plan (DRP) secara formal?
73. Apakah ada rencana pengembangan infrastruktur atau peningkatan kapasitas data center ITK dalam 1-3 tahun ke depan? (misalnya: penambahan server, migrasi ke cloud, peningkatan kapasitas jaringan, atau pembangunan ruang data center yang lebih memadai)
74. Jika Anda boleh menyebut satu tantangan terbesar yang dihadapi UPA TIK saat ini dalam mengelola infrastruktur IT kampus, apa yang akan Anda sebut? Dan apa yang paling dibutuhkan untuk mengatasinya?

---

## Penutup Wawancara

Terima kasih atas waktu, keterbukaan, dan informasi yang telah Bapak/Ibu berikan kepada tim kami. Hasil wawancara ini akan digunakan semata-mata untuk kepentingan akademis dalam penyusunan laporan studi lapangan terpadu mata kuliah Manajemen Pusat Data (MPD) dan Business Continuity Planning (BCP) di Institut Teknologi Kalimantan.

Seluruh data yang Anda berikan akan kami jaga kerahasiaannya dan hanya digunakan untuk keperluan internal akademis sesuai dengan etika penelitian.

CATATAN NOTULEN: Pastikan setiap jawaban dicatat secara verbatim atau direkam dengan izin narasumber. Lampirkan dokumen pendukung yang diberikan (seperti: struktur organisasi, topologi jaringan, atau kebijakan backup) sebagai lampiran laporan.

---

## Referensi Materi Perkuliahan

| No. | Topik                                           | Sumber / Standar                         |
| --- | ----------------------------------------------- | ---------------------------------------- |
| 1   | Konsep Uptime dan SLA Data Center (Five Nines)  | Uptime Institute, Materi MPD Sesi 1      |
| 2   | Klasifikasi Tier/Rating Data Center             | ANSI/TIA-942, SNI 8799                   |
| 3   | Manajemen Risiko IT                             | ISO 31000, ISO 27005                     |
| 4   | Keamanan Sistem Informasi (ISMS)                | ISO 27001                                |
| 5   | Panduan Business Continuity / Disaster Recovery | ISO/IEC 24762                            |
| 6   | Lingkungan & Pendinginan Data Center            | ASHRAE Guidelines                        |
| 7   | Proteksi Kebakaran Data Center                  | NFPA 72, NFPA 75                         |
| 8   | Perlindungan Data Pribadi                       | UU No. 27 Tahun 2022 (UU PDP)            |
| 9   | Manajemen Layanan IT & Helpdesk                 | ITK Helpdesk System (helpdesk.itk.ac.id) |
