# Log presentasi Canva BCP UPA TIK ITK

Desain: [Copy of BCP](https://canva.link/d0ghaqwn2klir1p) (`DAHdEGx6ZNs`). Desain sebelumnya (`DAHYbAUv8kc`) tidak digunakan kembali. Perubahan sebelumnya diurungkan dan teks asli di halaman terdampak diperiksa kembali, antara lain “About UPA TIK ITK”, “Trafik yang tinggi”, dan “Thank you”.

## Outline dan materi per slide

Slide 2 memuat empat bagian: konteks dan sasaran, tata kelola dan prioritas pemulihan, strategi dan respons, serta latihan dan evaluasi.

| # | Slide | Teks dan materi visual | Sumber laporan |
|---:|---|---|---|
| 1 | Perencanaan Keberlangsungan Bisnis | Integrasi *IT Disaster Recovery Plan* untuk Pusat Data UPA TIK Institut Teknologi Kalimantan, berbasis ISO 22301:2019. Kelompok 4. | Sampul |
| 2 | *Outline* | Pendahuluan, profil, sasaran, dan anggaran; tata kelola, risiko, dan target pemulihan; strategi, pencadangan, dan respons krisis; pelatihan, pengujian, audit, dan kesimpulan. | Susunan Bab I–V |
| 3 | Pendahuluan | Akses akademik bergantung pada konektivitas, layanan pusat data, dan perlindungan transaksi. BCP menetapkan prioritas dan cara menjaga fungsi minimum ketika layanan terganggu. | §1.1–1.2 |
| 4 | Profil UPA TIK ITK | Sebanyak 13 personel mengelola layanan TIK. Ruang A101B menampung 13 server fisik; jalur Telkom Kilo 13 dan Kilo 15 masih berasal dari operator yang sama. | §1.1, §4.3.1 |
| 5 | Tujuan dan Sasaran | Rencana mencakup sembilan fungsi vital. Target waktu dan kehilangan data ditetapkan per layanan dan harus dibuktikan lewat pengujian. | §1.2–1.3, Tabel 3.2A |
| 6 | Anggaran Rancangan | Belanja modal memperkuat fasilitas fisik. Anggaran operasional mencakup biaya awal dan pos berulang. Tabel: CapEx Rp91 juta, OpEx Rp101 juta, terdiri dari Rp22 juta biaya awal dan Rp79 juta pos berulang. | §1.4, Tabel 1.1A–1.1B |
| 7 | Tata Kelola dan Komando | CMT/Rektorat memegang otoritas strategis. Kepala UPA TIK memimpin respons insiden, dibantu Koordinator BCP dan tim teknis. Diagram: `komando.png`. | Bab II, Tabel 2.1 dan 2.3 |
| 8 | Lima Risiko Prioritas | Skor adalah perkalian kemungkinan dan dampak. Tabel: R-01 (5 × 4, 20) dan R-02 (4 × 5, 20); R-03, R-04, dan R-05 (4 × 4, 16). Kelima risiko berstatus Kritis. R-06 juga mendapat skor 16; lima baris ditampilkan dengan urutan ID untuk skor seri. | §3.1.1, Tabel 3.1 |
| 9 | BIA dan Fungsi Vital | BIA membandingkan dampak operasional, reputasi, dan kepatuhan pada sembilan fungsi vital. Angkanya adalah estimasi skenario yang perlu divalidasi, bukan kerugian aktual. | §3.2–3.3, Tabel 3.2A dan 3.3 |
| 10 | RTO dan RPO dalam Jam | RTO membatasi waktu pemulihan. RPO membatasi kehilangan data yang dapat ditoleransi. Tabel per tingkat, dalam jam: jaringan inti 1/0; Gerbang ITK 3/≤2; LMS 4/≤4; SIMKUR 6/≤4; surel 6/≤8; layanan bantuan 6/≤12; E-Office dan Sistem Uji Bahasa 12/≤24; Web Prodi 24/≤24. | Tabel 3.2B dan 4.3 |
| 11 | Strategi Proaktif dan Reaktif | Kurangi titik kegagalan tunggal melalui rancangan penguatan daya, jaringan, dan pencadangan. Saat gangguan, jalankan SOP manual, catat transaksi, lalu rekonsiliasi setelah pemulihan. | §4.1–4.2, Tabel 4.1–4.2 |
| 12 | Situs Pemulihan | A101B merupakan situs utama. PDN dan pemulihan berbasis awan masih kandidat yang harus lulus uji; Starlink dibatasi untuk komunikasi posko. Diagram: `gambar_4_1_topologi_dc_drc.png`. | §4.3.1–4.3.2, Tabel 4.4 |
| 13 | Pencadangan 3-2-1-1-0 | Targetkan tiga salinan pada dua media, satu salinan di luar lokasi, dan satu salinan WORM dengan retensi minimal 30 hari. Nol galat adalah kriteria uji, bukan hasil aktual. Diagram: `gambar_4_2_backup_32110.png`. | §4.3.3 |
| 14 | Pengalihan dan Pemulihan Balik | Pembekuan penulisan hanya 15–30 menit. Setelah DNS kembali, pantau layanan 1×24 jam sebelum penutupan. Tabel: alihkan jaringan; otorisasi dan siapkan lingkungan; pulihkan data dan alihkan layanan; rekonsiliasi dan buka layanan; siapkan situs utama dan bekukan penulisan; alihkan kembali DNS dan pantau; tutup insiden dan evaluasi. | §4.3.4, Tabel 4.5 |
| 15 | Komunikasi Krisis | Menit 0–15: verifikasi. Menit 15–30: klasifikasi dan aktifkan rantai kontak. Notifikasi awal mengikuti batas yang lebih awal: 60 menit sejak deteksi atau 30 menit sejak deklarasi, jika berlaku. | §4.2.3, §5.1 |
| 16 | Pelatihan dan Pengujian | Staf mendapat pengarahan; latihan menguji prosedur dan kesiapan pemulihan. Uji interupsi penuh memerlukan persetujuan dan rencana pemulihan balik. Tabel: telaah dokumen tiap tiga bulan, simulasi diskusi dua kali setahun, uji fungsional setiap tahun, uji interupsi penuh setiap 2–3 tahun. | §5.2–5.3, Tabel 5.2 |
| 17 | Audit dan Pemeliharaan | Siklus PDCA menggunakan hasil latihan dan audit untuk mengoreksi kontrol serta memperbarui dokumen. Kaji ulang manajemen dilakukan terpisah dari audit. | §5.4 |
| 18 | Kesimpulan | Prioritaskan layanan vital, latih respons, dan validasi target pemulihan sebelum mengklaim kesiapan. Terima kasih. | §1.3, Bab IV–V |

## Tata letak dan aset

- Judul memakai Noto Serif Display dari desain awal; narasi memakai Open Sans. Ukuran Canva: 36 pt untuk judul dan 18 pt untuk narasi. Judul dan narasi Indonesia memakai huruf tegak; *Outline*, *IT Disaster Recovery Plan*, *server*, dan *Helpdesk* tampil miring pada teks yang dapat diedit.
- Diagram memakai tiga PNG dari [PPT/](PPT/), dengan berkas sumber Draw.io di folder yang sama. Teks diagram adalah bagian dari PNG, bukan teks yang dapat diedit di Canva.
- Tabel anggaran, risiko, RTO/RPO, pengalihan layanan, dan jadwal pengujian menggunakan objek tabel Canva. Baris, kolom, dan sel tetap dapat diedit.
- Penataan ulang merujuk pada [Modern Annual Report](https://slidesgo.com/theme/modern-annual-report): panel kiri biru tua (`#172C40`), aksen koral (`#FF957D`), biru (`#B8CDDD`), dan biru pucat (`#EDF4F9`). Piktogram teks versi sebelumnya diganti dengan grafis dari Canva Elements, antara lain tim, sekolah, perangkat komputasi, perisai, jam, kalender, dan dompet. Grafis diletakkan pada lencana warna di dalam kartu atau di samping diagram; tidak ada foto atau gambar buatan AI yang ditambahkan.
- Slide 2 memakai empat kartu berisi angka 01–04 berukuran 56 pt, ikon, judul, dan uraian. Kartu metrik menggunakan angka tebal 52–63 pt dengan label yang lebih kecil. Kartu dan tabel yang diperbesar mengisi ruang di bagian bawah slide.
- Lebar lima tabel diperbesar menjadi 1.620 px pada kanvas 1.920 px. Tabel jadwal pengujian juga diperbesar secara vertikal. Kepala tabel menggunakan biru tua dengan teks putih tebal; baris data tetap selang-seling biru pucat dan putih.
- Sorotan angka: 13 personel, 13 server fisik, dan ruang A101B (slide 4), 9 fungsi vital (5), CapEx Rp91 juta dan OpEx Rp101 juta (6), skor risiko 20 dan 16 (8), RTO 1 jam untuk jaringan inti (10), pembekuan penulisan 15–30 menit dan pemantauan 1×24 jam (14), serta notifikasi awal ≤60 menit sejak deteksi atau ≤30 menit sejak deklarasi (15). RTO 1 jam tidak digeneralisasi ke seluruh tingkat 1 karena tabel juga mencantumkan Gerbang ITK dengan RTO 3 jam.

## Pemeriksaan tampilan

Canva menampilkan status tersimpan untuk 18 slide. Seluruh slide diperiksa melalui tangkapan layar; tidak terlihat teks bertumpuk atau terpotong. Pemeriksaan objek tidak menemukan teks asli yang hilang, em dash, atau objek di luar slide. Kelima tabel tetap dapat diedit (slide 6, 8, 10, 14, dan 16); seluruh isi sel cocok dengan versi sebelum penataan ulang. Jarak dalam sel tidak diatur ulang; perataan dan ruang sel yang ada dipertahankan. Gambar latar bergaris di belakang tabel slide 14 tetap dihapus. Tiga diagram Draw.io tetap pada slide 7, 12, dan 13.

Sebagian pencarian tidak menemukan ikon sesuai kata kunci. Pusat Data memakai ikon komputer; kartu CapEx memakai ikon daftar periksa. Beberapa ikon memakai bidang kartu sebagai latar atau masih memiliki sudut siku-siku.

Bukti: `/home/ubuntu/screenshots/p42/slide_01.png` sampai `slide_18.png`. Lembar kontak: `kontak_01_06.jpg`, `kontak_07_12.jpg`, dan `kontak_13_18.jpg` di folder yang sama.

## Penataan lanjutan dengan narasi berbasis laporan

Nomor pada tabel materi di atas merujuk ke urutan 18 slide sebelum pemisah bagian ditambahkan.

| Materi yang diperluas | Sumber dan isi baru |
|---|---|
| Pendahuluan dan profil | §1.1 dan §4.1.1–4.1.2: ketergantungan operator, dampak pada FRS/KRS, serta cadangan di luar lokasi. |
| Tujuan, sasaran, dan anggaran | §1.3–1.4, Tabel 1.1A–1.1B, Tabel 3.2B, dan §4.1.1: target per layanan, verifikasi transaksi, serta komponen CapEx dan OpEx. |
| Tata kelola, risiko, dan BIA | Bab II, Tabel 3.1, dan §3.3: wewenang komando, skor prioritas, serta dampak operasional, reputasi, dan kepatuhan. |
| Strategi dan pemulihan | §4.1–4.3: mitigasi listrik, cadangan luar lokasi, prosedur manual, rekonsiliasi, dan uji pemulihan. |
| Komunikasi, pelatihan, pengujian, dan audit | §5.1–5.4: urutan pelaporan, batas notifikasi, lingkungan uji terisolasi, persetujuan tertulis, dan tindak lanjut korektif. |

Nama di sampul disalin dari bagian “Disusun Oleh” pada sampul laporan (ekspor Google Docs dan TXT laporan di repositori): Ariel Itsbat Nurhaq, Dzakwan Fatih Fadillah, Muhammad Ariel Rayhan, Raditya Yudianto, dan Risky Nur Fatimah Bahar. NIM tidak ditampilkan. Logo ITK tidak ditemukan pada sampul laporan, desain yang sedang diedit, atau aset yang diperiksa di repositori; logo dari luar tidak digunakan.

- Desain 22 slide menempatkan pemisah Konteks (3), Prioritas (8), Respons (13), dan Evaluasi (19) mengikuti *Outline*. Slide materi memakai kotak **Inti** dan footer **Kelompok 4** dengan nomor posisi setelah penambahan pemisah.
- Sampul memakai ilustrasi rak pusat data dari bentuk Canva. Materi memakai tata letak teks/foto, panel bernomor, panel bertingkat, serta kisi PDCA dua kali dua. Bagian bawah BIA, jadwal pengujian, audit, dan kesimpulan memuat penjelasan atau rangkuman tambahan.
- Tabel anggaran, risiko, RTO/RPO, tahapan pemulihan, dan jadwal pengujian kini di slide 7, 10, 12, 17, dan 20; semua sel tetap sama dan dapat diedit. Diagram Draw.io yang sama berada pada slide 9, 15, dan 16.
- Foto ilustrasi stok dari Canva Elements/Photos, bukan dokumentasi ITK: **Close Up Photo of Cables Plugged into the Server** oleh Brett Sayles dan **A Group of People Working Together while Looking at the Papers on the Table** oleh Yan Krukau, keduanya dari Pexels.
- Pemeriksaan akhir: Canva menunjukkan semua perubahan tersimpan. Tinjauan 22 tangkapan layar diikuti pemeriksaan objek: tidak ada objek keluar kanvas, em dash, artefak angka yang terlihat, kotak Inti ganda/hilang, atau nomor footer yang salah. Narasi Indonesia menggunakan huruf tegak, termasuk kalimat pada kartu, subjudul pemisah, dan keterangan. Huruf miring hanya digunakan untuk istilah asing: *IT Disaster Recovery Plan*, *Outline*, *server*, *CapEx*, *OpEx*, dan *Helpdesk*. Pemeriksaan 22 slide tidak menemukan perubahan isi teks atau sel tabel. Tangkapan layar dan empat lembar kontak diperbarui setelah koreksi tipografi.

Bukti penataan lanjutan: `/home/ubuntu/screenshots/p43/slide_01.png` sampai `slide_22.png`. Lembar kontak di folder yang sama: `kontak_01_06.jpg`, `kontak_07_12.jpg`, `kontak_13_18.jpg`, dan `kontak_19_22.jpg`.

### Penyesuaian anggaran dan tampilan

- Slide 7 mempertahankan total rencana belanja modal **Rp91 juta** (§1.4.1, Tabel 1.1A) dan belanja operasional **Rp101 juta** (§1.4.2, Tabel 1.1B). Kartu belanja operasional merinci tiga pos tahunan, bukan total tambahan: **pelatihan Rp22 juta**, **simulasi meja Rp10 juta untuk dua sesi**, dan **audit Rp5 juta** (Tabel 1.1B butir 8–10; Bab V §5.2, Tabel 5.2, serta §5.4). Ekspor terbaru yang tersedia masih memuat Rp25 juta pada narasi/tabel pelatihan lama dan Rp10 juta per semester pada pengantar §5.3; slide mengikuti rincian anggaran dan angka tahunan yang eksplisit. Unduhan ulang Google Docs gagal (`TypeError: Failed to fetch`), sehingga angka dicocokkan dengan ekspor laporan terakhir yang tersedia. Google Docs tidak diubah.
- Judul memakai Montserrat, dipadukan dengan Open Sans. Palet memakai biru-kehijauan gelap, sage, biru pucat, dan latar netral; kepala tabel dan ubin ikon mengikuti palet baru. Nomor dan judul keempat pemisah dipusatkan pada sumbu yang sama. Jarak di atas subjudul sampul ditambah. Logo ITK dapat ditempatkan setelah pengguna mengunggah aset resmi.
- Slide 6 dan 14 menambah enam kalimat tentang analisis dampak, sasaran pemulihan, pengujian, pencadangan, dan rekonsiliasi (§3.2–3.3, §4.1, §4.2.1/§4.2.4, serta §5.3). Ikon dari Canva Elements ditambahkan kembali pada slide 11, 14, 18, dan 21. Kedua keterangan foto dihapus; foto tetap dipertahankan.
- Canva menampilkan `All changes saved`. Seluruh 22 tangkapan layar ditinjau. Lima tabel tetap dapat diedit dengan isi sel yang sama; tiga diagram Draw.io tetap ada. Pemeriksaan tidak menemukan objek keluar kanvas, em dash, atau penyimpangan huruf miring.

Bukti: `/home/ubuntu/screenshots/p44/slide_01.png` sampai `slide_22.png`. Lembar kontak: `kontak_01_06.jpg`, `kontak_07_12.jpg`, `kontak_13_18.jpg`, dan `kontak_19_22.jpg` di folder yang sama.

### Tindak lanjut verifikasi terhadap laporan final

Lima slide pada desain `DAHdEGx6ZNs` diselaraskan dengan laporan yang mendasari audit commit `f76768f`. Rincian per slide ada di [Verifikasi PPT](VERIFIKASI_PPT.md#hasil-setelah-koreksi).

- **15–16:** Dua diagram Draw.io pada slide Situs Pemulihan dan Pencadangan 3-2-1-1-0 dihapus dari kanvas. Penggantinya adalah kartu teks berdasarkan §4.3.2–4.3.3 dengan ikon dari pustaka Canva yang sudah dipakai di desain. Diagram komando slide 9 tidak diubah. Berkas sumber diagram di repo dipertahankan.
- **17:** T+0, RTO tiap tingkat layanan, WRT terpisah, dan tenggat AAR ditambahkan di luar tabel tahap. Target pembekuan dan pemantauan tetap ditampilkan.
- **20–21:** Slide pengujian memuat akses salinan luring, prasyarat uji interupsi, dan tenggat AAR. Slide PDCA mencatat audit bersama SPI minimal sekali setahun (Rp5 juta/tahun) dan status Ver 2.0 yang diajukan untuk pengesahan.

Canva menampilkan `All changes saved`. Seluruh 22 halaman ditangkap; lima slide yang dikoreksi ditinjau secara visual, termasuk kotak Inti dan footer. Kelima tabel terdeteksi sebagai objek tabel Canva, dengan isi sel tetap sama.

Bukti: `/home/ubuntu/screenshots/p51/slide_01.png` sampai `slide_22.png`; lembar kontak lima slide yang berubah: `/home/ubuntu/screenshots/p51/changed.jpg`. Google Docs tidak diubah.

Koreksi lanjutan slide 1: **Dzakwan Fatih Fadhilah → Dzakwan Fatih Fadillah**. Kelima nama di sampul Canva cocok karakter demi karakter dengan bagian “Disusun Oleh” pada sampul laporan. Teks lain tidak diubah. Canva menampilkan `All changes saved` dan tangkapan `/home/ubuntu/screenshots/p51/slide_01.png` diperbarui.

### Pemeriksaan data di luar wawancara

Pemeriksaan langsung pada teks dan sel tabel seluruh 22 slide tidak menemukan jumlah rak, jenis media APAR, angka beban atau durasi UPS, titik kumpul, tombol EPO, maupun nomor telepon pribadi. Bagan komando pada slide 9 juga diperiksa secara visual dan hanya menampilkan jabatan serta tim. Slide 5 menyebut **13 server fisik**, bukan jumlah rak; slide 7 tetap menampilkan anggaran rancangan tanpa spesifikasi media APAR atau pengukuran UPS; slide 18 menyebut rantai kontak terkendali tanpa nomor pribadi.

Tidak ada perubahan sebelum dan sesudah pada Canva karena tidak ada rincian sasaran yang perlu dihapus. Editor menampilkan `All changes saved`. [Lembar kontak pemeriksaan slide 5, 7, 9, dan 18](/home/ubuntu/screenshots/p54/reviewed.jpg) bukan lembar slide yang diubah. Google Docs tidak dibuka atau diubah untuk pemeriksaan ini.
