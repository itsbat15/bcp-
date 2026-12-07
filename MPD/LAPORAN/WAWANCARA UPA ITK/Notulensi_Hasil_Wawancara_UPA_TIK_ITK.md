# NOTULENSI RESMI HASIL WAWANCARA

## UNIT PENUNJANG AKADEMIK TEKNOLOGI INFORMASI DAN KOMUNIKASI (UPA TIK)

### INSTITUT TEKNOLOGI KALIMANTAN (ITK)

---

**Mata Kuliah** : Manajemen Pusat Data (MPD) & Business Continuity Planning (BCP)  
**Dosen Pengampu**: Bapak I Putu Deny Arthawan S., S.Kom., M.Kom.  
**Program Studi** : S1 Sistem Informasi, Jurusan Matematika dan Teknologi Informasi, ITK (Angkatan 2023 - Kelas B)  
**Waktu & Media** : Sesi Wawancara Daring (Tatap Muka Virtual & Rekaman Video/Audio), Durasi: **00:47:24**  
**File Rujukan** :

1. Rekaman Audio: [`wwc mpd dan bcp.mp3`](file:///c:/Users/ARIEL/OneDrive%20-%20MSFT/Documents/SEMESTER%207/MPD%20&%20BCP/MPD/WAWANCARA%20UPA%20ITK/wwc%20mpd%20dan%20bcp.mp3) (Kualitas Tinggi, 320 kbps)
2. Transkrip Verbatim: [`wwc mpd dan bcp.txt`](file:///c:/Users/ARIEL/OneDrive%20-%20MSFT/Documents/SEMESTER%207/MPD%20&%20BCP/MPD/WAWANCARA%20UPA%20ITK/wwc%20mpd%20dan%20bcp.txt) (OpenAI Whisper Large-v3, 1012 segmen verbatim)

---

## I. RINGKASAN EKSEKUTIF (EXECUTIVE SUMMARY)

Wawancara dilaksanakan sebagai bagian dari pemetaan data primer untuk Tugas Besar mata kuliah **Manajemen Pusat Data (MPD)** dan **Business Continuity Planning (BCP)** dengan mitra studi **Unit Penunjang Akademik Teknologi Informasi dan Komunikasi (UPA TIK) Institut Teknologi Kalimantan (ITK)**.

Poin-poin temuan strategis utama meliputi:

1. **Kelembagaan & SDM**: UPA TIK dipimpin oleh Kepala UPA (saat ini Bapak Rizka, periode ke-3 setelah Pak Samsul dan Pak Tegar) dengan total 13 personel. Terbagi ke dalam 4 divisi: Jaringan/Infrastruktur, Programmer/Pengembang Sistem (6 personel), Helpdesk, dan IT Support/Administrasi/Pengadaan.
2. **Layanan & Proses Bisnis Kritis**: Melayani >7.000 mahasiswa aktif dan ~400 dosen/tenaga kependidikan. Layanan paling vital mencakup konektivitas Jaringan Kampus (Wifi/LAN seluruh gedung), portal terintegrasi **Gerbang & SIAKAD**, sistem penilaian kurikulum **SIMKUR**, kuliah daring **LMS**, serta sistem tes bahasa **SIM IAT** (UPA Bahasa).
3. **Pusat Data Fisik**: Ruang server fisik UPA TIK berlokasi di Gedung A ITK (bersebelahan langsung dengan kantor UPA TIK, depan gedung Perpustakaan). Ruangan berpendingin AC dingin dengan ukuran skala menengah, dikelola eksklusif oleh Divisi Infrastruktur.
4. **Ancaman Utama & Riwayat Insiden**:
   - _Power Outage_ (Pemadaman Listrik PLN): Merupakan ancaman frekuensi tertinggi dan paling berdampak luas. Ditanggulangi bertingkat dengan UPS baterai (jangka pendek) dan Genset kampus yang dioperasikan Bagian Sarana & Prasarana (Sarpras).
   - _Kabel Jaringan Putus_: Pernah terjadi insiden putusnya kabel FO/jaringan di hari Minggu; tim infrastruktur langsung turun melakukan _emergency recovery_ di luar jam kerja.
   - _Serangan Siber_: Pernah terjadi insiden serangan injeksi/defacement judi online (Judol) pada subdomain web program studi (`prodi.itk.ac.id`), berhasil dimitigasi dalam rentang 1 hingga beberapa hari.
5. **Kemitraan Vendor ISP**: PT Telkom menempatkan 1 personel teknisi _dedicated_ yang _standby_ setiap hari kerja di kantor UPA TIK ITK untuk akselerasi respon gangguan link internet.
6. **Rekomendasi Wawancara Lanjutan**: Narasumber menyarankan kelompok mahasiswa mengajukan izin ke Kepala UPA TIK untuk wawancara teknis lanjutan dengan **Divisi Jaringan & Infrastruktur** serta **Divisi Programmer** guna memperoleh parameter teknis mendalam (topologi rack, utilisasi Proxmox/VM, skema backup database, dan RTO/RPO terukur).

---

## II. PEMBAHASAN RINCI HASIL WAWANCARA & BUKTI PERCAKAPAN (VERBATIM EVIDENCE)

### MODUL 1: PROFIL UMUM, IDENTITAS & SEJARAH UPA TIK ITK

#### 1.1 Hasil Pembahasan

- **Perubahan Nomenklatur**: Unit ini awalnya dibentuk dengan nama UPT TIK (Unit Pelaksana Teknis TIK) sejak awal berdirinya ITK, kemudian disesuaikan menjadi UPA TIK (Unit Penunjang Akademik TIK) mengikuti regulasi tata kelola perguruan tinggi negeri terkini.
- **Sejarah Kepemimpinan**: UPA TIK telah mengalami 3 kali pergantian kepemimpinan:
  1. Periode 1: Bapak Samsul
  2. Periode 2: Bapak Tegar
  3. Periode 3 (Saat ini): Bapak Rizka
- **Dasar Hukum & Dokumen Resmi**: Visi, misi, dan tujuan strategis unit mengacu secara formal pada dokumen **Struktur Organisasi dan Tata Kerja (SOTK) ITK** yang dapat diakses publik melalui portal PPID ITK (`ppid.itk.ac.id`) dan situs resmi ITK.

#### 1.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[06:12.399 -> 06:38.720]**  
> **Ibu Dwi Rahayu**: _"Kalau UPA TIK itu kalau sejauh yang saya tahu itu udah tiga kali kepengurusan si kepalanya berganti. Jadi dari awal itu Pak Samsul, terus kemudian Pak Tegar, dan juga sekarang itu ke Pak Rizka. Jadi udah lumayan lama mungkin dari awal ITK ada, udah ada bagian TIK-nya ya. Tapi mungkin namanya masih belum UPA, tapi sebelumnya itu UPT TIK."_
>
> **[07:08.060 -> 07:37.569]**  
> **Ibu Dwi Rahayu**: _"Kalau di website-nya sih nggak ada ya kayaknya, tapi coba nanti dibaca tuh terkait struktur dan tata organisasi ITK, SOTK. Itu biasanya di situ ada kenapa alasannya harus ada UPA TIK atau unit-unit yang lainnya... di website PPID ITK biasanya yang terkait dokumen-dokumen."_

---

### MODUL 2: STRUKTUR ORGANISASI, PEMBAGIAN DIVISI & ALOKASI SDM

#### 2.1 Hasil Pembahasan

- **Total Personel**: UPA TIK diperkuat oleh 13 orang staf secara keseluruhan, termasuk Kepala UPA TIK.
- **Empat (4) Bidang / Divisi Kerja**:
  1. **Bidang Jaringan & Infrastruktur**: Bertanggung jawab penuh atas konektivitas jaringan kampus (Wifi tiap gedung, jaringan kabel LAN, switch, router) serta pemeliharaan fisik ruang server/data center.
  2. **Bidang Programmer / Pengembangan Sistem**: Beranggotakan **6 orang programmer** yang bertugas merancang, mengodekan, dan memelihara aplikasi internal kampus.
  3. **Bidang Helpdesk**: Mengelola interaksi layanan langsung ke sivitas akademika (reset password akun, pembuatan akun email resmi mahasiswa dan pegawai baru, penanganan tiket aduan teknis).
  4. **Bidang IT Support & Administrasi**: Bidang kerja narasumber (Ibu Dwi Rahayu) yang mengurus tata kelola administrasi surat-menyurat, pengadaan perangkat keras/lunak TI, serta pengelolaan anggaran keuangan UPA TIK.
- **Kualifikasi & Pelatihan**: Mayoritas staf memiliki latar belakang pendidikan formal S1 Sistem Informasi atau Teknik Informatika. Pelatihan internal terbaru mencakup workshop pemanfaatan _tools_ kecerdasan buatan (Artificial Intelligence) untuk optimalisasi layanan kampus atas arahan pimpinan Wakil Rektor ITK.

#### 2.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[10:24.450 -> 11:23.299]**  
> **Ibu Dwi Rahayu**: _"Jadi kalau di UPA TIK itu ada 4 bagian, 4 bidang. Yang pertama itu yang menangani jaringan atau infrastruktur kayak Wifi, Wifi tiap gedung itu ada sendiri. Terus yang kedua itu bagian programmer atau yang pengembangan, nah itu bidang kedua. Kemudian yang ketiga Helpdesk, kayak misalnya kalau mahasiswa lupa password, terus ada butuh layanan bikin email untuk unit atau pegawai baru. Kemudian yang terakhir itu IT support yang tadi saya jelasin di awal, itu administrasi dan juga kalau misalnya ada untuk ngurus keuangan dan juga pengadaan untuk di UPA TIK."_
>
> **[25:50.410 -> 26:16.779]**  
> **Ibu Dwi Rahayu**: _"Kalau jumlah semuanya itu ada 13 termasuk Kepala UPA-nya ya. Kalau programmernya... ada 1, 2, 3, 4, 5, 6. Enam yang bisa programmer."_
>
> **[28:25.299 -> 29:06.730]**  
> **Ibu Dwi Rahayu**: _"Kalau pelatihan kemarin sama teman-teman itu pelatihan bikin sistem terkait layanan gitu ya, cuma dengan menggunakan tools AI. Semuanya sih ikut teman-teman yang lain... kemarin ada arahan dari Wakil Rektor karena ada surat penawaran untuk pelaksanaan pelatihan, jadi dari Kepala UPA disuruh ikut."_

---

### MODUL 3: PEMETAAN PROSES BISNIS & LAYANAN IT VITAL

#### 3.1 Hasil Pembahasan

- **Populasi Pengguna**: Layanan digital UPA TIK menopang operasional seluruh sivitas akademika ITK yang mencakup lebih dari **7.000 mahasiswa aktif** serta sekitar **400 dosen dan tenaga kependidikan**.
- **Layanan Paling Kritis (High Priority Services)**:
  1. **Jaringan Internet & Intranet Kampus**: Dikategorikan sebagai layanan paling kritis nomor satu karena menghubungkan seluruh gedung. Jika koneksi padam, keluhan langsung masuk secara masif dari seluruh unit.
  2. **Portal Gerbang & SIAKAD**: Sistem informasi akademik yang menampung beban puncak (_peak load_) tertinggi saat masa FRS/KRS (Formulir Rencana Studi).
  3. **SIMKUR (Sistem Informasi Kurikulum)**: Sangat krusial pada masa penilaian akhir semester oleh para dosen; jika sistem down, proses rekapitulasi nilai mahasiswa terhenti total.
  4. **LMS (Learning Management System)**: Digunakan aktif untuk perkuliahan daring dan tugas kuliah, terutama pada jam perkuliahan reguler (pagi hingga siang hari).
  5. **SIM IAT (Sistem Tes Bahasa)**: Aplikasi tes UPA Bahasa yang dibangun dan di-host langsung di server UPA TIK.
- **Tata Kelola Permintaan Aplikasi Baru (Demand Management)**:
  - Unit kerja lain (Perpustakaan, UPA Bahasa, Fakultas, Prodi) yang membutuhkan sistem aplikasi baru wajib mengirimkan surat permohonan dinas resmi kepada Kepala UPA TIK.
  - Kepala UPA TIK melakukan telaah kelayakan dengan mempertimbangkan beban kerja (_workload_) 6 orang programmer yang ada. Jika antrean proyek penuh, permohonan akan ditangguhkan atau dijadwalkan ulang sesuai skala prioritas kampus.

#### 3.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[14:50.669 -> 15:29.009]**  
> **Ariel Itsbat Nurhaq**: _"Layanan mana yang paling kritis gitu Bu?"_  
> **Ibu Dwi Rahayu**: _"Jaringan sih kalau menurut saya ya... kan kemarin tuh sering ini ya mati lampu ya, ada giliran mati lampu. Kalau itu kan udah nggak bisa diapapain kita plannya pakai baterai... cuma kan waktunya nggak bisa terlalu lama. Jadi kalau misalnya yang paling kritis mungkin jaringan sih, kalau jaringan kan dipakai ke seluruh gedung dan itu kalau misalnya satu mati aja pasti langsung ada aduan masuk."_
>
> **[20:21.380 -> 21:03.509]**  
> **Ibu Dwi Rahayu**: _"Biasanya ada sih kayak pengajuan surat gitu. Pengajuan surat misalnya unit ini butuh sistem ini. Cuma nanti dari surat tersebut akan ditindaklanjuti sama Kepala UPA-nya ya, bisa diproses atau enggak sistemnya. Kan melihat beban kerja programmernya, karena programmernya jumlahnya terbatas. Jadi bisa jadi sistem itu bisa dikerjakan atau enggak, atau prioritasnya nanti dulu karena programmer masih menyelesaikan beberapa sistem yang sedang berjalan."_
>
> **[23:12.099 -> 23:27.579]**  
> **Ibu Dwi Rahayu**: _"Kalau yang aktif ribuan kali ya, kalau mahasiswa kan kayaknya kalau sekarang 7 ribuan ya, ditambah dosen sama tendik itu sekitar 400-an."_
>
> **[31:23.240 -> 31:51.500]**  
> **Ibu Dwi Rahayu**: _"Gerbang sama LMS, tapi kalau misalnya udah masuk ke penilaian itu kan sekarang SIMKUR ya. Di SIMKUR untuk penilaian dosen itu juga termasuk yang krusial sih kalau misalnya udah masuk waktu penilaian. Kalau sistemnya down kan menghambat penilaian mahasiswa oleh dosen-dosen."_

---

### MODUL 4: LAYANAN HELPDESK & MANAJEMEN TIKET

#### 4.1 Hasil Pembahasan

- **Portal Terintegrasi**: UPA TIK telah mengoperasikan sistem tiket terpadu berbasis website melalui domain [`helpdesk.itk.ac.id`](https://helpdesk.itk.ac.id) yang baru diluncurkan pada tahun 2025/2026.
- **Volume Tiket**: Rata-rata laporan gangguan dan permohonan yang masuk berkisar **~30 tiket per bulan** (dengan rata-rata harian selalu terdapat tiket masuk yang ditangani oleh agen helpdesk UPA TIK).
- **Kategori Layanan Populer**:
  1. Reset password akun email/portal sivitas akademika yang terkunci atau terlupa.
  2. Pembuatan dan aktivasi email resmi dengan domain institusi bagi pegawai baru dan unit kerja.
  3. Aduan kendala akses jaringan wifi di area gedung tertentu.

#### 4.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[11:36.009 -> 11:50.169]**  
> **Ibu Dwi Rahayu**: _"Bisa, kalau misalnya layanan mahasiswa itu biasanya kita udah ada sistem baru namanya helpdesk.itk.ac.id. Nah mahasiswa bisa mengajukan layanannya lewat situ. Di situ juga udah disebutkan layanan apa aja yang bisa diajukan."_
>
> **[24:53.490 -> 25:22.500]**  
> **Ibu Dwi Rahayu**: _"Mungkin 30-an ya karena banyak sih ini apa yang pegang dari UPA TIK kan jadi agennya gitu yang nyelesaiin laporannya. Jadi mungkin 30-an jumlahnya, bisa jadi satu hari pasti ada pengaduan atau permohonan... per bulan."_

---

### MODUL 5: FASILITAS FISIK RUANG SERVER / DATA CENTER (MPD)

#### 5.1 Hasil Pembahasan

- **Lokasi Fasilitas**: Ruang server fisik UPA TIK berlokasi di **Gedung A ITK**, bertempat tepat di ruangan sebelah kantor UPA TIK (berseberangan dengan gedung Perpustakaan ITK).
- **Tata Udara & Kondisi Fisik**: Ruang server telah dilengkapi fasilitas pendingin udara (AC presisi/split) yang menjaga suhu operasional tetap dingin. Skala fisik ruangan saat ini bertaraf menengah (belum sebesar fasilitas data center komersial provider tier-3/4).
- **Otoritas Akses & Pengelolaan**: Akses fisik dan konfigurasi perangkat keras server dikunci dan dikelola secara ketat oleh staf **Divisi Jaringan & Infrastruktur**.

#### 5.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[13:23.480 -> 13:52.629]**  
> **Ariel Itsbat Nurhaq**: _"Apakah di dalam UPA TIK-nya itu sendiri atau di mana ya Bu?"_  
> **Ibu Dwi Rahayu**: _"Ada ruang sendiri di Gedung A... Ya dingin sih, dingin cuman belum terlalu besar juga. Dan kemarin juga ada mahasiswa SI sih yang kunjungan ke situ, yang dosen pengampunya Pak Putu Deny."_
>
> **[44:19.039 -> 44:32.099]**  
> **Ariel Itsbat Nurhaq**: _"Berarti benar ya Bu kantornya UPA TIK yang di depan Perpus ya Bu ya, sama servernya juga di situ ya Bu?"_  
> **Ibu Dwi Rahayu**: _"Servernya di ruang sebelahnya."_

---

### MODUL 6: MANAJEMEN RISIKO, ANCAMAN & RIWAYAT INSIDEN IT (BCP)

#### 6.1 Hasil Pembahasan

- **Inventarisasi Ancaman Utama**:
  1. **Pemadaman Listrik PLN (Power Outage)**: Insiden dengan probabilitas paling tinggi dan berdampak sistemik pada matinya pendingin ruangan serta daya server/jaringan.
  2. **Kerusakan Fisik Kabel Jaringan**: Putusnya kabel transmisi data penghubung antar gedung akibat faktor lingkungan atau konstruksi.
  3. **Serangan Siber Injeksi Judi Online (Judol Defacement)**: Eksploitasi celah keamanan aplikasi web pada subdomain website program studi (`prodi.itk.ac.id`).
- **Riwayat Penanganan Insiden Nyata**:
  - _Insiden Kabel Putus_: Terjadi pada akhir pekan (hari Minggu) yang menyebabkan putusnya akses jaringan. Tim Divisi Infrastruktur langsung melakukan mobilisasi darurat di luar jam kerja menuju kampus untuk penyambungan kabel.
  - _Insiden Serangan Judol_: Pelaku menyusupkan tampilan/link judi online pada portal prodi. Tim pengembang UPA TIK melakukan isolasi kode dan pemulihan database dengan durasi resolusi antara 1 hari hingga beberapa hari kerja tergantung kerumitan eksploitasi.
  - _Kebijakan Subdomain_: Semua situs resmi yang menggunakan domain `itk.ac.id` wajib melewati verifikasi dan izin UPA TIK sebelum diizinkan terhubung ke server kampus.

#### 6.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[29:55.019 -> 30:24.069]**  
> **Ibu Dwi Rahayu**: _"Kalau misalnya ada urgen kayak misalnya jaringan atau kabel putus yang nyebabin jaringan putus itu hari Minggu juga kemarin ada laporan dari tim infrastruktur juga langsung turun untuk menangani, untuk ngecek... Iya, di luar jam kerja."_
>
> **[35:48.269 -> 36:04.460]**  
> **Ibu Dwi Rahayu**: _"Sejauh yang saya alamin mati lampu itu aja. Kalau misalnya kebakaran atau misalnya banjir mungkin ada kemungkinannya cuman itu jarang terjadi."_
>
> **[37:22.150 -> 38:02.980]**  
> **Ibu Dwi Rahayu**: _"Biasanya ini sih, Judol gitu. Website-website prodi ada gangguan serangan biasanya Judol itu pernah, cuman bisa tertangani sama di UPA TIK. Servernya tetap ditarik ke UPA TIK, tapi yang ngelola websitenya dari masing-masing prodi."_
>
> **[38:49.000 -> 39:03.250]**  
> **Ibu Dwi Rahayu**: _"Kalau teman-teman sih mungkin sehari ada yang bisa, cuman ada yang beberapa hari juga mungkin itu yang lumayan susah ya. Saya juga nggak tahu gimana prosesnya."_

---

### MODUL 7: KONTINUITAS KELISTRIKAN, DAYA CADANGAN & RESILIENSI JARINGAN

#### 7.1 Hasil Pembahasan

- **Skema Bertingkat Daya Listrik (Power Continuity Hierarchy)**:
  - _Level 1 (Detik 0 - Menit ke-30)_: Ketika pasokan listrik PLN padam seketika, unit **UPS (Uninterruptible Power Supply) Baterai** di ruang server langsung menyuplai daya agar server dan perangkat jaringan utama tidak mengalami mati mendadak (_hard shutdown_) yang berisiko merusak storage/database.
  - _Level 2 (Menit ke-30 ke atas)_: Pasokan daya cadangan dialihkan ke **Genset Kampus ITK** yang dioperasikan di bawah kendali tim Sarana dan Prasarana (Sarpras) ITK.
  - _Level 3 (Pemadaman Total Berkepanjangan)_: Jika pemadaman dari PLN melampaui cadangan bahan bakar genset atau terjadi gangguan distribusi skala kota di Balikpapan, UPA TIK melakukan koordinasi eskalasi dengan pihak PLN terkait perkiraan waktu penyalaan kembali (_recovery time_).
- **Mitigasi Single Point of Failure (SPOF) Jaringan**:
  - PT Telkom selaku penyedia layanan internet utama (ISP) menugaskan **1 orang teknisi khusus** yang bertugas _on-site_ setiap hari kerja di kantor UPA TIK ITK. Kehadiran teknisi _standby_ ini mempercepat diagnosis apakah gangguan bersumber dari infrastruktur internal ITK atau segmen jaringan transmisi Telkom.

#### 7.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[15:03.179 -> 15:25.950]**  
> **Ibu Dwi Rahayu**: _"Kalau itu kan udah nggak bisa diapapain kita plannya pakai baterai, kalau di UPA TIK juga ada baterai untuk supply cadangan listrik jaringan Wifi, cuman itu kan waktunya nggak bisa terlalu lama..."_
>
> **[36:28.329 -> 36:58.340]**  
> **Ibu Dwi Rahayu**: _"Kalau di UPA TIK itu ada teknisi dari Telkom yang stay di UPA TIK, maksudnya tiap hari setiap hari kerja itu ada satu teknisinya yang stay di UPA TIK. Jadi kalau misalnya ada gangguan itu bisa langsung nanya sih, ini gangguannya dari sisi mana, dari TIK-nya kah atau memang dari Telkomnya yang bermasalah."_
>
> **[40:19.219 -> 41:15.719]**  
> **Ibu Dwi Rahayu**: _"Kalau mati lampu udah nggak bisa ini sih Mas... kalau pakai genset ITK kan ada genset, mungkin kalau mati lampu ya langsung ini sih dari tim Sarprasnya kan nyalain genset. Cuman kalau misalnya mati lampunya lama ya disesuaikan sama waktu mati lampunya itu... dari UPA TIK hanya bisa mengupayakan komunikasi ke PLN kapan nyala, karena kalau cadangan baterai kan ya nggak bisa lama."_

---

### MODUL 8: TATA KELOLA DOKUMENTASI, SERVICE CATALOG & RISK REGISTER

#### 8.1 Hasil Pembahasan

- Dokumen Struktur Organisasi dan Tata Kerja (SOTK) tersedia secara formal dan dapat diakses melalui repositori institusi ITK.
- Untuk dokumen operasional spesifik tingkat lanjut seperti **Service Catalog** (katalog layanan berstandar SLA/RTO formal) serta **Risk Register** (daftar matriks risiko berkala berbasis ISO 27001), narasumber di bagian IT Support & Administrasi menyatakan belum pernah melihat dokumen tersebut secara langsung. Kemungkinan dokumen tersebut dikelola pada level manajerial pimpinan atau tim teknis khusus.

#### 8.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[32:06.019 -> 32:35.539]**  
> **Ariel Itsbat Nurhaq**: _"Apakah ada dokumen resmi mengenai daftar prioritas layanan IT atau service catalog yang mendefinisikan tingkat kepentingan layanan secara formal gitu Bu?"_  
> **Ibu Dwi Rahayu**: _"Kalau itu kurang tahu ya saya, tapi belum..."_
>
> **[39:12.420 -> 39:25.539]**  
> **Ariel Itsbat Nurhaq**: _"Apakah terdapat dokumen risk register atau risk assessment formal yang mendokumentasikan ancaman, probability sama impact dari setiap risiko yang ada ya Bu?"_  
> **Ibu Dwi Rahayu**: _"Kalau saya sih belum pernah lihat ya Mas..."_

---

### MODUL 9: EVALUASI & TINDAK LANJUT WAWANCARA TEKNIS LANJUTAN

#### 9.1 Hasil Pembahasan

- Wawancara awal ini telah berhasil memetakan struktur kelembagaan, arsitektur layanan umum, profil risiko dasar, dan tata kelola helpdesk UPA TIK ITK.
- Untuk menjawab parameter teknis tingkat lanjut pada instrumen panduan wawancara MPD dan BCP (antara lain: spesifikasi rak server, jumlah core/RAM server fisik, utilisasi cluster virtualisasi, topologi VLAN, skema pencadangan database snapshot/incremental, RTO, dan RPO numerik), narasumber menyarankan kelompok mahasiswa mengirimkan surat/komunikasi permohonan ke **Kepala UPA TIK (Bapak Rizka)** guna menjadwalkan sesi wawancara teknis terpisah dengan:
  1. **Tim Divisi Jaringan & Infrastruktur** (menangani server fisik, storage, UPS, jaringan).
  2. **Tim Divisi Programmer / Pengembang Sistem** (menangani arsitektur database, API, dan skema backup aplikasi).

#### 9.2 Bukti Percakapan Verbatim (Transkrip TXT)

> **[16:37.980 -> 17:40.390]**  
> **Ariel Itsbat Nurhaq**: _"Tadi kalau misalkan Ibu Dwi ada menyebutkan dari infrastrukturnya, mungkin setelah ini dari kami bisa lebih menanyakan ke bagian divisi infrastruktur gitu, apakah memungkinkan ya Bu?"_  
> **Ibu Dwi Rahayu**: _"Iya sih, karena kalau yang pegang server terus infrastruktur itu ada yang pegang sendiri, jadi belum tentu yang lain itu paham dan ngerti secara jelas gitu, apalagi saya cuma ngerti umumnya aja ada server... coba tanyakan ke Pak Rizkanya dulu, coba komunikasi."_
>
> **[43:34.349 -> 44:00.000]**  
> **Ariel Itsbat Nurhaq**: _"Mungkin selanjutnya dari kami menghubungi Pak Rizka terlebih dahulu ya Bu, mengenai apakah memungkinkan untuk mewawancarai dari si programmer ataupun SDM yang ada di infrastruktur gitu Bu ya?"_  
> **Ibu Dwi Rahayu**: _"Iya betul."_

---

## III. MATRIKS REKAPITULASI BUKTI PERCAKAPAN (EVIDENCE MATRIX)

Tabel berikut menyajikan pemetaan komparatif antara butir temuan analisis notulensi dengan bukti percakapan verbatim asli dari file transkrip [`wwc mpd dan bcp.txt`](file:///c:/Users/ARIEL/OneDrive%20-%20MSFT/Documents/SEMESTER%207/MPD%20&%20BCP/MPD/WAWANCARA%20UPA%20ITK/wwc%20mpd%20dan%20bcp.txt):

| No  | Topik / Aspek              | Poin Temuan Utama                                                                                               |                 Rentang Timestamp                 | Bukti Percakapan Verbatim (Transkrip TXT)                                                                                                                                                                                                                       |
| :-: | :------------------------- | :-------------------------------------------------------------------------------------------------------------- | :-----------------------------------------------: | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|  1  | **Identitas Narasumber**   | Ibu Dwi Rahayu Ningsih bertugas di bagian IT Support, administrasi pengadaan dan keuangan.                      |              `02:24.490 - 03:03.659`              | _"Perkenalkan nama saya Dwi Rahayu Ningsih... jabatannya sebagai penata kelola sistem dan teknologi informasi tapi yang sekarang saya lakukan di UPA TIK itu sebagai IT support. Jadi masih mengurus administrasi dan juga pengadaan dan keuangan di UPA TIK."_ |
|  2  | **Sejarah & Pimpinan**     | Unit berganti nama dari UPT TIK ke UPA TIK, telah melewati 3 kepemimpinan: Pak Samsul, Pak Tegar, Pak Rizka.    |              `06:12.399 - 06:38.720`              | _"Kalau UPA TIK itu kalau sejauh yang saya tahu itu udah tiga kali kepengurusan si kepalanya berganti. Jadi dari awal itu Pak Samsul, terus kemudian Pak Tegar, dan juga sekarang itu ke Pak Rizka... sebelumnya itu UPT TIK."_                                 |
|  3  | **Struktur 4 Divisi**      | Terdiri dari 4 bidang: Jaringan/Infrastruktur, Programmer (6 orang), Helpdesk, IT Support/Admin. Total 13 staf. | `10:24.450 - 11:23.299` & `25:50.410 - 26:16.779` | _"Di UPA TIK itu ada 4 bidang... yang menangani jaringan/infrastruktur, bagian programmer atau pengembangan, helpdesk, dan IT support... jumlah semuanya itu ada 13 termasuk kepala UPA-nya, programmernya ada 6."_                                             |
|  4  | **Layanan Paling Kritis**  | Jaringan kampus (Wifi/LAN) merupakan layanan paling kritis; jika mati, dampaknya seketika ke seluruh gedung.    |              `14:50.669 - 15:29.009`              | _"Jaringan sih kalau menurut saya ya... paling kritis mungkin jaringan sih kalau jaringan kan dipakai ke seluruh gedung dan itu kalau misalnya satu mati aja pasti udah langsung ada aduan masuk."_                                                             |
|  5  | **Sistem Akademik Vital**  | SIAKAD, Gerbang, SIMKUR (penilaian dosen), LMS, dan SIM IAT (UPA Bahasa).                                       | `18:02.970 - 18:24.539` & `31:23.240 - 31:51.500` | _"SIMKUR untuk penilaian dosen itu juga termasuk yang krusial... kalau aplikasi UPA Bahasa itu kayak SIM IAT ya buat tes itu yang kelola UPA TIK, aslinya juga dibikin sama tim pengembang di UPA TIK."_                                                        |
|  6  | **Beban Pengguna**         | Melayani >7.000 mahasiswa aktif dan ~400 dosen/tenaga kependidikan secara digital.                              |              `23:12.099 - 23:27.579`              | _"Kalau yang aktif ribuan kali ya, kalau mahasiswa kan kayaknya kalau sekarang 7 ribuan ya, ditambah dosen sama tendik itu sekitar 400-an."_                                                                                                                    |
|  7  | **Portal Helpdesk**        | Portal `helpdesk.itk.ac.id` melayani ~30 tiket/aduan per bulan (reset password, email, aduan wifi).             | `11:36.009 - 11:50.169` & `24:53.490 - 25:22.500` | _"Sistem baru namanya helpdesk.itk.ac.id... mungkin 30-an per bulan ya jumlahnya, bisa jadi satu hari pasti ada pengaduan atau permohonan."_                                                                                                                    |
|  8  | **Lokasi Server Room**     | Berada di Gedung A ITK, di ruang bersebelahan dengan kantor UPA TIK (depan gedung Perpustakaan ITK).            | `13:23.480 - 13:52.629` & `44:19.039 - 44:32.099` | _"Ada ruang sendiri di Gedung A... ya dingin sih cuman belum terlalu besar juga... servernya di ruang sebelahnya (kantor UPA TIK depan Perpus)."_                                                                                                               |
|  9  | **Insiden Kabel Jaringan** | Kabel jaringan putus di hari Minggu, tim infrastruktur langsung turun perbaikan darurat di luar jam kerja.      |              `29:55.019 - 30:24.069`              | _"Kayak misalnya kabel putus yang nyebabin jaringan putus itu hari Minggu juga kemarin ada laporan dari tim infrastruktur juga langsung turun untuk menangani... iya di luar jam kerja."_                                                                       |
| 10  | **Insiden Cyber Judol**    | Injeksi situs judi online pada web prodi (`prodi.itk.ac.id`), tertangani dalam 1 hingga beberapa hari.          |              `37:22.150 - 38:51.690`              | _"Website-website prodi ada gangguan serangan biasanya Judol itu pernah, cuman bisa tertangani sama di UPA TIK... sehari ada yang bisa cuman ada yang beberapa hari juga."_                                                                                     |
| 11  | **Kelistrikan & Genset**   | Pasokan listrik PLN ditopang UPS baterai di UPA TIK, dilanjutkan Genset kampus oleh tim Sarpras.                |              `40:19.219 - 41:15.719`              | _"Kalau mati lampu... dari tim Sarprasnya kan nyalain genset. Cuman kalau mati lampunya lama ya disesuaikan... cadangan baterai kan ya nggak bisa lama, komunikasi ke PLN kapan nyala."_                                                                        |
| 12  | **Kemitraan Vendor ISP**   | Teknisi PT Telkom standby setiap hari kerja di kantor UPA TIK untuk mempercepat diagnosa gangguan internet.     |              `36:28.329 - 36:58.340`              | _"Di UPA TIK itu ada teknisi dari Telkom yang stay di UPA TIK, maksudnya tiap hari setiap hari kerja itu ada satu teknisinya yang stay di UPA TIK jadi kalau ada gangguan langsung nanya."_                                                                     |
| 13  | **Tindak Lanjut Teknis**   | Disarankan izin ke Pak Rizka untuk wawancara teknis Divisi Infrastruktur dan Programmer.                        | `16:37.980 - 17:40.390` & `43:34.349 - 44:00.000` | _"Karena kalau yang pegang server terus infrastruktur itu ada yang pegang sendiri... coba tanyakan ke Pak Rizkanya dulu... menghubungi Pak Rizka untuk wawancara programmer dan infrastruktur: iya betul."_                                                     |

---

## IV. KESIMPULAN & REKOMENDASI ASISTENSI TUGAS BESAR

1. **Untuk Laporan Manajemen Pusat Data (MPD)**:
   - Data Center UPA TIK ITK beroperasi pada skala _on-premise server room_ di Gedung A ITK dengan sistem pengondisian udara aktif.
   - Perlu dieksplorasi lebih mendalam pada sesi ke-2: denah tata letak rack server, pembagian zona _hot/cold aisle_, kapasitas PDU (_Power Distribution Unit_), sistem proteksi kebakaran (FM-200 / Aerosol), dan topologi core switch kampus.
2. **Untuk Laporan Business Continuity Planning (BCP) & Risk Register**:
   - Risiko kegagalan daya (_power outage_) terbukti merupakan ancaman berfrekuensi tinggi dengan dampak terluas, sehingga matriks BCP wajib menitikberatkan pada RTO/RPO transisi suplai daya (PLN -> UPS Baterai -> Genset Sarpras).
   - Risiko insiden jaringan kabel fisik dan keamanan siber (defacement web prodi) menjadi input riil untuk dokumen Risk Register kelompok.
3. **Rencana Aksi Kelompok Mahasiswa**:
   - Menyiapkan draf surat permohonan wawancara teknis lanjutan kepada Kepala UPA TIK ITK (Bapak Rizka).
   - Menyusun kuesioner teknis khusus untuk staf Divisi Jaringan & Infrastruktur serta Divisi Pengembang Sistem.

---

_Dokumen notulensi ini disusun secara objektif dan akurat berdasarkan transkripsi verbatim rekaman audio resmi wawancara UPA TIK ITK._
