---
title: "SRS Verifikasi Kelayakan Penerima Manfaat"
---

| Item | Isi |
|---|---|
| Subsistem | Verifikasi Kelayakan Penerima Manfaat, modul K8 Pendataan dan Verifikasi Penerima Manfaat |
| Kelompok | 10 (pasangan: Kelompok 9, Pendataan Penerima Manfaat) |
| Tim | 4, Penerima Manfaat dan Transparansi |
| Gelombang go-live | 2 |
| Standar struktur | ISO/IEC/IEEE 29148:2018, klausul 9.6 (isi SRS); pemetaan bab di 5.5 |
| Versi | 2.0 (draf) |
| Tanggal dokumen | 18 November 2026 |
| Penulis | Ahmad Faiz Zakaria (Business Analyst) |
| Status | DRAF. Belum ada sign-off narasumber. Butir bertanda **[DUGAAN]** belum dikonfirmasi klien; butir bertanda **[DRAF]** bersumber dari dokumen konfirmasi atau lembar pendaftaran tetapi belum disetujui final; **[USULAN]** adalah usulan tim |
| Sign-off narasumber | Belum (lihat 5.6) |

# Riwayat Revisi

Riwayat hanya mencatat perubahan yang berasal dari pertemuan dengan klien.

| Versi | Pertemuan klien | Sumber | Perubahan | Penulis |
|---|---|---|---|---|
| 1.0 | Jumat, 23 Oktober 2026, 10.30 sampai 11.00, Kantor BMT, Sentul | Notulen Pertemuan BMTZ, versi revisi (notulis Muhamad Muslim Al Hanif) | Penyusunan SRS awal Proyek 8 Pendataan dan Verifikasi Penerima Manfaat: pendataan pemohon dan dokumen, asesmen, penetapan kelayakan, kategori, dan asnaf, nominal dan kuitansi, pencarian dan rekap | Ahmad Faiz Zakaria |
| 2.0 | Kamis, 12 November 2026 | Berita Acara Konfirmasi Kebutuhan Sistem BMT-KKS-001 | BMTZ mengonfirmasi enam modul, termasuk K8. K8 dibagi dua subsistem; SRS ini disesuaikan menjadi SRS subsistem **Verifikasi Kelayakan Penerima Manfaat** (Kelompok 10). Pendataan pemohon, dokumen, dan data ganda dipindahkan ke SRS Kelompok 9; pencatatan nominal dan kuitansi tidak lagi masuk karena penyaluran tidak termasuk enam modul | Ahmad Faiz Zakaria |

> **Urutan sumber yang berlaku.** Bila dua sumber bertentangan, yang menang adalah (1) Berita Acara BMT-KKS-001 dan notulen pertemuan dengan BMTZ yang tercantum pada Riwayat Revisi, (2) Lembar Pendaftaran Kelompok dan Tim Gasal 2026/2027 beserta workbook proyek, (3) dokumen terkait lainnya. Notulen disusun dari percakapan dengan perwakilan BMTZ, bukan rekaman langsung dan bukan kutipan verbatim; karena itu butir yang bersumber darinya berstatus **[DRAF]** sampai dikonfirmasi lewat wawancara PIC.
>
> **Data sintetis.** Seluruh data pada contoh *acceptance criteria* dan mockup adalah **data sintetis**. Jangan memasukkan data penerima asli sebelum perjanjian pemrosesan data dan NDA ditandatangani.

# 1. Pendahuluan

## 1.1 Purpose (Tujuan)

Dokumen ini menetapkan kebutuhan perangkat lunak untuk subsistem **Verifikasi Kelayakan Penerima Manfaat** milik Baitulmal Tazkia (BMTZ). Subsistem ini membantu BMTZ mendigitalkan penugasan survei lapangan, pencatatan hasil survei, penilaian kelayakan menurut kriteria tertulis, penggolongan asnaf untuk dana zakat, keputusan kelayakan beserta keberatan atas keputusan, dan masa berlaku status kelayakan, tanpa mengubah siapa yang memutuskan kelayakan.

| Pembaca | Bagian utama |
|---|---|
| Narasumber BMTZ | 1.2, 1.3, 1.4, 1.5, 3.2.1, 5.6 |
| Pengembang | 3.1, 3.2, 3.5, 3.6, 3.8 |
| Penguji dan Quality Control | Acceptance criteria di 3.2, Bab 4, 5.3 (RTM) |
| Penulis dokumentasi | 1.3, 1.4, 3.2.1, 3.9 |
| Kelompok 9 dan Kelompok 12 | 1.3.2, 3.1.3 (antarmuka antarsubsistem) |

## 1.2 Scope (Ruang Lingkup)

Nama produk: Sistem Verifikasi Kelayakan Penerima Manfaat (Kelompok 10).

**Konteks keseluruhan.** SRS ini adalah satu bagian dari SRS gabungan untuk BMTZ. BMTZ mengonfirmasi enam modul (K1, K3, K4, K6, K8, K10; lihat 1.3.2), dan modul K8 dibagi menjadi dua subsistem: **Pendataan Penerima Manfaat** (Kelompok 9) dan **Verifikasi Kelayakan Penerima Manfaat** (SRS ini, Kelompok 10). Setiap SRS memuat dua jenis kebutuhan fungsional: **FR umum** yang dipakai bersama (empat tampilan: login, beranda setelah login, tabel, dan formulir input) dan **FR proyek**. SRS ini memuat FR umum dan 12 FR proyek (FR-VKPM-01 sampai FR-VKPM-12).

**Dalam lingkup subsistem ini** (media kerja berubah; urutan, pelaksana, dan aturan keputusan tetap):

- T-01: penugasan kunjungan survei kepada pendamping menurut wilayah pendampingannya.
- T-02 dan T-03: pencatatan hasil survei di lapangan, termasuk foto keadaan tempat tinggal bila penerima manfaat mengizinkan, dengan perangkat yang tetap bekerja tanpa koneksi, dan pemeriksaan kelengkapannya.
- T-04: penilaian kelayakan menurut kriteria tertulis, serta penggolongan menurut delapan asnaf untuk dana zakat.
- T-05: keputusan kelayakan beserta pihak yang memutuskan dan dasarnya.
- T-07: pencatatan dan peninjauan keberatan atas keputusan.
- T-08: masa berlaku status kelayakan beserta penjadwalan verifikasi ulang.
- T-09: penyerahan status kelayakan ke Kelompok 9 dan rekapitulasi tanpa identitas ke Kelompok 12.

**Fungsi pendukung yang diperlukan agar subsistem dapat dipakai** (kebutuhan implisit): login staf dengan akun Google disertai verifikasi OTP berbasis TOTP; tabel peran milik subsistem; kode wilayah administrasi Kementerian Dalam Negeri.

**Dalam lingkup subsistem lain pada SRS gabungan.** Pendataan calon penerima manfaat, susunan keluarga dan kondisi ekonominya, dokumen pendukung, pemeriksaan data ganda, persetujuan penggunaan data, serta penetapan wilayah pendampingan per pendamping dikerjakan Kelompok 9. Halaman laporan publik dan rekapitulasi penerima per asnaf dan wilayah dikerjakan Kelompok 12 (modul K10). Subsistem ini hanya bertukar data dengan subsistem lain lewat API.

**Tetap manual:**

- Kunjungan fisik pendamping ke rumah calon penerima, wawancara di lapangan, dan penyampaian keputusan kepada pemohon (T-06).
- Penilaian dan keputusan kelayakan tetap dilakukan manusia di BMTZ; sistem tidak menetapkan kelayakan secara otomatis.

**Di luar lingkup** (tidak termasuk subsistem mana pun pada enam modul yang dikonfirmasi):

- Pencatatan nominal, tujuan, dan kuitansi penyaluran, serta pembayaran dan penyerahan dana kepada penerima.
- Penetapan kelayakan secara otomatis tanpa keputusan pihak berwenang.

**Manfaat yang diharapkan:** keputusan kelayakan yang konsisten menurut kriteria tertulis, jejak dasar keputusan yang dapat diaudit, hasil survei yang tidak hilang saat sinyal buruk, dan jadwal verifikasi ulang yang tidak terlewat.

## 1.3 Product perspective (Perspektif Produk)

### 1.3.1 Proses bisnis: kondisi sekarang (as-is) dan usulan (to-be) **[DRAF]**

Nama peran, urutan rinci, dan jalur pengecualian belum dikonfirmasi pemilik proses. Kondisi sekarang digambar dengan **BPMN 2.0** (draf), dan usulan digambar dengan *flowchart* (garis putus-putus: tambahan yang masih menunggu konfirmasi). ID *task* (T-01 sampai T-09) sama pada kedua gambar, dipakai di RTM (5.3), dan dipertahankan stabil. Proses dimulai ketika Kelompok 9 menyerahkan pemohon yang datanya sudah lengkap.

**Kondisi sekarang (as-is), BPMN 2.0:**

![Model BPMN 2.0 kondisi sekarang (draf)](../img/bpmn.png){width=6.3in}

**Usulan (to-be), flowchart.** Urutan, pelaksana, dan aturan keputusan sama; yang berubah hanya media kerja. T-09 hanya ada pada usulan karena merupakan pertukaran data antarsubsistem.

![Alur usulan (flowchart)](../img/flow.png){width=4.3in}

| ID | Task | Pelaksana (belum dikonfirmasi) | Kondisi sekarang | Usulan | Batas sistem |
|---|---|---|---|---|---|
| T-01 | Menugaskan survei ke pendamping | Petugas verifikasi | Penugasan lisan atau pesan | Layar penugasan menurut wilayah pendampingan | Didukung |
| T-02 | Mengunjungi dan mencatat hasil survei | Pendamping | Catatan kertas | Formulir hasil survei, foto dengan izin, tetap bekerja tanpa koneksi | Didukung; kunjungan fisik **tetap manual** |
| T-03 | Memeriksa kelengkapan hasil survei | Petugas verifikasi | Pemeriksaan catatan kertas | Penanda kelengkapan dan pengembalian ke pendamping | Didukung |
| T-04 | Menilai kelayakan menurut kriteria tertulis dan menggolongkan asnaf | Petugas verifikasi | Penilaian oleh petugas | Layar penilaian per kriteria dan pilihan delapan asnaf; penilaian tetap oleh manusia | Didukung (pencatatan saja) |
| T-05 | Memutuskan kelayakan | Pihak berwenang | Keputusan oleh pihak berwenang | Layar putusan beserta dasar; keputusan tetap oleh BMTZ | Didukung (pencatatan saja) |
| T-06 | Menyampaikan keputusan ke pemohon | Petugas verifikasi | Disampaikan langsung atau lewat telepon | Tidak ada perubahan | **Tetap manual** |
| T-07 | Meninjau keberatan | Pihak berwenang | Belum diketahui | Pencatatan keberatan dan hasil tinjauan | Didukung **[menunggu konfirmasi]** |
| T-08 | Menetapkan masa berlaku dan jadwal verifikasi ulang | Pihak berwenang; petugas verifikasi | Belum ada | Tanggal berlaku, peringatan jatuh tempo, penugasan survei ulang | Didukung **[menunggu konfirmasi lama berlaku]** |
| T-09 | Menyerahkan status dan rekap | Sistem | Rekap dari berkas | API status ke Kelompok 9; API rekap ke Kelompok 12 | Didukung |

Kondisi di lapangan yang masih berupa dugaan: kriteria tertulis sudah dimiliki BMTZ (belum diterima tim), survei dilakukan sebelum keputusan, dan lokasi survei kadang tanpa koneksi internet. Waktu siklus dan titik tunggu belum diukur.

### 1.3.2 Posisi di antara subsistem lain

BMTZ mengonfirmasi enam modul pada Berita Acara BMT-KKS-001 tanggal 12 November 2026. Setiap modul dibagi menjadi dua subsistem yang dikerjakan 12 kelompok, dan seluruhnya digabung dalam satu SRS gabungan serta diarahkan menjadi satu aplikasi terpadu.

