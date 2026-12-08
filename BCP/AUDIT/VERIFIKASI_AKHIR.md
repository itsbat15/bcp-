# Verifikasi akhir laporan BCP

**Struktur, konsistensi utama, dan tata letak sudah diperbaiki, tetapi pemenuhan dua acuan belum 100%.** Audit ini menggantikan temuan sebelum putaran perbaikan. Google Docs diedit secara terarah setelah versi **Sebelum perbaikan verifikasi akhir** dibuat. Putaran RV-019/RV-035 dimulai dari versi **Sebelum RV-019**. Pemeriksaan memakai ekspor TXT, DOCX, dan PDF dari [LAPORAN BCP](https://docs.google.com/document/d/1nmiaphLmDy2hzTR9WS-1dEG-2AAq7ck6DZGP12a2MQc/edit) dalam status `Saved to Drive`. Canva dan file sumber repo tidak diubah.

Acuan: [rencana MD](RENCANA_REVISI_LAPORAN_BCP.md), lampiran pengguna `pasted-1796659161883.txt`, keputusan pengguna yang lebih baru, dan [log eksekusi](LOG_EKSEKUSI_30_POIN.md). Done = terpenuhi sesuai ruang lingkup terakhir; Partial = masih ada batas penerapan; Not done = hasil tidak ada; Superseded = dibatalkan atau digantikan keputusan yang lebih baru; Needs user data = perlu data, keputusan, atau bukti aktual. Status menilai naskah, bukan kesiapan operasional. Kedua daftar saling tumpang tindih dan tidak dijumlahkan sebagai pekerjaan unik.

| Sumber | Done | Partial | Not done | Superseded | Needs user data | Total |
|---|---:|---:|---:|---:|---:|---:|
| Lampiran TXT | 25 | 1 | 0 | 0 | 4 | 30 |
| Rencana MD | 35 | 1 | 0 | 3 | 9 | 48 |

## Pemeriksaan kerapian

| Aspek | Bukti ekspor akhir (halaman fisik PDF) |
|---|---|
| Halaman dan format | 155 halaman A4 (87 potret, 68 lanskap), tanpa halaman kosong, teks di luar batas halaman, heading kosong, em dash, atau kurung siku. Teks PDF memakai empat varian Times New Roman. Pemeriksaan font tidak mencakup teks yang merupakan bagian dari gambar. |
| Bagian depan | Kelima anggota dan identitas kelompok pada hal. 1; Pengesahan mulai hal. 2 dan Kata Pengantar berdiri sendiri pada hal. 3. |
| Caption dan tabel | Tabel 1.1A mulai bersama caption pada hal. 26; Tabel 4.3 mulai bersama caption pada hal. 126. Caption Tabel 4.5 juga mengikuti awal tabel pada hal. 135. Judul §1.4.2 dan paragraf OpEx mulai bersama pada hal. 32. Tabel 3.2B terbaca di hal. 90–93 lanskap, dengan kepala tabel berulang dan dua kolom baru. Kepala tabel utama yang melintasi halaman tetap berulang. Sejumlah halaman tabel masih renggang karena baris tidak dipotong (contoh Tabel 3.1, hal. 62–72); tidak terlihat kolom terpotong pada lembar kontak. |
| Daftar dan gambar | 19 entri Daftar Tabel cocok dengan caption badan dalam urutan kemunculan. Tabel 3.2 lama tidak ada; 3.2A/3.2B tetap mengikuti urutan bagian. Tiga gambar (hal. 17, 47, 89) identik dari sisi file media. Judul Gambar 2.1 diselaraskan pada ketiga lokasi; judul Gambar 1.1 sudah sesuai. Tidak ada rujukan ke Gambar 4.1/4.2/5.1/5.2 atau Tabel 3.4. |
| Daftar Isi | 60 label cocok dengan heading; 60 memakai titik pemandu dan penomoran otomatis. C.1 tampil 153 pada Daftar Isi otomatis dan berada di halaman fisik PDF 155. PDF memuat 37 anotasi tautan pada halaman Daftar Isi; tidak semua entri diekspor sebagai tautan. Tidak ada nomor yang diketik manual. |
| Lampiran | Form BIA dan form bukti dengan kolom isian aktual kosong pada hal. 154, logbook pada hal. 155. Tidak ada angka, hasil uji, pengesahan, atau kontak baru yang direka. |

Bukti visual terbaru: `/home/ubuntu/screenshots/p50-audit/`, lembar kontak `pages_001.jpg` sampai `pages_141.jpg`, Tabel 3.2B `page_090.png` sampai `page_093.png`, dan Langkah 4 Tabel 4.5 `page_138.png`.

## Matriks lampiran TXT (30 poin)

| Poin | Status | Lokasi dan bukti |
|---:|---|---|
| 1 | Done | Hal. 1–2. Kelima anggota dan seluruh identitas kelompok berada di sampul; Pengesahan dimulai pada halaman tersendiri. |
| 2 | Done | Hal. 3. Kata Pengantar pada halaman tersendiri, merangkum seluruh cakupan dan berterima kasih kepada UPA TIK serta fasilitator. |
| 3 | Needs user data | Hal. 2. Struktur pengesahan tanpa data palsu; perlu nama fasilitator, tanggal, dan tanda tangan asli. |
| 4 | Done | §1.1.3, hal. 15–16. Empat contoh, sembilan VBF, populasi bukan akses serentak, serta dependensi CMT/Sarpras/penyedia dijelaskan. |
| 5 | Done | §1.1.4/Gambar 1.1, hal. 17. Caption dan uraian enam cabang tanpa nomor sesuai bagan. Angka pada gambar dan ukuran visual dipertahankan sesuai arahan hanya menyesuaikan judul. |
| 6 | Done | Setelah Fishbone, hal. 20. Baseline mencatat 13 personel, jam reguler, dua jalur satu operator, sarana daya/APAR, 13 server, ukuran dan beban desain. Durasi UPS serta inventaris yang belum terukur tidak ditulis sebagai fakta terverifikasi. |
| 7 | Done | §1.3, hal. 22–23. Sasaran rancangan 98,5%–99,0%, batas per VBF sejak T+0, bukan jaminan dari snapshot, serta batas notifikasi 60/30 menit. Lihat poin 17 untuk penyelarasan Bab IV. |
| 8 | Done | §1.4.1 dan Tabel 1.1B beserta catatannya, hal. 25, 32–43. 13 server, Rated 2 sebagai sasaran; Rp91 juta CapEx, Rp101 juta total OpEx = Rp22 juta awal + Rp79 juta berulang, dan pembatasan biaya penyimpanan. |
| 9 | Done | §1.5, hal. 45–46. Linimasa mitra enam bulan dipisah dari penyerahan akademik minggu 14–16. |
| 10 | Done | §2.1.1 dan Tabel 2.3, hal. 46 dan 57–59. Empat bidang dan 13 personel; otoritas CMT/Rektorat dan IC dibedakan dari susunan kedinasan. |
| 11 | Done | Gambar 2.1, hal. 47. Judul menjadi Struktur Organisasi Kedinasan UPA TIK ITK pada badan, Daftar Gambar, dan Daftar Isi. Peran ICS dijelaskan dalam prosa dan Tabel 2.3, bukan diklaim tampak pada visual. |
| 12 | Done | §2.2 hal. 49; Tabel 4.2 hal. 116. Sekitar 30 tiket per bulan sebagai estimasi wawancara. |
| 13 | Needs user data | Tabel 2.2, hal. 54–57. Judul kanal, label PLN/Damkar, empat sel belum terverifikasi, serta akses terbatas dan uji kontak sudah tertulis; kontak resmi utama/cadangan dan daftar sah belum tersedia. |
| 14 | Needs user data | Tabel 2.3, hal. 57–59. Ada 13 peran internal dan 2 eksternal, dengan larangan menghitung pelapis sebelum disahkan. Perlu penetapan/pelapis yang sah. |
| 15 | Done | §3.1, §3.1.1, Tabel 3.1, hal. 60–72. Klausul 8.2.3, taksonomi, skala L/C, dasar R-01–R-12 dan kontrol sebagai mitigasi. |
| 16 | Done | §3.2–3.4, hal. 73–94. Tabel 3.2 lama dan Tabel 3.4 tidak ada; 3.2A/3.2B tetap dengan kode 01–09, interpretasi BIA, dan caption parameter pemulihan. |
| 17 | Done | §4.1.1–4.1.5, hal. 95–109. RPO SIMKUR empat jam; sasaran dua jam bersyarat; Rp101 juta total OpEx, terdiri dari Rp22 juta awal dan Rp79 juta berulang per tahun. |
| 18 | Done | Tabel 4.2/akhir §4.2.1, hal. 112–117. Pemicu, prosedur, dan sumber daya surel kedinasan dipindah ke PB-04; PB-05 untuk layanan penunjang. Persilangan PB/VBF mendahului §4.2.2. |
| 19 | Done | §4.2.2–4.2.4, hal. 117–123. WAR tetap opsi; pembaruan Tier 2–4 dua jam dan rekonsiliasi mencatat jumlah diterima, terimpor, duplikat, gagal, dan pengecualian. |
| 20 | Done | §4.3–§4.3.1 dan Tabel 4.3, hal. 124–129. 13 server fisik, pemulihan terurut per layanan, Web Prodi Tier 4, dan pengalihan LMS dipertimbangkan sebelum RTO jika pemulihan lokal meleset serta situs lulus uji. Caption dan tabel mulai bersama pada hal. 126. |
| 21 | Done | §4.3.2 dan Tabel 4.4, hal. 130–132. Pemisahan geografis, kandidat bersyarat, 20 TB dan Rp36 juta/tahun hanya penyimpanan. Narasi tetap; caption Gambar 4.1 tidak lagi diwajibkan. Prasyarat pengalihan juga ditambahkan pada Tabel 4.5; kesiapan tetap perlu bukti (RV-032/035). |
| 22 | Done | §4.3.3, hal. 132–134. NAS lokal 02.00 vs rancangan 3-2-1-1-0, retensi minimal 30 hari, checksum, uji mingguan/bulanan/triwulanan. Caption Gambar 4.2 tidak lagi diwajibkan. |
| 23 | Done | §4.3.4 dan Tabel 4.5, hal. 134–141. T+0, otoritas IC/CMT, target pembekuan 15–30 menit, tujuh tahap termasuk DNS kembali, pemantauan 1×24 jam dan penutupan. Perincian redline MD dinilai tersendiri di RV-035. |
| 24 | Done | §5.1, hal. 142–143. Templat untuk tim internal, sivitas, dan notifikasi PDP dapat diisi tanpa kurung siku. Tenggat PDP 3×24 jam hanya untuk kegagalan pelindungan data pribadi. |
| 25 | Done | §5.2/Tabel 5.1, hal. 143–145. Pelatihan Rp22 juta/tahun, pengarahan semua staf, sertifikasi perwakilan, dan Klausul 7.3 setelah tabel. |
| 26 | Done | §5.3/Tabel 5.2, hal. 145–147. Dua sesi Rp10 juta/tahun, skenario per semester, uji terisolasi, persetujuan/rollback, AAR tujuh hari kerja dan akses salinan luring. |
| 27 | Done | §5.4/Tabel 5.3, hal. 148–150. Audit Rp5 juta/tahun mencakup rancangan 3-2-1-1-0 dan bukti pengujian; kaji ulang, tindakan korektif, dan status dokumen dipertahankan. |
| 28 | Done | Daftar Pustaka, hal. 151–153. Kota penerbit dihapus dan DOI menjadi URL. Entri Prabowo dkk. memuat nama prosiding, halaman 33–39 dan penerbit dari [halaman penerbit](https://doi.org/10.5220/0013224500004605). |
| 29 | Needs user data | Lampiran A–C, hal. 154–155. Form BIA dan bukti, persilangan MPD dan logbook tersedia. Volume, tarif, hasil uji, bukti, dan catatan asistensi tetap membutuhkan data asli. |
| 30 | Partial | Hal. 4–8 dan 155. Daftar tersinkron (60 heading aktif, 19 caption tabel, 3 gambar); C.1 tampil 153 di Daftar Isi dan 155 di PDF. Nomor tetap otomatis sesuai arahan; gaya sebagian caption dan tautan ekspor masih tidak seragam. |

## Matriks rencana MD (RV-001–RV-048)

| Butir | Status | Lokasi dan bukti |
|---|---|---|
| RV-001 | Done | Hal. 1–2. Kelima anggota dan seluruh identitas kelompok berada di sampul; Pengesahan dimulai pada halaman tersendiri. |
| RV-002 | Needs user data | Pengesahan, hal. 2. Struktur ada; nama fasilitator, tanggal, dan tanda tangan perlu diisi dengan data asli. |
| RV-003 | Done | Kata Pengantar, hal. 3. Cakupan dan ucapan terima kasih, halaman tersendiri. |
| RV-004 | Partial | Hal. 4–8 dan 155. Daftar tersinkron (60 heading aktif, 19 caption tabel, 3 gambar); C.1 tampil 153 di Daftar Isi dan 155 di PDF. Nomor tetap otomatis sesuai arahan; gaya sebagian caption dan tautan ekspor masih tidak seragam. |
| RV-005 | Done | §1.1.3, hal. 15–16. Empat contoh vs sembilan VBF, populasi, dan dependensi eksternal. |
| RV-006 | Done | §1.1.4/Gambar 1.1, hal. 17. Caption dan uraian enam cabang tanpa nomor sesuai bagan. Angka pada gambar dan ukuran visual dipertahankan sesuai arahan hanya menyesuaikan judul. |
| RV-007 | Needs user data | §1.1.4, hal. 20. Baseline dan asumsi dicatat; jumlah rak, media APAR, pengukuran beban/durasi UPS perlu konfirmasi. |
| RV-008 | Done | §1.3, hal. 22–23. Ketersediaan sebagai sasaran, RTO/RPO per VBF, dan notifikasi 60/30 menit. Diselaraskan pada RV-026. |
| RV-009 | Done | §1.4.1, hal. 25. 13 server fisik dan Rated 2 sebagai target, bukan hasil penilaian. |
| RV-010 | Done | Tabel 1.1B dan catatan, hal. 32–43. Total OpEx Rp101 juta, biaya awal Rp22 juta dan berulang Rp79 juta; komputasi/transfer darurat tidak termasuk. §4.1.5 telah diselaraskan pada RV-026. |
| RV-011 | Done | §1.5, hal. 45–46. Enam bulan kerja mitra dan minggu 14–16 dibedakan. |
| RV-012 | Done | §2.1.1, hal. 46. Kepala dan empat bidang, fungsi, serta total 13 staf dijabarkan dalam prosa; tidak diperlukan text-art baru menurut TXT. |
| RV-013 | Done | §2.1.1/§2.1 dan Tabel 4.5 tahap 7, hal. 46–48 dan 141. CMT/Rektorat untuk darurat institusional dan Humas; IC untuk tindakan taktis dan penutupan operasional. |
| RV-014 | Done | Gambar 2.1, hal. 47. Judul menjadi Struktur Organisasi Kedinasan UPA TIK ITK pada badan, Daftar Gambar, dan Daftar Isi. Peran ICS dijelaskan dalam prosa dan Tabel 2.3, bukan diklaim tampak pada visual. |
| RV-015 | Done | §2.2, hal. 49, dan PB-04, hal. 115–116. Sekitar 30 tiket/bulan sebagai estimasi. |
| RV-016 | Needs user data | Tabel 2.2, hal. 54–57. Kanal terkendali dan sel standar tersedia; perlu daftar utama/cadangan yang disahkan serta hasil uji. |
| RV-017 | Needs user data | Tabel 2.3, hal. 57–59. 13 staf dan dua dukungan eksternal terpetakan; penetapan dan pelapis tidak boleh dianggap aktif sebelum ada pengesahan. |
| RV-018 | Done | §3.1–3.1.1/Tabel 3.1, hal. 60–72. Acuan ISO, skala, dasar 12 risiko dan mitigasi sebagai usulan. |
| RV-019 | Done | Hal. 73–74 dan 90–93. Tabel 3.2 lama dihapus; 3.2A dan 3.2B memakai VBF 01–09 berurutan. Tabel 3.2B memuat kolom MTTR estimasi (jam) dan Sistem dan dependensi pada empat halaman lanskap dengan kepala tabel berulang. Nilai MTD/RTO/RPO/WRT dan sel awal tidak berubah, termasuk RPO SIMKUR ≤4 jam. Daftar duplikat dihapus; catatan bahwa MTTR bukan hasil ukur tetap ada. |
| RV-020 | Done | §3.3, hal. 75–86, dan Lampiran A, hal. 154. Estimasi skenario dibedakan dari hasil ukur, dengan volume, jam-orang × tarif, biaya langsung, MTD dan satuan MBCO; validasi hasil tetap perlu data asli. |
| RV-021 | Done | §3.4 hal. 90–92 dan §4.3.1 hal. 125. RTO < MTD dan RTO + WRT ≤ MTD dipertahankan, RPO dapat melebihi RTO, target dirujukkan ke Tabel 3.2B. |
| RV-022 | Done | §3.4 dan daftar, hal. 6–7 dan 92. Tabel 3.4 hilang; seluruh rujukan label lama nol hasil. |
| RV-023 | Done | Daftar Gambar dan badan, hal. 8 dan 89. Caption RPO/RTO/WRT/MTD cocok dan visual dipertahankan. |
| RV-024 | Done | §3.4 dan Bab IV. SIM IAET digunakan di matriks dan narasi; pencarian SIM IAT nol hasil. |
| RV-025 | Done | §4.1.2/Tabel 4.1. Target ATS/durasi UPS dan tanggapan SRE/estimasi perbaikan dibedakan. Rancangan uji beban, perpindahan daya, alarm/sensor, dan evaluasi SNI/TIA ditambahkan; hasil aktual tetap perlu verifikasi mitra. |
| RV-026 | Done | §4.1.1–4.1.5, hal. 95–109. RPO SIMKUR empat jam; sasaran dua jam bersyarat; Rp101 juta total OpEx, terdiri dari Rp22 juta awal dan Rp79 juta berulang per tahun. |
| RV-027 | Done | Tabel 4.2/akhir §4.2.1, hal. 112–117. Pemicu, prosedur, dan sumber daya surel kedinasan dipindah ke PB-04; PB-05 untuk layanan penunjang. Persilangan PB/VBF mendahului §4.2.2. |
| RV-028 | Needs user data | §4.2.2, hal. 117–121. Ruang B/C/Labter dan WFH ditulis opsi serta daftar siaga rancangan; fasilitas/akses dan petugas siaga perlu konfirmasi. |
| RV-029 | Done | §4.2.2–4.2.4, hal. 117–123. WAR tetap opsi; pembaruan Tier 2–4 dua jam dan rekonsiliasi mencatat jumlah diterima, terimpor, duplikat, gagal, dan pengecualian. |
| RV-030 | Done | §4.2.4, hal. 122–123. Form/log per VBF membandingkan jumlah diterima, terimpor, duplikat, gagal, dan pengecualian; ID unik, uji terbatas, serta persetujuan pemilik tetap wajib. |
| RV-031 | Done | §4.3.1/Tabel 4.3, hal. 125–129. Semua baris berkode VBF-01–09, target SIMKUR ≤4 jam dan Web Prodi Tier 4. Caption dan tabel mulai pada hal. 126. |
| RV-032 | Needs user data | §4.3.2/Tabel 4.4 dan Tabel 4.5, hal. 130–135. Cloud DR hanya kandidat; aktivasi mensyaratkan uji dan otorisasi. Kontrak/SLA dan bukti kesiapan perlu mitra. Gambar 4.1 dibatalkan. |
| RV-033 | Done | §4.3.3, hal. 132–134. Jadwal MPD (02.00, 03.30, log per jam/15 menit) ditulis sebagai rancangan. Keterlambatan dan umur titik pulih harus diukur, dengan checksum, retensi dan frekuensi uji. |
| RV-034 | Superseded | §4.3.3. Penyisipan Gambar 4.2 dan caption dibatalkan; tidak ada label tersebut dalam dokumen. |
| RV-035 | Superseded | §4.3.4/Tabel 4.5, hal. 135–141. Urutan dari redline MD digantikan oleh tujuh tahap pada poin TXT 23 sebagaimana dikonfirmasi pengguna. Langkah 4 (hal. 138) memuat target RTO per tingkat sejak T+0 yang sama dengan Langkah 3, terpisah dari jendela WRT. |
| RV-036 | Needs user data | §5.1, hal. 142–143. Tiga templat dan protokol ada; jalur/titik kumpul serta alat pemutus darurat perlu dikonfirmasi oleh Sarpras. Gambar 5.1 dibatalkan. |
| RV-037 | Done | §5.2/Tabel 5.1, hal. 143–145. Rp22 juta/tahun, cakupan semua staf dan sertifikasi perwakilan; tidak ada angka Rp25 juta lama untuk pos ini. |
| RV-038 | Done | §5.2 setelah Tabel 5.1, hal. 145. Evaluasi pengarahan meliputi eskalasi, prosedur manual, dan pencatatan bukti. |
| RV-039 | Done | §5.3/Tabel 5.2, hal. 145–147. Uji penuh memerlukan uji nonproduksi, pemeriksaan Sarpras, persetujuan dan rencana pengembalian; fungsi minimum MBCO dicatat. |
| RV-040 | Needs user data | §5.3 dan Tabel 5.2, hal. 145–146. Salinan luring wajib diuji, tetapi penyimpan/lokasi/versi, hak akses, dan bukti tiap PIC dapat membukanya tanpa WAN/SSO belum ditetapkan atau tersedia. |
| RV-041 | Done | §5.4, hal. 148–149. Sampling, penyimpanan bukti, independensi dan verifikasi efektivitas ditambahkan; audit tetap rancangan Rp5 juta/tahun. |
| RV-042 | Done | §5.4, hal. 148–149. Agenda kaji ulang dan ukuran waktu pulih aktual/temuan berulang ditambahkan; penanggung jawab dan tenggat tercatat. |
| RV-043 | Superseded | §5.4. Penyisipan Gambar 5.2 dan caption dibatalkan; narasi PDCA tetap. |
| RV-044 | Done | Tabel 5.3, hal. 150. Kolom Status dokumen memuat ketiga status yang diminta; tidak menyatakan laporan sudah disahkan. |
| RV-045 | Done | Daftar Pustaka, hal. 151–153. Sumber yang diminta ditambahkan, kota penerbit dihapus dan DOI diformat sebagai URL. Metadata prosiding artikel Prabowo dkk. dicocokkan dengan keterangan penerbit. |
| RV-046 | Done | Lampiran A, hal. 154. Form BIA berisi petunjuk dan kolom isian aktual kosong; angka harus didukung sumber dan disetujui pemilik proses. |
| RV-047 | Done | Lampiran B, hal. 154. Tabel bukti menyediakan kolom isian aktual kosong; persilangan BCP dengan Tabel 4.1/4.6 dan Bab V MPD ditulis. Bukti aktual tidak direka. |
| RV-048 | Needs user data | Lampiran C/Tabel C.1, hal. 155. Logbook tersedia tanpa data palsu; tanggal, fasilitator, topik, tindak lanjut, dan bukti perlu diisi dari catatan asistensi. |

## Batas yang masih terbuka

- Perbedaan penomoran otomatis dan anotasi tautan pada PDF; sesuai keputusan pengguna tidak mengganti angka secara manual.
- Data asli yang harus disediakan kelompok atau mitra: pengesahan, inventaris/pengukuran, kontak dan pelapis resmi, akses lokasi pengganti, kesiapan situs pemulihan, jalur/titik kumpul dan pemutus darurat, bukti akses salinan luring, serta data BIA, hasil uji dan logbook.
