# Verifikasi akhir laporan BCP

**Struktur utama sudah terbentuk, tetapi laporan belum sepenuhnya rapi dan revisinya belum 100% selesai.** Bagian depan, Bab I–V, Daftar Pustaka, dan Lampiran A–C tersedia. Kekurangan utama adalah konsistensi target pemulihan dan anggaran dalam Bab IV, beberapa masalah tata letak PDF, dan data pengesahan serta bukti operasional yang belum tersedia.

Audit hanya membaca [Google Docs LAPORAN BCP](https://docs.google.com/document/d/1nmiaphLmDy2hzTR9WS-1dEG-2AAq7ck6DZGP12a2MQc/edit). DOCX, PDF, dan TXT diekspor ulang dari dokumen live berstatus `Saved to Drive`; tidak ada perubahan pada Docs, PDF sumber repo, atau Canva. Perbandingan menggunakan [rencana MD](RENCANA_REVISI_LAPORAN_BCP.md), lampiran pengguna `pasted-1796659161883.txt`, keputusan terbaru, dan [log eksekusi](LOG_EKSEKUSI_30_POIN.md) sebagai riwayat, bukan pengganti bukti dari ekspor baru. Nomor halaman di bawah merujuk ke **halaman fisik PDF**, bukan angka Daftar Isi.

**Status:** Done = permintaan pada bagian itu terpenuhi; Partial = sebagian diterapkan atau masih tidak konsisten; Not done = hasil yang diminta tidak ada; Superseded = tindakan tersebut dibatalkan oleh keputusan terbaru; Needs user data = struktur ada, tetapi penyelesaian membutuhkan data/pengesahan asli dari kelompok atau mitra. Status menilai naskah, bukan kesiapan operasional BCP. Satu status diberikan per butir; keputusan yang hanya membatalkan bagian dari suatu butir dicatat pada bukti.

| Sumber | Done | Partial | Not done | Superseded | Needs user data | Total |
|---|---:|---:|---:|---:|---:|---:|
| Lampiran TXT | 15 | 11 | 0 | 0 | 4 | 30 |
| Rencana MD | 15 | 24 | 0 | 2 | 7 | 48 |

Kedua daftar menilai banyak revisi yang sama; jangan menjumlahkannya sebagai daftar pekerjaan unik. Pencabutan empat caption disepakati setelah revisi awal. Di TXT penghapusan itu hanya mengganti sebagian dari poin 21, 22, 24, dan 27; pada MD, RV-034 dan RV-043 sepenuhnya batal, sedangkan RV-032 dan RV-036 masih punya unsur narasi/prosedur yang dinilai. Persetujuan mempertahankan RPO ETS berlaku pada matriks per layanan, bukan pada angka 12 jam yang masih tertulis untuk SIMKUR dalam §4.1.3.

## Pemeriksaan kerapian

| Aspek | Hasil pada ekspor baru |
|---|---|
| Cakupan, halaman kosong dan font | 153 halaman A4 (86 potret, 67 lanskap). Lembar kontak mencakup semua halaman. Tidak ditemukan halaman benar-benar kosong atau teks hasil ekstraksi di luar batas halaman. Teks PDF hanya memakai empat varian Times New Roman; teks yang menyatu dengan gambar tidak termasuk pemeriksaan font. |
| Sampul, pengesahan, dan halaman renggang | Hal. 1 berakhir setelah empat baris anggota; anggota kelima dan blok identitas sampul ikut ke hal. 2 sebelum Lembar Pengesahan. Kata Pengantar benar-benar terpisah di hal. 3. Hal. 7 hanya berisi dua entri terakhir Daftar Tabel; hal. 24, 73, 100, dan 126 antara lain memuat sedikit prosa sebelum berganti format/bagian. |
| Tabel dan judul yang terpisah | Caption Tabel 1.1A di hal. 25, kepala/baris pertama di hal. 26; caption Tabel 4.3 di hal. 127, kepala/baris pertama di hal. 128. Heading §1.4.2 menjadi baris terakhir hal. 31 dan paragrafnya mulai hal. 32. Kepala tabel multihalaman terulang pada rentang yang diperiksa (termasuk Tabel 3.2 hal. 74–76 dan Tabel 4.2 hal. 114–118); warna kepala Tabel 2.3, 3.2A, dan C.1 tetap `#D9E2F3`. Tidak terlihat kolom terpotong pada pemindaian visual; sejumlah tabel menyisakan banyak ruang karena hanya satu atau dua baris per halaman (misalnya Tabel 3.1 hal. 62–72). |
| Hierarki dan format prosa | Tidak ada heading kosong, em dash, atau kurung siku; 105 paragraf prosa yang memenuhi kriteria audit lama tidak memiliki tab literal atau penyimpangan inden/perataan/spasi pada kriteria tersebut. Hanya 6 dari 23 caption terdaftar memakai Heading 5; contoh caption biasa yang tidak memakai gaya itu: Tabel 1.1A, Tabel 4.3, dan Gambar 1.1. Gaya caption juga tampak berbeda, misalnya Gambar 1.1 hitam tebal/kiri dan Gambar 2.1 biru/tengah di badan (bukan tautan manual di Daftar Gambar). |
| Daftar Tabel dan Daftar Gambar | 20 judul tabel dan 3 judul gambar cocok dengan badan dan urutan kemunculannya. Seluruh label tabel/gambar bernomor yang ditemukan memiliki caption; tidak ada rujukan `Tabel 3.4` atau `Gambar 4.1/4.2/5.1/5.2`. Gambar 1.1, 2.1, dan 3.1 tetap memiliki visual pada hal. 17, 47, 92. Tidak ada celah penomoran yang tidak dijelaskan pada gambar; empat penghapusan disengaja. Skema tabel di Bab III masih tidak rapi: 3.2, 3.2A, 3.3, lalu 3.2B. |
| Daftar Isi | 60 dari 60 label entri cocok dengan heading/caption yang bergaya heading, tetapi 8 dari 10 nomor otomatis pada sampel berbeda dari PDF. Sampel: Pengesahan 2→2, Kata Pengantar 3→3, §1.4.1 26→25, §1.4.2 33→31, §2.1.1 48→46, Tabel 2.3 62→57, §3.3 84→78, §4.1.3 119→109, §5.1 155→141, dan Tabel C.1 170→153. PDF memiliki 37 anotasi tautan internal di halaman Daftar Isi, bukan satu tujuan PDF untuk setiap baris. Sesuai pilihan pengguna, nomor tetap otomatis: tidak boleh diganti angka manual. Daftar Tabel dan Daftar Gambar tanpa penanda manual. |
| Revisi yang harus dituntaskan terlebih dahulu | Selaraskan RPO SIMKUR **≤4 jam** di §4.1.3 (sekarang 12 jam, hal. 109, berbeda dari Tabel 3.2B/4.3); bedakan total OpEx **Rp101 juta** dari **Rp79 juta** pos berulang di §4.1.5 (sekarang Rp101 juta/tahun, hal. 111); benahi PB-04/PB-05 dan pastikan tindakan terkait Cloud DR tunduk pada kesiapan yang ditetapkan §4.3.2. |

Bukti visual lokal: `/home/ubuntu/screenshots/p48-audit/` (delapan lembar kontak `pages_001.jpg` sampai `pages_141.jpg`; pembesaran contoh `page_002.png`, `page_007.png`, `page_017.png`, `page_025.png`, `page_031.png`, `page_047.png`, dan `page_127.png`). Hasil tidak menyatakan semua pemenggalan kata atau kesesuaian istilah dalam gambar telah diperiksa satu per satu.

## Matriks lampiran TXT (30 poin)

| Poin | Status | Lokasi dan bukti |
|---:|---|---|
| 1 | Partial | Hal. 1–2. Empat identitas yang diminta ada, tetapi tidak muat pada halaman sampul; blok identitas dan anggota kelima berada di halaman Pengesahan. |
| 2 | Done | Hal. 3. Kata Pengantar pada halaman tersendiri, merangkum seluruh cakupan dan berterima kasih kepada UPA TIK serta fasilitator. |
| 3 | Needs user data | Hal. 2. Struktur pengesahan tanpa data palsu; perlu nama fasilitator, tanggal, dan tanda tangan asli. |
| 4 | Done | §1.1.3, hal. 15–16. Empat contoh, sembilan VBF, populasi bukan akses serentak, serta dependensi CMT/Sarpras/penyedia dijelaskan. |
| 5 | Partial | §1.1.4, hal. 17. Narasi enam cabang tanpa nomor sudah ada; gambar masih memberi cabang nomor 1–6 dan labelnya kecil. |
| 6 | Done | Setelah Fishbone, hal. 20. Baseline mencatat 13 personel, jam reguler, dua jalur satu operator, sarana daya/APAR, 13 server, ukuran dan beban desain. Durasi UPS serta inventaris yang belum terukur tidak ditulis sebagai fakta terverifikasi. |
| 7 | Done | §1.3, hal. 22–23. Sasaran rancangan 98,5%–99,0%, batas per VBF sejak T+0, bukan jaminan dari snapshot, serta batas notifikasi 60/30 menit. Lihat poin 17 untuk ketidakkonsistenan di Bab IV. |
| 8 | Done | §1.4.1 dan Tabel 1.1B beserta catatannya, hal. 25, 32–43. 13 server, Rated 2 sebagai sasaran; Rp91 juta CapEx, Rp101 juta total OpEx = Rp22 juta awal + Rp79 juta berulang, dan pembatasan biaya penyimpanan. |
| 9 | Done | §1.5, hal. 45–46. Linimasa mitra enam bulan dipisah dari penyerahan akademik minggu 14–16. |
| 10 | Done | §2.1.1, hal. 46. Empat bidang dan 13 personel, otoritas CMT/Rektorat dan IC dipisahkan. Ketidaksesuaian bagan dicatat pada poin 11. |
| 11 | Partial | Gambar 2.1, hal. 47. Caption sudah benar, tetapi visual masih bagan kedinasan (nama dan jabatan), bukan rantai komando ICS seperti judulnya. |
| 12 | Done | §2.2 hal. 49; Tabel 4.2 hal. 117. Sekitar 30 tiket per bulan sebagai estimasi wawancara. |
| 13 | Needs user data | Tabel 2.2, hal. 54–57. Judul kanal, label PLN/Damkar, empat sel belum terverifikasi, serta akses terbatas dan uji kontak sudah tertulis; kontak resmi utama/cadangan dan daftar sah belum tersedia. |
| 14 | Needs user data | Tabel 2.3, hal. 57–59. Ada 13 peran internal dan 2 eksternal, dengan larangan menghitung pelapis sebelum disahkan. Perlu penetapan/pelapis yang sah. |
| 15 | Done | §3.1, §3.1.1, Tabel 3.1, hal. 60–72. Klausul 8.2.3, taksonomi, skala L/C, dasar R-01–R-12 dan kontrol sebagai mitigasi. |
| 16 | Partial | §3.2–3.4, hal. 73–97. Tabel 3.2A/3.2B, estimasi dampak, caption RPO dan penghapusan Tabel 3.4 tercapai; Tabel 3.2 lama masih berdiri dengan judul yang sama dengan 3.2A. |
| 17 | Partial | §4.1.1–4.1.5, hal. 98–112. Prioritas, status usulan dan jadwal enam bulan ada; §4.1.3 masih menulis SIMKUR 12 jam dan target masa puncak 2 jam tanpa syarat persetujuan, §4.1.5 masih menulis total OpEx Rp101 juta/tahun. |
| 18 | Partial | Tabel 4.2 dan §4.2.2, hal. 117–119. Cakupan/WRT dan batas WhatsApp ditambah, tetapi langkah serta sumber daya surel kedinasan masih di PB-05; persilangan PB/VBF tampil setelah judul §4.2.2, bukan penutup §4.2.1. |
| 19 | Partial | §4.2.2–4.2.4, hal. 119–125. Opsi WAR/daftar siaga, judul, notifikasi dan syarat rekonsiliasi masuk. Rincian pembaruan §4.2.3 hal. 123 masih hanya menyebut Tier 2/3, bertentangan dengan aturan umum dua jam untuk semua tier lain. |
| 20 | Done | §4.3–§4.3.1 dan Tabel 4.3, hal. 125–131. 13 server fisik, pemulihan terurut per layanan, Web Prodi Tier 4, dan pengalihan LMS dipertimbangkan sebelum RTO jika pemulihan lokal meleset serta situs lulus uji. Caption terpisah dicatat pada pemeriksaan kerapian. |
| 21 | Done | §4.3.2 dan Tabel 4.4, hal. 132–134. Pemisahan geografis, kandidat bersyarat, 20 TB dan Rp36 juta/tahun hanya penyimpanan. Narasi tetap; caption Gambar 4.1 tidak lagi diwajibkan. Prosedur yang belum konsisten di Tabel 4.5 dicatat pada RV-032/035. |
| 22 | Done | §4.3.3, hal. 134–136. NAS lokal 02.00 vs rancangan 3-2-1-1-0, retensi minimal 30 hari, checksum, uji mingguan/bulanan/triwulanan. Caption Gambar 4.2 tidak lagi diwajibkan. |
| 23 | Done | §4.3.4 dan Tabel 4.5, hal. 136–140. T+0, otoritas IC/CMT, target pembekuan 15–30 menit, tujuh tahap termasuk DNS kembali, pemantauan 1×24 jam dan penutupan. Perincian redline MD dinilai tersendiri di RV-035. |
| 24 | Partial | §5.1, hal. 141–142. Evakuasi, 0–15/15–30 menit, batas notifikasi, dan PDP 3×24 jam khusus kegagalan PDP semuanya tertulis. Tiga jenis pesan dijelaskan, tetapi belum berbentuk tiga naskah siap diisi. Caption Gambar 5.1 tidak lagi diwajibkan. |
| 25 | Done | §5.2/Tabel 5.1, hal. 142–144. Pelatihan Rp22 juta/tahun, pengarahan semua staf, sertifikasi perwakilan, dan Klausul 7.3 setelah tabel. |
| 26 | Done | §5.3/Tabel 5.2, hal. 144–146. Dua sesi Rp10 juta/tahun, skenario per semester, uji terisolasi, persetujuan/rollback, AAR tujuh hari kerja dan akses salinan luring. |
| 27 | Partial | §5.4/Tabel 5.3, hal. 147–149. Rp5 juta/tahun, independensi, kaji ulang terpisah, ketidaksesuaian, pemicu uji dan tiga status versi sudah ada. Ruang lingkup audit hal. 147 masih menyebut 3-2-1, bukan rancangan 3-2-1-1-0. Caption Gambar 5.2 tidak lagi diwajibkan. |
| 28 | Partial | Daftar Pustaka, hal. 150–152. Gregory/Rothstein, kedua SNI, ANSI/TIA, notulensi/transkrip, serta urutan alfabetis ada. APA 7 belum konsisten: beberapa entri masih menyertakan kota penerbit dan DOI artikel masih memakai `DOI:` alih-alih URL. |
| 29 | Needs user data | Lampiran A–C, hal. 153. Judul dan narasi dasar ada; tabel logbook tanpa isian palsu. Form kalkulasi rinci dan persilangan MPD belum tersedia (RV-046/047); volume, tarif, hasil uji, bukti, dan catatan asistensi aktual perlu diberikan. |
| 30 | Partial | Hal. 4–8 dan 153. Semua entri sinkron dengan struktur yang ada, tanpa heading kosong, placeholder, atau label putus. Nomor otomatis tidak sama dengan PDF dan Tabel 3.2 lama tetap terdaftar. |

## Matriks rencana MD (RV-001–RV-048)

| Butir | Status | Lokasi dan bukti |
|---|---|---|
| RV-001 | Partial | Sampul, hal. 1–2. Identitas ada tetapi berpindah ke halaman Pengesahan. |
| RV-002 | Needs user data | Pengesahan, hal. 2. Struktur ada; nama fasilitator, tanggal, dan tanda tangan perlu diisi dengan data asli. |
| RV-003 | Done | Kata Pengantar, hal. 3. Cakupan dan ucapan terima kasih, halaman tersendiri. |
| RV-004 | Partial | Daftar hal. 4–8. Label sinkron; angka otomatis tidak cocok dengan PDF (C.1: 170→153), sebagian caption bukan Heading 5, Tabel 3.2 lama masih ada, dan tautan PDF hanya sebagian. Nomor manual/penanda daftar tidak diminta lagi; empat caption yang dibatalkan tidak dihitung kurang. |
| RV-005 | Done | §1.1.3, hal. 15–16. Empat contoh vs sembilan VBF, populasi, dan dependensi eksternal. |
| RV-006 | Partial | Gambar 1.1, hal. 17. Narasi enam cabang dirapikan, visual tetap berlabel angka dan sulit dibaca pada ukuran halaman. |
| RV-007 | Needs user data | §1.1.4, hal. 20. Baseline dan asumsi dicatat; jumlah rak, media APAR, pengukuran beban/durasi UPS perlu konfirmasi. |
| RV-008 | Done | §1.3, hal. 22–23. Ketersediaan sebagai sasaran, RTO/RPO per VBF, dan notifikasi 60/30 menit. Konflik Bab IV ada pada RV-026. |
| RV-009 | Done | §1.4.1, hal. 25. 13 server fisik dan Rated 2 sebagai target, bukan hasil penilaian. |
| RV-010 | Done | Tabel 1.1B dan catatan, hal. 32–43. Total OpEx Rp101 juta, biaya awal Rp22 juta dan berulang Rp79 juta; komputasi/transfer darurat tidak termasuk. Konflik di §4.1.5 ada pada RV-026. |
| RV-011 | Done | §1.5, hal. 45–46. Enam bulan kerja mitra dan minggu 14–16 dibedakan. |
| RV-012 | Done | §2.1.1, hal. 46. Kepala dan empat bidang, fungsi, serta total 13 staf dijabarkan dalam prosa; tidak diperlukan text-art baru menurut TXT. |
| RV-013 | Done | §2.1.1/§2.1 dan Tabel 4.5 tahap 7, hal. 46–48 dan 140. CMT/Rektorat untuk darurat institusional dan Humas; IC untuk tindakan taktis dan penutupan operasional. |
| RV-014 | Partial | Gambar 2.1, hal. 47. Caption ICS sudah benar, tetapi visual nama/jabatan kedinasan belum memetakan CMT, IC, koordinator, tim pemulihan, dan tim kontinuitas. |
| RV-015 | Done | §2.2, hal. 49, dan PB-04, hal. 117. Sekitar 30 tiket/bulan sebagai estimasi. |
| RV-016 | Needs user data | Tabel 2.2, hal. 54–57. Kanal terkendali dan sel standar tersedia; perlu daftar utama/cadangan yang disahkan serta hasil uji. |
| RV-017 | Needs user data | Tabel 2.3, hal. 57–59. 13 staf dan dua dukungan eksternal terpetakan; penetapan dan pelapis tidak boleh dianggap aktif sebelum ada pengesahan. |
| RV-018 | Done | §3.1–3.1.1/Tabel 3.1, hal. 60–72. Acuan ISO, skala, dasar 12 risiko dan mitigasi sebagai usulan. |
| RV-019 | Partial | Tabel 3.2, 3.2A, 3.2B, hal. 74–78 dan 92–96. RPO ETS VBF-05–08 ≤8/≤12/≤24/≤24 jam dan SIMKUR ≤4 jam terjaga di matriks, tetapi Tabel 3.2 lama tetap ada. Tabel 3.2B masih berformat PIC/justifikasi, tanpa kolom estimasi MTTR dan dependensi khusus, serta urutan baris 6–9 tidak sejajar dengan kode VBF di Tabel 3.2A. |
| RV-020 | Partial | §3.3/Tabel 3.3, hal. 78–90. Batas estimasi dan verifikasi pemilik disebut; metode kuantifikasi berbasis volume, jam-orang × tarif dan MBCO berunit belum terurai seperti rencana; Lampiran A belum memiliki formulir. |
| RV-021 | Done | §3.4 hal. 90–92 dan §4.3.1 hal. 127. RTO < MTD dan RTO + WRT ≤ MTD dipertahankan, RPO dapat melebihi RTO, target dirujukkan ke Tabel 3.2B. |
| RV-022 | Done | §3.4 dan daftar, hal. 6–7 dan 92. Tabel 3.4 hilang; seluruh rujukan label lama nol hasil. |
| RV-023 | Done | Daftar Gambar dan badan, hal. 8 dan 92. Caption RPO/RTO/WRT/MTD cocok dan visual dipertahankan. |
| RV-024 | Partial | Akhir Bab III dan Bab IV, hal. 95, 97, 118, 123 dan 131. Prioritas dan acuan sudah ada, tetapi ejaan lama `SIM IAT` masih muncul di kedua matriks, narasi, dan SOP, bercampur dengan `SIM IAET`. |
| RV-025 | Partial | §4.1.2/Tabel 4.1, hal. 101–109. Dual ATS, NAS sekunder, sensor, WAF dan pemadam ditandai usulan; catatan belum membedakan target transfer ATS dari waktu UPS dan SLA tanggapan SRE dari ETA perbaikan sebagaimana redline. Uji fasilitas dan inventaris tetap perlu verifikasi mitra. |
| RV-026 | Partial | §4.1.3–4.1.5, hal. 109–112. Jadwal enam bulan, verifikasi panggilan balik dan dua personel sudah ada; SIMKUR masih 12 jam, bukan ≤4, dan Rp101 juta/tahun masih mencakup biaya awal. |
| RV-027 | Partial | Tabel 4.2/§4.2.2, hal. 117–119. Layanan dan WRT benar pada kolom cakupan; pemicu/prosedur/sumber daya surel belum dipindah ke PB-04, dan persilangan masuk ke subbab WAR. |
| RV-028 | Needs user data | §4.2.2, hal. 119–121. Ruang B/C/Labter dan WFH ditulis opsi serta daftar siaga rancangan; fasilitas/akses dan petugas siaga perlu konfirmasi. |
| RV-029 | Partial | §4.2.3 hal. 121–123. Notifikasi 60/30 dan daftar terkendali ada. Rincian frekuensi menyebut Tier 2/3 saja, tidak memasukkan Tier 4. |
| RV-030 | Partial | §4.2.4, hal. 123–125. Syarat ID, pencocokan, uji batch dan persetujuan disebut. Rincian formulir/log per VBF dan pembandingan jumlah diterima/terimpor/duplikat/gagal/pengecualian belum dinyatakan seterang redline. |
| RV-031 | Partial | §4.3–4.3.1 dan Tabel 4.3, hal. 125–131. Pemicu LMS serta tier dan angka per layanan sesuai, tetapi kode VBF belum dipakai konsisten di tiap baris, nama SIM IAT belum seragam dan caption terpisah dari tabel. |
| RV-032 | Partial | §4.3.2/Tabel 4.4 hal. 132–134 menetapkan kandidat dan biaya penyimpanan; Tabel 4.5 tahap 2 hal. 137 masih memerintahkan penyalaan instans tanpa syarat eksplisit kesiapan. Caption/PNG Gambar 4.1 dikecualikan sesuai arahan. Kontrak/SLA dan hasil uji masih dibutuhkan. |
| RV-033 | Partial | §4.3.3, hal. 134–136. Baseline, aturan 3-2-1-1-0 dan frekuensi uji ada; jadwal desain MPD (mis. delta luar lokasi 03.30 WITA dan interval log/pengetatan saat FRS) dan verifikasi lag belum dijelaskan sesuai redline. |
| RV-034 | Superseded | §4.3.3. Penyisipan Gambar 4.2 dan caption dibatalkan; tidak ada label tersebut dalam dokumen. |
| RV-035 | Partial | §4.3.4/Tabel 4.5, hal. 136–140. Tujuh tahap, 15–30 menit, DNS balik dan penutupan tertulis; tahapan MD yang rinci untuk daya/termal/keselamatan, satu lokasi tulis saat aktivasi, dan fallback setelah cutover belum dijabarkan di Tabel 4.5. |
| RV-036 | Partial | §5.1, hal. 141–142. Keselamatan, *golden hour* dan syarat PDP sudah tertulis. Templat masih deskripsi, dan bukti penetapan jalur/titik kumpul serta perangkat pemutus darurat belum tersedia. Gambar 5.1 dibatalkan; jangan menempel placeholder kurung siku. |
| RV-037 | Done | §5.2/Tabel 5.1, hal. 142–144. Rp22 juta/tahun, cakupan semua staf dan sertifikasi perwakilan; tidak ada angka Rp25 juta lama untuk pos ini. |
| RV-038 | Partial | Setelah Tabel 5.1, hal. 144. Isi pengarahan Klausul 7.3 ada; contoh evaluasi khusus keputusan eskalasi, prosedur manual, dan pencatatan bukti belum dirinci dalam pengarahan itu. |
| RV-039 | Partial | §5.3/Tabel 5.2, hal. 144–146. Skenario inti, anggaran tahunan, AAR dan rollback masuk; prasyarat uji nonproduksi/kelaikan oleh Sarpras sebelum Full Interruption Test dan pengukuran MBCO tidak dinyatakan. |
| RV-040 | Needs user data | §5.3 dan Tabel 5.2, hal. 144–145. Salinan luring wajib diuji, tetapi penyimpan/lokasi/versi, hak akses, dan bukti tiap PIC dapat membukanya tanpa WAN/SSO belum ditetapkan atau tersedia. |
| RV-041 | Partial | §5.4, hal. 147. SPI, Rp5 juta/tahun dan independensi ada; program belum merinci metode sampling dan penyimpanan bukti secara khusus, serta daftar pemeriksaan masih menulis 3-2-1. |
| RV-042 | Partial | §5.4, hal. 147–148. Kaji ulang terpisah, tindakan korektif, pemicu perubahan dan uji terarah ada. Agenda kaji ulang, verifikasi efektivitas, dan ukuran hasil belum selengkap redline. |
| RV-043 | Superseded | §5.4. Penyisipan Gambar 5.2 dan caption dibatalkan; narasi PDCA tetap. |
| RV-044 | Done | Tabel 5.3, hal. 149. Kolom Status dokumen memuat ketiga status yang diminta; tidak menyatakan laporan sudah disahkan. |
| RV-045 | Partial | Daftar Pustaka, hal. 150–152. Sumber yang diminta ditambah dan diurutkan, tetapi unsur APA 7 belum seragam (kota penerbit dan format DOI). |
| RV-046 | Partial | Lampiran A, hal. 153. Judul dan deskripsi kolom ada, belum ada form/tabel kosong yang bisa dipakai untuk kalkulasi dan verifikasi; isian memerlukan data riil. |
| RV-047 | Partial | Lampiran B, hal. 153. Narasi pengantar ada, belum ada tabel bukti atau persilangan nomor BCP↔MPD yang diminta. Hasil uji dan bukti aktual perlu disediakan. |
| RV-048 | Needs user data | Lampiran C/Tabel C.1, hal. 153. Logbook tersedia tanpa data palsu; tanggal, fasilitator, topik, tindak lanjut, dan bukti perlu diisi dari catatan asistensi. |

## Tindak lanjut

1. Selesaikan kontradiksi teks dan fungsi tabel terlebih dahulu: SIMKUR, OpEx, SIM IAET, batas pengalihan Cloud DR, PB-04/PB-05, dan lingkup audit cadangan.
2. Setelah isi disetujui, rapikan sampul/pengesahan, dua caption dan subjudul yang terpisah, format daftar dan caption, serta cek PDF lagi tanpa mengganti nomor Daftar Isi otomatis.
3. Minta nama/tanda tangan/tanggal pengesahan, daftar kontak terbatas dan penugasan/pelapis, hasil ukur fasilitas dan persetujuan situs, serta data dan bukti untuk Lampiran A–C. Pisahkan perbaikan naskah dari klaim bahwa kontrol atau pemulihan telah terbukti berjalan.