| Modul | Kelompok (subsistem) |
|---|---|
| K1 Penerimaan Donasi dan Akun Donatur | 1 Penerimaan Donasi; 2 Akun Donatur dan Bukti Donasi |
| K3 Kalkulator Zakat dan Kepatuhan Syariah | 3 Kalkulator Zakat; 4 Kepatuhan Syariah dan Pemisahan Dana |
| K4 Donasi Berulang dan Kanal Pembayaran Digital | 5 Donasi Berulang; 6 Kanal Pembayaran Digital dan Settlement |
| K6 Penerimaan Donasi Luring | 7 Penerimaan Donasi di Booth; 8 Serah Terima dan Setoran Kas Booth |
| K8 Pendataan dan Verifikasi Penerima Manfaat | 9 Pendataan Penerima Manfaat; **10 Verifikasi Kelayakan Penerima Manfaat (SRS ini)** |
| K10 Pelaporan Publik dan Transparansi Dana | 11 Laporan Penghimpunan dan Tutup Periode; 12 Portal Transparansi Publik |

Kode K1 sampai K10 adalah kode modul pada berita acara; Kelompok 1 sampai 12 adalah kelompok kerja. Keduanya tidak bertukar arti. Selama kontrak antarsubsistem belum ditetapkan, subsistem ini hanya bertukar data lewat kontrak API, tanpa *foreign key* lintas subsistem. Pemilik tampilan bersama (login, beranda, pengelolaan akun lintas modul) belum ditetapkan (AS-04).

Arah pertukaran data yang sudah diketahui:

| Arah | Kelompok | Data |
|---|---|---|
| Hulu | 9 Pendataan Penerima Manfaat | Pemohon terdata beserta wilayah, penanda data ganda, persetujuan penggunaan data, dan wilayah pendampingan per pendamping beserta masa berlaku |
| Hilir | 9 Pendataan Penerima Manfaat | Status kelayakan, tanggal keputusan, dan masa berlaku |
| Hilir | 12 Portal Transparansi Publik | Rekap jumlah penerima manfaat per asnaf dan per wilayah, tanpa identitas perseorangan |

Kelompok 9 digolongkan gelombang 1 dan subsistem ini gelombang 2, sehingga data pemohon dari Kelompok 9 diharapkan sudah tersedia saat subsistem ini berjalan (AS-01).

## 1.4 Product functions (Fungsi Produk)

Selain empat FR umum (3.2.2), subsistem dibagi menjadi tujuh modul fungsional (M1 sampai M7). Fungsi tiap modul dirinci lewat use case pada 3.2.1.

![Peta modul](../img/mods.png){width=6.3in}

| ID | Modul | Ringkasan fungsi | Use case | Kebutuhan |
|---|---|---|---|---|
| M1 | Penugasan survei | Menugaskan kunjungan survei menurut wilayah pendampingan | UC-01 | FR-VKPM-01 |
| M2 | Hasil survei dan pencatatan luring | Mencatat hasil survei, izin dan foto, serta mengirimnya saat koneksi pulih | UC-02, UC-03 | FR-VKPM-02, FR-VKPM-03 |
| M3 | Kriteria dan penilaian | Menyimpan kriteria tertulis, menilai menurut kriteria, menggolongkan asnaf | UC-04, UC-05, UC-06 | FR-VKPM-04, FR-VKPM-05, FR-VKPM-06 |
| M4 | Keputusan dan keberatan | Mencatat keputusan, pemutus, dasar, dan keberatan | UC-07, UC-08 | FR-VKPM-07, FR-VKPM-08 |
| M5 | Masa berlaku dan verifikasi ulang | Menetapkan masa berlaku dan menjadwalkan verifikasi ulang; pencarian dan rekap | UC-09, UC-10 | FR-VKPM-09, FR-VKPM-10 |
| M6 | Pengguna, peran, dan hak akses | Tabel peran, pembatasan menurut wilayah, catatan akses (login mengikuti FR Umum 1) | UC-11, UC-12, UC-13 | FR-VKPM-11 |
| M7 | Layanan data antarsubsistem | API status ke Kelompok 9 dan rekap ke Kelompok 12 | UC-14 | FR-VKPM-12 |

## 1.5 User characteristics (Karakteristik Pengguna)

Disusun dari model as-is dan lembar pendaftaran. *Stakeholder register* resmi belum tersedia; nama peran konkret dan jumlah akun diisi setelah wawancara.

| Peran | Tugas | Data yang boleh dibuka | Perkiraan akun | Keahlian teknis | Status |
|---|---|---|---|---|---|
| Pendamping | Melakukan survei dan mencatat hasilnya, sering di lokasi tanpa koneksi | Hanya penerima di wilayah pendampingannya | (isi) | Pengguna ponsel awam (dugaan) | DUGAAN |
| Petugas verifikasi BMTZ | Menugaskan survei, memeriksa hasil, menilai, menggolongkan asnaf, mencatat keberatan | Seluruh wilayah (belum dikonfirmasi) | (isi) | (isi) | DUGAAN |
| Pihak berwenang BMTZ | Mengelola kriteria, memutuskan kelayakan, meninjau keberatan, menetapkan masa berlaku | Seluruh wilayah | (isi) | (isi) | DUGAAN (pejabat belum diketahui) |
| Admin | Mengelola akun, peran, dan catatan akses | Akun dan catatan akses | (isi) | (isi) | DUGAAN |
| Pemohon / penerima manfaat | Menerima survei dan keputusan; **bukan pengguna sistem** | Tidak ada | 0 | Beragam | DUGAAN |

## 1.6 Limitations (Batasan)

- Selama perjanjian pemrosesan data dan perjanjian kerahasiaan belum ditandatangani, pengembangan memakai data sintetis.
- Data identitas, foto tempat tinggal, hasil survei, dan kondisi sosial-ekonomi termasuk data pribadi; kondisi ekonomi dan kesehatan keluarga termasuk data pribadi spesifik menurut Undang-Undang Nomor 27 Tahun 2022.
- Foto tempat tinggal hanya boleh diambil bila penerima manfaat mengizinkan.
- Kredensial produksi tidak boleh masuk repository.
- Data subsistem lain hanya boleh diakses lewat API, bukan lewat database langsung.
- Kriteria kelayakan tertulis, batas waktu keberatan, dan lama masa berlaku belum ditetapkan BMTZ; kebutuhan terkaitnya berstatus MENUNGGU DATA.

## 1.7 Assumptions and dependencies (Asumsi dan Ketergantungan)

| ID | Asumsi atau ketergantungan | Pemilik | Tindakan bila tidak terpenuhi |
|---|---|---|---|
| AS-01 | Kelompok 9 menyediakan data pemohon dan wilayah pendampingan lewat kontrak API yang disepakati; Kelompok 9 gelombang 1, subsistem ini gelombang 2. Tanggal gelombang belum ada di dokumen | PM | Pengembangan memakai data pemohon sintetis; kontrak dirundingkan; perubahan lewat *change control* |
| AS-02 | BMTZ memiliki kriteria kelayakan tertulis dan menyerahkannya sebelum konstruksi | BA, BMTZ | Kriteria berupa contoh; FR-VKPM-04 tetap dapat diisi belakangan karena kriteria disimpan sebagai data |
| AS-03 | Delapan asnaf yang dipakai BMTZ sama dengan delapan golongan penerima zakat; daftar tepatnya dikonfirmasi BMTZ | BA | Daftar asnaf disimpan sebagai data yang dapat diubah |
| AS-04 | Seluruh subsistem digabung dalam satu aplikasi terpadu. Pemilik FR umum (login, beranda, pengelolaan akun lintas modul) belum ditetapkan | Tim penggabung SRS | Bagian 1.3.2, 3.1, dan DC-03 ditinjau ulang lewat *change control* |
| AS-05 | Pendamping memakai ponsel dengan kamera; lokasi survei dapat tanpa koneksi internet | BA | Pencatatan luring (FR-VKPM-03) tetap Must |
| AS-06 | Wilayah pendampingan per pendamping dan masa berlakunya ditetapkan di Kelompok 9 dan dibaca subsistem ini | PM | Penugasan survei tidak dapat dibatasi menurut wilayah; kebutuhan dibahas ulang |
| AS-07 | Staf BMTZ memiliki akun Google dan dapat memasang aplikasi TOTP di ponsel | BMTZ | Metode masuk alternatif diputuskan lewat *change control* |
| AS-08 | Perjanjian pemrosesan data dan NDA ditandatangani sebelum data asli dipakai | PM | Pengembangan tetap memakai data sintetis |

## 1.8 Apportioning of requirements (Prioritas Kebutuhan)

Prioritas memakai MoSCoW. Kategori *Must* harus muat dalam kapasitas konstruksi.

| Prioritas | Kebutuhan |
|---|---|
| Must | FR-VKPM-01, 02, 03, 04, 05, 06, 07, 08, 09, 11, 12; NFR-S1, S2, S3, S4, S6, S7, S8, U1, U2 |
| Should | FR-VKPM-10; NFR-P1 sampai P4, S5, S9, S10, U3 |
| Could | Ekspor laporan |
| Won't (semester ini) | Persetujuan otomatis kelayakan; pembayaran dan penyerahan dana |

**Kebutuhan yang mengubah proses.** Kebutuhan yang menambah, menghapus, atau mengubah urutan, pelaksana, atau aturan keputusan sebuah *task* tidak dimasukkan ke SRS sebagai kebutuhan; dicatat sebagai kandidat *change request* di 5.4 dan diajukan lewat *change control*.

# 2. References (Referensi)

| No. | Rujukan | Keterangan |
|---|---|---|
| 1 | Berita Acara Konfirmasi Kebutuhan Sistem BMT-KKS-001, 12 November 2026 | Sumber utama; dicatat pada Riwayat Revisi |
| 2 | Notulen Pertemuan BMTZ, Jumat 23 Oktober 2026, versi revisi (notulis Muhamad Muslim Al Hanif; 10.30 sampai 11.00, Kantor BMT, Sentul) | Sumber kebutuhan awal; dicatat pada Riwayat Revisi |
| 3 | Lembar Pendaftaran Kelompok dan Tim, Proyek Terintegrasi Baitulmal Tazkia, Gasal 2026/2027 | Lingkup awal Kelompok 9 dan Kelompok 10 |
| 4 | Workbook Kelompok K8 Pendataan dan Verifikasi Penerima Manfaat, Gasal 2026/2027 | Struktur SRS, dugaan, dan risiko |
| 5 | ISO/IEC/IEEE 29148:2018, *Systems and software engineering, Life cycle processes, Requirements engineering* | Kerangka isi SRS (pemetaan di 5.5) |
| 6 | Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi | Kepatuhan 3.7 |
| 7 | Undang-Undang Nomor 23 Tahun 2011 tentang Pengelolaan Zakat | Dasar delapan asnaf; **perlu diverifikasi** terhadap acuan BMTZ |
| 8 | Kode wilayah administrasi Kementerian Dalam Negeri | Referensi wilayah (kebutuhan implisit) |
| 9 | Kriteria kelayakan tertulis BMTZ | **Belum diterima** |
| 10 | Peta ketergantungan antarsubsistem dan kontrak API dengan Kelompok 9 dan 12 | **Belum disepakati** |
| 11 | Wireframe tampilan bersama (login, beranda, tabel, formulir) | Dasar FR umum (3.2.2) |
| 12 | *Stakeholder register* | **Belum tersedia** |

# 3. Specific requirements (Persyaratan Spesifik)

Kolom **Sumber** menunjuk ke Berita Acara, pertemuan klien, lembar pendaftaran, workbook, atau elisitasi.

## 3.1 External interfaces (Antarmuka Eksternal)

### 3.1.1 Antarmuka pengguna

Aplikasi web responsif yang terbaca pada lebar layar telepon dan laptop. Layar pendamping dirancang untuk ponsel dan dapat dipakai tanpa koneksi (FR-VKPM-03). Layar utama per peran:

| Peran | Layar utama | Isi |
|---|---|---|
| Pendamping | Survei saya, formulir hasil survei, menunggu dikirim | Penerima di wilayahnya, hasil survei, foto |
| Petugas verifikasi | Antrean survei, penugasan, penilaian, rekap | Data pemohon, hasil survei, penilaian |
| Pihak berwenang | Antrean keputusan, keberatan, verifikasi ulang, kriteria | Penilaian, hasil survei, tombol putusan |
| Admin | Peran dan wilayah, catatan akses | Akun, peran, riwayat akses |

#### 3.1.1.1 Tema dan tampilan bersama **[USULAN]**

