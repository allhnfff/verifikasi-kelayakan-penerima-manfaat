---
title: "Kebutuhan Fungsional Lengkap, Verifikasi Kelayakan Penerima Manfaat"
---


Status [DRAF] pada tiap kebutuhan berarti bersumber dari dokumen klien atau lembar pendaftaran yang belum disetujui final. Setiap FR proyek dilengkapi mockup (bila berupa layar) dan Test Scenario ringkas; Test Scenario lengkap per FR ada pada folder `04-pengujian-dan-penerimaan/Test-Scenario/`.

## FR umum (dipakai bersama seluruh subsistem)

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

![Layar login](../../../img/umum-1-login.png){width=6.3in}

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

![Beranda setelah login](../../../img/umum-2-beranda.png){width=6.3in}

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

![Tampilan tabel](../../../img/umum-3-tabel.png){width=6.3in}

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

![Tampilan formulir input](../../../img/umum-4-formulir.png){width=6.3in}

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

## Modul M1: Penugasan survei

#### FR-VKPM-01 Penugasan survei menurut wilayah **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10; Berita Acara modul K8 |
| Aktor | Petugas verifikasi |
| Deskripsi | Petugas menugaskan kunjungan survei atas pemohon terdata kepada pendamping yang wilayah pendampingannya mencakup wilayah pemohon. Wilayah pendampingan dibaca dari Kelompok 9; subsistem ini tidak menetapkannya. |
| Task proses | T-01 |

**Diagram alur**

![Alur FR-VKPM-01](../../../diagram/img/fr-fitur-01.png){height=5in}

**Acceptance criteria**

- **Given** pemohon di Kec. Contoh dan pendamping dengan wilayah Kec. Contoh yang masih berlaku, **When** petugas menugaskan survei dengan tanggal kunjungan, **Then** status pemohon menjadi "Ditugaskan" dan tugas muncul di daftar pendamping tersebut.
- **Given** pendamping dengan wilayah di kecamatan lain, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.
- **Given** pendamping yang masa berlaku wilayahnya sudah habis, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.

**Mockup**

![Tugaskan survei](../../../img/vkpm-01-penugasan.png){width=6.3in}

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

## Modul M2: Hasil survei dan pencatatan luring

#### FR-VKPM-02 Pencatatan hasil survei, izin, dan foto **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must (hasil survei); Should (foto) |
| Sumber | Lembar pendaftaran Kelompok 10 |
| Aktor | Pendamping; petugas verifikasi |
| Deskripsi | Pendamping mencatat hasil survei di lapangan: kunjungan, orang yang ditemui, kondisi sosial-ekonomi, dan catatan. Foto keadaan tempat tinggal hanya dapat ditambahkan bila penerima manfaat mengizinkan dan izin itu dicatat. Petugas menyatakan hasil lengkap atau mengembalikannya. Sistem hanya mencatat; penilaian tetap oleh manusia. |
| Task proses | T-02, T-03 |

**Diagram alur**

![Alur FR-VKPM-02](../../../diagram/img/fr-fitur-02.png){height=5in}

**Acceptance criteria**

- **Given** pemohon berstatus "Ditugaskan", **When** pendamping mengirim hasil survei dengan kolom wajib terisi, **Then** hasil tersimpan terkait pemohon dan menunggu pemeriksaan petugas.
- **Given** izin foto tidak dicentang, **When** pendamping mencoba menambahkan foto, **Then** sistem menolak dan tombol tambah foto tidak aktif.
- **Given** hasil survei dinyatakan tidak lengkap oleh petugas, **When** petugas mengembalikannya dengan catatan, **Then** status tetap "Ditugaskan" dan pendamping melihat catatan pengembalian.
- **Given** petugas menyatakan hasil lengkap, **When** petugas menyimpan, **Then** status pemohon menjadi "Survei selesai".

**Mockup**

![Hasil survei](../../../img/vkpm-02-hasil-survei.png){width=6.3in}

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

**Diagram alur**

![Alur FR-VKPM-03](../../../diagram/img/fr-fitur-03.png){height=5in}

**Acceptance criteria**

- **Given** pendamping telah memuat tugasnya saat ada koneksi dan kini tanpa koneksi, **When** pendamping mengisi dan menyimpan hasil survei, **Then** hasil tersimpan di perangkat dan berstatus "Menunggu dikirim".
- **Given** hasil survei menunggu dikirim, **When** koneksi pulih, **Then** hasil dikirim otomatis, tercatat di server satu kali, dan tanda berubah menjadi "Terkirim".
- **Given** pengiriman terputus di tengah jalan, **When** pendamping mengirim ulang, **Then** server tidak membuat catatan ganda dan tidak menimpa hasil yang sudah ada tanpa pemberitahuan.
- **Given** perangkat hilang atau dikunci, **When** akun pendamping dinonaktifkan, **Then** data lokal tidak dapat dibuka tanpa login ulang dan hasil yang sudah terkirim tidak terpengaruh.

**Mockup**

![Menunggu dikirim](../../../img/vkpm-03-luring.png){width=6.3in}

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

## Modul M3: Kriteria dan penilaian

