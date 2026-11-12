---
title: "Software Requirements Specification (SRS)"
subtitle: "Sistem Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"
---

| Item | Isi |
|---|---|
| Proyek | Proyek 8, Pendataan dan Verifikasi Penerima Manfaat (modul Penyaluran dan Donatur) |
| Kelompok | 7 |
| Standar struktur | ISO/IEC/IEEE 29148:2018, klausul 9.6 (isi SRS), sesuai workbook subbab 7.1; pemetaan bab di 5.5 |
| Versi | 1.0 (draf) |
| Tanggal dokumen | 10 November 2026 |
| Penulis | Ahmad Faiz Zakaria (Business Analyst) |
| Status | DRAF. Belum ada sign-off narasumber. Butir bertanda **[DUGAAN]** belum dikonfirmasi klien; butir bertanda **[DRAF]** bersumber dari pertemuan klien tetapi belum disetujui final |
| Sign-off narasumber | Belum (lihat 5.6) |

# Riwayat Revisi

Riwayat hanya mencatat perubahan yang berasal dari pertemuan dengan klien.

| Versi | Pertemuan klien | Sumber | Perubahan | Penulis |
|---|-----|-----|-----------|----|
| 1.0 | Jumat, 23 Oktober 2026, 10.30 sampai 11.00, Kantor BMT, Sentul | Notulen Pertemuan BMTZ, versi revisi (notulis Muhamad Muslim Al Hanif) | Penyusunan SRS dari hasil pertemuan: pendataan pemohon dan dokumen pendukung; asesmen kondisi pemohon; penetapan kelayakan, kategori, dan asnaf; pencatatan nominal dan kuitansi; pencarian, filter, dan rekap; hal yang masih perlu dikonfirmasi BMTZ | Ahmad Faiz Zakaria |

> **Urutan sumber yang berlaku.** Bila dua sumber bertentangan, yang menang adalah (1) notulen pertemuan dengan BMTZ yang tercantum pada Riwayat Revisi, (2) workbook proyek, (3) dokumen terkait lainnya. Notulen disusun dari percakapan Project Manager dengan perwakilan BMTZ, bukan rekaman langsung dan bukan kutipan verbatim; karena itu butir yang bersumber darinya berstatus **[DRAF]** sampai dikonfirmasi lewat wawancara PIC.
>
> **Data sintetis.** Seluruh data pada contoh *acceptance criteria* dan mockup adalah **data sintetis**. Jangan memasukkan data penerima asli sebelum perjanjian pemrosesan data dan NDA ditandatangani.

# 1. Pendahuluan

## 1.1 Purpose (Tujuan)

Dokumen ini menetapkan kebutuhan perangkat lunak untuk subsistem **Pendataan dan Verifikasi Penerima Manfaat** milik Baitulmal Tazkia (BMTZ). Subsistem ini membantu BMTZ mendigitalkan pencatatan pemohon bantuan, dokumen pendukungnya, hasil asesmen, status verifikasi, nominal bantuan, dan dokumentasi kuitansi, tanpa mengubah siapa yang memutuskan kelayakan.

Sasaran pembaca dan bagian yang paling perlu dibaca:

| Pembaca | Bagian utama |
|---|---|
| Narasumber BMTZ | 1.2, 1.3, 1.4, 1.5, 3.2.1, 5.6 |
| Pengembang | 3.1, 3.2, 3.5, 3.6, 3.8 |
| Penguji dan Quality Control | Acceptance criteria di 3.2, Bab 4, 5.3 (RTM) |
| Penulis dokumentasi | 1.3, 1.4, 3.2.1, 3.9 |

## 1.2 Scope (Ruang Lingkup)

Nama produk: Sistem Pendataan dan Verifikasi Penerima Manfaat (Proyek 8).

**Konteks keseluruhan.** SRS ini adalah satu bagian dari SRS gabungan untuk BMTZ. Seluruh 12 proyek pada empat modul (1.3.2) termasuk ruang lingkup pengembangan. Setiap SRS proyek memuat dua jenis kebutuhan fungsional: **FR umum** yang dipakai bersama (empat tampilan: login, beranda setelah login, tabel, dan formulir input) dan **FR proyek**. SRS ini memuat FR umum dan 12 FR proyek Pendataan dan Verifikasi Penerima Manfaat (FR-PVPM-01 sampai FR-PVPM-12).

**Dalam lingkup proyek ini** (media kerja berubah; urutan, pelaksana, dan aturan keputusan tetap):

- T-01 dan T-02: pencatatan data pemohon, unggah dokumen pendukung, dan pemeriksaan kelengkapan.
- T-03: pencatatan hasil asesmen.
- T-04: pencatatan keputusan kelayakan, kategori bantuan, dan asnaf oleh pihak berwenang BMTZ.
- T-05: pencatatan nominal dan tujuan bantuan **[DRAF, batas dengan proyek Penyaluran belum dikonfirmasi]**.
- T-07: dokumentasi digital kuitansi bertanda tangan.
- T-08: pencarian, pemfilteran, dan rekap penerima serta nominal per kategori dan periode.

**Dalam lingkup proyek lain pada SRS gabungan.** Proyek lain termasuk ruang lingkup keseluruhan dan dikerjakan pada SRS masing-masing. Proyek ini hanya bertukar data dengan proyek lain lewat API: penyaluran bantuan dan pemantauan program (Proyek 9), pelaporan publik dan transparansi dana (Proyek 10), pengelolaan dana per peruntukan (Proyek 7), serta proyek lain pada empat modul.

**Tetap manual:**

- T-01 bagian pengisian formulir kertas oleh pemohon, dan T-06 penyerahan bantuan serta penandatanganan kuitansi fisik.
- Penilaian kondisi pemohon dan keputusan kelayakan tetap dilakukan manusia di BMTZ; sistem tidak menetapkan kelayakan secara otomatis.

**Di luar lingkup** (tidak termasuk proyek mana pun pada empat modul):

- Pembayaran dan penyerahan dana kepada penerima.
- Penetapan kelayakan secara otomatis tanpa keputusan pihak berwenang.
- Hal lain yang tidak termasuk dalam 12 proyek pada empat modul.

**Manfaat yang diharapkan:** berkurangnya penggunaan kertas, arsip yang tertata, data yang mudah dicari, serta dukungan untuk pelaporan dan audit.

## 1.3 Product perspective (Perspektif Produk)

### 1.3.1 Proses bisnis: kondisi sekarang (as-is) dan usulan (to-be) **[DRAF]**

Nama peran, urutan rinci, dan jalur pengecualian belum dikonfirmasi pemilik proses. Kondisi sekarang digambar dengan **BPMN 2.0** (draf; berkas `diagram/proses-as-is.bpmn` dapat dibuka di demo.bpmn.io), dan usulan digambar dengan *flowchart* (garis putus-putus: kandidat *change request*). ID *task* (T-01 sampai T-08) sama dengan ID pada berkas BPMN, dipakai di RTM (5.3), dan dipertahankan stabil.

**Kondisi sekarang (as-is), BPMN 2.0:**

![Model BPMN 2.0 kondisi sekarang (draf)](../diagram/img/proses-as-is-bpmn.png){ width=100% }

**Usulan (to-be), flowchart.** Urutan, pelaksana, dan aturan keputusan sama; yang berubah hanya media kerja:

![Alur usulan (flowchart)](../diagram/img/alur-usulan.png){ width=78% }

| ID | Task | Pelaksana (belum dikonfirmasi) | Kondisi sekarang | Usulan | Batas sistem |
|--|-----|----|------|------|----|
| T-01 | Mengisi formulir dan melampirkan dokumen | Pemohon; petugas BMTZ | Pemohon mengisi formulir fisik dan melampirkan KTP, SKTM, atau proposal | Petugas mencatat data dan mengunggah lampiran; pengisian formulir kertas tetap manual | Didukung sebagian |
| T-02 | Memeriksa kelengkapan dokumen | Petugas BMTZ | Pemeriksaan berkas fisik | Daftar dokumen dan penanda kelengkapan | Didukung |
| T-03 | Melakukan asesmen kondisi pemohon | Petugas BMTZ | Asesmen oleh petugas | Layar isian hasil asesmen; penilaian tetap oleh manusia | Didukung (pencatatan saja) |
| T-04 | Menetapkan kelayakan, kategori, dan asnaf | Pihak berwenang BMTZ | Keputusan oleh pihak berwenang | Layar putusan beserta alasan; keputusan tetap oleh BMTZ | Didukung (pencatatan saja) |
| T-05 | Mencatat nominal dan tujuan penyaluran | Petugas BMTZ | Dicatat pada data penerima | Layar isian nominal dan tujuan | Didukung **[batas belum dikonfirmasi]** |
| T-06 | Menyerahkan bantuan dan menandatangani kuitansi fisik | Petugas BMTZ; penerima | Kuitansi fisik bertanda tangan | Tidak ada perubahan | **Tetap manual** |
| T-07 | Mendokumentasikan kuitansi bertanda tangan | Petugas BMTZ | Kuitansi fisik disimpan | Unggah foto atau salinan kuitansi | Didukung |
| T-08 | Merekap penerima untuk laporan | Petugas BMTZ | Rekap dari berkas | Pencarian, filter, dan rekap otomatis | Didukung |

Kondisi di lapangan yang sudah diketahui: pendataan memakai formulir dan dokumen fisik; bantuan yang dibahas terutama berupa uang. Masalah kinerja proses (waktu siklus, titik tunggu, jumlah dokumen per hari) belum diukur dan menunggu catatan observasi wawancara.

### 1.3.2 Posisi di antara proyek lain

Seluruh proyek dihimpun dalam satu SRS gabungan dan diarahkan menjadi satu aplikasi terpadu; setiap proyek tetap memiliki kebutuhan dan batasnya sendiri. Dua belas proyek dikelompokkan ke dalam empat modul:

| Modul | Proyek |
|---|---|
| 1. Penghimpunan | 1. Penerimaan Donasi dan Akun; 2. Manajemen Kampanye; 3. Kalkulator Zakat dan Kepatuhan Syariah |
| 2. Kanal dan Operasional | 4. Donasi Berulang dan Kanal Pembayaran Digital; 6. Penerimaan Donasi Luring; 12. Relawan dan Operasional Acara |
| 3. Keuangan dan Transparansi | 5. Rekonsiliasi dan Settlement; 7. Pengelolaan Dana per Peruntukan; 10. Pelaporan Publik dan Transparansi Dana |
| 4. Penyaluran dan Donatur | 8. Pendataan dan Verifikasi Penerima Manfaat (SRS ini); 9. Penyaluran Bantuan dan Pemantauan Program; 11. Hubungan Donatur dan Komunikasi |

Selama kontrak antarproyek belum ditetapkan, batas yang dipakai tetap batas workbook: proyek ini hanya bertukar data dengan proyek lain lewat kontrak API, tanpa *foreign key* lintas proyek. Pemilik tampilan bersama (login, beranda, pengelolaan akun lintas modul) belum ditetapkan (AS-04).

Peta ketergantungan antarproyek (workbook bab 8, minggu 2) belum disepakati; arah yang sudah diketahui:

| Arah | Proyek | Data |
|---|---|---|
| Hilir | 9. Penyaluran Bantuan dan Pemantauan Program | Daftar penerima layak beserta kategori dan asnaf |
| Hilir | 10. Pelaporan Publik dan Transparansi Dana | Rekap jumlah penerima tanpa identitas |

Batas pencatatan nominal dan kuitansi (AS-05) dibahas dengan pengampu Proyek 9. Kedua proyek hilir menerima data dari proyek ini.

## 1.4 Product functions (Fungsi Produk)

Selain empat FR umum (3.2.2), subsistem dibagi menjadi tujuh modul fungsional (M1 sampai M7). Fungsi tiap modul dirinci lewat use case pada 3.2.1 (diagram use case ada di sana).

