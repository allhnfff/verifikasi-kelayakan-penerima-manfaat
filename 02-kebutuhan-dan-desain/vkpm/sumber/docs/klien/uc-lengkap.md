---
title: "Use Case Lengkap, Verifikasi Kelayakan Penerima Manfaat"
---


![Use case diagram](../../../img/uc.png){width=6.3in}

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
