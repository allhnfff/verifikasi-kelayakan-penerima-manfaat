# Notulen Rapat

**Topic of Meeting:** Evaluasi Kebutuhan Sistem, Prioritisasi Fitur, dan Koordinasi Pengembangan Proyek BMTZ

## Informasi Meeting

| Keterangan | Informasi |
| --- | --- |
| Rapat | Evaluasi kebutuhan sistem (requirement), penyesuaian modul, prioritisasi fitur, dan koordinasi lintas semester proyek BMTZ |
| Tanggal | Akhir Oktober 2026 (Periode berjalan sesuai pembahasan rapat) |
| Pukul | Malam hari (Durasi rekaman: 53 menit 46 detik) |
| Tempat | Daring melalui Zoom Meeting |
| Notulis | Rahmawati (Rahma) / Tim Project Manager |

## Daftar Hadir

| No | Nama | Peran |
| --- | --- | --- |
| 1 | Pak Andi | Dosen Pengarah / Pembimbing Proyek |
| 2 | Rahma (Rahmawati) | Project Manager (PM) – Semester 5 |
| 3 | Rafli | Project Manager (PM) – Semester 5 |
| 4 | Nabil | Project Manager (PM) – Semester 5 |
| 5 | Akmal | Software Architect (SA) – Semester 5 |
| 6 | Amau (Ama) | Software Architect (SA) – Semester 5 |
| 7 | Riska | Business Analyst (BA) / Anggota Tim – Semester 3 |
| 8 | Sabian | Business Analyst (BA) – Semester 3 |
| 9 | Alif | Business Analyst (BA) & Developer – Semester 3 |
| 10 | Alya | Business Analyst (BA) / Anggota Tim – Semester 3 |
| 11 | Jingga | Anggota Tim – Semester 3 |
| 12 | Aisyah & Destri | Anggota Tim – Semester 3 (Terkait evaluasi modul donasi luring) |
| 13 | Mahasiswa Semester 3 & Semester 5 | Tim Business Analyst, Developer, Software Architect, dan DevOps |
| 14 | Kak Dewi & Bang Nafan (Disebut dalam rapat) | Perwakilan / PIC BMTZ |

## I. Agenda Pembahasan

1. Pembahasan kesepakatan legalitas dokumen Non-Disclosure Agreement (NDA) proyek BMTZ
2. Evaluasi hasil pertemuan awal klien dan penyesuaian pembagian 12 subsistem/kelompok
3. Penyusunan daftar kebutuhan (requirement), skala prioritas fitur, dan estimasi tingkat kesulitan
4. Strategi dan etika komunikasi dengan pihak BMTZ sebagai satu kesatuan tim pengembang
5. Koordinasi alur kerja paralel lintas semester (BA, PM, Software Architect, DevOps, dan Developer)
6. Standarisasi desain antarmuka (template mockup 4 screen utama), persetujuan (approval) PIC, dan penjadwalan rapat gabungan

## II. Target dan Timeline

- Kompilasi daftar modul, fitur end-to-end, dan usulan skala prioritas: diselesaikan di internal tim sebelum hari Senin pagi.
- Pengiriman dokumen daftar fitur dan skala prioritas ke pihak BMTZ: ditargetkan Senin pagi, dengan follow-up pada Senin sore atau paling lambat Selasa pagi.
- Laporan progres (checkpoint) kepada Pak Andi: dijadwalkan pada hari Selasa sore atau Rabu setelah ada tanggapan dari pihak BMTZ.
- Pengerjaan skema database, arsitektur sistem, dan pencicilan coding: dilakukan secara paralel segera setelah draf SRS dan mockup dari BA selesai, tanpa menunggu review klien tuntas.
- Pertemuan evaluasi gabungan (Semester 3 dan Semester 5): dijadwalkan pada hari Rabu pukul 08.00 – 09.30 WIB di Masjid STIMIK.
- Penetapan pembagian kelompok final (reshuffle/merger): ditargetkan selesai pekan depan setelah daftar prioritas fitur dikonfirmasi oleh pihak BMTZ.

