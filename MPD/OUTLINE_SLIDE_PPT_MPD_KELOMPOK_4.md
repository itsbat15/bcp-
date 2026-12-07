## DETAIL KONTEN SLIDE PER ANGGOTA

### 👤 DZAKWAN FATIH FADILLAH (Bab I & Bab II) : Total 3 Slide

🔹 **Slide 1: Cover Proyek & Identitas Tim**

- Judul Proyek: Penyusunan Disaster Recovery Plan (DRP) Data Center UPA TIK Institut Teknologi Kalimantan Berdasarkan Standar Pusat Data SNI 8799 dan Framework NIST SP 800-34
- Laporan Progres Evaluasi Tengah Semester (ETS) / Tugas Besar Manajemen Pusat Data
- Tim Penyusun: Dzakwan Fatih, Ariel Itsbat, Muhammad Ariel, Raditya Yudianto, Risky Nur Fatimah
- Dosen Pengampu: Ir. I Putu Deny Arthawan Sugih Prabowo, S.Kom., M.Eng.

🔹 **Slide 2: Profil Operasional UPA TIK & Urgensi Kebutuhan DRP**

- Beban Layanan Riil: Melayani >7.000 mahasiswa aktif dan ~400 dosen/tendik di atas sistem mandiri (Gerbang ITK, SIAKAD, LMS, SIMKUR, Helpdesk).
- Fasilitas Ruang Server Gedung A (Ruang A101B): Luas 10 x 5 meter (~50 m²), menampung 13 unit server fisik komputasi on-premise (total beban daya ~9.750 Watt).
- Kesenjangan Tata Kelola (_Governance Gap_): Belum memiliki dokumen formal DRP yang teruji, dokumen MRTI/SOP penanganan insiden masih tahap draf internal, dan belum pernah diselenggarakan simulasi pemulihan (_disaster recovery exercise_).

🔹 **Slide 3: Landasan Standar: Dua Pilar Acuan (SNI 8799 & NIST SP 800-34)**

- Pilar 1 - Fasilitas Fisik Pusat Data (SNI 8799:2023): Digunakan untuk menilai kelayakan ruang server, kelistrikan, tata udara pendingin, dan menetapkan klasifikasi eksisting pada Strata 1 (fasilitas dasar tanpa komponen redundan).
- Pilar 2 - Prosedur Kontinjensi & Pengujian (NIST SP 800-34 Rev. 1): Digunakan untuk menyusun siklus tiga fase pemulihan bencana (Aktivasi, Pemulihan, Rekonstitusi), penetapan metrik (RTO/RPO/MTD), dan simulasi _Tabletop Exercise_.
- Menghindari _over-framework_: Menggantikan standar asing ANSI/TIA-942 dan ISO agar selaras dengan regulasi nasional PP No. 71/2019 dan fokus operasional teknis.

---

### 👤 RISKY NUR FATIMAH BAHAR / KIKY (Bab III.1) : Total 2 Slide

🔹 **Slide 4: Inventarisasi dan Klasifikasi Aset Kritis TIK**

- Klasifikasi 6 Kategori Aset TIK UPA TIK:
  1. Sistem Teknologi Informasi: 13 server on-premise kluster Proxmox VE, Server NAS backup internal (rotasi 10-20 salinan harian), rak server tertata kabel power/data terpisah.
  2. Sistem Informasi & Aplikasi: 11 aplikasi inti (Gerbang ITK, SIAKAD, LMS, SIMKUR, Helpdesk, Webmail, Website Prodi, Sistem Basis Data).
  3. Fasilitas Fisik & MEP: Ruang A101B lantai dasar Gedung A, pasokan listrik tunggal PLN, baterai UPS cadangan, genset darurat Sarpras, 2 AC split rumahan, APAR manual.
  4. Sistem Transmisi Jaringan: Dual-route kabel serat optik Telkom (jalur Kilo 13 & Kilo 15) dan cadangan satelit Starlink.
  5. Sumber Daya Manusia: 13 personel internal (6 programmer, 4 bidang layanan) dan 1 orang teknisi SRE Telkom _dedicated on-site_.

🔹 **Slide 5: Analisis Fungsi & Ketergantungan Antar-Aset (Asset Dependencies)**