Seluruh mockup (FR umum dan FR proyek) memakai kerangka yang sama: warna **navy** (#0A2A6B dan #012766) dan **emas** (#F0A81C) sesuai identitas Baitulmal Tazkia, logo BMTZ pada pojok kiri atas, menu samping, dan bilah atas dengan nama pengguna dan peran. Menu samping memuat Beranda dan enam modul; menu yang tampil menyesuaikan peran akun. Gambar adalah wireframe usulan dengan data fiktif dan belum disetujui BMTZ.

#### 3.1.1.2 Kamus data formulir **[USULAN]**

Seluruh panjang, rentang, dan format di bawah adalah usulan tim yang menunggu persetujuan BMTZ. Bagian ini mendeskripsikan masukan pengguna, bukan skema basis data.

| Formulir | Field | Tipe data | Panjang atau rentang | Wajib | Format dan validasi | Pesan galat |
|---|---|---|---|---|---|---|
| Penugasan | Pendamping | Pilihan | Pendamping yang wilayahnya mencakup calon penerima | Ya | Hanya pendamping dengan wilayah berlaku | "Pilih pendamping" |
| Penugasan | Tanggal kunjungan | Tanggal | Hari ini atau sesudahnya | Ya | Format tanggal sah | "Tanggal kunjungan tidak boleh sebelum hari ini" |
| Penugasan | Catatan | Teks | 0 sampai 500 karakter | Tidak | - | - |
| Hasil survei | Tanggal kunjungan | Tanggal | Tidak melewati hari ini | Ya | Format tanggal sah | "Tanggal kunjungan tidak boleh setelah hari ini" |
| Hasil survei | Orang yang ditemui | Teks | 1 sampai 100 karakter | Ya | Tidak kosong | "Orang yang ditemui wajib diisi" |
| Hasil survei | Status tempat tinggal | Pilihan | Milik sendiri, sewa, menumpang, lain | Ya | Salah satu pilihan | "Pilih status tempat tinggal" |
| Hasil survei | Kondisi sosial-ekonomi | Teks | 1 sampai 1000 karakter | Ya | Tidak kosong | "Kondisi wajib diisi" |
| Hasil survei | Catatan pendamping | Teks | 1 sampai 1000 karakter | Ya | Tidak kosong | "Catatan wajib diisi" |
| Hasil survei | Izin foto | Kotak centang | Ya atau tidak | Ya | Bawaan tidak | - |
| Hasil survei | Foto | Berkas gambar | JPG atau PNG; maksimal 5 MB; maksimal 5 foto | Tidak (hanya bila izin foto dicentang) | Jenis dan ukuran diperiksa | "Foto harus JPG atau PNG dan tidak lebih dari 5 MB" |
| Kriteria | Kode | Teks | 2 sampai 10 karakter | Ya | Unik per versi | "Kode kriteria sudah dipakai" |
| Kriteria | Uraian | Teks | 1 sampai 500 karakter | Ya | Tidak kosong | "Uraian wajib diisi" |
| Kriteria | Wajib dinilai | Pilihan | Ya, tidak | Ya | Salah satu pilihan | "Tentukan wajib dinilai atau tidak" |
| Penilaian | Hasil per kriteria | Pilihan | Memenuhi, tidak memenuhi, tidak dapat dinilai | Ya, untuk kriteria wajib | Salah satu pilihan | "Nilai kriteria KR-xx" |
| Penilaian | Catatan penilai | Teks | 1 sampai 1000 karakter | Ya | Tidak kosong | "Catatan wajib diisi" |
| Asnaf | Sumber dana | Pilihan | Zakat, infak, sedekah | Ya | Salah satu pilihan | "Pilih sumber dana" |
| Asnaf | Golongan asnaf | Pilihan | Fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, ibnu sabil | Bila sumber zakat | Salah satu pilihan | "Pilih golongan asnaf" |
| Asnaf | Dasar penggolongan | Teks | 1 sampai 500 karakter | Bila sumber zakat | Tidak kosong | "Dasar wajib diisi" |
| Keputusan | Putusan | Pilihan | Layak, tidak layak | Ya | Salah satu pilihan | "Pilih putusan" |
| Keputusan | Kategori bantuan | Pilihan | Daftar kategori BMTZ | Bila layak | Salah satu pilihan | "Pilih kategori bantuan" |
| Keputusan | Dasar keputusan | Teks | 1 sampai 500 karakter | Ya | Tidak kosong | "Dasar keputusan wajib diisi" |
| Keberatan | Tanggal diterima | Tanggal | Tidak melewati hari ini | Ya | Format tanggal sah | "Tanggal tidak boleh setelah hari ini" |
| Keberatan | Diterima melalui | Pilihan | Datang ke kantor, telepon, pesan, lain | Ya | Salah satu pilihan | "Pilih cara penerimaan" |
| Keberatan | Alasan keberatan | Teks | 1 sampai 1000 karakter | Ya | Tidak kosong | "Alasan wajib diisi" |
| Keberatan | Hasil tinjauan | Pilihan | Putusan dipertahankan, putusan diubah | Ya | Salah satu pilihan | "Pilih hasil tinjauan" |
| Masa berlaku | Lama berlaku (bulan) | Bilangan bulat | 1 sampai 60; usulan awal 12 | Ya | Hanya angka | "Lama berlaku harus 1 sampai 60 bulan" |
| Masa berlaku | Peringatan sebelum jatuh tempo (hari) | Bilangan bulat | 0 sampai 180; usulan awal 30 | Ya | Hanya angka | "Isi 0 sampai 180 hari" |
| Akun | Akun Google | Teks (surel) | Maksimal 100 karakter | Ya | Format surel; unik | "Akun Google tidak valid atau sudah terdaftar" |
| Akun | Peran | Pilihan | Pendamping, petugas verifikasi, pihak berwenang, Admin | Ya | Salah satu pilihan | "Pilih peran" |
| Akun | Status | Pilihan | Aktif, nonaktif | Ya | Salah satu pilihan | "Pilih status akun" |
| Pencarian dan rekap | Kata kunci | Teks | Maksimal 100 karakter | Tidak | - | - |
| Pencarian dan rekap | Periode | Rentang tanggal | Awal tidak melewati akhir | Tidak | Format tanggal sah | "Tanggal akhir tidak boleh sebelum tanggal awal" |

### 3.1.2 Antarmuka perangkat keras

Tidak ada perangkat keras khusus. Pengguna memakai ponsel atau laptop dengan peramban web modern; kamera ponsel dipakai pendamping untuk memotret keadaan tempat tinggal. Penyimpanan perangkat dipakai untuk menahan hasil survei saat tanpa koneksi.

### 3.1.3 Antarmuka perangkat lunak (antarsubsistem)

Kontrak rinci (jalur, parameter, kode status, contoh *response*) ditetapkan di dokumen OpenAPI dan **tidak disalin ke SRS**. Kebutuhan antarmuka:

| ID | Pihak | Arah | Data yang diserahkan atau diterima | Pemilik data | Status |
|---|---|---|---|---|---|
| IF-01 | Kelompok 9 Pendataan Penerima Manfaat | Masuk | Pemohon terdata: pengenal, nama, alamat, kode wilayah, kategori, penanda data ganda, status persetujuan penggunaan data | Kelompok 9 | MENUNGGU DATA |
| IF-02 | Kelompok 9 Pendataan Penerima Manfaat | Masuk | Wilayah pendampingan per pendamping beserta masa berlakunya | Kelompok 9 | MENUNGGU DATA |
| IF-03 | Kelompok 9 Pendataan Penerima Manfaat | Keluar | Status kelayakan, tanggal keputusan, kategori, asnaf, masa berlaku | Subsistem ini | MENUNGGU DATA |
| IF-04 | Kelompok 12 Portal Transparansi Publik | Keluar | Rekap jumlah penerima per asnaf dan per wilayah, tanpa nama, NIK, atau alamat; berikut waktu pembaruan | Subsistem ini | MENUNGGU DATA |
| IF-05 | Penyedia akun Google | Masuk | Identitas akun staf saat login | Pihak ketiga | Berlaku |

### 3.1.4 Antarmuka komunikasi

Seluruh komunikasi klien-server dan antarsubsistem memakai HTTPS. Format pertukaran data API adalah JSON.

## 3.2 Functions (Persyaratan Fungsional)

### 3.2.1 Model use case

![Use case diagram](../img/uc.png){width=6.3in}

| ID | Use case | Aktor | FR | Task |
|---|---|---|---|---|
| UC-01 | Menugaskan survei | Petugas verifikasi | FR-VKPM-01 | T-01 |
| UC-02 | Mencatat hasil survei | Pendamping | FR-VKPM-02 | T-02, T-03 |
| UC-03 | Mengirim hasil survei tanpa koneksi | Pendamping | FR-VKPM-03 | T-02 |
| UC-04 | Mengelola kriteria kelayakan | Pihak berwenang | FR-VKPM-04 | T-04 |
| UC-05 | Menilai kelayakan menurut kriteria | Petugas verifikasi | FR-VKPM-05 | T-04 |
| UC-06 | Menggolongkan asnaf | Petugas verifikasi | FR-VKPM-06 | T-04 |
| UC-07 | Memutuskan kelayakan | Pihak berwenang | FR-VKPM-07 | T-05 |
| UC-08 | Mencatat dan meninjau keberatan | Petugas verifikasi; pihak berwenang | FR-VKPM-08 | T-07 |
| UC-09 | Mengelola masa berlaku dan verifikasi ulang | Pihak berwenang | FR-VKPM-09 | T-08 |
| UC-10 | Mencari dan merekap | Petugas; pihak berwenang | FR-VKPM-10 | semua |
| UC-11 | Login | Semua peran staf | FR Umum 1 | semua |
| UC-12 | Mengelola akun dan peran | Admin | FR-VKPM-11 | semua |
| UC-13 | Melihat catatan akses | Admin | FR-VKPM-11 | semua |
| UC-14 | Menyerahkan status dan rekap | Sistem Kelompok 9 dan 12 | FR-VKPM-12 | T-09 |

**Use case rinci** (alur utama, alternatif, kegagalan; seluruh alur **[DUGAAN]** sampai dikonfirmasi).

**UC-01 Menugaskan survei**

- Prakondisi: petugas sudah login; ada pemohon berstatus "Menunggu penugasan" dari Kelompok 9.
- Alur utama: (1) petugas membuka pemohon; (2) sistem menampilkan pendamping yang wilayah pendampingannya berlaku dan mencakup wilayah pemohon; (3) petugas memilih pendamping dan tanggal kunjungan; (4) menyimpan; (5) status menjadi "Ditugaskan".
- Alur alternatif: penugasan ulang ke pendamping lain sebelum hasil survei dikirim; penugasan survei ulang untuk verifikasi ulang (FR-VKPM-09).
- Alur kegagalan: tidak ada pendamping yang wilayahnya mencakup pemohon, sistem menampilkan pesan dan menandai pemohon "Perlu wilayah pendamping".
- Pascakondisi: pendamping melihat tugas pada daftar "Survei saya".

**UC-02 Mencatat hasil survei**

- Prakondisi: pendamping sudah login; ada penugasan atas namanya.
- Alur utama: (1) pendamping membuka tugas; (2) mengisi tanggal, orang yang ditemui, status tempat tinggal, kondisi, dan catatan; (3) bila penerima mengizinkan, mencentang izin dan menambahkan foto; (4) mengirim hasil survei; (5) status menjadi "Survei selesai" setelah petugas menyatakan lengkap.
- Alur alternatif: menyimpan sebagai draf lalu melanjutkan; hasil dinyatakan tidak lengkap oleh petugas dan dikembalikan ke pendamping.
- Alur kegagalan: kolom wajib kosong, sistem menolak; foto ditambahkan tanpa izin dicentang, sistem menolak.
- Pascakondisi: hasil survei tersimpan terkait pemohon.

**UC-03 Mengirim hasil survei tanpa koneksi**

- Prakondisi: aplikasi sudah dibuka pendamping saat ada koneksi dan tugas sudah termuat di perangkat.
- Alur utama: (1) pendamping mencatat hasil survei saat tanpa koneksi; (2) aplikasi menyimpannya di perangkat dan menandai "Menunggu dikirim"; (3) saat koneksi pulih aplikasi mengirim otomatis; (4) server menyimpan dan mengonfirmasi; (5) tanda berubah menjadi "Terkirim".
- Alur alternatif: pendamping menekan "Kirim sekarang".
- Alur kegagalan: pengiriman gagal, hasil tetap di perangkat dan dicoba lagi; hasil yang sudah ada di server tidak ditimpa tanpa pemberitahuan.
- Pascakondisi: tidak ada hasil survei yang hilang atau terkirim dua kali.

**UC-04 Mengelola kriteria kelayakan**

- Prakondisi: pihak berwenang sudah login.
- Alur utama: (1) membuka daftar kriteria; (2) menambah atau mengubah kriteria; (3) menerbitkan versi baru; (4) sistem memakai versi baru untuk penilaian berikutnya.
- Alur kegagalan: kode kriteria ganda, sistem menolak.
- Pascakondisi: penilaian lama tetap mengacu ke versi saat dinilai.

**UC-05 Menilai kelayakan menurut kriteria**

- Prakondisi: pemohon berstatus "Survei selesai".
- Alur utama: (1) petugas membuka pemohon dan hasil survei; (2) menilai setiap kriteria versi berlaku; (3) mengisi catatan; (4) menyimpan; (5) status menjadi "Dinilai" setelah asnaf (bila zakat) digolongkan.
- Alur kegagalan: kriteria wajib belum dinilai, sistem menolak.

**UC-06 Menggolongkan asnaf**

- Prakondisi: penilaian disimpan.
- Alur utama: (1) petugas memilih sumber dana; (2) bila zakat, memilih satu dari delapan asnaf dan menulis dasarnya; (3) menyimpan.
- Alur alternatif: sumber infak atau sedekah, asnaf tidak diisi.
- Alur kegagalan: sumber zakat tanpa asnaf, sistem menolak.

**UC-07 Memutuskan kelayakan**

- Prakondisi: pihak berwenang sudah login; ada pemohon berstatus "Dinilai".
- Alur utama: (1) membuka pemohon dan melihat hasil survei serta penilaian; (2) memilih "Layak" atau "Tidak layak"; (3) mengisi dasar keputusan; (4) bila layak, memilih kategori; (5) menyimpan; (6) sistem menetapkan masa berlaku (FR-VKPM-09).
- Alur kegagalan: dasar kosong, sistem menolak. Sistem tidak pernah mengubah status menjadi "Layak" tanpa tindakan pihak berwenang.
- Pascakondisi: putusan, dasar, pemutus, dan waktu tersimpan.

**UC-08 Mencatat dan meninjau keberatan**

- Prakondisi: ada keputusan; penerima menyampaikan keberatan kepada BMTZ.
- Alur utama: (1) petugas mencatat tanggal, cara penerimaan, dan alasan keberatan; (2) status menjadi "Keberatan diajukan"; (3) pihak berwenang meninjau dan memilih hasil; (4) bila putusan diubah, pihak berwenang membuat keputusan baru.
- Alur kegagalan: keberatan melewati batas waktu (menunggu konfirmasi BMTZ), sistem memberi peringatan tetapi keputusan pencatatan tetap di tangan pihak berwenang.
- Pascakondisi: keputusan lama tetap tersimpan sebagai riwayat.

**UC-09 Mengelola masa berlaku dan verifikasi ulang**

- Prakondisi: ada penerima berstatus "Layak".
- Alur utama: (1) pihak berwenang menetapkan lama berlaku; (2) sistem menghitung tanggal berakhir; (3) sistem menampilkan daftar jatuh tempo menurut peringatan; (4) petugas menugaskan survei ulang (UC-01); (5) bila lewat tanggal berakhir tanpa verifikasi ulang, status menjadi "Perlu verifikasi ulang".
- Alur kegagalan: lama berlaku di luar rentang, sistem menolak.

**UC-10 Mencari dan merekap**

- Prakondisi: pengguna sudah login.
- Alur utama: (1) pengguna mengisi kata kunci atau memilih filter (wilayah, status, asnaf, periode); (2) sistem menampilkan daftar; (3) pengguna membuka rekap jumlah per status dan per asnaf.
- Alur alternatif: hasil kosong, sistem menampilkan "tidak ada data".
- Catatan: hasil dibatasi menurut peran dan wilayah.

**UC-11 Login** (mengikuti FR Umum 1)

- Prakondisi: akun Google terdaftar dan aktif; TOTP sudah diaktifkan.
- Alur utama: (1) memilih masuk dengan akun Google; (2) memasukkan kode TOTP; (3) sistem memeriksa peran; (4) sistem membuka layar sesuai peran.
- Alur kegagalan: akun tidak terdaftar atau nonaktif, atau kode TOTP salah, sistem menolak dengan pesan umum.

**UC-12 Mengelola akun dan peran**

- Prakondisi: pengguna berperan Admin.
- Alur utama: (1) Admin menambah akun Google; (2) menetapkan peran; (3) menyimpan.
- Alur alternatif: Admin menonaktifkan akun.
- Alur kegagalan: pengguna non-Admin mencoba mengakses, sistem menolak dengan 403.

**UC-13 Melihat catatan akses**

- Prakondisi: pengguna berperan Admin.
- Alur utama: (1) Admin membuka catatan; (2) menyaring berdasarkan pengguna, pemohon, atau waktu; (3) sistem menampilkan siapa membuka data siapa dan kapan.
- Pascakondisi: catatan tidak dapat diubah dari antarmuka.

**UC-14 Menyerahkan status dan rekap**

- Prakondisi: sistem Kelompok 9 atau 12 memiliki kredensial sah.
- Alur utama: Kelompok 9 mengambil status kelayakan; Kelompok 12 mengambil rekap per asnaf dan wilayah tanpa identitas.
- Alur kegagalan: kredensial tidak sah, sistem menjawab 401 atau 403; periode tidak valid, 400.

### 3.2.2 Kebutuhan fungsional per modul

Status [DRAF] pada tiap kebutuhan berarti bersumber dari dokumen klien atau lembar pendaftaran yang belum disetujui final. Setiap FR proyek dilengkapi mockup (bila berupa layar) dan Test Scenario ringkas; Test Scenario lengkap per FR ada pada folder `04-pengujian-dan-penerimaan/Test-Scenario/`.

### FR umum (dipakai bersama seluruh subsistem)

Empat FR umum disepakati bersama para Business Analyst dan berlaku untuk seluruh subsistem. FR umum **tidak memakai kode proyek**. Isi dan tampilan di bawah diselaraskan dengan wireframe tampilan bersama dan lembar pendaftaran (login staf dengan akun Google dan TOTP).

#### FR Umum 1: Layar login **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Pertemuan BA; lembar pendaftaran (login staf akun Google; TOTP) |
| Aktor | Semua pengguna staf |
| Deskripsi | Staf masuk dengan akun Google pada satu layar login untuk semua civitas BMTZ, lalu memasukkan kode TOTP. Tidak ada kata sandi yang disimpan aplikasi. |
| Task proses | Semua |

**Acceptance criteria**

- **Given** akun Google terdaftar, aktif, dan TOTP sudah diaktifkan, **When** staf memasukkan kode TOTP yang benar, **Then** sistem menerbitkan token berumur terbatas dan membuka beranda sesuai peran.
- **Given** akun yang dinonaktifkan atau tidak terdaftar, **When** pemilik akun mencoba masuk, **Then** sistem menolak login.
- **Given** kode TOTP salah, **When** staf menekan Verifikasi, **Then** sistem menampilkan pesan umum tanpa menyebut bagian yang salah.

**Mockup**

![Layar login](../img/umum-1-login.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Masuk dengan akun Google | Tombol | Mengarahkan ke penyedia akun Google |
| Kode TOTP | Kolom angka | Wajib; 6 angka |
| Verifikasi | Tombol | Memeriksa kode; bila gagal tampil pesan umum |

Pesan galat: "Akun atau kode verifikasi tidak valid."

**Test Scenario ringkas** (TS Umum 1; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Akun terdaftar dan kode TOTP benar | Beranda sesuai peran terbuka |
| Benar (Right) | Akun nonaktif | Ditolak |
| Batas (Boundary) | Kode TOTP 5 angka | Ditolak |
| Batas (Boundary) | Kode TOTP kedaluwarsa | Ditolak |

#### FR Umum 2: Beranda setelah login **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Pertemuan BA; wireframe tampilan bersama |
| Aktor | Semua pengguna |
| Deskripsi | Beranda memuat ringkasan dan menu sesuai peran akun. Menu: Beranda dan enam modul. |
| Task proses | Semua |

**Acceptance criteria**

- **Given** pengguna berperan pendamping, **When** pengguna login, **Then** menu hanya memuat Beranda dan modul Penerima Manfaat, dan ringkasan hanya tugas surveinya.
- **Given** pengguna berperan pihak berwenang, **When** pengguna login, **Then** ringkasan memuat jumlah menunggu keputusan dan jatuh tempo verifikasi ulang.

**Mockup**

![Beranda setelah login](../img/umum-2-beranda.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Menu samping | Navigasi | Hanya menampilkan menu yang boleh dipakai peran |
| Kartu ringkasan | Angka | Menyesuaikan peran dan modul |
| Aktivitas terbaru | Daftar | Data sesuai hak akses |
| Bilah atas | Profil | Nama dan peran pengguna; Keluar |

Pesan galat: "Tidak ada data."

**Test Scenario ringkas** (TS Umum 2; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Pendamping login | Hanya menu dan kartu yang sesuai peran |
| Batas (Boundary) | Tidak ada tugas | Kartu menampilkan 0 |

#### FR Umum 3: Tampilan tabel **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Pertemuan BA; wireframe tampilan bersama |
| Aktor | Semua pengguna |
| Deskripsi | Tampilan standar untuk daftar data: pencarian, saring, tambah data, tabel, status berwarna, dan paginasi. |
| Task proses | Semua |

**Acceptance criteria**

- **Given** terdapat 48 data, **When** pengguna membuka tabel, **Then** sistem menampilkan data per halaman beserta jumlah total.
- **Given** filter tidak cocok dengan data, **When** pengguna menyaring, **Then** sistem menampilkan "tidak ada data".

**Mockup**

![Tampilan tabel](../img/umum-3-tabel.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Cari, Status, Periode | Kolom dan pilihan | Menyaring tabel |
| Tambah Data | Tombol | Membuka formulir |
| Tabel | Tabel | Kolom menyesuaikan subsistem; tampil "tidak ada data" bila kosong |
| Paginasi | Navigasi | Berpindah halaman data |

Pesan galat: "Tidak ada data."

**Test Scenario ringkas** (TS Umum 3; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | 48 data dibuka | Halaman pertama dan total 48 |
| Batas (Boundary) | Filter tanpa hasil | "Tidak ada data" |

#### FR Umum 4: Tampilan formulir input **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Pertemuan BA; wireframe tampilan bersama |
| Aktor | Semua pengguna |
| Deskripsi | Tampilan standar untuk mengisi data: kolom wajib bertanda bintang, pesan galat di bawah kolom, tombol Simpan dan Batal. |
| Task proses | Semua |

**Acceptance criteria**

- **Given** kolom wajib kosong, **When** pengguna menekan Simpan, **Then** sistem menolak dan menyebut kolom yang kurang.
- **Given** seluruh kolom valid, **When** pengguna menekan Simpan, **Then** sistem menyimpan data dan kembali ke tabel.

**Mockup**

![Tampilan formulir input](../img/umum-4-formulir.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Kolom isian | Teks, pilihan, tanggal | Kolom wajib bertanda * |
| Keterangan, Lampiran | Teks, berkas | Opsional |
| Simpan, Batal | Tombol | Simpan memeriksa kolom wajib; Batal kembali ke tabel |

Pesan galat: "Kolom wajib diisi."

**Test Scenario ringkas** (TS Umum 4; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Semua kolom valid | Tersimpan dan kembali ke tabel |
| Batas (Boundary) | Satu kolom wajib kosong | Ditolak dan kolom disebut |

### Modul M1: Penugasan survei

#### FR-VKPM-01 Penugasan survei menurut wilayah **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10; Berita Acara modul K8 |
| Aktor | Petugas verifikasi |
| Deskripsi | Petugas menugaskan kunjungan survei atas pemohon terdata kepada pendamping yang wilayah pendampingannya mencakup wilayah pemohon. Wilayah pendampingan dibaca dari Kelompok 9; subsistem ini tidak menetapkannya. |
| Task proses | T-01 |

**Acceptance criteria**

- **Given** pemohon di Kec. Contoh dan pendamping dengan wilayah Kec. Contoh yang masih berlaku, **When** petugas menugaskan survei dengan tanggal kunjungan, **Then** status pemohon menjadi "Ditugaskan" dan tugas muncul di daftar pendamping tersebut.
- **Given** pendamping dengan wilayah di kecamatan lain, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.
- **Given** pendamping yang masa berlaku wilayahnya sudah habis, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.

**Mockup**

![Tugaskan survei](../img/vkpm-01-penugasan.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Data calon penerima | Kartu baca saja | Dari Kelompok 9; tidak dapat diubah |
| Pendamping | Pilihan | Hanya pendamping dengan wilayah berlaku dan mencakup pemohon |
| Tanggal kunjungan | Tanggal | Tidak boleh sebelum hari ini |
| Tugaskan survei | Tombol | Mengubah status menjadi Ditugaskan |

Pesan galat: "Pilih pendamping."; "Tanggal kunjungan tidak boleh sebelum hari ini."

**Test Scenario ringkas** (TS-VKPM-01; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Menugaskan pemohon Kec. Contoh ke pendamping Kec. Contoh | Status "Ditugaskan"; tugas muncul di pendamping |
| Benar (Right) | Pendamping luar wilayah dicari | Tidak tampil |
| Kebalikan (Inverse) | Penugasan diubah ke pendamping lain, lalu dilihat riwayatnya | Penugasan lama tercatat, yang baru berlaku |
| Batas (Boundary) | Tanggal kunjungan: hari ini | Diterima |
| Batas (Boundary) | Tanggal kunjungan: kemarin | Ditolak |
| Batas (Boundary) | Wilayah pendamping berakhir hari ini | Masih tampil hari itu, tidak tampil keesokan harinya (menunggu konfirmasi) |
| Silang (Cross-check) | Jumlah "Ditugaskan" di rekap dibandingkan daftar tugas pendamping | Sama |

### Modul M2: Hasil survei dan pencatatan luring

#### FR-VKPM-02 Pencatatan hasil survei, izin, dan foto **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must (hasil survei); Should (foto) |
| Sumber | Lembar pendaftaran Kelompok 10 |
| Aktor | Pendamping; petugas verifikasi |
| Deskripsi | Pendamping mencatat hasil survei di lapangan: kunjungan, orang yang ditemui, kondisi sosial-ekonomi, dan catatan. Foto keadaan tempat tinggal hanya dapat ditambahkan bila penerima manfaat mengizinkan dan izin itu dicatat. Petugas menyatakan hasil lengkap atau mengembalikannya. Sistem hanya mencatat; penilaian tetap oleh manusia. |
| Task proses | T-02, T-03 |

**Acceptance criteria**

- **Given** pemohon berstatus "Ditugaskan", **When** pendamping mengirim hasil survei dengan kolom wajib terisi, **Then** hasil tersimpan terkait pemohon dan menunggu pemeriksaan petugas.
- **Given** izin foto tidak dicentang, **When** pendamping mencoba menambahkan foto, **Then** sistem menolak dan tombol tambah foto tidak aktif.
- **Given** hasil survei dinyatakan tidak lengkap oleh petugas, **When** petugas mengembalikannya dengan catatan, **Then** status tetap "Ditugaskan" dan pendamping melihat catatan pengembalian.
- **Given** petugas menyatakan hasil lengkap, **When** petugas menyimpan, **Then** status pemohon menjadi "Survei selesai".

**Mockup**

![Hasil survei](../img/vkpm-02-hasil-survei.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Tanggal kunjungan, Orang yang ditemui, Status tempat tinggal | Kolom | Wajib |
| Kondisi sosial-ekonomi, Catatan pendamping | Kolom teks | Wajib |
| Izin foto | Kotak centang | Bila tidak dicentang, foto tidak dapat ditambahkan |
| Foto | Berkas gambar | JPG atau PNG; maksimal 5 MB; maksimal 5 foto |
| Simpan sebagai draf, Kirim hasil survei | Tombol | Draf dapat dilanjutkan; kirim memeriksa kolom wajib |

Pesan galat: "Kondisi wajib diisi."; "Foto harus JPG atau PNG dan tidak lebih dari 5 MB."

**Test Scenario ringkas** (TS-VKPM-02; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Hasil survei dikirim dengan kolom wajib terisi | Tersimpan dan menunggu pemeriksaan |
| Benar (Right) | Foto ditambahkan dengan izin dicentang | Foto tersimpan terkait hasil survei |
| Benar (Right) | Foto ditambahkan tanpa izin | Ditolak |
| Kebalikan (Inverse) | Hasil disimpan lalu dibuka kembali | Seluruh isian sama |
| Batas (Boundary) | Foto 5 MB tepat | Diterima |
| Batas (Boundary) | Foto lebih dari 5 MB | Ditolak |
| Batas (Boundary) | Foto keenam | Ditolak |
| Batas (Boundary) | Catatan: kosong | Ditolak |
| Silang (Cross-check) | Jumlah foto di aplikasi dibandingkan jumlah foto pada rekap pendamping | Sama |

#### FR-VKPM-03 Pencatatan hasil survei tanpa koneksi dan sinkronisasi **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (perangkat tetap bekerja tanpa koneksi) |
| Aktor | Pendamping |
| Deskripsi | Aplikasi pendamping tetap dapat dipakai untuk mencatat hasil survei dan foto saat tanpa koneksi. Hasil disimpan di perangkat, ditandai "Menunggu dikirim", dikirim otomatis saat koneksi pulih, dan tidak hilang atau terkirim ganda. |
| Task proses | T-02 |

**Acceptance criteria**

- **Given** pendamping telah memuat tugasnya saat ada koneksi dan kini tanpa koneksi, **When** pendamping mengisi dan menyimpan hasil survei, **Then** hasil tersimpan di perangkat dan berstatus "Menunggu dikirim".
- **Given** hasil survei menunggu dikirim, **When** koneksi pulih, **Then** hasil dikirim otomatis, tercatat di server satu kali, dan tanda berubah menjadi "Terkirim".
- **Given** pengiriman terputus di tengah jalan, **When** pendamping mengirim ulang, **Then** server tidak membuat catatan ganda dan tidak menimpa hasil yang sudah ada tanpa pemberitahuan.
- **Given** perangkat hilang atau dikunci, **When** akun pendamping dinonaktifkan, **Then** data lokal tidak dapat dibuka tanpa login ulang dan hasil yang sudah terkirim tidak terpengaruh.

**Mockup**

![Menunggu dikirim](../img/vkpm-03-luring.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Spanduk mode luring | Pemberitahuan | Tampil saat tidak ada koneksi |
| Daftar menunggu dikirim | Tabel | Hasil, waktu catat, jumlah foto, status kirim |
| Kirim sekarang | Tombol | Mencoba mengirim seluruh antrean |
| Status kirim | Penanda | Menunggu koneksi, Gagal kirim, Terkirim |

Pesan galat: "Hasil belum terkirim. Akan dicoba lagi saat ada koneksi."

**Test Scenario ringkas** (TS-VKPM-03; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Mencatat hasil survei saat tanpa koneksi | Tersimpan di perangkat dan "Menunggu dikirim" |
| Benar (Right) | Koneksi pulih | Terkirim otomatis dan satu kali |
| Kebalikan (Inverse) | Hasil terkirim lalu dibuka dari server | Sama dengan yang dicatat di perangkat |
| Batas (Boundary) | Koneksi putus saat mengirim | Hasil tetap di perangkat dan dicoba lagi |
| Batas (Boundary) | Pengiriman ganda | Server menolak catatan ganda |
| Batas (Boundary) | Tiga hasil dan 15 foto menunggu | Seluruhnya terkirim tanpa ada yang hilang |
| Silang (Cross-check) | Jumlah hasil di perangkat dibandingkan jumlah di server setelah sinkron | Sama |

### Modul M3: Kriteria dan penilaian

#### FR-VKPM-04 Pengelolaan kriteria kelayakan tertulis **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (kriteria tertulis) |
| Aktor | Pihak berwenang |
| Deskripsi | Kriteria kelayakan tertulis BMTZ disimpan sebagai data, bukan di kode program. Perubahan kriteria menerbitkan versi baru; penilaian lama tetap mengacu ke versi saat dinilai. Isi kriteria menunggu BMTZ. |
| Task proses | T-04 |

**Acceptance criteria**

- **Given** kriteria versi 1 berlaku, **When** pihak berwenang menerbitkan versi 2, **Then** penilaian berikutnya memakai versi 2 dan penilaian lama tetap mengacu ke versi 1.
- **Given** kode kriteria sudah dipakai pada versi yang sama, **When** pihak berwenang menyimpan, **Then** sistem menolak dan meminta kode lain.
- **Given** pengguna bukan pihak berwenang, **When** mencoba mengubah kriteria, **Then** sistem menolak dengan 403.

**Mockup**

![Kriteria kelayakan](../img/vkpm-04-kriteria.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Daftar kriteria | Tabel | Kode, uraian, jenis jawaban, wajib dinilai |
| Tambah kriteria | Tombol | Membuka formulir |
| Terbitkan versi baru | Tombol | Mengunci versi dan memberlakukannya untuk penilaian baru |

Pesan galat: "Kode kriteria sudah dipakai."; "Uraian wajib diisi."

**Test Scenario ringkas** (TS-VKPM-04; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Menerbitkan versi baru | Versi baru berlaku; riwayat versi lama tetap |
| Kebalikan (Inverse) | Versi baru dibuka kembali | Seluruh kriteria sama |
| Batas (Boundary) | Kode: 2 karakter | Diterima |
| Batas (Boundary) | Kode: 11 karakter | Ditolak |
| Batas (Boundary) | Uraian: kosong | Ditolak |
| Silang (Cross-check) | Penilaian lama dibandingkan versi kriteria yang tercatat | Sama |

#### FR-VKPM-05 Penilaian kelayakan menurut kriteria **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 |
| Aktor | Petugas verifikasi |
| Deskripsi | Petugas menilai pemohon pada setiap kriteria versi berlaku (memenuhi, tidak memenuhi, atau tidak dapat dinilai) berdasarkan hasil survei, dan menulis catatan. Sistem menampilkan ringkasan jumlah kriteria yang terpenuhi, tetapi tidak menetapkan kelayakan. |
| Task proses | T-04 |

**Acceptance criteria**

- **Given** pemohon berstatus "Survei selesai", **When** petugas menilai seluruh kriteria wajib dan menyimpan dengan catatan, **Then** penilaian tersimpan beserta versi kriteria, penilai, dan waktu.
- **Given** ada kriteria wajib belum dinilai, **When** petugas menyimpan, **Then** sistem menolak dan menyebut kriteria yang kurang.
- **Given** seluruh kriteria terpenuhi, **When** petugas menyimpan, **Then** status tidak berubah menjadi "Layak"; keputusan tetap di tangan pihak berwenang.

**Mockup**

![Penilaian kelayakan](../img/vkpm-05-penilaian.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Ringkasan hasil survei | Kartu baca saja | Dari FR-VKPM-02 |
| Kriteria versi berlaku | Pilihan per baris | Memenuhi, tidak memenuhi, tidak dapat dinilai |
| Ringkasan | Teks | Jumlah kriteria terpenuhi; bukan keputusan |
| Catatan penilai | Kolom teks | Wajib |
| Simpan penilaian | Tombol | Menyimpan penilaian |

Pesan galat: "Nilai kriteria KR-01."; "Catatan wajib diisi."

**Test Scenario ringkas** (TS-VKPM-05; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Seluruh kriteria dinilai dengan catatan | Tersimpan |
| Benar (Right) | Seluruh kriteria memenuhi | Status tidak otomatis "Layak" |
| Kebalikan (Inverse) | Penilaian disimpan lalu dibuka kembali | Seluruh isian sama |
| Batas (Boundary) | Satu kriteria wajib kosong | Ditolak |
| Batas (Boundary) | Catatan: kosong | Ditolak |
| Silang (Cross-check) | Ringkasan "2 dari 3" dibandingkan baris yang dinilai | Sama |

#### FR-VKPM-06 Penggolongan menurut delapan asnaf **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (delapan asnaf untuk dana zakat) |
| Aktor | Petugas verifikasi |
| Deskripsi | Untuk penerima yang direncanakan menerima dana zakat, petugas memilih satu dari delapan golongan asnaf (fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, ibnu sabil) dan menulis dasarnya. Untuk dana infak atau sedekah, asnaf tidak diisi. Daftar asnaf yang dipakai BMTZ menunggu konfirmasi. |
| Task proses | T-04 |

**Acceptance criteria**

- **Given** sumber dana zakat, **When** petugas memilih asnaf "Miskin" dan menulis dasarnya, **Then** penggolongan tersimpan dan status menjadi "Dinilai".
- **Given** sumber dana zakat, **When** petugas menyimpan tanpa asnaf, **Then** sistem menolak dan meminta asnaf.
- **Given** sumber dana infak, **When** petugas menyimpan tanpa asnaf, **Then** sistem menerima.

**Mockup**

![Penggolongan asnaf](../img/vkpm-06-asnaf.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Sumber dana | Pilihan | Zakat, infak, sedekah |
| Golongan asnaf | Pilihan | Delapan golongan; wajib bila zakat |
| Dasar penggolongan | Kolom teks | Wajib bila zakat |
| Simpan golongan | Tombol | Menyimpan |

Pesan galat: "Pilih golongan asnaf."; "Dasar wajib diisi."

**Test Scenario ringkas** (TS-VKPM-06; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Zakat dengan asnaf Miskin | Tersimpan |
| Benar (Right) | Infak tanpa asnaf | Diterima |
| Batas (Boundary) | Zakat tanpa asnaf | Ditolak |
| Batas (Boundary) | Zakat dengan dua asnaf | Hanya satu yang dapat dipilih |
| Batas (Boundary) | Dasar: kosong pada zakat | Ditolak |
| Silang (Cross-check) | Jumlah per asnaf di rekap dibandingkan jumlah di daftar | Sama |

### Modul M4: Keputusan dan keberatan

#### FR-VKPM-07 Keputusan kelayakan beserta pemutus dan dasar **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10; Berita Acara modul K8 |
| Aktor | Pihak berwenang |
| Deskripsi | Pihak berwenang menetapkan layak atau tidak layak beserta dasar keputusan dan, bila layak, kategori bantuan. Sistem mencatat pemutus dan waktu, tidak menetapkan kelayakan secara otomatis. Pemisahan penilai dan pemutus tidak dimasukkan sebagai kebutuhan; dicatat sebagai kandidat CR-01 (5.4). |
| Task proses | T-05 |

**Acceptance criteria**

- **Given** pemohon berstatus "Dinilai", **When** pihak berwenang memilih "Layak", mengisi dasar, dan kategori "Pendidikan", **Then** status menjadi "Layak" dan putusan, dasar, kategori, pemutus, dan waktu tersimpan.
- **Given** pemohon berstatus "Dinilai" dan seluruh kriteria terpenuhi, **When** tidak ada pihak berwenang yang memutuskan, **Then** status tidak berubah.
- **Given** pihak berwenang memilih "Tidak layak" tanpa dasar, **When** menyimpan, **Then** sistem menolak dan meminta dasar.

**Mockup**

![Putuskan kelayakan](../img/vkpm-07-keputusan.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Penilaian, Survei | Kartu baca saja | Hanya peran berwenang |
| Putusan, Kategori bantuan, Dasar keputusan | Pilihan dan kolom | Dasar wajib; kategori wajib bila layak |
| Simpan keputusan | Tombol | Mencatat putusan, pemutus, dan waktu |

Pesan galat: "Pilih putusan."; "Dasar keputusan wajib diisi."

**Test Scenario ringkas** (TS-VKPM-07; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Putusan "Layak" dengan dasar dan kategori | Status "Layak"; semua data tersimpan |
| Benar (Right) | Seluruh kriteria terpenuhi tanpa keputusan | Status tetap "Dinilai" |
| Kebalikan (Inverse) | Putusan diubah menjadi "Tidak layak" lewat tinjauan keberatan | Kedua putusan tercatat, yang terbaru berlaku |
| Batas (Boundary) | Dasar: kosong | Ditolak |
| Batas (Boundary) | Dasar: 500 karakter | Diterima |
| Batas (Boundary) | Dasar: 501 karakter | Ditolak |
| Silang (Cross-check) | Jumlah "Layak" di rekap dibandingkan daftar | Sama |

#### FR-VKPM-08 Pencatatan keberatan atas keputusan **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (pencatatan keberatan) |
| Aktor | Petugas verifikasi; pihak berwenang |
| Deskripsi | Penerima manfaat dapat menyampaikan keberatan atas keputusan kepada BMTZ. Petugas mencatat keberatan (tanggal, cara penerimaan, alasan), lalu pihak berwenang meninjau dan memilih hasil. Keputusan lama tidak dihapus. Batas waktu pengajuan dan jalur tinjauan menunggu konfirmasi BMTZ. |
| Task proses | T-07 |

**Acceptance criteria**

- **Given** keputusan "Tidak layak" sudah tersimpan, **When** petugas mencatat keberatan dengan alasan, **Then** status menjadi "Keberatan diajukan" dan keputusan lama tetap tersimpan.
- **Given** keberatan diajukan, **When** peninjau memilih "Putusan diubah" dan membuat keputusan baru, **Then** keputusan baru berlaku dan keputusan lama menjadi riwayat.
- **Given** keberatan diajukan, **When** peninjau memilih "Putusan dipertahankan", **Then** status kembali ke putusan semula dan hasil tinjauan tercatat.

**Mockup**

![Keberatan atas keputusan](../img/vkpm-08-keberatan.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Keputusan yang diajukan keberatan | Kartu baca saja | Putusan, tanggal, pemutus, dasar |
| Tanggal diterima, Diterima melalui, Alasan | Kolom | Wajib |
| Peninjau, Hasil tinjauan | Pilihan | Wajib |
| Catat keberatan, Simpan hasil tinjauan | Tombol | Mengubah status dan menulis riwayat |

Pesan galat: "Alasan wajib diisi."; "Pilih hasil tinjauan."

**Test Scenario ringkas** (TS-VKPM-08; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Keberatan dicatat lalu putusan diubah | Keputusan baru berlaku; lama jadi riwayat |
| Benar (Right) | Keberatan dicatat lalu putusan dipertahankan | Status semula; hasil tinjauan tercatat |
| Kebalikan (Inverse) | Keputusan lama dibuka setelah diubah | Tetap dapat dilihat |
| Batas (Boundary) | Alasan: kosong | Ditolak |
| Batas (Boundary) | Tanggal diterima: besok | Ditolak |
| Batas (Boundary) | Keberatan setelah batas waktu | Peringatan tampil (menunggu batas dari BMTZ) |
| Silang (Cross-check) | Jumlah keberatan di rekap dibandingkan daftar | Sama |

### Modul M5: Masa berlaku, verifikasi ulang, dan rekap

#### FR-VKPM-09 Masa berlaku status kelayakan dan verifikasi ulang **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (masa berlaku dan penjadwalan verifikasi ulang) |
| Aktor | Pihak berwenang; petugas verifikasi |
| Deskripsi | Setiap status "Layak" memiliki tanggal mulai dan tanggal berakhir. Sistem menampilkan daftar penerima yang mendekati atau melewati tanggal berakhir, dan petugas menugaskan survei ulang lewat FR-VKPM-01. Penerima yang melewati tanggal berakhir tanpa verifikasi ulang berstatus "Perlu verifikasi ulang". Lama berlaku menunggu konfirmasi BMTZ (usulan awal 12 bulan, peringatan 30 hari). |
| Task proses | T-08 |

**Acceptance criteria**

- **Given** keputusan "Layak" disimpan pada 10/11/2026 dengan lama berlaku 12 bulan, **When** tanggal berakhir dihitung, **Then** tanggal berakhir adalah 10/11/2027.
- **Given** penerima berlaku sampai 05/12/2026 dan peringatan 30 hari, **When** tanggal hari ini 18/11/2026, **Then** penerima tampil pada daftar jatuh tempo.
- **Given** tanggal berakhir telah lewat tanpa verifikasi ulang, **When** hari berganti, **Then** status menjadi "Perlu verifikasi ulang".
- **Given** survei ulang ditugaskan dan keputusan baru "Layak" disimpan, **When** tanggal berakhir dihitung ulang, **Then** masa berlaku baru dihitung dari keputusan baru.

**Mockup**

![Masa berlaku dan verifikasi ulang](../img/vkpm-09-verifikasi-ulang.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Kartu jatuh tempo | Angka | Jumlah jatuh tempo dan sudah lewat |
| Tabel masa berlaku | Tabel | Penerima, mulai, berakhir, status |
| Tugaskan survei ulang | Tautan | Membuka FR-VKPM-01 |
| Pengaturan masa berlaku | Formulir | Lama berlaku dan peringatan |

Pesan galat: "Lama berlaku harus 1 sampai 60 bulan."

**Test Scenario ringkas** (TS-VKPM-09; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Layak 12 bulan dari 10/11/2026 | Berakhir 10/11/2027 |
| Benar (Right) | Tanggal berakhir terlewati | Status "Perlu verifikasi ulang" |
| Kebalikan (Inverse) | Verifikasi ulang selesai | Masa berlaku baru; riwayat lama tersimpan |
| Batas (Boundary) | Lama berlaku: 1 bulan | Diterima |
| Batas (Boundary) | Lama berlaku: 0 bulan | Ditolak |
| Batas (Boundary) | Lama berlaku: 61 bulan | Ditolak |
| Batas (Boundary) | Hari jatuh tempo tepat | Tampil sebagai jatuh tempo |
| Silang (Cross-check) | Jumlah "Perlu verifikasi ulang" di rekap dibandingkan daftar | Sama |

#### FR-VKPM-10 Daftar, pencarian, dan rekap verifikasi **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Should |
| Sumber | Pertemuan klien (pencarian dan rekap); lembar pendaftaran |
| Aktor | Petugas verifikasi; pihak berwenang |
| Deskripsi | Pengguna mencari dan menyaring penerima menurut nama, wilayah, status, asnaf, dan periode, serta melihat rekap jumlah per status dan per asnaf. Hasil dibatasi menurut peran dan wilayah. |
| Task proses | Semua |

**Acceptance criteria**

- **Given** data terdapat 48 penerima, **When** pengguna menyaring menurut wilayah dan status, **Then** sistem menampilkan hanya yang cocok beserta jumlahnya.
- **Given** periode dengan tanggal akhir sebelum tanggal awal, **When** pengguna menyaring, **Then** sistem menolak dan menjelaskan.
- **Given** pendamping membuka daftar, **When** pendamping mencari penerima di luar wilayahnya, **Then** sistem tidak menampilkan hasil.

**Mockup**

![Daftar dan rekap verifikasi](../img/vkpm-10-rekap.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Cari, Wilayah, Status, Periode | Kolom dan pilihan | Menyaring daftar dan rekap |
| Kartu status | Angka | Jumlah per status |
| Layak per asnaf | Angka | Jumlah per asnaf |
| Tabel | Tabel | Nama, wilayah, pendamping, status |

Pesan galat: "Tanggal akhir tidak boleh sebelum tanggal awal."; "Tidak ada data."

**Test Scenario ringkas** (TS-VKPM-10; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Filter wilayah dan status | Hanya yang cocok tampil |
| Kebalikan (Inverse) | Filter dilepas | Seluruh data kembali |
| Batas (Boundary) | Periode satu hari | Diterima |
| Batas (Boundary) | Akhir sebelum awal | Ditolak |
| Batas (Boundary) | Kata kunci 100 karakter | Diterima |
| Silang (Cross-check) | Jumlah rekap dibandingkan jumlah baris tabel | Sama |

### Modul M6: Pengguna, peran, dan hak akses

#### FR-VKPM-11 Peran, hak akses menurut wilayah, dan catatan akses **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must (peran dan akses); Should (catatan akses) |
| Sumber | Lembar pendaftaran (RBAC; tabel peran milik subsistem; TOTP) |
| Aktor | Admin |
| Deskripsi | Admin mengelola akun Google, peran, dan status. Hak akses diperiksa di server: pendamping hanya membuka penerima di wilayah pendampingannya (dibaca dari Kelompok 9), peran lain menurut tabel peran subsistem. Staf wajib memakai TOTP. Setiap pembukaan data penerima dicatat (siapa, data siapa, kapan). |
| Task proses | T-01 sampai T-09 |

**Acceptance criteria**

- **Given** pendamping dengan wilayah Kec. Contoh, **When** pendamping membuka penerima di Kec. Lain lewat tautan langsung, **Then** sistem menolak dengan 403.
- **Given** Admin menambah akun dan peran, **When** Admin menyimpan, **Then** akun dapat login dan hanya melihat menu perannya.
- **Given** pengguna membuka data penerima, **When** Admin melihat catatan akses, **Then** tampil pengguna, penerima, dan waktu.

**Mockup**

![Peran dan wilayah](../img/vkpm-11-peran.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Daftar akun | Tabel | Akun Google, peran, wilayah, TOTP, status |
| Tambah akun | Formulir | Akun Google dan peran |
| Wilayah | Kolom baca saja | Dibaca dari Kelompok 9 |
| Catatan akses | Tab | Siapa membuka data siapa dan kapan; tidak dapat diubah |

Pesan galat: "Akun Google tidak valid atau sudah terdaftar."; "Pilih peran."

**Test Scenario ringkas** (TS-VKPM-11; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Pendamping membuka penerima di wilayahnya | Berhasil |
| Benar (Right) | Pendamping memanggil endpoint peran tinggi langsung | 403 |
| Batas (Boundary) | Wilayah pendamping habis hari ini | Akses sampai akhir hari (menunggu konfirmasi) |
| Batas (Boundary) | Akun nonaktif | Login ditolak |
| Silang (Cross-check) | Catatan akses dibandingkan aksi yang dilakukan pada uji | Sama |

### Modul M7: Layanan data antarsubsistem

#### FR-VKPM-12 Layanan data untuk Kelompok 9 dan Kelompok 12 **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran (pasangan Kelompok 9; rekap per asnaf dan wilayah ke Kelompok 12); kode wilayah Kemendagri |
| Aktor | Sistem Kelompok 9; sistem Kelompok 12 |
| Deskripsi | Subsistem menyediakan API: (1) status kelayakan penerima beserta masa berlaku untuk Kelompok 9; (2) rekap jumlah penerima per asnaf dan per wilayah, tanpa identitas perseorangan dan memakai kode wilayah administrasi, untuk Kelompok 12, beserta waktu pembaruan. Subsistem juga membaca pemohon dan wilayah pendampingan dari Kelompok 9. Kontrak rinci ada di OpenAPI. |
| Task proses | T-09 |

**Acceptance criteria**

- **Given** Kelompok 12 memiliki kredensial sah, **When** mengambil rekap per asnaf dan wilayah, **Then** respons memuat jumlah dan waktu pembaruan, tanpa nama, NIK, atau alamat.
- **Given** Kelompok 9 memiliki kredensial sah, **When** mengambil status penerima, **Then** respons memuat status kelayakan, tanggal keputusan, dan masa berlaku.
- **Given** kredensial tidak sah, **When** memanggil API, **Then** sistem menjawab 401 atau 403.

**Test Scenario ringkas** (TS-VKPM-12; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Rekap per asnaf dan wilayah dipanggil | Jumlah sesuai data; tanpa identitas |
| Benar (Right) | Status penerima dipanggil Kelompok 9 | Status sesuai keputusan terakhir |
| Batas (Boundary) | Periode tidak valid | 400 |
| Batas (Boundary) | Kredensial salah | 401 atau 403 |
| Silang (Cross-check) | Jumlah rekap API dibandingkan rekap layar (FR-VKPM-10) | Sama |

## 3.3 Usability requirements (Persyaratan Kegunaan)

| ID | Kebutuhan | Ukuran | Status |
|---|---|---|---|
| NFR-U1 | Antarmuka terbaca dan dapat dipakai pada lebar layar telepon, terutama layar pendamping | Lebar minimal 360 px; tombol utama terjangkau tanpa gulir horizontal | USULAN |
| NFR-U2 | Pesan galat menjelaskan cara memperbaiki masukan | Setiap penolakan validasi menyebut kolom dan alasan | DUGAAN |
| NFR-U3 | Pendamping menyelesaikan satu hasil survei beserta tiga foto | Maksimal 10 menit di luar waktu kunjungan oleh pendamping yang sudah dilatih; diukur saat UAT | USULAN |

## 3.4 Performance requirements (Persyaratan Kinerja)

Angka diisi bersama klien; tidak memakai kata "cepat" tanpa ukuran.

| ID | Kebutuhan | Ukuran | Status |
|---|---|---|---|
| NFR-P1 | Kapasitas data: jumlah pemohon yang diverifikasi dan pertumbuhan per tahun | Dirancang untuk 5.000 penerima dan pertumbuhan 1.000 per tahun; angka sebenarnya menunggu BMTZ | USULAN |
| NFR-P2 | Kapasitas pengguna: akun per peran dan pengguna bersamaan saat puncak | Dirancang untuk 30 akun (pendamping terbanyak) dan 10 pengguna bersamaan; angka sebenarnya menunggu BMTZ | USULAN |
| NFR-P3 | Waktu respons halaman daftar, detail, dan rekap | Tampil maksimal 3 detik pada 10 pengguna bersamaan | USULAN |
| NFR-P4 | Berkas foto hasil survei | JPG atau PNG; maksimal 5 MB per foto dan 5 foto per hasil survei; angka sebenarnya menunggu BMTZ | USULAN |

## 3.5 Logical database requirements (Persyaratan Basis Data Logis)

Entitas utama. Rancangan skema ditetapkan di dokumen perancangan; ERD logis **tidak disalin** ke SRS agar tidak menyimpang saat berubah.

| Entitas | Isi utama | Memuat data pribadi | Masa simpan |
|---|---|---|---|
| Salinan pemohon (dari Kelompok 9) | Pengenal, nama, kode wilayah, status | Ya (identitas) | Menunggu BMTZ |
| Penugasan survei | Pemohon, pendamping, tanggal, status | Tidak langsung | Menunggu BMTZ |
| Hasil survei | Kunjungan, orang ditemui, kondisi, catatan | Ya (data pribadi spesifik) | Menunggu BMTZ |
| Foto dan izin foto | Berkas, izin, waktu | Ya | Menunggu BMTZ |
| Kriteria dan versi kriteria | Kode, uraian, wajib, versi | Tidak | Riwayat tidak dihapus |
| Penilaian | Hasil per kriteria, versi kriteria, penilai, catatan | Ya (data pribadi spesifik) | Menunggu BMTZ |
| Penggolongan asnaf | Sumber dana, asnaf, dasar | Tidak langsung | Menunggu BMTZ |
| Keputusan kelayakan | Putusan, dasar, kategori, pemutus, waktu, masa berlaku | Tidak langsung | Riwayat tidak dihapus |
| Keberatan | Tanggal, cara terima, alasan, peninjau, hasil | Ya | Menunggu BMTZ |
| Pengguna, peran | Akun Google, peran, status TOTP | Ya (surel) | Selama akun aktif |
| Log akses | Pengguna, penerima, waktu | Tidak langsung | Menunggu BMTZ |
| Kode wilayah | Kode dan nama wilayah Kemendagri | Tidak | Tetap |

Aturan: tidak ada *foreign key* lintas subsistem; hubungan ke Kelompok 9 dan 12 lewat pengenal dan API.

## 3.6 Design constraints (Batasan Desain)

| ID | Batasan |
|---|---|
| DC-01 | Arsitektur berlapis (*controller, service, repository*) dengan aturan bisnis di *service* (program studi) |
| DC-02 | Kontrak API ditulis dalam OpenAPI dan diterbitkan sebelum struktur database dirancang bebas |
| DC-03 | Data subsistem lain hanya diakses lewat API, bukan database langsung |
| DC-04 | Pembatasan akses menurut peran dan wilayah diterapkan di satu tempat terpusat di server |
| DC-05 | Pengembangan memakai data sintetis sampai perjanjian pemrosesan data dan NDA ditandatangani |
| DC-06 | Aplikasi pendamping dapat berjalan tanpa koneksi dengan penyimpanan di perangkat dan sinkronisasi saat koneksi pulih; teknik penerapan ditetapkan arsitek |
| DC-07 | Bahasa pemrograman dan basis data ditetapkan oleh arsitek; belum ditentukan |

## 3.7 Standards compliance (Kepatuhan pada Standar)

| ID | Standar atau ketentuan | Dampak | Status |
|---|---|---|---|
| STD-01 | Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi | Dasar NFR-S3: pembatasan akses, izin foto, catatan akses, retensi | Berlaku |
| STD-02 | Ketentuan pengelolaan zakat yang berlaku bagi BMTZ, termasuk delapan asnaf (mis. Undang-Undang Nomor 23 Tahun 2011 tentang Pengelolaan Zakat) | Dasar pilihan asnaf pada FR-VKPM-06 | **Perlu diverifikasi**: acuan yang dipakai BMTZ belum dikonfirmasi |
| STD-03 | Kode wilayah administrasi Kementerian Dalam Negeri | Dasar kode wilayah pada rekap ke Kelompok 12 | Berlaku |
| STD-04 | RFC 6238 (TOTP: *Time-Based One-Time Password*) | Dasar verifikasi OTP staf pada FR Umum 1 | Berlaku |

## 3.8 Software system attributes (Atribut Sistem Perangkat Lunak)

| ID | Atribut | Kebutuhan | Ukuran | Status |
|---|---|---|---|---|
| NFR-S1 | Keamanan | Login staf lewat akun Google disertai TOTP; token berumur terbatas dengan mekanisme pembaruan; tidak ada kata sandi yang disimpan | Masa sesi 8 jam | USULAN |
| NFR-S2 | Keamanan | Seluruh pembatasan akses, termasuk wilayah pendamping, diperiksa di server | Permintaan tidak sah langsung ke API ditolak | DUGAAN |
| NFR-S3 | Privasi | Hasil survei, foto tempat tinggal, dan penilaian diperlakukan sebagai data pribadi (UU No. 27 Tahun 2022) dan hanya dibuka peran berwenang | Peran yang boleh membuka ditetapkan BMTZ; sebelum itu hanya pihak berwenang dan petugas verifikasi | USULAN, menunggu BMTZ |
| NFR-S4 | Keamanan | Tidak ada kredensial di kode maupun riwayat repository | Pemindai rahasia pada *pipeline* lulus | DUGAAN |
| NFR-S5 | Retensi | Data dan dokumen disimpan selama jangka waktu yang ditetapkan BMTZ dan dapat ditelusuri saat audit | Menunggu ketentuan BMTZ | MENUNGGU DATA |
| NFR-S6 | Ketersediaan | Pencatatan hasil survei tetap bekerja tanpa koneksi dan tidak kehilangan data | Hasil yang disimpan luring terkirim seluruhnya setelah koneksi pulih pada uji dengan 20 hasil dan 60 foto | DRAF |
| NFR-S7 | Keandalan | Operasi yang mengubah beberapa tabel (keputusan, riwayat, masa berlaku) dibatalkan seluruhnya bila satu langkah gagal | Uji integrasi lulus | DUGAAN |
| NFR-S8 | Pemeliharaan | Aplikasi dapat dijalankan anggota lain dari repository hanya dengan mengikuti dokumentasi | Instalasi oleh orang di luar tim berhasil | DUGAAN |
| NFR-S9 | Portabilitas | Aplikasi berjalan di peramban modern pada ponsel dan laptop | Dua versi terbaru Chrome, Edge, Firefox, dan Safari | USULAN |
| NFR-S10 | Keamanan | Data hasil survei dan foto yang disimpan sementara di perangkat dilindungi dan dihapus dari perangkat setelah terkirim | Tidak terbaca tanpa login; terhapus setelah konfirmasi server | USULAN |

## 3.9 Supporting information (Informasi Pendukung)

### 3.9.1 Contoh formulir dan dokumen klien

**Belum diterima.** Kriteria kelayakan tertulis BMTZ, contoh formulir survei, dan daftar asnaf yang dipakai diminta kepada BMTZ. Setelah diterima, hanya versi yang telah dibersihkan dari data pribadi yang dilampirkan di sini.

### 3.9.2 Status pemohon pada subsistem ini **[DRAF]**

![Status pemohon](../img/state.png){width=5.3in}

Daftar status final dikonfirmasi BMTZ. Status "Diajukan" dan "Dokumen belum lengkap" milik Kelompok 9; subsistem ini mulai dari "Menunggu penugasan".

### 3.9.3 Dokumentasi untuk pengguna **[DRAF]**

| Dokumen | Pembaca | Isi | Format |
|---|---|---|---|
| Panduan pengguna per peran | Pendamping, petugas, pihak berwenang, Admin | Langkah kerja tiap peran, contoh layar, arti pesan galat | DOCX/PDF |
| Panduan pendamping di lapangan | Pendamping | Cara mencatat tanpa koneksi, mengambil foto dengan izin, dan memeriksa status kirim | DOCX/PDF |
| Panduan pemasangan dan pemeliharaan | Administrator BMTZ | Pemasangan, pencadangan, pemulihan data | DOCX/PDF |
| Materi pelatihan | Seluruh pengguna | Ringkasan alur kerja dan latihan dengan data sintetis | Slide atau DOCX |

# 4. Verification (Verifikasi)

Metode: **T** = uji, **I** = inspeksi dokumen atau kode, **D** = demonstrasi bersama klien. Setiap baris terhubung ke RTM (5.3). Kasus uji per FR ada pada folder `04-pengujian-dan-penerimaan/Test-Scenario/` (TS-VKPM-01 sampai TS-VKPM-12) dan memakai teknik RIGHT-BICEP, nilai batas, dan pemeriksaan silang.

| ID | Metode | Cara verifikasi |
|---|---|---|
| FR Umum 1 sampai 4 | T, D | Uji tampilan dan perilaku pada empat tampilan bersama; demonstrasi UAT |
| FR-VKPM-01, FR-VKPM-02 | T, D | Uji integrasi per *acceptance criteria*; demonstrasi dengan data sintetis |
| FR-VKPM-03 | T, D | Uji dengan koneksi diputus dan dipulihkan; demonstrasi di ponsel |
| FR-VKPM-04, FR-VKPM-05, FR-VKPM-06 | T, D | Uji integrasi; demonstrasi penilaian dengan kriteria contoh |
| FR-VKPM-07, FR-VKPM-08 | T, D | Uji integrasi; demonstrasi keputusan dan keberatan |
| FR-VKPM-09 | T | Uji dengan tanggal sistem dimajukan |
| FR-VKPM-10 | T, D | Uji filter dan rekap dengan data sintetis |
| FR-VKPM-11 | T, I | Peran berwenang rendah memanggil *endpoint* peran tinggi langsung; inspeksi isi catatan akses |
| FR-VKPM-12 | T | Uji kontrak terhadap dokumen OpenAPI |
| NFR-P1 sampai P4 | T | Uji beban setelah angka disepakati |
| NFR-S1, S4 | I | Inspeksi kode dan hasil pemindai rahasia |
| NFR-S2, S7 | T | Uji integrasi |
| NFR-S3, S10 | I, D | Inspeksi pembatasan akses dan penyimpanan di perangkat; demonstrasi ke klien |
| NFR-S6 | T | Uji sinkronisasi 20 hasil dan 60 foto setelah koneksi pulih |
| NFR-U1, U2 | T, D | Uji pada lebar layar telepon; demonstrasi UAT |

# 5. Appendices (Lampiran)

## 5.1 Glosarium istilah domain

| Istilah | Arti |
|---|---|
| BMTZ | Baitulmal Tazkia |
| Pemohon | Orang atau lembaga yang mengajukan bantuan |
| Penerima manfaat (PM) / mustahik | Pemohon yang ditetapkan layak menerima bantuan |
| Pendamping | Petugas lapangan BMTZ yang melakukan survei di wilayah pendampingannya |
| Survei | Kunjungan pendamping ke tempat tinggal pemohon untuk mencatat kondisi |
| Wilayah pendampingan | Wilayah administrasi yang menjadi tanggung jawab seorang pendamping, ditetapkan di Kelompok 9 |
| Kriteria kelayakan | Syarat tertulis BMTZ yang dipakai menilai kelayakan pemohon |
| Asnaf | Golongan penerima zakat; delapan golongan: fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, ibnu sabil |
| Keberatan | Penyampaian ketidaksetujuan penerima atas keputusan kelayakan |
| Verifikasi ulang | Survei dan penilaian ulang menjelang atau setelah masa berlaku status kelayakan berakhir |
| TOTP | Kode sekali pakai berbasis waktu dari aplikasi autentikator |
| FR umum | Kebutuhan fungsional yang dipakai bersama seluruh subsistem: login, beranda, tabel, dan formulir input |
| Modul (K1 sampai K10) | Pengelompokan pada Berita Acara BMT-KKS-001 (enam modul) |
| Kelompok (1 sampai 12) | Kelompok kerja yang mengerjakan satu subsistem |

## 5.2 Akronim dan singkatan

BRS (*Business Requirements Specification*), SRS (*Software Requirements Specification*), FR (*Functional Requirement*), NFR (*Non-Functional Requirement*), RTM (*Requirements Traceability Matrix*), BPMN (*Business Process Model and Notation*), API (*Application Programming Interface*), UAT (*User Acceptance Test*), TOTP (*Time-Based One-Time Password*), MoSCoW (*Must, Should, Could, Won't*), PIC (*person in charge*), CR (*change request*), UU PDP (Undang-Undang Pelindungan Data Pribadi), VKPM (Verifikasi Kelayakan Penerima Manfaat; singkatan kode, menunggu konfirmasi PM).

## 5.3 Requirements Traceability Matrix (RTM)

Penelusuran dua arah: kebutuhan, task proses, rancangan, uji. **Task proses** memakai ID T-xx yang sama dengan gambar BPMN dan flowchart (1.3.1).

| ID | Modul | MoSCoW | Sumber | Task proses | Elemen rancangan | Kasus uji | Status |
|---|---|---|---|---|---|---|---|
| FR Umum 1 sampai 4 | Umum | Must | Pertemuan BA; lembar pendaftaran | Semua | Tampilan bersama | AC FR Umum | Draf |
| FR-VKPM-01 | M1 | Must | Lembar pendaftaran; BA K8 | T-01 | M1; UC-01 | AC FR-VKPM-01 (3) | Draf |
| FR-VKPM-02 | M2 | Must | Lembar pendaftaran | T-02, T-03 | M2; UC-02 | AC FR-VKPM-02 (4) | Draf |
| FR-VKPM-03 | M2 | Must | Lembar pendaftaran | T-02 | M2; UC-03 | AC FR-VKPM-03 (4) | Draf |
| FR-VKPM-04 | M3 | Must | Lembar pendaftaran | T-04 | M3; UC-04 | AC FR-VKPM-04 (3) | Draf |
| FR-VKPM-05 | M3 | Must | Lembar pendaftaran | T-04 | M3; UC-05 | AC FR-VKPM-05 (3) | Draf |
| FR-VKPM-06 | M3 | Must | Lembar pendaftaran | T-04 | M3; UC-06 | AC FR-VKPM-06 (3) | Draf |
| FR-VKPM-07 | M4 | Must | Lembar pendaftaran; BA K8 | T-05 | M4; UC-07 | AC FR-VKPM-07 (3) | Draf |
| FR-VKPM-08 | M4 | Must | Lembar pendaftaran | T-07 | M4; UC-08 | AC FR-VKPM-08 (3) | Draf |
| FR-VKPM-09 | M5 | Must | Lembar pendaftaran | T-08 | M5; UC-09 | AC FR-VKPM-09 (4) | Draf |
| FR-VKPM-10 | M5 | Should | Pertemuan klien; lembar pendaftaran | Semua | M5; UC-10 | AC FR-VKPM-10 (3) | Draf |
| FR-VKPM-11 | M6 | Must | Lembar pendaftaran (RBAC, TOTP) | T-01 sampai T-09 | M6; UC-11 sampai UC-13 | AC FR-VKPM-11 (3) | Draf |
| FR-VKPM-12 | M7 | Must | Lembar pendaftaran | T-09 | M7; UC-14; OpenAPI | AC FR-VKPM-12 (3) | Draf |
| NFR-U1, U2 | Lintas | Must | Workbook | Semua | Dokumen perancangan | Test plan | Draf |
| NFR-U3 | Lintas | Should | Elisitasi (isi) | T-02 | Dokumen perancangan | Test plan | Usulan |
| NFR-P1 sampai P4 | Lintas | Should | Elisitasi (isi) | Semua | Dokumen perancangan | Test plan | Usulan |
| NFR-S1, S2, S3, S4 | Lintas | Must | Workbook; lembar pendaftaran | Semua | Dokumen perancangan | Test plan | Draf |
| NFR-S5 | Lintas | Should | Workbook | Semua | Dokumen perancangan | Test plan | Usulan |
| NFR-S6 | Lintas | Must | Lembar pendaftaran | T-02 | Dokumen perancangan | Test plan | Draf |
| NFR-S7, S8 | Lintas | Must | Workbook | T-05, T-08 | Dokumen perancangan | Test plan | Draf |
| NFR-S9, S10 | Lintas | Should | Workbook | T-02 | Dokumen perancangan | Test plan | Usulan |

### 5.3.1 Pemetaan FR ke dokumen FR dan Test Scenario

| FR (SRS) | Nama | Dokumen FR | Test Scenario |
|---|---|---|---|
| FR-VKPM-01 | Penugasan survei menurut wilayah | `FR-VKPM-01` | `TS-VKPM-01` |
| FR-VKPM-02 | Pencatatan hasil survei, izin, dan foto | `FR-VKPM-02` | `TS-VKPM-02` |
| FR-VKPM-03 | Hasil survei tanpa koneksi dan sinkronisasi | `FR-VKPM-03` | `TS-VKPM-03` |
| FR-VKPM-04 | Pengelolaan kriteria kelayakan tertulis | `FR-VKPM-04` | `TS-VKPM-04` |
| FR-VKPM-05 | Penilaian kelayakan menurut kriteria | `FR-VKPM-05` | `TS-VKPM-05` |
| FR-VKPM-06 | Penggolongan menurut delapan asnaf | `FR-VKPM-06` | `TS-VKPM-06` |
| FR-VKPM-07 | Keputusan kelayakan beserta pemutus dan dasar | `FR-VKPM-07` | `TS-VKPM-07` |
| FR-VKPM-08 | Pencatatan keberatan atas keputusan | `FR-VKPM-08` | `TS-VKPM-08` |
| FR-VKPM-09 | Masa berlaku dan verifikasi ulang | `FR-VKPM-09` | `TS-VKPM-09` |
| FR-VKPM-10 | Daftar, pencarian, dan rekap verifikasi | `FR-VKPM-10` | `TS-VKPM-10` |
| FR-VKPM-11 | Peran, hak akses wilayah, dan catatan akses | `FR-VKPM-11` | `TS-VKPM-11` |
| FR-VKPM-12 | Layanan data untuk Kelompok 9 dan 12 | `FR-VKPM-12` | `TS-VKPM-12` |

## 5.4 Kandidat change request

Kebutuhan yang mengubah urutan, pelaksana, atau aturan keputusan *task* tidak masuk SRS sebelum disetujui lewat *change control*.

| ID | Usulan | Task terdampak | Perubahan | Bottleneck atau waste yang dihilangkan | Status |
|---|---|---|---|---|---|
| CR-01 | Pemisahan tugas: penilai dan peninjau keberatan tidak boleh pemutus keputusan yang sama | T-04, T-05, T-07 | Menambah aturan pada task keputusan dan tinjauan | Belum terukur; mengurangi risiko keputusan tanpa pemeriksaan kedua | Diusulkan |
| CR-02 | Pengingat verifikasi ulang lewat kanal di luar aplikasi (mis. pesan ke pendamping) | T-08 | Menambah penerima pesan pada task jadwal | Verifikasi ulang terlewat; belum terukur | Diusulkan |
| CR-03 | Batas waktu pengajuan keberatan yang diberlakukan sistem | T-07 | Menolak keberatan melewati batas | Menunggu aturan BMTZ | Ditahan |

## 5.5 Pemetaan ke ISO/IEC/IEEE 29148

| Klausul 29148 (isi SRS, klausul 9.6) | Bab pada SRS ini |
|---|---|
| 9.6.1 Pendahuluan (tujuan, ruang lingkup, perspektif produk, fungsi produk, karakteristik pengguna, batasan, asumsi) | Bab 1 |
| 9.6.2 Rujukan | Bab 2 |
| 9.6.3 Persyaratan spesifik (antarmuka eksternal, fungsi, kegunaan, kinerja, basis data logis, batasan desain, kepatuhan standar, atribut sistem) | Bab 3 |
| 9.6.4 Verifikasi | Bab 4 |
| 9.6.5 Lampiran | Bab 5 |

Tambahan di luar kerangka standar: FR umum (3.2.2), mockup dan Test Scenario ringkas per FR (3.2.2), dan penelusuran ke dokumen FR lengkap (5.3.1).

## 5.6 Persetujuan

Setelah ditandatangani, perubahan SRS melewati prosedur *change control*.

| Peran | Nama | Tanda tangan | Tanggal |
|---|---|---|---|
| Narasumber Baitulmal Tazkia | | | |
| Business Analyst | Ahmad Faiz Zakaria | | |
| Project Manager | Rizka Sugiarto | | |