![Peta modul](../diagram/img/modul.png){ width=100% }

| ID | Modul | Ringkasan fungsi | Use case | Kebutuhan |
|---|---|---|---|---|
| M1 | Pendataan pemohon dan dokumen pendukung | Menyimpan data pemohon (individu atau lembaga), tujuan, kategori, dan dokumen (KTP, SKTM, proposal PDF) | UC-01, UC-02 | FR-PVPM-01, FR-PVPM-02 |
| M2 | Asesmen | Mencatat hasil asesmen kondisi pemohon | UC-03 | FR-PVPM-03 |
| M3 | Verifikasi dan penetapan kelayakan | Mencatat status verifikasi, keputusan kelayakan, kategori, dan asnaf | UC-04, UC-05 | FR-PVPM-04, FR-PVPM-05 |
| M4 | Pencatatan bantuan dan bukti penerimaan | Mencatat nominal, tujuan, dan foto kuitansi bertanda tangan | UC-06, UC-07 | FR-PVPM-06, FR-PVPM-07 |
| M5 | Pencarian, filter, dan rekap | Mencari dan memfilter penerima; merekap jumlah dan nominal per kategori dan periode | UC-08 | FR-PVPM-08 |
| M6 | Pengguna, peran, dan hak akses | Akun, peran, pembatasan data, log akses (login mengikuti FR umum) | UC-09, UC-10, UC-11 | FR-PVPM-09, FR-PVPM-10, FR-PVPM-11 |
| M7 | Layanan data untuk proyek hilir | API daftar penerima layak dan rekap tanpa identitas | UC-12, UC-13 | FR-PVPM-12 |

## 1.5 User characteristics (Karakteristik Pengguna)

Disusun dari *lane* model as-is dan *stakeholder register*. *Stakeholder register* resmi belum tersedia; nama peran konkret dan jumlah akun diisi setelah wawancara. Peserta pertemuan 23 Oktober dari BMTZ adalah Mbak Nadzua dan Mbak Dewi (perwakilan BMT); peran jabatannya belum dikonfirmasi.

| Peran | Tugas | Data yang boleh dibuka | Perkiraan akun | Keahlian teknis | Status |
|---|---|---|---|---|---|
| Petugas pendataan BMTZ | Mencatat data pemohon, mengunggah dokumen, mencatat hasil asesmen, nominal, dan kuitansi | (isi; belum dikonfirmasi) | (isi) | (isi) | DUGAAN |
| Pihak berwenang BMTZ | Menetapkan kelayakan, kategori, asnaf; menyetujui penyaluran | (isi) | (isi) | (isi) | DUGAAN (pejabat berwenang belum diketahui) |
| Admin | Mengelola akun, peran, dan log akses | (isi) | (isi) | (isi) | DUGAAN |
| Pemohon / penerima | Mengisi formulir dan menerima bantuan; **bukan pengguna sistem** (belum dikonfirmasi) | Tidak ada | 0 | Beragam | DUGAAN |

## 1.6 Limitations (Batasan)

- Selama perjanjian pemrosesan data dan perjanjian kerahasiaan belum ditandatangani, pengembangan memakai data sintetis.
- Data identitas, KTP, SKTM, dan kondisi sosial-ekonomi pemohon termasuk data pribadi; kondisi ekonomi dan kesehatan keluarga termasuk data pribadi spesifik menurut Undang-Undang Nomor 27 Tahun 2022.
- Kredensial produksi tidak boleh masuk repository.
- Data subsistem proyek lain hanya boleh diakses lewat API, bukan lewat database langsung.
- Ketentuan akses, keamanan dokumen, dan penyimpanan data pribadi belum ditetapkan BMTZ; kebutuhan terkaitnya berstatus MENUNGGU DATA.

## 1.7 Assumptions and dependencies (Asumsi dan Ketergantungan)

| ID | Asumsi atau ketergantungan | Pemilik | Tindakan bila tidak terpenuhi |
|---|---|---|---|
| AS-01 | Proyek Penyaluran dan Pelaporan Publik mengambil data lewat kontrak API yang disepakati (peta ketergantungan minggu 2, kontrak minggu 5) | PM | M7 ditunda; kontrak dirundingkan ulang; perubahan lewat *change control* |
| AS-02 | Petugas memakai ponsel atau laptop dengan koneksi internet memadai (dugaan D3) | BA | NFR-S6 dinaikkan menjadi Must dan pencatatan luring diajukan sebagai kandidat *change request* |
| AS-03 | Pemohon individu memiliki NIK yang tercantum di KTP (dugaan D1; KTP disebut sebagai dokumen pendukung) | BA | Pengenal alternatif ditetapkan; kolom NIK dijadikan opsional |
| AS-04 | Seluruh proyek digabung dalam satu SRS dan diarahkan menjadi satu aplikasi terpadu. Penggabungan dilakukan oleh tim penggabung SRS. Pemilik FR umum (login, beranda, pengelolaan akun lintas modul) belum ditetapkan | Tim penggabung SRS | Bila ditetapkan, bagian 1.3.2, 3.1, dan DC-03 ditinjau ulang lewat *change control* |
| AS-05 | Pencatatan nominal, tujuan, dan foto kuitansi dilakukan di subsistem ini, bukan di proyek Penyaluran | PM, BA | Bila dipindah ke Penyaluran, FR-PVPM-06 dan FR-PVPM-07 dipindahkan atau dihapus dan IF-01 diubah |
| AS-06 | Sebelum penerimaan manfaat, asesmen kondisi pemohon sudah dilakukan (dugaan D2 sebagian didukung, bentuk asesmen berupa kunjungan atau berkas belum diketahui) | BA | Urutan task dikoreksi dan SRS direvisi |
| AS-07 | Perjanjian pemrosesan data dan NDA ditandatangani sebelum data asli dipakai | PM | Pengembangan tetap memakai data sintetis |

## 1.8 Apportioning of requirements (Prioritas Kebutuhan)

Prioritas memakai MoSCoW. Kategori *Must* harus muat dalam kapasitas konstruksi minggu 9 sampai 16.

| Prioritas | Kebutuhan |
|---|---|
| Must | FR-PVPM-01, FR-PVPM-02, FR-PVPM-03, FR-PVPM-04, FR-PVPM-08, FR-PVPM-09, FR-PVPM-10, FR-PVPM-12; NFR-S1, S2, S3, S4, S7, S8, U1, U2 |
| Should | FR-PVPM-06, FR-PVPM-07, FR-PVPM-11; NFR-P1 sampai P4, S5, S9, U3 |
| Could | FR-PVPM-05 (kandidat CR-01); foto kondisi tempat tinggal di FR-PVPM-03 (kandidat CR-02); ekspor laporan; NFR-S6 |
| Won't (semester ini) | Persetujuan otomatis kelayakan; pembayaran dan penyerahan dana |

**Kebutuhan yang mengubah proses.** Kebutuhan yang menambah, menghapus, atau mengubah urutan, pelaksana, atau aturan keputusan sebuah *task* tidak dimasukkan ke SRS sebagai kebutuhan; dicatat sebagai kandidat *change request* di 5.4 dan diajukan lewat *change control*.

# 2. References (Referensi)

| No. | Rujukan | Keterangan |
|---|---|---|
| 1 | Notulen Pertemuan BMTZ, Jumat 23 Oktober 2026, versi revisi (notulis Muhamad Muslim Al Hanif; hadir Rizka, Mbak Nadzua, Mbak Dewi; 10.30 sampai 11.00, Kantor BMT, Sentul) | Sumber utama; dicatat pada Riwayat Revisi |
| 2 | Workbook Proyek 8 (Pendataan dan Verifikasi Penerima Manfaat), Baitulmal Tazkia (Klaster Penyaluran), Gasal 2026/2027, subbab 7.1 | Struktur SRS dan aturan |
| 3 | ISO/IEC/IEEE 29148:2018, *Systems and software engineering, Life cycle processes, Requirements engineering* | Kerangka isi SRS (pemetaan di 5.5) |
| 4 | Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi | Kepatuhan 3.7 |
| 5 | Catatan wawancara (`docs/01-elisitasi/catatan-wawancara.md`) dan daftar pertanyaan lanjutan (`docs/01-elisitasi/pertanyaan-lanjutan-pic.md`) | Hasil elisitasi |
| 6 | BRS (`docs/02-brs/brs.md`) | Kebutuhan bisnis |
| 7 | Model BPMN as-is (`diagram/proses-as-is.bpmn`) | **Draf**; belum divalidasi pemilik proses |
| 8 | *Stakeholder register* | **Belum tersedia** |
| 9 | Peta ketergantungan antarproyek (workbook bab 8, minggu 2) | **Belum disepakati** |
| 10 | Contoh formulir penerima manfaat, dokumen persyaratan, dan kuitansi BMTZ | **Belum diterima** |
| 11 | Daftar 12 proyek dan empat modul (1.3.2) | Peta proyek pada SRS gabungan |
| 12 | Wireframe tampilan bersama (login, beranda, tabel, formulir) | Dasar FR umum (3.2.2) |

# 3. Specific requirements (Persyaratan Spesifik)

Kolom **Sumber** menunjuk ke pertemuan klien, workbook, atau elisitasi.

## 3.1 External interfaces (Antarmuka Eksternal)

### 3.1.1 Antarmuka pengguna

Aplikasi web responsif yang terbaca pada lebar layar telepon dan laptop. Layar utama per peran:

| Peran | Layar utama | Isi |
|---|---|---|
| Petugas pendataan | Daftar pemohon, formulir pemohon, unggah dokumen, hasil asesmen, nominal dan kuitansi, rekap | Data pemohon dan dokumennya |
| Pihak berwenang | Antrean verifikasi, detail pemohon | Data, dokumen, hasil asesmen, tombol putusan |
| Admin | Kelola akun, log akses | Akun, peran, riwayat akses |

Kolom formulir utama ditetapkan setelah contoh formulir BMTZ diterima; usulan awal:

| Formulir | Kolom | Wajib |
|---|---|---|
| Pemohon | Jenis (individu atau lembaga), nama, NIK (individu), alamat, tujuan atau kebutuhan bantuan, kategori bantuan | Nama, tujuan, kategori (usulan) |
| Dokumen | Jenis (KTP, SKTM, proposal, lain), berkas | Menurut jenis bantuan (daftar belum diketahui) |
| Hasil asesmen | Tanggal, penilai, kondisi sosial-ekonomi, catatan | Tanggal, catatan |
| Keputusan | Putusan, alasan, kategori, asnaf | Putusan, alasan |
| Bantuan | Nominal, tujuan, tanggal, foto kuitansi | Nominal, tujuan |

### 3.1.1.1 Tema dan tampilan bersama **[USULAN]**