## III. Point Pembahasan

### A. Kesepakatan legalitas dan dokumen NDA

- Pembahasan mengenai Non-Disclosure Agreement (NDA) untuk kebutuhan legalitas proyek telah disepakati bersama pihak kampus berdasarkan informasi dari Kak Dewi.
- Mekanisme penandatanganan dokumen NDA (apakah dilakukan per masing-masing kelompok atau diwakili secara terpusat) masih menunggu konfirmasi lebih lanjut dari pihak terkait.

### B. Evaluasi kebutuhan sistem dan penyesuaian 12 subsistem awal

- Daftar 12 kelompok atau subsistem awal yang disusun oleh Pak Andi merupakan draf estimasi berdasarkan diskusi awal selama 1–2 jam bersama BMTZ, sehingga sifatnya tidak kaku dan dapat berubah (misalnya menjadi 10 hingga 20 modul) sesuai kebutuhan riil.
- Beberapa fitur pada rancangan awal diketahui sudah tersedia atau tidak lagi beroperasi di BMTZ, seperti layanan booth offline (donasi luring di pusat perbelanjaan/mall) yang sudah dihentikan operasionalnya serta bagian kepatuhan syariah.
- Pada bagian program yang ditangani kelompok Riska, fitur pendataan biodata tetap diperlukan, sedangkan fitur kalkulator zakat hanya bersifat pelengkap/formalitas (prioritas rendah) karena mayoritas donatur telah menghitung sendiri nominal bantuannya.
- Pada Kelompok 12 (modul relawan dan operasional acara), kebutuhan sistem relawan di BMTZ berbeda dari asumsi awal tim (bukan sekadar pendaftaran relawan bencana atau pembagian zakat umum), sehingga istilah, proses bisnis, serta daftar fiturnya perlu direvisi.
- Kelompok yang modul awalnya dihapus atau berprioritas rendah (seperti modul donasi luring pada kelompok Aisyah dan Destri, maupun kalkulator zakat) akan dialihkan (switch) atau digabungkan (merger) untuk menangani fitur lain yang memiliki prioritas tinggi dan mendesak bagi BMTZ.

### C. Penyusunan skala prioritas dan tingkat kesulitan fitur

- Tim diinstruksikan mengumpulkan daftar kebutuhan (requirement) dan fitur secara menyeluruh dari ujung ke ujung (end-to-end) untuk satu klien BMTZ, kemudian menata ulang pengelompokan modulnya (seperti modul donasi, akuntansi, program, dan marketing).
- Project Manager (Semester 5) bersama Business Analyst (Semester 3) wajib menyusun dua parameter penilaian untuk seluruh fitur, yaitu skala prioritas (Tinggi/Menengah/Rendah atau skala 1–5) dan tingkat kesulitan/beban kerja.
- Penentuan skala prioritas bertujuan memastikan fitur utama yang mendesak dan digunakan setiap hari dikerjakan lebih dahulu. Apabila waktu satu semester menjelang UAS tidak mencukupi, fitur berprioritas rendah dapat dinegosiasikan dengan klien untuk dipangkas (cut) atau ditunda ke tahap kedua.
- Dokumen bersih yang dikirimkan kepada pihak BMTZ hanya mencantumkan daftar modul, fitur, dan usulan skala prioritas untuk dikonfirmasi. Adapun penilaian tingkat kesulitan dan estimasi waktu pengerjaan bersifat rahasia internal (dapur tim) sebagai bahan PM dalam mengelola ekspektasi (manage expectation) klien.

### D. Etika dan strategi komunikasi dengan klien