#### FR-VKPM-04 Pengelolaan kriteria kelayakan tertulis **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (kriteria tertulis) |
| Aktor | Pihak berwenang |
| Deskripsi | Kriteria kelayakan tertulis BMTZ disimpan sebagai data, bukan di kode program. Perubahan kriteria menerbitkan versi baru; penilaian lama tetap mengacu ke versi saat dinilai. Isi kriteria menunggu BMTZ. |
| Task proses | T-04 |

**Diagram alur**

![Alur FR-VKPM-04](../../../diagram/img/fr-fitur-04.png){height=5in}

**Acceptance criteria**

- **Given** kriteria versi 1 berlaku, **When** pihak berwenang menerbitkan versi 2, **Then** penilaian berikutnya memakai versi 2 dan penilaian lama tetap mengacu ke versi 1.
- **Given** kode kriteria sudah dipakai pada versi yang sama, **When** pihak berwenang menyimpan, **Then** sistem menolak dan meminta kode lain.
- **Given** pengguna bukan pihak berwenang, **When** mencoba mengubah kriteria, **Then** sistem menolak dengan 403.

**Mockup**

![Kriteria kelayakan](../../../img/vkpm-04-kriteria.png){width=6.3in}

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

**Diagram alur**

![Alur FR-VKPM-05](../../../diagram/img/fr-fitur-05.png){height=5in}

**Acceptance criteria**

- **Given** pemohon berstatus "Survei selesai", **When** petugas menilai seluruh kriteria wajib dan menyimpan dengan catatan, **Then** penilaian tersimpan beserta versi kriteria, penilai, dan waktu.
- **Given** ada kriteria wajib belum dinilai, **When** petugas menyimpan, **Then** sistem menolak dan menyebut kriteria yang kurang.
- **Given** seluruh kriteria terpenuhi, **When** petugas menyimpan, **Then** status tidak berubah menjadi "Layak"; keputusan tetap di tangan pihak berwenang.

**Mockup**

![Penilaian kelayakan](../../../img/vkpm-05-penilaian.png){width=6.3in}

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

**Diagram alur**

![Alur FR-VKPM-06](../../../diagram/img/fr-fitur-06.png){height=5in}

**Acceptance criteria**

- **Given** sumber dana zakat, **When** petugas memilih asnaf "Miskin" dan menulis dasarnya, **Then** penggolongan tersimpan dan status menjadi "Dinilai".
- **Given** sumber dana zakat, **When** petugas menyimpan tanpa asnaf, **Then** sistem menolak dan meminta asnaf.
- **Given** sumber dana infak, **When** petugas menyimpan tanpa asnaf, **Then** sistem menerima.

**Mockup**

![Penggolongan asnaf](../../../img/vkpm-06-asnaf.png){width=6.3in}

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

## Modul M4: Keputusan dan keberatan

#### FR-VKPM-07 Keputusan kelayakan beserta pemutus dan dasar **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10; Berita Acara modul K8 |
| Aktor | Pihak berwenang |
| Deskripsi | Pihak berwenang menetapkan layak atau tidak layak beserta dasar keputusan dan, bila layak, kategori bantuan. Sistem mencatat pemutus dan waktu, tidak menetapkan kelayakan secara otomatis. Pemisahan penilai dan pemutus tidak dimasukkan sebagai kebutuhan; dicatat sebagai kandidat CR-01 (5.4). |
| Task proses | T-05 |

**Diagram alur**

![Alur FR-VKPM-07](../../../diagram/img/fr-fitur-07.png){height=5in}

**Acceptance criteria**

- **Given** pemohon berstatus "Dinilai", **When** pihak berwenang memilih "Layak", mengisi dasar, dan kategori "Pendidikan", **Then** status menjadi "Layak" dan putusan, dasar, kategori, pemutus, dan waktu tersimpan.
- **Given** pemohon berstatus "Dinilai" dan seluruh kriteria terpenuhi, **When** tidak ada pihak berwenang yang memutuskan, **Then** status tidak berubah.
- **Given** pihak berwenang memilih "Tidak layak" tanpa dasar, **When** menyimpan, **Then** sistem menolak dan meminta dasar.

**Mockup**

![Putuskan kelayakan](../../../img/vkpm-07-keputusan.png){width=6.3in}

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

**Diagram alur**

![Alur FR-VKPM-08](../../../diagram/img/fr-fitur-08.png){height=5in}

**Acceptance criteria**

- **Given** keputusan "Tidak layak" sudah tersimpan, **When** petugas mencatat keberatan dengan alasan, **Then** status menjadi "Keberatan diajukan" dan keputusan lama tetap tersimpan.
- **Given** keberatan diajukan, **When** peninjau memilih "Putusan diubah" dan membuat keputusan baru, **Then** keputusan baru berlaku dan keputusan lama menjadi riwayat.
- **Given** keberatan diajukan, **When** peninjau memilih "Putusan dipertahankan", **Then** status kembali ke putusan semula dan hasil tinjauan tercatat.

**Mockup**

![Keberatan atas keputusan](../../../img/vkpm-08-keberatan.png){width=6.3in}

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

