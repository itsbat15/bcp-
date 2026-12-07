# Log presentasi Canva BCP UPA TIK ITK

Desain yang digunakan: [Copy of BCP - Presentation](https://canva.link/d0ghaqwn2klir1p) (`DAHdEGx6ZNs`). Desain lama (`DAHYbAUv8kc`) tidak digunakan kembali. Perubahan lama diurungkan dan teks asli pada halaman yang terdampak diperiksa kembali, termasuk “About UPA TIK ITK”, “Trafik yang tinggi”, “Tenaga Ahli: 6 orang”, “Thank you”, dan “For your attention”.

## Isi dan sumber per slide

| Slide | Teks dan isi visual | Sumber laporan BCP |
|---|---|---|
| 1. Judul | Perencanaan Keberlangsungan Bisnis dan Integrasi IT Disaster Recovery Plan pada Pusat Data UPA TIK Institut Teknologi Kalimantan Berbasis ISO 22301:2019; Kelompok 4 dan identitas anggota. | Sampul. |
| 2. Pembahasan | Profil, lingkup layanan, dan tata kelola; risiko dan prioritas pemulihan; pengujian, audit, dan pemeliharaan. | Susunan Bab I–V. |
| 3. Profil UPA TIK ITK | 7.000+ mahasiswa; 400 dosen dan tenaga kependidikan; 13 personel; 13 server fisik di A101B; jalur Telkom Kilo 13 dan 15. Visual: `profil`. | §1.1, §1.3 dan §4.3.1. |
| 4. Lingkup dan Sasaran BCP | Pusat Data Gedung A (A101B) dan sembilan layanan vital; akses akademik, konektivitas, dan perlindungan data; rancangan redundansi daya, jaringan, dan pencadangan. | §1.2, §1.3, Tabel 3.2A, §4.1. |
| 5. Alokasi Anggaran | Rencana CapEx Rp91.000.000; rencana OpEx Rp101.000.000, terdiri dari Rp22.000.000 biaya awal dan Rp79.000.000 pos berulang. Visual: `anggaran`. | §1.4, Tabel 1.1A–1.1B. |
| 6. Struktur Komando BCP | CMT/Rektorat, Kepala UPA TIK sebagai komandan insiden, Koordinator BCP, tim jaringan/infrastruktur, dan tim sistem informasi/operasi layanan. Visual: `komando`. | Bab II, Tabel 2.1 dan 2.3. |
| 7. Situs Pemulihan IT | Situs utama A101B, 13 server Proxmox, NAS dan basis data; PDN/Cloud DR merupakan rancangan. Dua rute Telkom; Starlink untuk komunikasi posko. Visual: `gambar_4_1_topologi_dc_drc`. | §4.3.1–§4.3.2, Tabel 4.3–4.4 dan RV-032. |
| 8. Pencadangan 3-2-1-1-0 | Tiga salinan, dua media, satu salinan di luar lokasi, satu WORM dengan retensi minimal 30 hari, nol galat sebagai kriteria uji, bukan hasil aktual. Visual: `gambar_4_2_backup_32110`. | §4.3.3 dan RV-033/RV-034. |
| 9. Prioritas Risiko | R-01 pasokan listrik: 20 Kritis; R-02 kehilangan data: 20 Kritis; R-07 kerusakan saat pemadaman api: 15 Tinggi. Visual: `risiko`. | §3.1.1, Tabel 3.1. |
| 10. Pengalihan dan Pemulihan Layanan | Alihkan jaringan; otorisasi dan siapkan lingkungan; pulihkan data dan alihkan layanan; rekonsiliasi dan buka layanan; siapkan situs utama dengan pembekuan penulisan 15–30 menit; alihkan kembali DNS dan pantau 1×24 jam; tutup dan evaluasi. Visual: `alih_pemulihan`. | §4.3.4, Tabel 4.5. |
| 11. Komunikasi Krisis | Menit 0–15 verifikasi gangguan; menit 15–30 klasifikasi dan aktivasi rantai kontak; notifikasi awal memakai batas yang lebih awal antara 60 menit sejak deteksi dan 30 menit sejak deklarasi, jika darurat dideklarasikan. Visual: `komunikasi`. | §5.1 dan §4.2.3. |
| 12. RTO dan RPO dalam Jam | RTO/RPO: jaringan inti 1/0; Gerbang ITK 3/≤2; LMS 4/≤4; SIMKUR 6/≤4; surel 6/≤8; Helpdesk 6/≤12; E-Office dan SIM IAET 12/≤24; web prodi 24/≤24. Visual: `bia`. | Tabel 3.2B dan 4.3; RPO ETS VBF-05–08. |
| 13. Jadwal Pengujian BCP | Telaah dokumen tiap tiga bulan, simulasi diskusi dua kali setahun, uji fungsional tahunan, serta uji interupsi penuh tiap 2–3 tahun. Visual: `pengujian`. | §5.3, Tabel 5.2. |
| 14. Audit dan Pemeliharaan | Siklus perencanaan, penerapan, pemeriksaan dan tindak lanjut: tinjau risiko/target, jalankan latihan, tinjau uji dan audit, perbarui dokumen dan kontrol. Visual: `pdca`. | §5.4. |
| 15. Penutup | Terima kasih; atas perhatian Anda; Institut Teknologi Kalimantan dan Kelompok 4. | Identitas sampul; penutup presentasi. |

Setiap nama visual di atas merujuk pada pasangan berkas `.drawio` dan `.png` di [PPT/](PPT/). Diagram Gambar 4.1 dan 4.2 digunakan di Canva, bukan disisipkan ke Google Docs.

Pemeriksaan tampilan: 15 slide tersimpan di desain baru. Slide 9 dan 12 diperiksa pada ukuran lebih besar setelah pembaruan label R-07 dan angka RPO. Bukti: `/home/ubuntu/screenshots/p35_final/canva_15_slides.jpg`, `/home/ubuntu/screenshots/bcp_canva_slide_09.jpg`, dan `/home/ubuntu/screenshots/bcp_canva_slide_12.jpg`. Tidak ada em dash pada teks editor yang diekstrak. Format miring semua istilah di dalam diagram PNG tidak diperiksa sebagai format teks Canva karena teksnya menyatu dengan gambar.
