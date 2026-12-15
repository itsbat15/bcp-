# Latihan tanya jawab dosen: BCP UPA TIK ITK

Acuan: ekspor laporan BCP terakhir yang terverifikasi setelah penggantian Gambar 1.1 dan transkrip wawancara di repositori. Jawaban membedakan kondisi yang dilaporkan, usulan kelompok, dan hasil yang belum dibuktikan.

## 1. Dari mana angka RTO, RPO, dan skor risiko berasal?

Kami memakai wawancara Kepala UPA TIK dan staf pendukung TI, observasi ruang *server*, serta dampak gangguan pada proses kampus untuk menyusun penilaian. RTO dan RPO ditetapkan sebagai target per layanan berdasarkan analisis dampak bisnis, bukan hasil pengukuran pemulihan. Skor risiko dihitung dari kemungkinan × konsekuensi, dengan masing-masing dinilai pada skala ordinal 1–5. Artinya, skor itu penilaian terstruktur, bukan statistik kejadian.

Sumber: [Laporan BCP][laporan], §3.1–3.1.1, §3.2–3.4, Tabel 3.1 dan 3.2B; [transkrip Pak Riska][riska], 11:04–11:45 dan 18:23–19:17; [notulensi Bu Dwi][dwi].

## 2. Kenapa RPO VBF-05 sampai VBF-08 berbeda dari RTO?

RTO menjawab “berapa lama layanan boleh terganggu sebelum fungsi minimumnya pulih?”, sedangkan RPO menjawab “seberapa jauh data boleh mundur ke titik pemulihan terakhir?”. Di Tabel 3.2B, pasangan RTO/RPO dalam jam adalah surel **6/≤8**, layanan bantuan **6/≤12**, persuratan **12/≤24**, dan sistem uji bahasa **12/≤24**. RPO boleh lebih besar karena kedua target mengukur hal yang berbeda. Semua angka tersebut masih target, bukan hasil uji.

Sumber: [Laporan BCP][laporan], §3.4, Tabel 3.2B dan 4.3.

## 3. Kenapa R-07 berskor 15 tetapi kategorinya Tinggi?

Untuk skenario kebakaran ruang *server*, kemungkinan diberi nilai 3 dan konsekuensi 5, sehingga skornya **3 × 5 = 15**. Pada matriks laporan, **10–15 adalah Tinggi** dan **16–25 adalah Kritis**, jadi skor 15 berada di batas atas kategori Tinggi. Ini penilaian skenario; wawancara mengonfirmasi adanya APAR manual, bukan sistem pemadaman otomatis.

Sumber: [Laporan BCP][laporan], §3.1–3.1.1, Tabel 3.1 baris R-07; [transkrip Pak Riska][riska], sekitar 03:26.

## 4. Dari mana CapEx Rp91 juta dan OpEx Rp101 juta berasal?

Rp91 juta adalah jumlah usulan belanja modal pada Tabel 1.1A untuk penguatan fasilitas pusat data. Rp101 juta adalah total rencana belanja operasional pada Tabel 1.1B: **Rp22 juta biaya awal ditambah Rp79 juta biaya berulang per tahun**, bukan Rp101 juta setiap tahun. Keduanya adalah alokasi yang diusulkan kelompok, bukan pengeluaran aktual atau anggaran yang sudah disetujui.

Sumber: [Laporan BCP][laporan], §1.4.1–1.4.2, Tabel 1.1A–1.1B, dan §4.1.5.

## 5. Apakah peran ICS di Tabel 2.3 sudah ditetapkan UPA TIK?

Belum bisa kami nyatakan demikian. Tabel 2.3 secara eksplisit memetakan jabatan yang ada ke peran *Incident Command System* (ICS) **sebagai rancangan**, misalnya Kepala UPA TIK diusulkan menjadi komandan insiden. Wawancara memberi gambaran tentang pembagian kerja saat gangguan, tetapi tidak membuktikan bahwa struktur usulan tersebut sudah ditetapkan secara resmi.

Sumber: [Laporan BCP][laporan], §2.1.1, Gambar 2.1 dan Tabel 2.3; [transkrip Pak Riska][riska], 18:23–19:59.

## 6. Apakah sudah ada kontrak atau SLA untuk PDN atau pemulihan berbasis awan?

Belum ada bukti kontrak atau SLA yang dapat kami tunjukkan. Dalam wawancara, PDN masih dalam tahap pendekatan, dan laporan menempatkan PDN atau pemulihan berbasis awan sebagai kandidat jika Gedung A mengalami gangguan total. Penggunaannya baru bisa diandalkan setelah kontrak, SLA, konektivitas, dan uji pemulihan terhadap target tiap layanan dikonfirmasi.