## Modul M5: Masa berlaku, verifikasi ulang, dan rekap

#### FR-VKPM-09 Masa berlaku status kelayakan dan verifikasi ulang **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (masa berlaku dan penjadwalan verifikasi ulang) |
| Aktor | Pihak berwenang; petugas verifikasi |
| Deskripsi | Setiap status "Layak" memiliki tanggal mulai dan tanggal berakhir. Sistem menampilkan daftar penerima yang mendekati atau melewati tanggal berakhir, dan petugas menugaskan survei ulang lewat FR-VKPM-01. Penerima yang melewati tanggal berakhir tanpa verifikasi ulang berstatus "Perlu verifikasi ulang". Lama berlaku menunggu konfirmasi BMTZ (usulan awal 12 bulan, peringatan 30 hari). |
| Task proses | T-08 |

**Diagram alur**

![Alur FR-VKPM-09](../../../diagram/img/fr-fitur-09.png){height=5in}

**Acceptance criteria**

- **Given** keputusan "Layak" disimpan pada 10/11/2026 dengan lama berlaku 12 bulan, **When** tanggal berakhir dihitung, **Then** tanggal berakhir adalah 10/11/2027.
- **Given** penerima berlaku sampai 05/12/2026 dan peringatan 30 hari, **When** tanggal hari ini 18/11/2026, **Then** penerima tampil pada daftar jatuh tempo.
- **Given** tanggal berakhir telah lewat tanpa verifikasi ulang, **When** hari berganti, **Then** status menjadi "Perlu verifikasi ulang".
- **Given** survei ulang ditugaskan dan keputusan baru "Layak" disimpan, **When** tanggal berakhir dihitung ulang, **Then** masa berlaku baru dihitung dari keputusan baru.

**Mockup**

![Masa berlaku dan verifikasi ulang](../../../img/vkpm-09-verifikasi-ulang.png){width=6.3in}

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

**Diagram alur**

![Alur FR-VKPM-10](../../../diagram/img/fr-fitur-10.png){height=5in}

**Acceptance criteria**

- **Given** data terdapat 48 penerima, **When** pengguna menyaring menurut wilayah dan status, **Then** sistem menampilkan hanya yang cocok beserta jumlahnya.
- **Given** periode dengan tanggal akhir sebelum tanggal awal, **When** pengguna menyaring, **Then** sistem menolak dan menjelaskan.
- **Given** pendamping membuka daftar, **When** pendamping mencari penerima di luar wilayahnya, **Then** sistem tidak menampilkan hasil.

**Mockup**

![Daftar dan rekap verifikasi](../../../img/vkpm-10-rekap.png){width=6.3in}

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

## Modul M6: Pengguna, peran, dan hak akses

#### FR-VKPM-11 Peran, hak akses menurut wilayah, dan catatan akses **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must (peran dan akses); Should (catatan akses) |
| Sumber | Lembar pendaftaran (RBAC; tabel peran milik subsistem; TOTP) |
| Aktor | Admin |
| Deskripsi | Admin mengelola akun Google, peran, dan status. Hak akses diperiksa di server: pendamping hanya membuka penerima di wilayah pendampingannya (dibaca dari Kelompok 9), peran lain menurut tabel peran subsistem. Staf wajib memakai TOTP. Setiap pembukaan data penerima dicatat (siapa, data siapa, kapan). |
| Task proses | T-01 sampai T-09 |

**Diagram alur**

![Alur FR-VKPM-11](../../../diagram/img/fr-fitur-11.png){height=5in}

**Acceptance criteria**

- **Given** pendamping dengan wilayah Kec. Contoh, **When** pendamping membuka penerima di Kec. Lain lewat tautan langsung, **Then** sistem menolak dengan 403.
- **Given** Admin menambah akun dan peran, **When** Admin menyimpan, **Then** akun dapat login dan hanya melihat menu perannya.
- **Given** pengguna membuka data penerima, **When** Admin melihat catatan akses, **Then** tampil pengguna, penerima, dan waktu.

**Mockup**

![Peran dan wilayah](../../../img/vkpm-11-peran.png){width=6.3in}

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

## Modul M7: Layanan data antarsubsistem

#### FR-VKPM-12 Layanan data untuk Kelompok 9 dan Kelompok 12 **[DRAF]**

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran (pasangan Kelompok 9; rekap per asnaf dan wilayah ke Kelompok 12); kode wilayah Kemendagri |
| Aktor | Sistem Kelompok 9; sistem Kelompok 12 |
| Deskripsi | Subsistem menyediakan API: (1) status kelayakan penerima beserta masa berlaku untuk Kelompok 9; (2) rekap jumlah penerima per asnaf dan per wilayah, tanpa identitas perseorangan dan memakai kode wilayah administrasi, untuk Kelompok 12, beserta waktu pembaruan. Subsistem juga membaca pemohon dan wilayah pendampingan dari Kelompok 9. Kontrak rinci ada di OpenAPI. |
| Task proses | T-09 |

**Diagram alur**

![Alur FR-VKPM-12](../../../diagram/img/fr-fitur-12.png){height=5in}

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