Seluruh mockup (FR umum dan FR proyek) memakai kerangka tampilan yang sama: warna **navy** (#0A2A6B dan #012766) dan **emas** (#F0A81C) sesuai identitas Baitulmal Tazkia, logo BMTZ pada pojok kiri atas, menu samping, dan bilah atas dengan nama pengguna dan peran. Menu samping memuat Beranda dan empat modul (Penghimpunan, Kanal dan Operasional, Keuangan dan Transparansi, Penyaluran dan Donatur); menu yang tampil menyesuaikan peran akun. Mockup FR umum ada di 3.2.2 (FR umum) dan mockup tiap FR proyek ada pada FR yang bersangkutan. Gambar adalah wireframe usulan dengan data fiktif dan belum disetujui BMTZ. Sumber HTML ada di `diagram/ui/` dan dibuat ulang dengan `tools/gen_mockup.py`.

### 3.1.1.2 Kamus data formulir **[USULAN]**

Seluruh panjang, rentang, dan format di bawah adalah usulan tim yang menunggu persetujuan BMTZ. Bagian ini mendeskripsikan masukan pengguna, bukan skema basis data.

| Formulir | Field | Tipe data | Panjang atau rentang | Wajib | Format dan validasi | Pesan galat |
|---|---|---|---|---|---|---|
| Pemohon | Jenis | Pilihan | Perorangan, lembaga | Ya | Salah satu pilihan | "Pilih jenis pemohon" |
| Pemohon | Nama | Teks | 1 sampai 100 karakter | Ya | Tidak kosong | "Nama wajib diisi" |
| Pemohon | NIK | Teks angka | Tepat 16 digit | Perorangan, bila ada | Hanya angka | "NIK harus 16 angka" |
| Pemohon | Penanggung jawab | Teks | 1 sampai 100 karakter | Lembaga | Tidak kosong | "Penanggung jawab wajib diisi" |
| Pemohon | Alamat | Teks | 1 sampai 255 karakter | Ya | Tidak kosong | "Alamat wajib diisi" |
| Pemohon | Tujuan atau kebutuhan | Teks | 1 sampai 500 karakter | Ya | Tidak kosong | "Tujuan wajib diisi" |
| Pemohon | Kategori bantuan | Pilihan | Daftar kategori BMTZ | Ya | Salah satu pilihan | "Pilih kategori bantuan" |
| Pemohon | Status | Pilihan otomatis | Diajukan, Diasesmen, Layak, Tidak layak, Disalurkan | Otomatis | Diubah aplikasi menurut tindakan | - |
| Pemohon | Tanggal diajukan | Tanggal otomatis | - | Otomatis | Tanggal penyimpanan | - |
| Dokumen | Jenis | Pilihan | KTP, SKTM, proposal, lain | Ya | Salah satu pilihan | "Pilih jenis dokumen" |
| Dokumen | Keterangan | Teks | 1 sampai 100 karakter | Jenis "lain" | Tidak kosong | "Isi keterangan jenis dokumen" |
| Dokumen | Berkas | Berkas | PDF, JPG, atau PNG; maksimal 5 MB | Ya | Jenis dan ukuran diperiksa; berkas kosong ditolak | "Berkas harus PDF, JPG, atau PNG dan tidak lebih dari 5 MB" |
| Hasil asesmen | Tanggal asesmen | Tanggal | Tidak melewati hari ini | Ya | Format tanggal sah | "Tanggal asesmen tidak boleh setelah hari ini" |
| Hasil asesmen | Kondisi sosial-ekonomi | Teks | 1 sampai 1000 karakter | Ya | Tidak kosong | "Kondisi wajib diisi" |
| Hasil asesmen | Kebutuhan bantuan | Teks | 1 sampai 500 karakter | Ya | Tidak kosong | "Kebutuhan wajib diisi" |
| Hasil asesmen | Catatan | Teks | 1 sampai 1000 karakter | Ya | Tidak kosong | "Catatan wajib diisi" |
| Keputusan | Putusan | Pilihan | Layak, tidak layak | Ya | Salah satu pilihan | "Pilih putusan" |
| Keputusan | Alasan | Teks | 1 sampai 500 karakter | Ya | Tidak kosong | "Alasan wajib diisi" |
| Keputusan | Kategori bantuan | Pilihan | Daftar kategori BMTZ | Bila layak | Salah satu pilihan | "Pilih kategori bantuan" |
| Keputusan | Golongan asnaf | Pilihan | Daftar golongan (menunggu konfirmasi) | Bila dana zakat | Salah satu pilihan | "Pilih golongan asnaf" |
| Bantuan | Nominal | Bilangan bulat (rupiah) | 1 sampai 9.999.999.999 | Ya | Lebih dari 0; hanya angka | "Nominal harus berupa angka lebih dari 0" |
| Bantuan | Tujuan bantuan | Teks | 1 sampai 255 karakter | Ya | Tidak kosong | "Tujuan bantuan wajib diisi" |
| Bantuan | Tanggal | Tanggal | Tidak melewati hari ini | Ya | Format tanggal sah | "Tanggal tidak boleh setelah hari ini" |
| Kuitansi | Berkas | Berkas | PDF, JPG, atau PNG; maksimal 5 MB | Tidak (dapat menyusul) | Jenis dan ukuran diperiksa | "Berkas harus PDF, JPG, atau PNG dan tidak lebih dari 5 MB" |
| Akun | Nama pengguna | Teks | 4 sampai 30 karakter | Ya | Huruf kecil, angka, titik; unik | "Nama pengguna tidak valid atau sudah dipakai" |
| Akun | Kata sandi | Teks tersembunyi | Minimal 8 karakter | Ya | Disimpan terenkripsi satu arah | "Kata sandi minimal 8 karakter" |
| Akun | Peran | Pilihan | Petugas pendataan, pihak berwenang, Admin | Ya | Salah satu pilihan | "Pilih peran" |
| Akun | Status | Pilihan | Aktif, nonaktif | Ya | Salah satu pilihan | "Pilih status akun" |
| Pencarian dan rekap | Kata kunci | Teks | Maksimal 100 karakter | Tidak | - | - |
| Pencarian dan rekap | Periode | Rentang tanggal | Awal tidak melewati akhir | Tidak | Format tanggal sah | "Tanggal akhir tidak boleh sebelum tanggal awal" |

### 3.1.2 Antarmuka perangkat keras

Tidak ada perangkat keras khusus. Pengguna memakai ponsel atau laptop dengan peramban web modern; kamera ponsel dipakai untuk memotret kuitansi.

### 3.1.3 Antarmuka perangkat lunak (antarsubsistem)

Kontrak rinci (jalur, parameter, kode status, contoh *response*) ditetapkan di dokumen OpenAPI pada minggu 5 dan **tidak disalin ke SRS**. Kebutuhan antarmuka:

| ID | Pihak | Arah | Data yang diserahkan atau diterima | Pemilik data | Perkiraan volume | Batas waktu response | Status |
|---|---|---|---|---|---|---|---|
| IF-01 | Penyaluran Bantuan dan Pemantauan Program | Keluar | Daftar penerima berstatus layak: pengenal, nama, alamat, kategori, asnaf, tanggal penetapan | Subsistem ini | (isi, E-30) | (isi) | MENUNGGU DATA |
| IF-02 | Pelaporan Publik dan Transparansi Dana | Keluar | Rekap jumlah penerima dan nominal per kategori dan periode, tanpa nama, NIK, atau alamat | Subsistem ini | (isi) | (isi) | MENUNGGU DATA |

### 3.1.4 Antarmuka komunikasi

Seluruh komunikasi klien-server dan antarsubsistem memakai HTTPS. Format pertukaran data API adalah JSON.

## 3.2 Functions (Persyaratan Fungsional)

### 3.2.1 Model use case

![Use case diagram](../diagram/img/use-case.png){ width=100% }

| ID | Use case | Aktor | FR | Task |
|---|---|---|---|---|
| UC-01 | Mendata pemohon | Petugas pendataan | FR-PVPM-01 | T-01 |
| UC-02 | Mengunggah dokumen pendukung | Petugas pendataan | FR-PVPM-02 | T-01, T-02 |
| UC-03 | Mengisi hasil asesmen | Petugas pendataan | FR-PVPM-03 | T-03 |
| UC-04 | Menetapkan kelayakan, kategori, dan asnaf | Pihak berwenang | FR-PVPM-04 | T-04 |
| UC-05 | Memeriksa penerimaan berulang (kandidat CR-01) | Sistem | FR-PVPM-05 | T-03, T-04 |
| UC-06 | Mencatat nominal dan tujuan penyaluran | Petugas pendataan | FR-PVPM-06 | T-05 |
| UC-07 | Mengunggah bukti penerimaan | Petugas pendataan | FR-PVPM-07 | T-07 |
| UC-08 | Mencari dan merekap penerima | Petugas, pihak berwenang | FR-PVPM-08 | T-08 |
| UC-09 | Login | Semua peran | FR Umum 1 | semua |
| UC-10 | Mengelola akun dan peran | Admin | FR-PVPM-09, FR-PVPM-10 | semua |
| UC-11 | Melihat log akses | Admin | FR-PVPM-11 | semua |
| UC-12 | Mengambil daftar penerima layak | Sistem Penyaluran | FR-PVPM-12 | T-04 |
| UC-13 | Mengambil rekap penerima | Sistem Pelaporan | FR-PVPM-12 | T-08 |

**Use case rinci** (alur utama, alternatif, kegagalan; seluruh alur **[DUGAAN]** sampai dikonfirmasi).

**UC-01 Mendata pemohon**

- Prakondisi: petugas sudah login.
- Alur utama: (1) petugas memilih "Pemohon baru"; (2) memilih jenis pemohon; (3) mengisi nama, alamat, tujuan atau kebutuhan, dan kategori; (4) menyimpan; (5) sistem menyimpan pemohon berstatus "Diajukan".
- Alur alternatif: pemohon lembaga (mis. pengurus musala), petugas mengisi nama lembaga dan penanggung jawab. Pemohon individu tanpa NIK, petugas mengosongkan NIK dan mengisi alasan (bila dugaan D1 terbantah).
- Alur kegagalan: kolom wajib kosong, sistem menolak dan menyebut kolom yang kurang.
- Pascakondisi: pemohon muncul di daftar.

**UC-02 Mengunggah dokumen pendukung**

- Prakondisi: pemohon sudah tercatat.
- Alur utama: (1) petugas memilih jenis dokumen; (2) memilih berkas; (3) sistem memeriksa jenis dan ukuran berkas; (4) sistem menyimpan dan menautkan berkas ke pemohon.
- Alur alternatif: dokumen lain di luar daftar, petugas memilih jenis "lain" dan menulis keterangan.
- Alur kegagalan: jenis atau ukuran berkas tidak diizinkan, sistem menolak dan menyebut batasnya.
- Pascakondisi: dokumen tampil di daftar dokumen pemohon.

**UC-03 Mengisi hasil asesmen**

- Prakondisi: pemohon berstatus "Diajukan" dan dokumen sudah diperiksa lengkap.
- Alur utama: (1) petugas membuka pemohon; (2) memilih "Isi hasil asesmen"; (3) mengisi tanggal, kondisi sosial-ekonomi, dan catatan; (4) menyimpan; (5) status menjadi "Diasesmen".
- Alur alternatif: dokumen belum lengkap, sistem menandai pemohon "Dokumen belum lengkap" dan petugas dapat melanjutkan setelah dilengkapi.
- Alur kegagalan: catatan kosong, sistem menolak.
- Pascakondisi: hasil asesmen tersimpan terkait pemohon.

**UC-04 Menetapkan kelayakan, kategori, dan asnaf**

- Prakondisi: pihak berwenang sudah login; ada pemohon berstatus "Diasesmen".
- Alur utama: (1) pihak berwenang membuka pemohon dan melihat data, dokumen, dan hasil asesmen; (2) memilih "Layak" atau "Tidak layak"; (3) mengisi alasan; (4) bila layak, memilih kategori dan asnaf; (5) menyimpan.
- Alur alternatif: penanda penerimaan berulang muncul (hanya bila CR-01 disetujui), pihak berwenang meninjau penerima yang mirip.
- Alur kegagalan: alasan kosong, sistem menolak. Sistem tidak pernah mengubah status menjadi "Layak" tanpa tindakan pihak berwenang.
- Pascakondisi: status "Layak" atau "Tidak layak"; putusan, alasan, kategori, asnaf, penetap, dan waktu tersimpan.

**UC-05 Memeriksa penerimaan berulang (kandidat CR-01)**

- Prakondisi: pemohon berstatus "Diasesmen".
- Alur utama: (1) sistem membandingkan nama dan alamat dengan penerima yang sudah ada memakai kemiripan; (2) bila ada yang mirip, sistem menandai pemohon dan menyimpan daftar kemiripan.
- Alur kegagalan: pemeriksaan gagal karena kesalahan sistem, pemohon tetap masuk antrean dengan penanda "pemeriksaan belum selesai" dan kesalahan dicatat.
- Catatan: use case ini tidak disebut pada pertemuan klien. Karena menambah *task* pemeriksaan, ia tidak berlaku sebagai kebutuhan sebelum CR-01 disetujui.

**UC-06 Mencatat nominal dan tujuan penyaluran**

- Prakondisi: pemohon berstatus "Layak".
- Alur utama: (1) petugas memilih "Catat bantuan"; (2) mengisi nominal, tujuan, dan tanggal; (3) menyimpan; (4) status menjadi "Disalurkan".
- Alur kegagalan: pemohon berstatus "Tidak layak" atau belum diputuskan, sistem menolak pencatatan.
- Pascakondisi: catatan bantuan tersimpan terkait pemohon.

**UC-07 Mengunggah bukti penerimaan**

- Prakondisi: catatan bantuan sudah ada.
- Alur utama: (1) petugas memotret atau memilih berkas kuitansi bertanda tangan; (2) mengunggah; (3) sistem menautkan ke catatan bantuan.
- Alur alternatif: kuitansi diunggah belakangan, catatan bantuan tetap sah tanpa berkas.
- Alur kegagalan: berkas bukan gambar atau PDF, sistem menolak.
- Catatan: kuitansi fisik bertanda tangan tetap menjadi bukti utama.

**UC-08 Mencari dan merekap penerima**

- Prakondisi: pengguna sudah login.
- Alur utama: (1) pengguna mengisi kata kunci atau memilih filter (kategori, periode, status); (2) sistem menampilkan daftar; (3) pengguna membuka rekap jumlah penerima dan total nominal.
- Alur alternatif: hasil kosong, sistem menampilkan pesan "tidak ada data".
- Alur kegagalan: rentang periode tidak valid, sistem menolak dan menjelaskan.
- Catatan: hasil dibatasi menurut peran; bentuk ekspor dan format laporan menunggu konfirmasi.

**UC-09 Login** (mengikuti FR Umum 1)

- Prakondisi: akun aktif.
- Alur utama: (1) memasukkan nama pengguna dan kata sandi; (2) sistem memverifikasi; (3) sistem menerbitkan token berumur terbatas; (4) sistem membuka layar sesuai peran.
- Alur kegagalan: kata sandi salah atau akun nonaktif, sistem menolak tanpa menyebut mana yang salah.

**UC-10 Mengelola akun dan peran**

- Prakondisi: pengguna berperan Admin.
- Alur utama: (1) Admin membuat akun; (2) menetapkan peran; (3) menyimpan.
- Alur alternatif: Admin menonaktifkan akun.
- Alur kegagalan: pengguna non-Admin mencoba mengakses, sistem menolak dengan 403.

**UC-11 Melihat log akses**

- Prakondisi: pengguna berperan Admin.
- Alur utama: (1) Admin membuka log; (2) menyaring berdasarkan pengguna, pemohon, atau waktu; (3) sistem menampilkan siapa membuka data siapa dan kapan.
- Pascakondisi: log tidak dapat diubah dari antarmuka.

**UC-12 Mengambil daftar penerima layak**

- Prakondisi: Sistem Penyaluran memiliki kredensial sah.
- Alur utama: Penyaluran memanggil API; sistem mengembalikan penerima berstatus "Layak" beserta kategori dan asnaf.
- Alur kegagalan: kredensial tidak sah, sistem menjawab 401 atau 403.

**UC-13 Mengambil rekap penerima**

- Prakondisi: Sistem Pelaporan memiliki kredensial sah.
- Alur utama: Pelaporan memanggil API dengan periode; sistem mengembalikan jumlah dan nominal per kategori tanpa identitas.
- Alur kegagalan: periode tidak valid, sistem menjawab 400.

### 3.2.2 Kebutuhan fungsional per modul

Status [DRAF] pada tiap kebutuhan berarti bersumber dari pertemuan klien yang belum disetujui final. Setiap FR proyek dilengkapi mockup dan Test Scenario ringkas; Test Scenario lengkap per FR ada pada folder `FR/Test-Scenario/`.

### FR umum (dipakai bersama seluruh proyek)

Empat FR umum disepakati bersama para Business Analyst dan berlaku untuk seluruh proyek. FR umum **tidak memakai kode proyek**. Isi dan tampilan di bawah adalah usulan Kelompok 7 yang diselaraskan dengan wireframe tampilan bersama.

#### FR Umum 1: Layar login **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Aktor | Semua pengguna |
| Deskripsi | Pengguna memasukkan nama pengguna dan kata sandi pada satu layar login yang sama untuk semua civitas BMTZ. |

**Mockup**

![Layar login](../diagram/img/ui/umum-01-login.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Nama pengguna | Kolom teks | Wajib |
| Kata sandi | Kolom tersembunyi | Wajib; tidak pernah ditampilkan |
| Masuk | Tombol | Memeriksa akun; bila gagal tampil pesan umum |
| Lupa kata sandi | Teks | Mengarahkan ke administrator |

Pesan galat: "Nama pengguna atau kata sandi salah."

**Acceptance criteria**

- **Given** akun aktif dengan kata sandi benar,
  **When** pengguna menekan Masuk,
  **Then** sistem menerbitkan token berumur terbatas dan membuka beranda sesuai peran.
- **Given** akun yang dinonaktifkan,
  **When** pemilik akun menekan Masuk,
  **Then** sistem menolak login.
- **Given** kata sandi salah,
  **When** pengguna menekan Masuk,
  **Then** sistem menampilkan pesan umum tanpa menyebut bagian yang salah.

#### FR Umum 2: Beranda setelah login **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Aktor | Semua pengguna |
| Deskripsi | Beranda memuat ringkasan dan menu sesuai peran akun. Menu: Beranda, empat modul, dan Pengaturan (Pengaturan adalah usulan Kelompok 7). |

**Mockup**

![Beranda setelah login](../diagram/img/ui/umum-02-beranda.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Menu samping | Navigasi | Hanya menampilkan menu yang boleh dipakai peran |
| Kartu ringkasan | Angka | Menyesuaikan peran dan modul |
| Grafik dan aktivitas terbaru | Grafik, daftar | Data sesuai hak akses |
| Bilah atas | Pencarian, profil | Nama dan peran pengguna; Keluar |

**Acceptance criteria**

- **Given** pengguna berperan staf keuangan,
  **When** pengguna login,
  **Then** menu hanya memuat Beranda dan modul Keuangan dan Transparansi.
- **Given** pengguna berperan owner,
  **When** pengguna login,
  **Then** menu memuat seluruh modul.

#### FR Umum 3: Tampilan tabel **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Aktor | Semua pengguna |
| Deskripsi | Tampilan standar untuk daftar data: pencarian, saring, tambah data, tabel, status berwarna, dan paginasi. |

**Mockup**

![Tampilan tabel](../diagram/img/ui/umum-03-tabel.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Cari, Status, Periode | Kolom dan pilihan | Menyaring tabel |
| Tambah Data | Tombol | Membuka formulir |
| Tabel | Tabel | Kolom menyesuaikan proyek; tampil "tidak ada data" bila kosong |
| Lihat, Ubah | Tautan | Hanya untuk peran yang berhak |
| Paginasi | Navigasi | Berpindah halaman data |

Pesan galat: "Tidak ada data."

**Acceptance criteria**

- **Given** terdapat 48 data,
  **When** pengguna membuka tabel,
  **Then** sistem menampilkan enam data per halaman beserta jumlah total.
- **Given** filter tidak cocok dengan data,
  **When** pengguna menyaring,
  **Then** sistem menampilkan "tidak ada data".

#### FR Umum 4: Tampilan formulir input **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Aktor | Semua pengguna |
| Deskripsi | Tampilan standar untuk mengisi data: kolom wajib bertanda bintang, pesan galat di bawah kolom, tombol Simpan dan Batal. |

**Mockup**

![Tampilan formulir input](../diagram/img/ui/umum-04-form.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Kolom isian | Teks, pilihan, tanggal | Kolom wajib bertanda * |
| Keterangan, Lampiran | Teks, berkas | Opsional |
| Simpan, Batal | Tombol | Simpan memeriksa kolom wajib; Batal kembali ke tabel |

Pesan galat: "Kolom wajib diisi."

**Acceptance criteria**

- **Given** kolom wajib kosong,
  **When** pengguna menekan Simpan,
  **Then** sistem menolak dan menyebut kolom yang kurang.
- **Given** seluruh kolom valid,
  **When** pengguna menekan Simpan,
  **Then** sistem menyimpan data dan kembali ke tabel.

### Modul M1: Pendataan pemohon dan dokumen pendukung

#### FR-PVPM-01 Pendataan pemohon **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Pertemuan klien |
| Aktor | Petugas pendataan |
| Deskripsi | Sistem menyimpan data pemohon (individu atau lembaga): identitas atau nama, tujuan atau kebutuhan bantuan, dan kategori bantuan |
| Task proses | T-01 |

**Acceptance criteria**

- **Given** petugas sudah login,
  **When** petugas mengirim formulir pemohon "Siti Aminah (sintetis)", alamat "Jl. Mawar No. 5", tujuan "biaya sekolah anak", kategori "Pendidikan",
  **Then** sistem menyimpan pemohon berstatus "Diajukan" dan menampilkannya di daftar.
- **Given** formulir pemohon tanpa nama,
  **When** petugas mengirim formulir,
  **Then** sistem menolak dengan pesan "Nama wajib diisi" dan tidak menyimpan data.
- **Given** pemohon lembaga "Musala Al-Hidayah (sintetis)",
  **When** petugas menyimpan dengan jenis "lembaga" dan tujuan "pembangunan musala",
  **Then** sistem menyimpan tanpa mewajibkan NIK.

**Mockup**

![Formulir pemohon](../diagram/img/ui/03-formulir-pemohon.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Jenis pemohon | Pilihan | Perorangan atau lembaga; lembaga tidak mewajibkan NIK |
| Nama, NIK, Alamat, Tujuan | Kolom | Nama, alamat, dan tujuan wajib; NIK 16 angka bila ada |
| Kategori bantuan | Pilihan | Mengikuti daftar kategori BMTZ |
| Simpan, Batal | Tombol | Simpan memeriksa kolom wajib; status awal Diajukan |

Pesan galat: "Nama wajib diisi."; "NIK harus 16 angka."; "Alamat wajib diisi."; "Tujuan wajib diisi."; "Pilih kategori bantuan."

![Daftar pemohon](../diagram/img/ui/02-daftar-pemohon.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Cari nama | Kolom teks | Menyaring tabel |
| Kategori, Status, Periode | Pilihan dan rentang tanggal | Periode awal tidak boleh melewati akhir |
| Pemohon baru | Tombol | Membuka formulir pemohon |
| Tabel pemohon | Tabel | Nama, jenis, kategori, status, tanggal, kelengkapan dokumen |
| Buka | Tautan | Membuka detail pemohon |

Pesan galat: "Tanggal akhir tidak boleh sebelum tanggal awal."; "Tidak ada data."

**Test Scenario ringkas** (TS-PVPM-01; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Petugas mengisi formulir "Siti Aminah", alamat "Jl. Mawar No. 5", tujuan "biaya sekolah anak", kategori "Pendidikan" | Data tersimpan dengan status "Diajukan" dan muncul di daftar |
| Benar (Right) | Formulir dikirim tanpa nama | Aplikasi menolak dengan pesan "Nama wajib diisi"; data tidak tersimpan |
| Kebalikan (Inverse) | Pemohon "Siti Aminah" disimpan, lalu dicari lewat daftar | Data yang tampil sama dengan yang dimasukkan |
| Batas (Boundary) | NIK: 15 angka | Ditolak |
| Batas (Boundary) | NIK: 16 angka | Diterima |
| Batas (Boundary) | NIK: 17 angka | Ditolak |
| Silang (Cross-check) | Jumlah pemohon di daftar dibandingkan jumlah formulir kertas pada hari yang sama | Sama |

#### FR-PVPM-02 Unggah dokumen pendukung **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Pertemuan klien |
| Aktor | Petugas pendataan |
| Deskripsi | Sistem menerima unggahan KTP, SKTM, proposal (terutama PDF), dan dokumen lain, serta menautkannya ke pemohon; jenis dan jumlah dokumen wajib per jenis bantuan menunggu contoh formulir BMTZ |
| Task proses | T-01, T-02 |

**Acceptance criteria**

- **Given** pemohon tercatat,
  **When** petugas mengunggah berkas PDF "proposal-sintetis.pdf" berjenis "proposal",
  **Then** sistem menyimpan berkas dan menampilkannya di daftar dokumen pemohon.
- **Given** berkas berjenis yang tidak diizinkan (mis. berkas program),
  **When** petugas mengunggah,
  **Then** sistem menolak dan menyebut jenis berkas yang diizinkan.
- **Given** berkas melebihi batas ukuran (batas ditetapkan di NFR-P4),
  **When** petugas mengunggah,
  **Then** sistem menolak dan menyebut batas ukuran.

**Mockup**

![Detail pemohon dan dokumen](../diagram/img/ui/07-detail-pemohon.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Data pemohon | Kartu baca saja | Hanya terbuka bagi peran yang berhak |
| Daftar dokumen | Tabel | Jenis, berkas, tanggal unggah; penanda kelengkapan |
| Jenis dokumen, Berkas | Pilihan dan pemilih berkas | PDF, JPG, atau PNG; maksimal 5 MB (usulan) |
| Unggah | Tombol | Menyimpan dan menautkan berkas ke pemohon |
| Isi hasil asesmen | Tombol | Membuka formulir asesmen |

Pesan galat: "Berkas harus PDF, JPG, atau PNG dan tidak lebih dari 5 MB."; "Isi keterangan jenis dokumen."

**Test Scenario ringkas** (TS-PVPM-02; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Petugas mengunggah "proposal-contoh.pdf" berjenis "proposal" | Berkas tersimpan dan tampil pada daftar dokumen pemohon |
| Benar (Right) | Petugas mengunggah berkas program (.exe) | Aplikasi menolak dan menyebutkan jenis yang diizinkan |
| Kebalikan (Inverse) | Berkas diunggah lalu dibuka kembali | Isi berkas sama dengan yang diunggah |
| Batas (Boundary) | Ukuran berkas: tepat di batas | Diterima |
| Batas (Boundary) | Ukuran berkas: 1 byte di atas batas | Ditolak |
| Batas (Boundary) | Ukuran berkas: 0 byte | Ditolak |
| Silang (Cross-check) | Jumlah dokumen di aplikasi dibandingkan berkas fisik di map pemohon | Sama |

### Modul M2: Asesmen

#### FR-PVPM-03 Pencatatan hasil asesmen **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must (pencatatan hasil); Could (foto kondisi tempat tinggal, kandidat CR-02) |
| Sumber | Pertemuan klien; foto: workbook 3.6 |
| Aktor | Petugas pendataan |
| Deskripsi | Sistem menyimpan hasil asesmen atas kondisi pemohon, termasuk kebutuhan dan kondisi sosial-ekonomi. Sistem hanya mencatat; penilaian tetap oleh manusia |
| Task proses | T-03 |

**Acceptance criteria**

- **Given** pemohon berstatus "Diajukan",
  **When** petugas menyimpan hasil asesmen dengan catatan terisi,
  **Then** status berubah menjadi "Diasesmen" dan hasil tersimpan terkait pemohon.
- **Given** hasil asesmen tanpa catatan,
  **When** petugas menyimpan,
  **Then** sistem menolak dan meminta catatan.

**Mockup**

![Hasil asesmen](../diagram/img/ui/08-hasil-asesmen.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Tanggal asesmen | Tanggal | Tidak boleh setelah hari ini |
| Penilai | Otomatis | Akun yang login |
| Kondisi, Kebutuhan, Catatan | Kolom teks | Wajib |
| Simpan hasil asesmen | Tombol | Menyimpan dan mengubah status menjadi Diasesmen |

Pesan galat: "Tanggal asesmen tidak boleh setelah hari ini."; "Catatan wajib diisi."

**Test Scenario ringkas** (TS-PVPM-03; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Petugas menyimpan hasil asesmen dengan catatan terisi untuk pemohon berstatus "Diajukan" | Status berubah menjadi "Diasesmen" dan hasil tersimpan |
| Benar (Right) | Hasil asesmen disimpan tanpa catatan | Aplikasi menolak dan meminta catatan diisi |
| Kebalikan (Inverse) | Hasil asesmen disimpan, lalu dibuka kembali | Seluruh isian sama |
| Batas (Boundary) | Tanggal asesmen: hari ini | Diterima |
| Batas (Boundary) | Tanggal asesmen: besok | Ditolak |
| Batas (Boundary) | Catatan: kosong | Ditolak |
| Silang (Cross-check) | Hasil asesmen di aplikasi dibandingkan catatan asesmen kertas BMTZ | Sama |

### Modul M3: Verifikasi dan penetapan kelayakan

#### FR-PVPM-04 Penetapan kelayakan, kategori, dan asnaf **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Pertemuan klien |
| Aktor | Pihak berwenang BMTZ |
| Deskripsi | Pihak berwenang menetapkan layak atau tidak layak beserta alasan, kategori, dan asnaf; sistem mencatat status verifikasi dan tidak menetapkan kelayakan secara otomatis |
| Task proses | T-04 |

**Acceptance criteria**

- **Given** pemohon berstatus "Diasesmen",
  **When** pihak berwenang memilih "Layak", mengisi alasan, memilih kategori "Pendidikan" dan satu asnaf,
  **Then** status berubah menjadi "Layak" dan putusan, alasan, kategori, asnaf, penetap, dan waktu tersimpan.
- **Given** pemohon berstatus "Diasesmen" dan seluruh dokumen lengkap,
  **When** tidak ada pihak berwenang yang memutuskan,
  **Then** status tidak berubah (tidak ada persetujuan otomatis).
- **Given** pihak berwenang memilih "Tidak layak" tanpa alasan,
  **When** menyimpan,
  **Then** sistem menolak dan meminta alasan.

**Mockup**

![Tinjau dan putuskan](../diagram/img/ui/04-keputusan.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Data, Dokumen, Hasil asesmen | Kartu baca saja | Hanya peran berwenang |
| Putusan, Kategori, Golongan asnaf, Alasan | Pilihan dan kolom | Alasan wajib; golongan wajib bila dana zakat (menunggu konfirmasi) |
| Simpan keputusan | Tombol | Mencatat putusan, penetap, dan waktu |

Pesan galat: "Pilih putusan."; "Alasan wajib diisi."; "Pilih golongan asnaf."

**Test Scenario ringkas** (TS-PVPM-04; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Pihak berwenang memilih "Layak", mengisi alasan, kategori "Pendidikan", dan satu golongan asnaf | Status menjadi "Layak"; putusan, alasan, kategori, golongan, penetap, dan waktu tersimpan |
| Benar (Right) | Seluruh dokumen pemohon lengkap tetapi belum ada keputusan | Status tetap "Diasesmen" (tidak ada persetujuan otomatis) |
| Kebalikan (Inverse) | Keputusan "Layak" diubah menjadi "Tidak layak" lalu dilihat riwayatnya | Kedua keputusan tercatat, yang terbaru berlaku |
| Batas (Boundary) | Alasan: kosong | Ditolak |
| Batas (Boundary) | Alasan: 1 karakter | Diterima bila tidak ada batas minimum (menunggu konfirmasi) |
| Batas (Boundary) | Golongan asnaf: kosong pada dana zakat | Ditolak |
| Silang (Cross-check) | Jumlah layak di rekap dibandingkan jumlah layak di daftar penerima | Sama |

#### FR-PVPM-05 Pemeriksaan penerimaan berulang **[DUGAAN, kandidat CR-01]**

| Atribut | Isi |
|---|---|
| Prioritas | Could |
| Sumber | Workbook 3.2 dan 3.7; **tidak disebut pada pertemuan klien** |
| Aktor | Sistem, pihak berwenang |
| Deskripsi | Sistem membandingkan pemohon dengan penerima yang ada memakai kemiripan nama dan alamat, bukan kecocokan persis. Menambah *task* pemeriksaan sehingga hanya berlaku bila CR-01 disetujui |
| Task proses | T-03, T-04 (usulan) |

**Acceptance criteria**

- **Given** penerima tercatat "Siti Aminah, Jl. Mawar No. 5" (sintetis),
  **When** pemohon baru "Siti Aminah, Jl Mawar 5" masuk antrean verifikasi,
  **Then** sistem menandai "kemungkinan penerimaan berulang" dan menampilkan data yang mirip.
- **Given** pemohon yang tidak mirip penerima mana pun,
  **When** masuk antrean,
  **Then** tidak ada penanda.

> Ambang kemiripan dan algoritma ditetapkan di dokumen perancangan (ADR), bukan di SRS.

**Mockup**

![Penanda penerimaan ganda](../diagram/img/ui/25-penanda-ganda.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Kartu penanda | Peringatan | Menampilkan pemohon yang mirip; hanya peringatan |
| Bukan duplikasi, Duplikasi | Tombol | Pihak berwenang memilih; keputusan tetap pada pihak berwenang |

**Test Scenario ringkas** (TS-PVPM-05; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Penerima tercatat "Siti Aminah, Jl. Mawar No. 5"; pemohon baru "Siti Aminah, Jl Mawar 5" masuk antrean | Aplikasi memberi penanda dan menampilkan data yang mirip |
| Benar (Right) | Pemohon yang tidak mirip penerima mana pun masuk antrean | Tidak ada penanda |
| Kebalikan (Inverse) | Penanda diberikan lalu ditandai "bukan duplikasi" disertai alasan | Penanda hilang dari antrean dan alasan tercatat |
| Batas (Boundary) | Kemiripan: tepat di ambang | Diberi penanda (ambang ditetapkan saat desain teknis) |
| Batas (Boundary) | Kemiripan: sedikit di bawah ambang | Tidak diberi penanda |
| Silang (Cross-check) | Hasil penanda dibandingkan penilaian petugas BMTZ atas sampel data | Sebagian besar kasus sama; selisih dibahas |

### Modul M4: Pencatatan bantuan dan bukti penerimaan

#### FR-PVPM-06 Pencatatan nominal dan tujuan bantuan **[DRAF, batas dengan Penyaluran belum dikonfirmasi]**

| Atribut | Isi |
|---|---|
| Prioritas | Should |
| Sumber | Pertemuan klien |
| Aktor | Petugas pendataan |
| Deskripsi | Setelah verifikasi, sistem mencatat nominal bantuan (terutama uang) dan tujuan bantuan pada data penerima |
| Task proses | T-05 |

**Acceptance criteria**

- **Given** pemohon berstatus "Layak",
  **When** petugas menyimpan nominal Rp1.000.000 (sintetis) dengan tujuan "biaya sekolah",
  **Then** sistem menyimpan catatan bantuan dan status menjadi "Disalurkan".
- **Given** pemohon berstatus "Tidak layak" atau belum diputuskan,
  **When** petugas mencoba mencatat nominal,
  **Then** sistem menolak.

**Mockup**

![Catat bantuan dan kuitansi](../diagram/img/ui/09-catat-bantuan.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Nominal | Kolom angka | Rupiah, lebih dari 0 |
| Tanggal, Tujuan bantuan | Tanggal, teks | Tanggal tidak boleh setelah hari ini |
| Simpan | Tombol | Hanya untuk pemohon berstatus Layak; status menjadi Disalurkan |
| Kuitansi | Pemilih berkas | Dapat menyusul; PDF, JPG, PNG; maksimal 5 MB (usulan) |

Pesan galat: "Nominal harus berupa angka lebih dari 0."; "Tujuan bantuan wajib diisi."

**Test Scenario ringkas** (TS-PVPM-06; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Pemohon berstatus "Layak"; petugas menyimpan nominal Rp1.000.000, tujuan "biaya sekolah" | Catatan bantuan tersimpan dan status menjadi "Disalurkan" |
| Benar (Right) | Pemohon berstatus "Tidak layak"; petugas mencoba mencatat nominal | Aplikasi menolak |
| Kebalikan (Inverse) | Nominal Rp1.000.000 disimpan lalu dibuka kembali | Tampil Rp1.000.000 tanpa pembulatan |
| Batas (Boundary) | Nominal: 0 | Ditolak |
| Batas (Boundary) | Nominal: 1 | Diterima |
| Batas (Boundary) | Nominal: negatif | Ditolak |
| Silang (Cross-check) | Total nominal di rekap dibandingkan pembukuan penyaluran BMTZ | Sama |

#### FR-PVPM-07 Dokumentasi kuitansi bertanda tangan **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Should |
| Sumber | Pertemuan klien |
| Aktor | Petugas pendataan |
| Deskripsi | Sistem menerima foto atau salinan kuitansi fisik bertanda tangan sebagai dokumentasi digital; kuitansi fisik tetap menjadi bukti penerimaan |
| Task proses | T-07 (T-06 tetap manual) |

**Acceptance criteria**

- **Given** catatan bantuan sudah ada,
  **When** petugas mengunggah foto kuitansi berformat gambar atau PDF,
  **Then** sistem menautkan berkas ke catatan bantuan tersebut.
- **Given** catatan bantuan belum ada,
  **When** petugas mengunggah kuitansi,
  **Then** sistem menolak dan meminta pencatatan bantuan terlebih dahulu.

**Mockup**

![Kuitansi tertaut pada catatan bantuan](../diagram/img/ui/28-kuitansi-unggah.png){ width=100% }

**Test Scenario ringkas** (TS-PVPM-07; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Catatan bantuan ada; petugas mengunggah foto kuitansi berformat gambar | Berkas tertaut pada catatan bantuan tersebut |
| Benar (Right) | Catatan bantuan belum ada; petugas mengunggah kuitansi | Aplikasi menolak dan meminta bantuan dicatat dulu |
| Kebalikan (Inverse) | Kuitansi diunggah lalu dibuka kembali | Gambar sama dengan yang diunggah |
| Batas (Boundary) | Ukuran berkas: tepat di batas | Diterima |
| Batas (Boundary) | Ukuran berkas: 1 byte di atas batas | Ditolak |
| Silang (Cross-check) | Jumlah kuitansi di aplikasi dibandingkan jumlah bantuan yang tercatat | Sama, kecuali yang ditandai menyusul |

### Modul M5: Pencarian, filter, dan rekap

#### FR-PVPM-08 Pencarian, pemfilteran, dan rekap **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must (pencarian dan rekap); Could (ekspor) |
| Sumber | Pertemuan klien |
| Aktor | Petugas pendataan, pihak berwenang |
| Deskripsi | Sistem mencari dan memfilter penerima, serta merekap jumlah penerima dan total nominal per kategori dan periode untuk laporan internal, laporan ke pihak terkait, dan audit. Format laporan dan ekspor menunggu konfirmasi |
| Task proses | T-08 |

**Acceptance criteria**

- **Given** terdapat 3 penerima kategori "Pendidikan" dengan total nominal Rp3.000.000 dan 2 penerima kategori "Kesehatan" pada Oktober 2026 (sintetis),
  **When** pengguna memfilter kategori "Pendidikan", periode Oktober 2026,
  **Then** sistem menampilkan 3 penerima dan total Rp3.000.000.
- **Given** pencarian dengan nama yang tidak ada,
  **When** pengguna mencari,
  **Then** sistem menampilkan "tidak ada data".

**Mockup**

![Rekap penerima](../diagram/img/ui/10-rekap.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Periode, Kategori | Rentang tanggal dan pilihan | Awal tidak boleh melewati akhir |
| Tabel rekap | Tabel | Jumlah penerima dan total nominal per kategori |

Pesan galat: "Tanggal akhir tidak boleh sebelum tanggal awal."; "Tidak ada data."

**Test Scenario ringkas** (TS-PVPM-08; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Oktober 2026 ada 3 penerima kategori "Pendidikan" (total Rp3.000.000) dan 2 kategori "Kesehatan"; pengguna memfilter "Pendidikan" Oktober 2026 | Aplikasi menampilkan 3 penerima dan total Rp3.000.000 |
| Benar (Right) | Pengguna mencari nama yang tidak ada | Aplikasi menampilkan "tidak ada data" |
| Kebalikan (Inverse) | Filter diterapkan lalu dikosongkan | Daftar kembali ke seluruh data |
| Batas (Boundary) | Periode: tanggal awal sama dengan tanggal akhir | Diterima, hasil satu hari |
| Batas (Boundary) | Periode: tanggal akhir sehari sebelum tanggal awal | Ditolak |
| Batas (Boundary) | Hasil: 0 data | Tampil "tidak ada data" |
| Silang (Cross-check) | Total rekap dibandingkan penjumlahan manual dari daftar | Sama |

### Modul M6: Pengguna, peran, dan hak akses

#### FR-PVPM-09 Pembatasan akses menurut peran **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | pertemuan klien (hak akses dan keamanan dokumen perlu dikonfirmasi); workbook 3.2, 3.6, 3.7 |
| Aktor | Semua peran |
| Deskripsi | Sistem membatasi data dan dokumen yang dapat dibuka menurut peran, diterapkan terpusat. Pembatasan per wilayah hanya berlaku bila terbukti diperlukan |
| Task proses | T-01 sampai T-08 |

**Acceptance criteria**

- **Given** pengguna berperan Petugas pendataan,
  **When** memanggil langsung API halaman kelola akun tanpa lewat antarmuka,
  **Then** server menolak dengan kode 403.
- **Given** pengguna tanpa peran Admin,
  **When** membuka halaman kelola akun,
  **Then** sistem menolak akses.

**Mockup**

![Beranda](../diagram/img/ui/06-beranda.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Kartu ringkasan | Angka | Menyesuaikan peran: petugas melihat pemohon baru, pihak berwenang melihat antrean keputusan |
| Daftar terbaru | Tabel | Memuat pemohon terbaru sesuai hak akses |
| Menu samping | Navigasi | Hanya menampilkan menu yang boleh dipakai peran |

![Akses ditolak](../diagram/img/ui/33-akses-ditolak.png){ width=100% }

**Test Scenario ringkas** (TS-PVPM-09; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Pengguna tanpa peran Admin membuka halaman kelola akun | Akses ditolak |
| Benar (Right) | Petugas pendataan membuka halaman penetapan kelayakan lewat alamat langsung | Akses tetap ditolak |
| Kebalikan (Inverse) | Peran dicabut dari pengguna lalu pengguna mencoba tindakan sebelumnya | Akses ditolak |
| Batas (Boundary) | Peran: pengguna tanpa peran | Ditolak pada semua tindakan |
| Batas (Boundary) | Peran: peran terendah mencoba tindakan peran tertinggi | Ditolak |
| Silang (Cross-check) | Isi matriks hak akses dibandingkan perilaku aplikasi, tindakan demi tindakan | Sama |

#### FR-PVPM-10 Pengelolaan akun dan peran **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Workbook 8.9 dan 8.10; pertemuan klien |
| Aktor | Admin |
| Deskripsi | Admin membuat akun, menonaktifkan akun, dan menetapkan peran akun untuk proyek ini. Tampilan dan proses masuk (login) mengikuti **FR Umum 1: Layar login** dan tidak diulang di sini |
| Task proses | T-01 sampai T-08 |

**Acceptance criteria**

- **Given** pengguna berperan Admin,
  **When** Admin membuat akun dengan nama pengguna unik, kata sandi minimal 8 karakter, dan peran "Petugas pendataan",
  **Then** sistem menyimpan akun aktif dan menampilkannya di tabel akun.
- **Given** akun yang dinonaktifkan Admin,
  **When** pemilik akun login melalui layar login umum,
  **Then** sistem menolak login.
- **Given** nama pengguna yang sudah dipakai,
  **When** Admin membuat akun dengan nama yang sama,
  **Then** sistem menolak dan menyebut nama sudah dipakai.

**Mockup**

![Kelola akun](../diagram/img/ui/11-kelola-akun.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Tabel akun | Tabel | Nama pengguna, peran, status |
| Akun baru | Formulir | Nama pengguna unik, kata sandi minimal 8 karakter, peran |
| Ubah, Atur ulang sandi, Aktifkan | Tautan | Hanya Admin |

Pesan galat: "Nama pengguna tidak valid atau sudah dipakai."; "Kata sandi minimal 8 karakter."; "Pilih peran."

Layar login: lihat FR Umum 1 (dengan pesan galat "Nama pengguna atau kata sandi salah.").

**Test Scenario ringkas** (TS-PVPM-10; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Admin membuat akun "petugas.contoh" berperan petugas pendataan | Akun aktif tampil di tabel akun |
| Benar (Right) | Admin membuat akun dengan nama pengguna yang sudah dipakai | Ditolak dengan pesan nama sudah dipakai |
| Kebalikan (Inverse) | Akun dinonaktifkan lalu diaktifkan kembali | Pemilik akun dapat login lagi |
| Batas (Boundary) | Kata sandi: kurang satu karakter dari minimum | Ditolak (batas menunggu konfirmasi) |
| Batas (Boundary) | Kata sandi: tepat minimum | Diterima |
| Batas (Boundary) | Nama pengguna: 3, 4, dan 30 karakter | 3 ditolak; 4 dan 30 diterima (usulan) |
| Silang (Cross-check) | Daftar akun di aplikasi dibandingkan daftar petugas resmi BMTZ | Sama |

#### FR-PVPM-11 Log akses data pribadi **[DUGAAN]**

| Atribut | Isi |
|---|---|
| Prioritas | Should |
| Sumber | Workbook 3.6, 2.1; pertemuan klien (penelusuran saat audit) |
| Aktor | Admin |
| Deskripsi | Sistem mencatat siapa membuka data atau dokumen pemohon siapa dan kapan |
| Task proses | T-01 sampai T-08 |

**Acceptance criteria**

- **Given** petugas membuka detail satu pemohon,
  **When** Admin membuka log akses,
  **Then** log memuat nama petugas, ID pemohon, dan waktu akses.

**Mockup**

![Catatan akses](../diagram/img/ui/12-catatan-akses.png){ width=100% }

| Elemen | Jenis | Perilaku |
|---|---|---|
| Filter pengguna, pemohon, tanggal | Pilihan dan rentang | Menyaring tabel |
| Tabel catatan | Tabel baca saja | Waktu, pengguna, pemohon, jenis akses; tidak dapat diubah atau dihapus |

Pesan galat: "Tidak ada data."

**Test Scenario ringkas** (TS-PVPM-11; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Petugas membuka detail satu pemohon, lalu Admin membuka catatan akses | Tercatat nama petugas, pemohon, jenis akses, dan waktu |
| Benar (Right) | Pengguna non-Admin membuka menu catatan akses | Akses ditolak |
| Kebalikan (Inverse) | Satu data dibuka lalu dicari pada catatan akses | Catatan yang sesuai ditemukan |
| Batas (Boundary) | Rentang waktu filter: satu hari | Hanya catatan hari itu |
| Batas (Boundary) | Hasil: 0 catatan | Tampil "tidak ada data" |
| Silang (Cross-check) | Jumlah catatan akses dibandingkan jumlah pembukaan data pada uji | Sama |

### Modul M7: Layanan data untuk proyek hilir

#### FR-PVPM-12 Penyediaan data untuk proyek hilir **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Workbook 3.5; pertemuan klien |
| Aktor | Proyek Penyaluran, Proyek Pelaporan Publik |
| Deskripsi | Sistem menyediakan melalui API: (a) daftar penerima layak beserta kategori dan asnaf, (b) rekap jumlah dan nominal tanpa identitas. Kontrak di OpenAPI (IF-01, IF-02) |
| Task proses | T-04, T-08 |

**Acceptance criteria**

- **Given** 2 pemohon berstatus "Layak" dan 1 "Tidak layak",
  **When** Proyek Penyaluran memanggil API daftar layak,
  **Then** respons memuat tepat 2 penerima beserta kategori dan asnafnya.
- **Given** data yang sama,
  **When** Proyek Pelaporan Publik memanggil API rekap,
  **Then** respons hanya berisi jumlah dan nominal per kategori dan tidak memuat nama, NIK, atau alamat.

**Mockup.** Tidak berlaku: FR ini berupa layanan data antarproyek (API) tanpa layar. Contoh isi respons: daftar penerima berstatus Layak (pengenal, nama, kategori, asnaf, tanggal penetapan) dan rekap jumlah serta nominal per kategori tanpa identitas.

**Test Scenario ringkas** (TS-PVPM-12; lengkap di `FR/Test-Scenario/`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Ada 2 pemohon "Layak" dan 1 "Tidak layak"; modul penyaluran meminta daftar penerima layak | Yang diberikan tepat 2 penerima beserta kategori dan golongannya |
| Benar (Right) | Modul pelaporan meminta rekap | Yang diberikan hanya jumlah dan nominal per kategori, tanpa nama, NIK, atau alamat |
| Kebalikan (Inverse) | Data diberikan ke modul lain lalu dibandingkan dengan data sumber | Sama persis |
| Batas (Boundary) | Daftar penerima layak: 0 penerima | Daftar kosong, tanpa kesalahan |
| Batas (Boundary) | Periode: awal sama dengan akhir | Diterima |
| Silang (Cross-check) | Jumlah penerima yang diberikan dibandingkan jumlah berstatus Layak di aplikasi | Sama |

## 3.3 Usability requirements (Persyaratan Kegunaan)

| ID | Kebutuhan | Ukuran | Status |
|---|---|---|---|
| NFR-U1 | Antarmuka terbaca dan dapat dipakai pada lebar layar telepon | Lebar minimal 360 px; tombol utama terjangkau tanpa gulir horizontal | USULAN |
| NFR-U2 | Pesan galat menjelaskan cara memperbaiki masukan | Setiap penolakan validasi menyebut kolom dan alasan | DUGAAN |
| NFR-U3 | Petugas menyelesaikan satu pendataan pemohon beserta dokumennya | Satu pemohon beserta tiga dokumen selesai maksimal 10 menit oleh petugas yang sudah dilatih; diukur saat UAT | USULAN |

## 3.4 Performance requirements (Persyaratan Kinerja)

Angka diisi bersama klien; tidak memakai kata "cepat" tanpa ukuran.

| ID | Kebutuhan | Ukuran | Status |
|---|---|---|---|
| NFR-P1 | Kapasitas data: jumlah pemohon saat ini dan pertumbuhan per tahun | Dirancang untuk 5.000 pemohon dan pertumbuhan 1.000 per tahun; angka sebenarnya menunggu BMTZ (E-30) | USULAN |
| NFR-P2 | Kapasitas pengguna: akun per peran dan pengguna bersamaan saat puncak | Dirancang untuk 10 akun dan 5 pengguna bersamaan; angka sebenarnya menunggu BMTZ (E-31, E-32) | USULAN |
| NFR-P3 | Waktu respons halaman daftar, detail, dan rekap | Halaman daftar, detail, dan rekap tampil maksimal 3 detik pada 5 pengguna bersamaan | USULAN |
| NFR-P4 | Jenis, ukuran, dan jumlah berkas unggahan (KTP, SKTM, proposal PDF, kuitansi) per pemohon | PDF, JPG, PNG; maksimal 5 MB per berkas dan 10 berkas per pemohon; angka sebenarnya menunggu BMTZ (E-33) | USULAN |

## 3.5 Logical database requirements (Persyaratan Basis Data Logis)

Entitas utama. Rancangan skema ditetapkan di dokumen perancangan; ERD logis ada di `diagram/erd.mmd` dan **tidak disalin** ke SRS agar tidak menyimpang saat berubah.

| Entitas | Isi utama | Memuat data pribadi | Masa simpan |
|---|---|---|---|
| Pemohon | Jenis, nama, NIK, alamat, tujuan, kategori, status verifikasi | Ya (identitas) | Menunggu BMTZ |
| Kategori bantuan | Nama kategori | Tidak | Tetap |
| Dokumen | Jenis, berkas (KTP, SKTM, proposal, kuitansi, foto) | Ya (KTP, SKTM memuat identitas dan kondisi ekonomi) | Menunggu BMTZ |
| Anggota keluarga, keadaan ekonomi | Hubungan, usia, pekerjaan, penghasilan, tanggungan | Ya (data pribadi spesifik) | Menunggu BMTZ |
| Hasil asesmen | Tanggal, penilai, kondisi sosial-ekonomi, catatan | Ya (data pribadi spesifik) | Menunggu BMTZ |
| Keputusan kelayakan | Putusan, alasan, kategori, asnaf, penetap, waktu | Tidak langsung | Riwayat tidak dihapus |
| Catatan bantuan | Nominal, tujuan, tanggal | Tidak langsung | Menunggu BMTZ |
| Pengguna, peran | Akun, kata sandi (hash), peran | Ya (nama pengguna) | Selama akun aktif |
| Log akses | Pengguna, pemohon, waktu | Tidak langsung | Menunggu BMTZ |

Aturan: tidak ada *foreign key* lintas subsistem. Entitas anggota keluarga, keadaan ekonomi, dan wilayah berasal dari workbook dan belum disebut pada pertemuan klien; keberadaannya dikonfirmasi lewat wawancara.

## 3.6 Design constraints (Batasan Desain)

| ID | Batasan |
|---|---|
| DC-01 | Arsitektur berlapis (*controller, service, repository*) dengan aturan bisnis di *service* (program studi) |
| DC-02 | Kontrak API ditulis dalam OpenAPI dan diterbitkan sebelum struktur database dirancang bebas |
| DC-03 | Data subsistem lain hanya diakses lewat API, bukan database langsung |
| DC-04 | Pembatasan akses diterapkan di satu tempat terpusat, bukan tersebar di tiap halaman |
| DC-05 | Pengembangan memakai data sintetis sampai perjanjian pemrosesan data dan NDA ditandatangani |
| DC-06 | Bahasa pemrograman dan basis data ditetapkan oleh arsitek tiap proyek; belum ditentukan |

## 3.7 Standards compliance (Kepatuhan pada Standar)

| ID | Standar atau ketentuan | Dampak | Status |
|---|---|---|---|
| STD-01 | Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi | Dasar NFR-S3: pembatasan akses, log akses, persetujuan penggunaan data, retensi | Berlaku |
| STD-02 | Ketentuan pengelolaan zakat yang berlaku bagi BMTZ, termasuk golongan asnaf (mis. Undang-Undang Nomor 23 Tahun 2011 tentang Pengelolaan Zakat) | Dasar pilihan asnaf dan pencatatan penyaluran | **Perlu diverifikasi**: peraturan yang dipakai BMTZ belum dikonfirmasi |
| STD-03 | Acuan BAZNAS | Disebut pada pertemuan klien hanya untuk kalkulator zakat (Proyek 3, ditangani proyek tersebut) | Tidak berlaku bagi proyek ini |

## 3.8 Software system attributes (Atribut Sistem Perangkat Lunak)

| ID | Atribut | Kebutuhan | Ukuran | Status |
|---|---|---|---|---|
| NFR-S1 | Keamanan | Kata sandi disimpan dengan *hashing* algoritma yang dirancang untuk keperluan itu; token berumur terbatas dengan mekanisme pembaruan | Kata sandi minimal 8 karakter; masa sesi 8 jam | USULAN |
| NFR-S2 | Keamanan | Seluruh pembatasan akses diperiksa di server | Permintaan tidak sah langsung ke API ditolak | DUGAAN |
| NFR-S3 | Privasi | Dokumen KTP, SKTM, dan data asesmen diperlakukan sebagai data pribadi (UU No. 27 Tahun 2022) dan hanya dibuka peran berwenang | Peran yang boleh membuka ditetapkan BMTZ; sebelum itu, hanya pihak berwenang | USULAN, menunggu BMTZ |
| NFR-S4 | Keamanan | Tidak ada kredensial di kode maupun riwayat repository | Pemindai rahasia pada *pipeline* lulus | DUGAAN |
| NFR-S5 | Retensi | Data dan dokumen disimpan selama jangka waktu yang ditetapkan BMTZ dan dapat ditelusuri saat audit | Menunggu ketentuan BMTZ (belum ada angka) | MENUNGGU DATA |
| NFR-S6 | Ketersediaan | Pencatatan di lapangan tanpa jaringan | Tidak dalam cakupan awal; kandidat CR-03 | MENUNGGU DATA |
| NFR-S7 | Keandalan | Operasi yang mengubah beberapa tabel dibatalkan seluruhnya bila satu langkah gagal | Uji integrasi lulus | DUGAAN |
| NFR-S8 | Pemeliharaan | Aplikasi dapat dijalankan anggota lain dari repository hanya dengan mengikuti dokumentasi | Instalasi oleh orang di luar tim berhasil | DUGAAN |
| NFR-S9 | Portabilitas | Aplikasi berjalan di peramban modern pada ponsel dan laptop | Dua versi terbaru Chrome, Edge, Firefox, dan Safari | USULAN |

## 3.9 Supporting information (Informasi Pendukung)

### 3.9.1 Contoh formulir dan dokumen klien

**Belum diterima.** Contoh formulir penerima manfaat, dokumen persyaratan, dan kuitansi fisik BMTZ diminta kepada BMTZ. Setelah diterima, hanya versi yang telah dibersihkan dari data pribadi yang dilampirkan di sini.

### 3.9.2 Status pemohon **[DRAF]**

![Status pemohon](../diagram/img/status-penerima.png){ height=9cm }

Pada pertemuan klien disebut "status verifikasi" tanpa daftar nilai; daftar status final ditanyakan ke BMTZ.

### 3.9.3 Dokumentasi untuk pengguna **[DRAF]**

| Dokumen | Pembaca | Isi | Format |
|---|---|---|---|
| Panduan pengguna per peran | Petugas, pihak berwenang, Admin | Langkah kerja tiap peran, contoh layar, arti pesan galat | DOCX/PDF |
| Panduan pemasangan dan pemeliharaan | Administrator BMTZ | Pemasangan, pencadangan, pemulihan data | DOCX/PDF |
| Materi pelatihan | Seluruh pengguna | Ringkasan alur kerja dan latihan dengan data sintetis | Slide atau DOCX |

# 4. Verification (Verifikasi)

Metode: **T** = uji, **I** = inspeksi dokumen atau kode, **D** = demonstrasi bersama klien. Setiap baris terhubung ke RTM (5.3). Kasus uji per FR ada pada folder `FR/Test-Scenario/` (TS-PVPM-01 sampai TS-PVPM-12) dan memakai teknik RIGHT-BICEP, nilai batas, dan pemeriksaan silang.

| ID | Metode | Cara verifikasi |
|---|---|---|
| FR Umum 1 sampai 4 | T, D | Uji tampilan dan perilaku pada empat tampilan bersama; demonstrasi UAT |
| FR-PVPM-01, FR-PVPM-02, FR-PVPM-03, FR-PVPM-04 | T, D | Uji integrasi per *acceptance criteria*; demonstrasi pada UAT |
| FR-PVPM-05 | T | Diuji hanya bila CR-01 disetujui |
| FR-PVPM-06, FR-PVPM-07 | T, D | Uji integrasi; demonstrasi dengan kuitansi sintetis |
| FR-PVPM-08 | T, D | Uji filter dan rekap dengan data sintetis; demonstrasi laporan ke klien |
| FR-PVPM-09, FR-PVPM-10 | T | Peran berwenang rendah memanggil *endpoint* peran tinggi langsung |
| FR-PVPM-11 | T, I | Uji log setelah akses; inspeksi isi log |
| FR-PVPM-12 | T | Uji kontrak terhadap dokumen OpenAPI |
| NFR-P1 sampai P4 | T | Uji beban setelah angka disepakati |
| NFR-S1, S4 | I | Inspeksi kode dan hasil pemindai rahasia |
| NFR-S2, S7 | T | Uji integrasi |
| NFR-S3 | I, D | Inspeksi pembatasan akses; demonstrasi ke klien |
| NFR-U1, U2 | T, D | Uji pada lebar layar telepon; demonstrasi UAT |

# 5. Appendices (Lampiran)

## 5.1 Glosarium istilah domain

| Istilah | Arti |
|---|---|
| BMTZ | Baitulmal Tazkia |
| Pemohon | Orang atau lembaga yang mengajukan bantuan |
| Penerima manfaat (PM) / mustahik | Pemohon yang ditetapkan layak menerima bantuan |
| Muzaki / donatur | Pihak yang menyalurkan dana; berbeda dari penerima manfaat |
| Asnaf | Golongan penerima zakat; daftar yang dipakai BMTZ menunggu konfirmasi |
| Kategori bantuan | Pengelompokan bantuan (pendidikan, kesehatan, ekonomi, sosial/kemanusiaan atau sosial/dakwah; nama final menunggu konfirmasi) |
| Asesmen | Penilaian kondisi pemohon oleh BMTZ |
| SKTM | Surat Keterangan Tidak Mampu |
| Kuitansi fisik | Bukti penerimaan bantuan bertanda tangan |
| FR umum | Kebutuhan fungsional yang dipakai bersama seluruh proyek: login, beranda, tabel, dan formulir input |
| Modul | Pengelompokan proyek pada aplikasi terpadu (empat modul) |
| Proyek | Satu dari 12 proyek pada SRS gabungan |
| Penerimaan berulang | Satu penerima atau keluarga menerima bantuan lebih dari sekali tanpa diketahui |

## 5.2 Akronim dan singkatan

BRS (*Business Requirements Specification*), SRS (*Software Requirements Specification*), FR (*Functional Requirement*), NFR (*Non-Functional Requirement*), RTM (*Requirements Traceability Matrix*), BPMN (*Business Process Model and Notation*), API (*Application Programming Interface*), UAT (*User Acceptance Test*), ADR (*Architecture Decision Record*), MoSCoW (*Must, Should, Could, Won't*), PIC (*person in charge*), CR (*change request*), UU PDP (Undang-Undang Pelindungan Data Pribadi).

## 5.3 Requirements Traceability Matrix (RTM)

Penelusuran dua arah: kebutuhan, task proses, rancangan, uji. **Task proses** memakai ID T-xx yang sama dengan berkas `diagram/proses-as-is.bpmn` (1.3.1). **Sumber** diganti dengan ID butir elisitasi (E-xx) setelah wawancara PIC.

| ID | Modul | MoSCoW | Sumber | Task proses | Elemen rancangan | Kasus uji | Status |
|---|---|---|---|---|---|---|---|
| FR Umum 1 sampai 4 | Umum | Must | Pertemuan BA; wireframe tampilan bersama | Semua | Tampilan bersama | AC FR Umum (2 per tampilan) | Draf |
| FR-PVPM-01 | M1 | Must | Pertemuan klien | T-01 | M1; UC-01; formulir pemohon | AC FR-PVPM-01 (3) | Draf |
| FR-PVPM-02 | M1 | Must | Pertemuan klien | T-01, T-02 | M1; UC-02 | AC FR-PVPM-02 (3) | Draf |
| FR-PVPM-03 | M2 | Must | Pertemuan klien | T-03 | M2; UC-03 | AC FR-PVPM-03 (2) | Draf |
| FR-PVPM-04 | M3 | Must | Pertemuan klien | T-04 | M3; UC-04 | AC FR-PVPM-04 (3) | Draf |
| FR-PVPM-05 | M3 | Could | Workbook 3.2, 3.7 | T-03, T-04 (usulan) | M3; UC-05; ADR kemiripan | AC FR-PVPM-05 (2) | Ditahan (CR-01) |
| FR-PVPM-06 | M4 | Should | Pertemuan klien | T-05 | M4; UC-06 | AC FR-PVPM-06 (2) | Draf |
| FR-PVPM-07 | M4 | Should | Pertemuan klien | T-07 | M4; UC-07 | AC FR-PVPM-07 (2) | Draf |
| FR-PVPM-08 | M5 | Must | Pertemuan klien | T-08 | M5; UC-08 | AC FR-PVPM-08 (2) | Draf |
| FR-PVPM-09 | M6 | Must | Pertemuan klien; workbook 3.6 | T-01 sampai T-08 | M6; UC-10; otorisasi terpusat | AC FR-PVPM-09 (2) | Draf |
| FR-PVPM-10 | M6 | Must | Pertemuan klien; workbook 8.9, 8.10 | T-01 sampai T-08 | M6; UC-10 (login: FR Umum 1, UC-09) | AC FR-PVPM-10 (3) | Draf |
| FR-PVPM-11 | M6 | Should | Workbook 2.1, 3.6; pertemuan klien | T-01 sampai T-08 | M6; UC-11 | AC FR-PVPM-11 (1) | Draf |
| FR-PVPM-12 | M7 | Must | Workbook 3.5; pertemuan klien | T-04, T-08 | M7; UC-12, UC-13; OpenAPI | AC FR-PVPM-12 (2) | Draf |
| NFR-U1 | Lintas | Must | Workbook 8.6 | T-01 sampai T-08 | Dokumen perancangan | Test plan | Draf |
| NFR-U2 | Lintas | Must | Workbook 8.7 | T-01 sampai T-08 | Dokumen perancangan | Test plan | Draf |
| NFR-U3 | Lintas | Should | Elisitasi (isi) | T-01 | Dokumen perancangan | Test plan | Draf |
| NFR-P1 | Lintas | Should | E-30 (isi) | T-01 sampai T-08 | Dokumen perancangan | Test plan | Usulan |
| NFR-P2 | Lintas | Should | E-31, E-32 (isi) | T-01 sampai T-08 | Dokumen perancangan | Test plan | Usulan |
| NFR-P3 | Lintas | Should | Elisitasi (isi) | T-08 | Dokumen perancangan | Test plan | Usulan |
| NFR-P4 | Lintas | Should | Pertemuan klien; E-33 | T-01, T-02, T-07 | Dokumen perancangan | Test plan | Usulan |
| NFR-S1 | Lintas | Must | Workbook 8.9 | T-01 sampai T-08 | Dokumen perancangan | Test plan | Draf |
| NFR-S2 | Lintas | Must | Workbook 8.10 | T-01 sampai T-08 | Dokumen perancangan | Test plan | Draf |
| NFR-S3 | Lintas | Must | Pertemuan klien; workbook 2.1 | T-01 sampai T-08 | Dokumen perancangan | Test plan | Usulan |
| NFR-S4 | Lintas | Must | Workbook 2.1, 5.1 | Tidak terikat task | Dokumen perancangan | Test plan | Draf |
| NFR-S5 | Lintas | Should | Pertemuan klien; workbook 3.3 | T-01 sampai T-08 | Dokumen perancangan | Test plan | Usulan |
| NFR-S6 | Lintas | Could | Workbook 3.1 (D3) | T-01, T-03 | Dokumen perancangan | Test plan | Usulan |
| NFR-S7 | Lintas | Must | Workbook 8.13 | T-04, T-05 | Dokumen perancangan | Test plan | Draf |
| NFR-S8 | Lintas | Must | Workbook 8.14 | Tidak terikat task | Dokumen perancangan | Test plan | Draf |
| NFR-S9 | Lintas | Should | Workbook 8.6 | T-01 sampai T-08 | Dokumen perancangan | Test plan | Draf |

### 5.3.1 Pemetaan FR ke Fitur (dokumen klien)

Dokumen untuk BMTZ memakai nama "Fitur 01" dan seterusnya (tanpa nama tim). Nomor Fitur berbeda dari nomor FR; tabel ini menjadi rujukannya.

| Fitur (dokumen klien) | FR (SRS) | Nama | Dokumen FR | Test Scenario |
|---|---|---|---|---|
| Fitur 01 | FR-PVPM-01 | Pendataan pemohon | `FR-PVPM-01` | `TS-PVPM-01` |
| Fitur 02 | FR-PVPM-02 | Unggah dokumen pendukung | `FR-PVPM-02` | `TS-PVPM-02` |
| Fitur 03 | FR-PVPM-03 | Pencatatan hasil asesmen | `FR-PVPM-03` | `TS-PVPM-03` |
| Fitur 04 | FR-PVPM-04 | Penetapan kelayakan dan golongan | `FR-PVPM-04` | `TS-PVPM-04` |
| Fitur 05 | FR-PVPM-08 | Pencarian, filter, dan rekap | `FR-PVPM-08` | `TS-PVPM-08` |
| Fitur 06 | FR-PVPM-09 | Hak akses menurut peran | `FR-PVPM-09` | `TS-PVPM-09` |
| Fitur 07 | FR-PVPM-10 | Pengelolaan akun dan peran | `FR-PVPM-10` | `TS-PVPM-10` |
| Fitur 08 | FR-PVPM-06 | Pencatatan nominal dan tujuan bantuan | `FR-PVPM-06` | `TS-PVPM-06` |
| Fitur 09 | FR-PVPM-07 | Dokumentasi kuitansi | `FR-PVPM-07` | `TS-PVPM-07` |
| Fitur 10 | FR-PVPM-11 | Catatan akses data | `FR-PVPM-11` | `TS-PVPM-11` |
| Fitur 11 | FR-PVPM-12 | Berbagi data dengan modul lain | `FR-PVPM-12` | `TS-PVPM-12` |
| Fitur 12 | FR-PVPM-05 | Penanda kemungkinan penerimaan ganda (usulan tim) | `FR-PVPM-05` | `TS-PVPM-05` |

## 5.4 Kandidat change request

Kebutuhan yang mengubah urutan, pelaksana, atau aturan keputusan *task* tidak masuk SRS sebelum disetujui lewat *change control* (diajukan pada minggu 5).

| ID | Usulan | Task terdampak | Perubahan | Bottleneck atau waste yang dihilangkan | Status |
|---|---|---|---|---|---|
| CR-01 | Pemeriksaan penerimaan berulang otomatis (FR-PVPM-05) | T-03, T-04 | Menambah *task* pemeriksaan sebelum keputusan | Belum terukur; menunggu catatan observasi (belum ada bukti dari pertemuan klien) | Diusulkan |
| CR-02 | Foto kondisi tempat tinggal dengan izin pemilik (bagian FR-PVPM-03) | T-03 | Menambah bukti di *task* asesmen | Belum terukur; tidak disebut pada pertemuan klien | Diusulkan |
| CR-03 | Pencatatan luring di lapangan (NFR-S6) | T-01, T-03 | Mengubah cara pencatatan bila internet tidak tersedia | Menunggu hasil dugaan D3 | Ditahan |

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