- Peta Ketergantungan Bertingkat:
  - Layanan Pengguna (Gerbang/SIAKAD/LMS) bergantung mutlak pada Sistem Basis Data (MSSQL/MySQL).
  - Sistem Basis Data & Aplikasi bergantung pada 13 unit Server On-Premise.
  - Server On-Premise bergantung pada Kestabilan Daya Listrik (UPS & Genset) serta Pendingin Udara (AC Split).
  - Akses Eksternal Civitas bergantung 100% pada Jaringan Serat Optik Telkom.
- Identifikasi Titik Kegagalan Tunggal (_Single Point of Failure_ / SPOF):
  - Jaringan merupakan komponen paling kritis karena putusnya FO melumpuhkan seluruh akses civitas secara instan.
  - Panel daya tunggal PLN menjadi SPOF fatal bagi operasional seluruh server fisik di Gedung A.

---

### 👤 ARIEL ITSBAT NURHAQ (Bab III.2) : Total 2 Slide

🔹 **Slide 6: Taksonomi 12 Ancaman Pusat Data (T-01 s.d. T-12)**

- Klasifikasi 12 Ancaman Spesifik Berdasarkan NIST SP 800-30 Rev. 1:
  - Kelistrikan & MEP: [T-01] Pemadaman massal PLN & genset kampus gagal; [T-03] Akumulasi panas & malfungsi AC split (_overheating_).
  - Data & Storage: [T-02] Kehilangan data permanen (backup hanya di NAS lokal tanpa off-site/DRC); [T-09] Kerusakan fisik server (_hardware failure_) non-stop 24/7 & multi-database.
  - SDM & Tata Kelola: [T-04] Keterlambatan respon insiden luar jam kerja & ketiadaan DRP teruji; [T-10] Ketiadaan log pemeliharaan preventif resmi & baseline SLA.
  - Kapasitas & Siber: [T-05] Lonjakan trafik ekstrem periode FRS/KRS; [T-06] Serangan siber injeksi web judi online (_judol_) prodi.
  - Jaringan & Lingkungan Fisik: [T-08] Putusnya kabel serat optik Telkom Kilo 13 & 15; [T-07] Kebakaran fisik ruang server; [T-11] Akses fisik tanpa kontrol biometrik; [T-12] Bencana alam skala makro (petir ekstrem, gempa).

🔹 **Slide 7: Evaluasi Kerentanan Eksisting & Matriks Pemetaan (Tabel 3.1)**

- Temuan Kunci Kerentanan Eksisting:
  - Fasilitas ruang server A101B terkonfirmasi berada pada level **Strata 1 (SNI 8799-1:2023)** tanpa komponen redundan.
  - AC pendingin masih tipe split rumahan konvensional tanpa pengatur kelembaban otomatis ASHRAE TC 9.9.
  - Proteksi kebakaran hanya tabung APAR serbuk kimia manual tanpa sensor dini VESDA atau gas bersih (_clean agent_).
  - Tidak ada shift operasional teknis 24/7 untuk 13 staf yang ada.
- Matriks Pemetaan Hubungan: Menghubungkan secara presisi 12 ancaman (T-01 s.d. T-12), kerentanan internal, dan aset kritis terdampak sebagai masukan langsung (_input_) bagi penilaian risiko di Sub-bab 3.3.

---

### 👤 MUHAMMAD ARIEL RAYHAN (Bab III.3) : Total 2 Slide

🔹 **Slide 8: Kriteria Penilaian Risiko & Analisis Skor 12 Risiko (R01 s.d. R12)**

- Metode Pengukuran Risiko (NIST SP 800-30):
  $$\text{Skor Risiko} = \text{Kemungkinan / Likelihood (1 - 5)} \times \text{Dampak / Impact (1 - 5)}$$
  - Skala Kategori: Kritis (Skor 16 - 25), Tinggi (Skor 10 - 15), Sedang (Skor 5 - 9), Rendah (Skor 1 - 4).
- Tabel Analisis Kemungkinan dan Dampak:
  - Menjabarkan hasil pembobotan nilai L, I, dan Skor untuk ke-12 peristiwa risiko (R01 sampai R12) yang diturunkan 1-ke-1 dari ancaman T-01 sampai T-12.
  - Dampak diukur terhadap kelumpuhan layanan tridharma bagi 7.000 mahasiswa, integritas data, dan kerusakan perangkat keras server.