- Pihak BMTZ tidak memiliki dokumen spesifikasi teknis siap pakai, sehingga tim wajib menyiapkan draf Functional Requirement (FR) dan mockup awal terlebih dahulu sebelum bertemu klien agar diskusi berfokus pada konfirmasi dan validasi, bukan bertanya dari tangan kosong.
- Saat berhadapan dengan BMTZ, seluruh mahasiswa wajib tampil sebagai satu kesatuan tim pengembang (development team). Pembagian 12 kelompok maupun urusan nilai akademik merupakan prosedur internal kampus yang tidak relevan bagi klien dan tidak perlu disebutkan.
- Untuk menghindari kebingungan di pihak klien, perwakilan Project Manager (PM) yang berkomunikasi langsung dengan BMTZ dibatasi maksimal 3 orang dari mahasiswa Semester 5.
- Frekuensi permintaan rapat dengan klien harus diminimalkan agar tidak mengganggu jam kerja mereka. Apabila diperlukan rapat konfirmasi setelah dokumen dikirimkan, durasi pertemuan dibatasi maksimal 1 jam, serta wajib direkam (record), ditranskrip, dan dibuatkan notulensi.

### E. Pembuatan mockup dan standarisasi 4 template screen utama

- Pembuatan mockup tahap awal tidak memerlukan pemrograman (coding), melainkan cukup menampilkan kejelasan kolom data (field) dan alur perpindahan antar-layar (screen flow).
- Agar desain antarmuka seluruh kelompok memiliki keseragaman warna, jenis huruf (font), dan tata letak logo BMTZ, tim harus membuat 4 template screen utama sebagai patokan untuk dimintakan persetujuan (approval) klien terlebih dahulu, yaitu: (1) Login Screen, (2) Homepage setelah login yang memuat menu navigasi, logo, dan tombol logout, (3) Tampilan Tabel (contohnya daftar donatur atau daftar transaksi donasi), serta (4) Tampilan Form Input (contohnya formulir registrasi atau input donasi).
- Setelah keempat template screen awal tersebut disetujui oleh pihak BMTZ, seluruh perancangan layar pada modul-modul lainnya wajib mengikuti standar desain tersebut.

### F. Alur kerja paralel lintas semester (BA, PM, SA, DevOps, dan Developer)

- Seluruh anggota tim lintas semester diwajibkan bekerja secara paralel tanpa saling menunggu dan rutin berkoordinasi di luar jam kuliah menggunakan grup internal Development BMTZ maupun Google Meet.
- Begitu Business Analyst (Semester 3) menyelesaikan draf Software Requirements Specification (SRS) dan mockup awal, Software Architect (Semester 5) harus langsung merancang skema database (tabel), class diagram, dan desain integrasi tanpa menunggu proses review klien selesai. Selanjutnya, Developer (Semester 3) langsung mencicil penulisan kode (coding) begitu skema tabel tersedia.
- Dalam evaluasi progres modul Chatbot (bahasa natural, jeda waktu balasan admin) dan komunikasi donatur, Sabian (BA Semester 3) telah mengirimkan SRS, sehingga Rafli (PM Semester 5) ditugaskan memastikan Akmal (SA Semester 5) segera membaca dokumen tersebut dan menyusun skema database-nya.
- Pada modul Laporan Publik dan Transparansi Dana, Alif (BA/Developer Semester 3) telah menyelesaikan SRS, FR, dan diagram desain, sementara Amau (SA Semester 5) sedang memproses perancangan skema database-nya. Dokumentasi DevOps untuk rencana deployment server juga disusun mengacu pada spesifikasi di dalam SRS.

### G. Persetujuan (approval) dokumen per PIC, repositori kode, dan rapat gabungan

- Permintaan persetujuan (approval) dokumen spesifikasi detail harus diajukan kepada PIC BMTZ yang sesuai dengan pengguna fitur tersebut (misalnya fitur bagian program diajukan kepada Bang Nafan, sedangkan fitur yang digunakan oleh Kak Dewi dikonfirmasikan kepada Kak Dewi).
- Keputusan mengenai jumlah repositori kode (repo) akan ditentukan oleh Pak Andi setelah daftar fitur keseluruhan selesai dipetakan, mengingat sistem belum tentu harus digabung menjadi satu aplikasi tunggal yang terlalu besar.
- Pertemuan evaluasi gabungan antara mahasiswa Semester 3 dan Semester 5 bersama Pak Andi disepakati pada hari Rabu pukul 08.00 – 09.30 WIB di Masjid STIMIK dengan menyiapkan proyektor dan kabel yang telah diuji coba sebelumnya.

