# Audit PPT, pembagian pemapar, dan narasi Ariel

## Unduh

- [Laporan BCP (PDF)](https://docs.google.com/document/d/1nmiaphLmDy2hzTR9WS-1dEG-2AAq7ck6DZGP12a2MQc/export?format=pdf) · [Laporan BCP (Word)](https://docs.google.com/document/d/1nmiaphLmDy2hzTR9WS-1dEG-2AAq7ck6DZGP12a2MQc/export?format=docx). Gunakan akun yang memiliki akses.
- [Presentasi BCP di Canva](https://canva.link/d0ghaqwn2klir1p). Untuk mengunduh: **Bagikan → Unduh → Microsoft PowerPoint (.pptx)**. Tautan Canva membuka desain, bukan unduhan langsung.

## Audit isi per slide

Acuan: teks, sel tabel, dan label grafik dari **23 halaman berbeda** dalam editor Canva live `DAHdEGx6ZNs`, dengan pemeriksaan visual pada sampul, anggaran, dan penutup. Editor menampilkan `All changes saved`. Ada 23 halaman, bukan 22 seperti pada audit sebelumnya. Acuan laporan adalah TXT, DOCX, dan PDF 153 halaman yang diverifikasi setelah Gambar 1.1 diganti (audit commit `20953f959b0ca905ec822830d2e29c43535eb7bd`). Ekspor ulang TXT gagal (`TypeError: Failed to fetch`) dan Google Docs menampilkan pemberitahuan sesi keluar, sehingga perubahan laporan setelah ekspor tersebut tidak dapat diperiksa. Canva dan Google Docs tidak disunting.

| Halaman Canva | Materi | Status | Perbandingan dengan laporan |
|---:|---|---|---|
| 1 | Sampul | Tidak cocok | **Dzakwan Fatih Fadhilah** di Canva berbeda dari **Dzakwan Fatih Fadillah** di sampul laporan. Empat nama lain dan kelima NIM cocok. Kelompok 4 Kelas B, UPA TIK ITK, lingkup IT DRP, dan ISO 22301:2019 cocok. Judul Canva hanya menonjolkan integrasi IT DRP; judul lengkap laporan juga menyebut Perencanaan Keberlangsungan Bisnis. Foto rak bukan bukti fasilitas ITK. |
| 2 | *Outline* | Sesuai | Empat bagian merangkum Bab I–V: Konteks, Prioritas, Respons, dan Evaluasi. |
| 3 | 01 Konteks | Sesuai | Pendahuluan, profil, sasaran, dan anggaran sesuai Bab I. |
| 4 | Pendahuluan | Sesuai | Konektivitas, risiko satu operator meskipun rute berbeda, dampak FRS/KRS, fungsi minimum, dan kebutuhan salinan luar lokasi sesuai §1.1–1.2 dan §4.3.3. |
| 5 | Profil UPA TIK ITK | Sesuai | **13 personel**, termasuk Kepala UPA TIK, dan **13 server fisik** di A101B adalah dua angka berbeda. Kilo 13 dan Kilo 15 merupakan dua jalur fisik Telkom, bukan dua operator (§1.1.2, §2.1.1 dan §4.3.1). |
| 6 | Tujuan dan Sasaran | Sesuai | Sembilan fungsi vital, prioritas berdasarkan dampak operasional, reputasi, dan kepatuhan, serta validasi teknis yang terpisah dari verifikasi transaksi (§1.2–1.3, Tabel 3.2A–3.2B dan §4.2.4). Ukur waktu dan titik pemulihan saat pengujian. |
| 7 | Anggaran Rancangan, grafik | Sesuai | CapEx **Rp91 juta** dan OpEx **Rp101 juta** = **Rp22 juta awal + Rp79 juta berulang per tahun**. Irisan grafik **47,4% / 11,5% / 41,1%** benar jika pembaginya Rp192 juta, yakni jumlah tiga komponen yang ditampilkan, bukan biaya tahunan. Pos tahunan dalam OpEx: pelatihan Rp22 juta, simulasi meja Rp10 juta total untuk dua sesi, audit Rp5 juta (§1.4/Tabel 1.1A–1.1B, §4.1.5, §5.2–5.4). |
| 8 | Anggaran Rancangan, tabel | Duplikasi | Kelima belas sel, termasuk kepala tabel, konsisten dengan Tabel 1.1A–1.1B. Pos tahunan benar. Ini mengulang slide 7 tanpa angka baru. Jika keduanya tetap dipakai, jadikan slide ini perincian singkat, bukan bacaan kedua untuk angka yang sama. |
| 9 | 02 Prioritas | Sesuai | Tata kelola, risiko, dan target pemulihan sesuai Bab II–III. |
| 10 | Tata Kelola dan Komando | Perlu diperjelas | Hierarki dan label bagan sesuai §2.1.1/Tabel 2.3. Bagan ini merangkum peran BCP, bukan Gambar 2.1 yang merupakan bagan kedinasan. Kartu menggabungkan “Koordinator BCP dan tim teknis” di bawah “Menjalankan pemulihan jaringan, sistem, dan layanan”. Lebih tepat membedakan koordinasi, pemantauan target dan pencatatan oleh Koordinator BCP dari pelaksanaan pemulihan oleh tim teknis. Sebut susunan ini sebagai rancangan. |
| 11 | Lima Risiko Prioritas | Sesuai | R-01 listrik 5 × 4 = 20, R-02 kehilangan data 4 × 5 = 20, R-03 pendinginan, R-04 respons terlambat, dan R-05 beban puncak masing-masing 4 × 4 = 16; semua Kritis. R-06 juga 16, dan slide menjelaskan pemilihan dengan urutan ID untuk nilai seri (§3.1.1/Tabel 3.1). |
| 12 | BIA dan Fungsi Vital | Sesuai | Sembilan fungsi, dampak FRS/KRS, reputasi, pelindungan data, dan estimasi skenario yang bukan kerugian aktual sesuai §3.2–3.3 dan Tabel 3.2A/3.3. |
| 13 | RTO dan RPO dalam Jam | Sesuai | Seluruh baris cocok dengan Tabel 3.2B/4.3. Dalam jam: tingkat 1 jaringan inti 1/0 dan Gerbang ITK 3/≤2; tingkat 2 LMS 4/≤4, SIMKUR 6/≤4, surel 6/≤8; tingkat 3 Helpdesk 6/≤12, E-Office 12/≤24, Sistem Uji Bahasa 12/≤24; tingkat 4 web prodi 24/≤24. RPO 0 adalah target, bukan bukti tidak ada data hilang. |
| 14 | 03 Respons | Sesuai | Strategi, pencadangan, dan respons krisis sesuai Bab IV dan §5.1. |
| 15 | Strategi Proaktif dan Reaktif | Sesuai | Penguatan daya dan jaringan, salinan luar Gedung A, uji cadangan, prosedur manual, log transaksi, serta pemeriksaan duplikasi dan kelengkapan sesuai §4.1–4.2. Tidak ada kode PB yang keliru: jika ditanya, surel kedinasan ada di **PB-04** pada Tabel 4.2. |
| 16 | Situs Pemulihan | Sesuai | A101B utama, NAS/perangkat siaga untuk gangguan parsial tanpa pemisahan geografis; PDN/awan kandidat untuk gangguan total Gedung A, bersyarat kontrak, SLA, konektivitas, dan uji. Starlink untuk komunikasi posko, bukan konektivitas akademik (§4.3.1–4.3.2/Tabel 4.4 dan §4.3.4). Tidak ada diagram lama Gambar 4.1. |
| 17 | Pencadangan 3-2-1-1-0 | Sesuai | NAS lokal pukul 02.00 WITA adalah kondisi berjalan. Tiga salinan, dua media, satu cadangan luar lokasi terenkripsi, satu salinan WORM terisolasi minimal 30 hari dan nol galat saat uji adalah rancangan/kriteria, bukan hasil (§4.3.3). Tidak ada diagram lama Gambar 4.2. |
| 18 | Pengalihan dan Pemulihan Balik | Sesuai | Tabel 4.5: tujuh tahap, T+0 awal gangguan, tahap 1 dalam 0–30 dan tahap 2 dalam 30–60 menit; RTO tahap 3–4 cocok dengan seluruh target per fungsi di slide 13. Tahap 4 WRT 1–4 jam setelah kesiapan teknis. Pembekuan penulisan 15–30 menit pada jendela yang disetujui, pantau 1×24 jam setelah DNS kembali, AAR maksimal 7 hari kerja setelah kegiatan. |
| 19 | Komunikasi Krisis | Sesuai | Verifikasi dan laporan pada menit 0–15 sejak deteksi, klasifikasi dan aktivasi rantai kontak pada menit 15–30. Notifikasi awal mengikuti batas lebih dahulu: ≤60 menit sejak deteksi atau ≤30 menit sejak deklarasi darurat jika berlaku (§4.2.3, §5.1). |
| 20 | 04 Evaluasi | Sesuai | Pelatihan, pengujian, audit, dan kesimpulan sesuai Bab V serta penutup presentasi. |
| 21 | Pelatihan dan Pengujian | Sesuai | Semua staf mendapat pengarahan; sertifikasi untuk perwakilan. Telaah dokumen dan kontak serta cek salinan BCP luring tiap tiga bulan, simulasi dua kali setahun, uji fungsional terisolasi tiap tahun, interupsi terkendali tiap 2–3 tahun. Syarat uji nonproduksi, pemeriksaan Sarpras, waktu di luar puncak, persetujuan tertulis, pemulihan balik, dan AAR maksimal 7 hari kerja setelah setiap uji sesuai §5.2–5.3/Tabel 5.2. |
| 22 | Audit dan Pemeliharaan | Belum lengkap | PDCA, audit bersama SPI minimal setahun sekali sebesar Rp5 juta/tahun, kaji ulang manajemen yang terpisah, dan pencatatan koreksi sesuai §5.4. Desain saat ini tidak lagi menampilkan status Ver 2.0 yang dalam Tabel 5.3 **diajukan untuk pengesahan fasilitator**, bukan sudah disahkan. Keterangan perubahan signifikan memicu tinjau dan uji ulang terarah juga tidak tampil. |
| 23 | Kesimpulan | Sesuai | Prioritas menurut dampak, latihan koordinasi dan prosedur, serta pengujian target waktu dan kehilangan data sesuai §1.3 dan Bab III–V. Tidak mengklaim kesiapan sudah terbukti. |

**Ringkasan:** 19 sesuai, 1 tidak cocok, 1 duplikasi, 1 perlu diperjelas, dan 1 belum lengkap. Nomor halaman di atas mengikuti urutan Canva, bukan footer. Sejumlah footer setelah halaman 8 masih tertinggal satu nomor (misalnya halaman 10 bertuliskan 9 dan halaman 22 bertuliskan 21). Foto bersifat ilustratif. Dalam ekspor laporan yang dipakai, **Tabel 3.1 baris R-03 masih mencantumkan angka kepadatan kabel** meski label Gambar 1.1 sudah dikoreksi. Angka tersebut tidak muncul di PPT dan tidak dipakai dalam narasi.

## Usulan pembagian pemapar

Nomor di bawah adalah urutan Canva saat diaudit, termasuk kedua slide anggaran. Tidak ditemukan pembagian penulis per bab di laporan. Pembagian ini diusulkan untuk presentasi, bukan sebagai atribusi penulisan.

| Pemapar | Slide | Bagian |
|---|---|---|
| Ariel Itsbat Nurhaq | **1–4, 23** | Salam, alur, pembuka Konteks, masalah yang melatarbelakangi BCP, dan kesimpulan. |
| Dzakwan Fatih Fadillah | **5–8** | Profil UPA TIK, tujuan dan sasaran, lalu grafik dan tabel anggaran. Bacakan angkanya sekali saja. |
| Muhammad Ariel Rayhan | **9–13** | Prioritas: komando, profil risiko, BIA, dan target pemulihan. |
| Raditya Yudianto | **14–17** | Respons: strategi proaktif dan reaktif, situs pemulihan, dan pencadangan. |
| Risky Nur Fatimah Bahar | **18–22** | Pengalihan dan pemulihan balik, komunikasi krisis, lalu Evaluasi: pelatihan, pengujian, dan audit. Kembalikan ke Ariel untuk kesimpulan. |

## Narasi Ariel Itsbat Nurhaq

Narasi di bawah diselaraskan dengan teks dan visual slide 1–4 dan 23 yang tampil di editor Canva. [Lembar kontak](/home/ubuntu/screenshots/p56/ariel.jpg). Editor menampilkan 23 halaman dan status `Saving error` saat pemeriksaan ini, sehingga bukti menunjukkan tampilan editor, bukan konfirmasi bahwa versi itu sudah tersimpan. Desain tidak disunting.

| Slide | Hasil pencocokan narasi |
|---:|---|
| 1 | Narasi sebelumnya sejalan, tetapi belum menyebut judul *IT Disaster Recovery Plan* secara eksplisit. Pembukaan kini mengikuti sampul dan memperlakukan foto sebagai ilustrasi. Terpisah dari narasi, Canva masih mengeja nama Dzakwan “Fadhilah”; ejaan laporan dan pembagian pemapar adalah “Fadillah”. |
| 2 | Empat bagian sudah benar. Narasi kini menyebut pendahuluan dan profil, menyebut respons krisis secara eksplisit, dan menyertakan kesimpulan pada bagian Evaluasi. |
| 3 | Narasi sebelumnya relevan, tetapi langsung membahas kebutuhan dan biaya. Narasi kini mengikuti fungsi slide pemisah: memperkenalkan pendahuluan, profil, sasaran, dan anggaran secara berurutan. |
| 4 | Fakta sudah sejalan, tetapi narasi lama membuka dengan FRS/KRS sebelum konektivitas dan menambahkan verifikasi transaksi yang tidak dirinci di slide. Kini urutannya mengikuti tiga poin visual: konektivitas, akses akademik, perlindungan data. |
| 23 | Tiga gagasan sudah sejalan. Narasi kini menyebut kesiapan personel dan dua tolok ukur validasi per layanan, tanpa menambahkan langkah verifikasi transaksi yang tidak tampil di penutup. |

### Slide 1: Sampul

Selamat pagi, Bapak, Ibu, dan teman-teman. Saya Ariel Itsbat Nurhaq dari Kelompok 4 Kelas B. Hari ini kami memaparkan integrasi *IT Disaster Recovery Plan*, atau rencana pemulihan bencana TI, untuk pusat data UPA TIK Institut Teknologi Kalimantan. Foto pada sampul hanya ilustrasi pusat data. Dengan mengacu pada ISO 22301:2019, kami menghubungkan pemulihan sistem TI dengan kebutuhan kampus untuk menjaga layanan penting ketika terjadi gangguan. Yang kami sampaikan adalah rancangan dan target yang masih perlu diuji.

### Slide 2: Alur presentasi

Ada empat bagian, sesuai urutan kotak pada slide. Pertama, Konteks: kami mulai dari pendahuluan, profil UPA TIK, sasaran, dan anggaran rancangan. Kedua, Prioritas: kami bahas siapa yang mengambil keputusan, risiko yang perlu didahulukan, dan target pemulihan layanan. Ketiga, Respons: kami jelaskan strategi, pencadangan, dan cara mengoordinasikan respons saat krisis. Terakhir, Evaluasi: kami bahas pelatihan, pengujian, dan audit untuk menilai apakah rencana dapat dijalankan, lalu kami tutup dengan kesimpulan.

### Slide 3: Konteks

Kita masuk ke bagian pertama, yaitu Konteks. Di pendahuluan, saya akan menjelaskan kenapa gangguan pusat data bisa berdampak langsung pada kegiatan akademik. Setelah itu, kita lihat profil UPA TIK: siapa yang mengelola layanan dan bagaimana kondisi pusat data mendukungnya. Dari situ, kita beralih ke sasaran keberlangsungan dan anggaran yang diusulkan. Urutannya penting supaya jelas apa masalahnya, apa yang ingin dicapai, dan apa yang perlu disiapkan sebelum kita membahas respons saat terjadi gangguan.

### Slide 4: Pendahuluan

Akses akademik bergantung pada jaringan, layanan pusat data, dan perlindungan transaksi. Pertama, soal konektivitas: dua jalur fisik kampus memang berbeda, tetapi masih bergantung pada satu operator. Kedua, soal akses akademik: kalau gangguan terjadi saat pengisian FRS atau KRS, registrasi bisa tertunda. Ketiga, soal perlindungan data: salinan di luar lokasi diperlukan agar masih ada data yang bisa dipulihkan jika ruang utama terdampak. Rencana keberlangsungan bisnis ini menetapkan prioritas agar fungsi minimum tetap berjalan saat terjadi gangguan. Selanjutnya, Dzakwan akan menjelaskan profil UPA TIK, sasaran, dan anggaran.

### Slide 23: Kesimpulan

Sebagai penutup, ada tiga hal yang ingin kami tekankan. Pertama, prioritaskan layanan vital berdasarkan dampak gangguan agar jelas layanan mana yang perlu pulih lebih dulu. Kedua, latih respons supaya koordinasi, prosedur, dan kesiapan personel benar-benar bisa diperiksa. Ketiga, validasi target tiap layanan: berapa lama layanan dipulihkan dan apakah kehilangan datanya masih dalam batas toleransi. Adanya dokumen belum berarti tim sudah siap. Kesiapan baru bisa dinilai dari hasil latihan dan pengujian. Terima kasih atas perhatian Bapak, Ibu, dan teman-teman. Kami siap menerima pertanyaan.