Sumber: [Laporan BCP][laporan], §4.3.2 dan Tabel 4.4; [transkrip Pak Riska][riska], 12:55–13:18.

## 7. Kenapa Tabel 2.2 hanya memakai nomor resmi kampus?

Tabel 2.2 mencantumkan jabatan dan nomor **(0542) 8530801** sebagai kanal awal koordinasi resmi kampus, bukan nomor langsung setiap petugas atau mitra. Kami tidak menjadikan nomor pribadi atau jalur yang belum terverifikasi sebagai kontak resmi. Koordinator BCP masih perlu memvalidasi dan menguji rantai eskalasinya saat penelaahan prosedur.

Sumber: [Laporan BCP][laporan], §2.2, catatan di bawah Tabel 2.2, dan §4.2.3.

## 8. Bagaimana 3-2-1-1-0 diterapkan di UPA TIK sekarang?

Berdasarkan wawancara, yang berjalan adalah pencadangan harian ke NAS internal pukul **02.00 WITA**. Skema lengkap **3-2-1-1-0 masih rancangan**: tiga salinan pada dua media, satu di luar lokasi, satu salinan terkunci dengan akses terpisah dan retensi minimal 30 hari, serta nol galat sebagai kriteria lulus uji pemulihan. Jadi, pencadangan lokal bukan bukti seluruh skema sudah diterapkan.

Sumber: [Laporan BCP][laporan], §4.3.3; [transkrip Pak Riska][riska], 20:19–20:45 dan 31:59–33:18.

## 9. Kenapa jendela pemulihan balik pukul 22.00–04.00 WITA?

Laporan menyebut **22.00–04.00 WITA** sebagai jendela pemeliharaan, tetapi tidak menjelaskan alasan pemilihan jam tersebut. Yang ditegaskan adalah pembekuan penulisan **ditargetkan 15–30 menit** pada jendela yang disetujui, bukan selama enam jam penuh. Jadi, saya akan menyebutnya sebagai jendela rancangan yang perlu disetujui, bukan mengklaim jam itu dipilih berdasarkan data trafik.

Sumber: [Laporan BCP][laporan], §4.3.4 dan Tabel 4.5 Langkah 5.

## 10. Apakah BCP ini sudah diuji?

Kami belum memiliki bukti bahwa BCP ini sudah diuji sebagai satu rencana lengkap. Laporan baru memuat rancangan telaah dokumen, simulasi meja, uji fungsional, dan uji interupsi penuh. Lampiran B menyediakan format bukti, bukan hasil uji aktual, dan rancangan mewajibkan laporan evaluasi paling lambat tujuh hari kerja setelah pengujian.

Sumber: [Laporan BCP][laporan], §5.2–5.3, Tabel 5.2 dan Lampiran B; [transkrip Pak Riska][riska], 35:21–36:16, tentang belum adanya pelatihan khusus tanggap darurat.

## 11. Bagaimana PIC membuka salinan luring tanpa jaringan atau SSO?

Laporan mewajibkan tim memeriksa akses salinan BCP luring saat telaah dokumen, tetapi belum menetapkan media, lokasi penyimpanan, atau cara akses PIC tanpa jaringan dan SSO. Usulan kami adalah menetapkan salinan terkendali yang bisa dibuka secara lokal oleh PIC berwenang, lalu membuktikan aksesnya dalam uji tanpa jaringan dan SSO. Sebelum uji itu dilakukan, akses tersebut belum bisa kami nyatakan siap.

Sumber: [Laporan BCP][laporan], §5.3 dan Tabel 5.2, baris telaah dokumen.

## 12. Kapan BCP ditinjau ulang?

Rancangannya menetapkan **telaah dokumen setiap tiga bulan** dan **peninjauan terjadwal setiap tahun**; audit bersama Satuan Pengawasan Internal minimal setahun sekali dan terpisah dari kaji ulang manajemen. BCP juga segera ditinjau ketika ada perubahan signifikan pada infrastruktur, layanan atau tim, setelah insiden nyata atau kegagalan target saat simulasi, atau saat ada regulasi baru. Perubahan signifikan juga memicu uji ulang terarah.

Sumber: [Laporan BCP][laporan], §5.3–5.4 dan Tabel 5.2–5.3.

[laporan]: https://docs.google.com/document/d/1nmiaphLmDy2hzTR9WS-1dEG-2AAq7ck6DZGP12a2MQc/edit
[riska]: ../WAWANCARA/txt/WAWANCARA%20PAK%20RISKA.txt
[dwi]: ../../MPD/LAPORAN/WAWANCARA%20UPA%20ITK/Notulensi%20Wawancara%20Bu%20Dwi%20Rahayu.txt