🔹 **Slide 9: Matriks Penilaian Risiko (Heatmap 5x5) & Urutan Prioritas Risiko**

- Visualisasi Risk Heatmap 5x5: Menampilkan sebaran kluster risiko di mana mayoritas profil risiko UPA TIK terkonsentrasi pada zona Kritis dan Tinggi.
- 6 Risiko Prioritas Utama Kategori Kritis:
  1. R01: Pemadaman PLN berkepanjangan disertai genset manual gagal saat weekend (Skor 20 - Kritis)
  2. R02: Kehilangan data permanen akibat backup hanya di NAS lokal tanpa off-site/DRC (Skor 20 - Kritis)
  3. R03: Kegagalan pendinginan AC split dan kepadatan kabel tray mencapai 95% (Skor 16 - Kritis)
  4. R04: Keterlambatan respon insiden luar jam kerja & ketiadaan DRP teruji (Skor 16 - Kritis)
  5. R05: Overload kapasitas komputasi server saat periode puncak FRS/KRS (Skor 16 - Kritis)
  6. R06: Serangan siber injeksi web defacement judol dan ketiadaan WAF terpadu (Skor 16 - Kritis)
- 4 Risiko Kategori Tinggi: R07 (Kebakaran ruang server - Skor 15), R08 (FO putus - Skor 12), R09 (Hardware failure - Skor 12), R10 (Ketiadaan log SLA - Skor 12).

---

### 👤 RADITYA YUDIANTO (Bab III.4 & Penutup) : Total 2 Slide

🔹 **Slide 10: Strategi Mitigasi Risiko: Pengamanan Preventif MEP & Pemulihan DRP**

- Pilar 1 - Pengamanan Preventif MEP (Menuju Strata 2 SNI 8799):
  - Kelistrikan: Pengadaan panel Automatic Transfer Switch (ATS) mandiri ruang server dan sensor daya IoT (peringatan dini Telegram/WhatsApp).
  - Tata Udara: Pengadaan unit Precision Air Conditioning (PAC) bertahap (suhu 18°C-27°C, RH 40%-60% ASHRAE TC 9.9) dan penataan koridor lorong dingin (_cold aisle containment_) tirai PVC.
  - Keselamatan Fisik: Penggantian APAR bubuk kimia dengan gas pemadam ramah elektronik (_Clean Agent_ FM-200/Novec) + sensor aspirasi asap VESDA dan akses pintu RFID/biometrik.
- Pilar 2 - Strategi Pemulihan & Tata Kelola (NIST SP 800-34):
  - Aturan Pencadangan 3-2-1: 3 salinan data, 2 media berbeda (disk lokal & NAS), 1 salinan terenkripsi di luar gedung (integrasi cloud / Pusat Data Nasional PDN).
  - Formalisasi Tim DRP (Incident Commander, Network Lead, System/DBA Lead, Helpdesk Lead) dan penyusunan _Disaster Recovery Runbook_ teknis.

🔹 **Slide 11: Roadmap Implementasi Bertahap & Kesimpulan Progres ETS**

- Peta Jalan Perbaikan Berkelanjutan (Tabel 3.14):
  - Jangka Pendek (1 - 3 Bulan / Low Cost High Impact): Pengesahan dokumen DRP, pembentukan SK Tim Tanggap Darurat, backup off-site harian, dan pelaksanaan simulasi _Tabletop Exercise_ perdana.
  - Jangka Menengah (3 - 6 Bulan): Instalasi panel ATS mandiri, sensor lingkungan IoT, tirai cold aisle, dan APAR clean agent.
  - Jangka Panjang (6 - 12 Bulan): Peremajaan sistem pendingin presisi (PAC), sertifikasi Strata 2 SNI 8799, dan integrasi DRC eksternal / PDN.
- Kesimpulan Progres:
  - Analisis inventarisasi aset, 12 ancaman, 12 kerentanan (Strata 1), dan 12 matriks risiko telah tuntas dan tervalidasi fakta lapangan.
  - Kelompok 4 siap melanjutkan ke tahap pengujian simulasi _Tabletop Exercise_ dan pengesahan Berita Acara bersama pihak mitra UPA TIK ITK.