## IV. Hasil Diskusi dan Status Kesepakatan

Pembahasan menegaskan perlunya kompilasi ulang daftar modul dan fitur end-to-end BMTZ beserta skala prioritasnya sebagai dasar konfirmasi kepada klien dan penataan ulang (reshuffle) kelompok. Seluruh tim lintas semester (Semester 3 dan Semester 5) diarahkan menerapkan alur kerja paralel mulai dari penyusunan SRS, penyeragaman 4 template screen antarmuka, perancangan skema database dan arsitektur, hingga pencicilan coding, sembari menunggu persetujuan final daftar prioritas fitur dan standar desain antarmuka dari pihak BMTZ.

## V. Tindak Lanjut

| No | Tindak lanjut | Status |
| --- | --- | --- |
| 1 | Mengompilasi ulang daftar modul dan fitur end-to-end BMTZ beserta usulan skala prioritas (tanpa mencantumkan tingkat kesulitan). | Target selesai sebelum Senin pagi |
| 2 | Mengirimkan dokumen daftar fitur dan skala prioritas kepada pihak BMTZ serta melakukan follow-up konfirmasi. | Kirim Senin pagi; follow-up Senin sore / Selasa pagi |
| 3 | Menentukan maksimal 3 orang perwakilan Project Manager (Semester 5) sebagai kontak utama komunikasi dengan pihak BMTZ. | Perlu koordinasi internal PM |
| 4 | Membuat 4 template screen standar (Login, Homepage, Tabel, Form Input) dengan warna, font, dan logo BMTZ yang seragam. | Perlu koordinasi tim desain |
| 5 | Meneruskan dokumen SRS dan mockup dari BA (Semester 3) kepada SA (Semester 5) untuk dibuatkan skema database, class diagram, dan dicicil coding-nya. | Berjalan paralel (On-progress) |
| 6 | Menyiapkan lokasi rapat evaluasi gabungan di Masjid STIMIK beserta perlengkapan proyektor dan kabel yang sudah dites. | Rabu, pukul 08.00 – 09.30 WIB |

## VI. Hal yang Perlu Dikonfirmasi

- Pihak yang berwenang menandatangani dokumen legalitas Non-Disclosure Agreement (NDA) dari sisi kampus maupun BMTZ.
- Konfirmasi dan koreksi dari pihak BMTZ terhadap daftar lengkap modul, fitur end-to-end, serta urutan skala prioritas (Tinggi/Menengah/Rendah atau skala 1–5) yang diusulkan tim.
- Persetujuan (approval) dari masing-masing PIC BMTZ terkait (Kak Dewi dan Bang Nafan) atas detail Functional Requirement (FR), SRS, serta standar desain 4 template screen awal.
- Penetapan pembagian ulang (reshuffle/merger) kelompok final serta jumlah repositori kode (repo) bersama Pak Andi setelah kebutuhan prioritas tinggi dari klien terkonfirmasi.

## VII. Penutup

Pertemuan koordinasi ini memberikan arahan menyeluruh mengenai strategi pemetaan kebutuhan klien, penentuan skala prioritas fitur, etika komunikasi profesional, serta mekanisme kerja paralel lintas semester. Hasil diskusi ini menjadi acuan kerja bagi seluruh tim Semester 3 dan Semester 5 menjelang pengiriman konfirmasi prioritas ke pihak BMTZ pada hari Senin serta rapat evaluasi gabungan pada hari Rabu pukul 08.00 – 09.30 WIB di Masjid STIMIK.
