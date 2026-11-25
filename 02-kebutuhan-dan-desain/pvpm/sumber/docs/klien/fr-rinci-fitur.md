---
title: "Rincian Fitur dan Contoh Pengujian"
subtitle: "Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"
---

| Item | Isi |
|---|---|
| Versi | 0.1 (usulan untuk dikonfirmasi) |
| Tanggal | 3 November 2026 |
| Disusun oleh | Tim pengembang aplikasi BMTZ |

Dokumen ini merinci tiap fitur pada Daftar Fitur dan Usulan Prioritas. Seluruh butir masih **usulan** dan mohon dikoreksi. Semua nama dan data pada contoh pengujian adalah **data fiktif**. Penentuan layak atau tidak layak tetap sepenuhnya oleh BMTZ; aplikasi hanya mencatat.

# Fitur 01 - Pendataan pemohon

| | |
|---|---|
| Pengguna | Petugas pendataan |
| Usulan prioritas | Tinggi |
| Yang dilakukan | Mencatat data pemohon, baik perorangan maupun lembaga: nama, alamat, tujuan atau kebutuhan bantuan, dan kategori bantuan |

**Contoh pengujian**

1. Jika petugas mengisi formulir untuk "Siti Aminah" dengan alamat "Jl. Mawar No. 5", tujuan "biaya sekolah anak", dan kategori "Pendidikan", maka data tersimpan dengan status "Diajukan" dan muncul di daftar pemohon.
2. Jika formulir dikirim tanpa nama, maka aplikasi menolak dengan pesan "Nama wajib diisi" dan tidak menyimpan data.
3. Jika pemohon adalah lembaga ("Musala Al-Hidayah") dengan tujuan "pembangunan musala", maka data tersimpan tanpa mewajibkan NIK.

# Fitur 02 - Unggah dokumen pendukung

| | |
|---|---|
| Pengguna | Petugas pendataan |
| Usulan prioritas | Tinggi |
| Yang dilakukan | Mengunggah KTP, SKTM, proposal (terutama PDF), dan dokumen lain milik pemohon; dokumen tampil pada data pemohon |

**Contoh pengujian**

1. Jika petugas mengunggah berkas PDF "proposal-contoh.pdf" berjenis "proposal" pada data pemohon, maka berkas tersimpan dan tampil di daftar dokumen pemohon tersebut.
2. Jika petugas mengunggah berkas dengan jenis yang tidak diizinkan, maka aplikasi menolak dan menyebutkan jenis berkas yang diizinkan.
3. Jika berkas melebihi batas ukuran, maka aplikasi menolak dan menyebutkan batas ukurannya.

# Fitur 03 - Pencatatan hasil asesmen

| | |
|---|---|
| Pengguna | Petugas pendataan |
| Usulan prioritas | Tinggi |
| Yang dilakukan | Mencatat hasil penilaian BMTZ atas kondisi sosial-ekonomi pemohon dan kebutuhannya. Penilaian dilakukan oleh manusia; aplikasi hanya menyimpan hasilnya |

**Contoh pengujian**

1. Jika petugas menyimpan hasil asesmen dengan catatan terisi untuk pemohon berstatus "Diajukan", maka status berubah menjadi "Diasesmen" dan hasil tersimpan pada data pemohon.
2. Jika hasil asesmen disimpan tanpa catatan, maka aplikasi menolak dan meminta catatan diisi.

# Fitur 04 - Penetapan kelayakan dan golongan

| | |
|---|---|
| Pengguna | Pihak berwenang BMTZ |
| Usulan prioritas | Tinggi |
| Yang dilakukan | Mencatat keputusan layak atau tidak layak beserta alasan, kategori bantuan, dan golongan asnaf. Aplikasi tidak pernah memutuskan kelayakan sendiri |

**Contoh pengujian**

1. Jika pihak berwenang memilih "Layak", mengisi alasan, serta memilih kategori "Pendidikan" dan satu golongan asnaf, maka status menjadi "Layak" dan keputusan, alasan, kategori, golongan, pemutus, dan waktu tersimpan.
2. Jika seluruh dokumen pemohon sudah lengkap tetapi belum ada keputusan dari pihak berwenang, maka status tidak berubah (tidak ada persetujuan otomatis).
3. Jika pihak berwenang memilih "Tidak layak" tanpa alasan, maka aplikasi menolak dan meminta alasan.

# Fitur 05 - Pencarian, filter, dan rekap

| | |
|---|---|
| Pengguna | Petugas pendataan, pihak berwenang BMTZ |
| Usulan prioritas | Tinggi |
| Yang dilakukan | Mencari dan menyaring penerima menurut kategori, periode, dan status; menampilkan rekap jumlah penerima dan total nominal bantuan untuk laporan internal, laporan ke pihak terkait, dan audit |

**Contoh pengujian**

1. Jika pada Oktober 2026 terdapat 3 penerima kategori "Pendidikan" dengan total Rp3.000.000 dan 2 penerima kategori "Kesehatan", lalu pengguna menyaring kategori "Pendidikan" periode Oktober 2026, maka aplikasi menampilkan 3 penerima dan total Rp3.000.000.
2. Jika pengguna mencari nama yang tidak ada, maka aplikasi menampilkan "tidak ada data".

# Fitur 06 - Hak akses menurut peran

| | |
|---|---|
| Pengguna | Seluruh pengguna |
| Usulan prioritas | Tinggi |
| Yang dilakukan | Membatasi data dan dokumen yang dapat dibuka tiap pengguna sesuai perannya. Pembatasan diperiksa oleh aplikasi, bukan sekadar menyembunyikan menu |

**Contoh pengujian**

1. Jika pengguna tanpa peran Admin membuka halaman kelola akun, maka akses ditolak.
2. Jika petugas mencoba membuka halaman yang bukan haknya dengan mengetik alamatnya langsung, maka akses tetap ditolak.

# Fitur 07 - Login dan pengelolaan akun

| | |
|---|---|
| Pengguna | Seluruh pengguna, Admin |
| Usulan prioritas | Tinggi |
| Yang dilakukan | Masuk dengan akun pribadi. Admin membuat dan menonaktifkan akun serta menetapkan peran. Mengikuti login bersama aplikasi BMTZ |

**Contoh pengujian**

1. Jika akun aktif dan kata sandi benar, maka pengguna masuk dan melihat layar sesuai perannya.
2. Jika akun sudah dinonaktifkan Admin, maka pengguna ditolak saat masuk.

# Fitur 08 - Pencatatan nominal dan tujuan bantuan

| | |
|---|---|
| Pengguna | Petugas pendataan |
| Usulan prioritas | Menengah |
| Yang dilakukan | Mencatat besar bantuan (terutama uang) dan tujuannya setelah pemohon dinyatakan layak |

**Contoh pengujian**

1. Jika pemohon berstatus "Layak" dan petugas menyimpan nominal Rp1.000.000 dengan tujuan "biaya sekolah", maka catatan bantuan tersimpan dan status menjadi "Disalurkan".
2. Jika pemohon berstatus "Tidak layak" atau belum diputuskan, maka aplikasi menolak pencatatan nominal.

# Fitur 09 - Dokumentasi kuitansi

| | |
|---|---|
| Pengguna | Petugas pendataan |
| Usulan prioritas | Menengah |
| Yang dilakukan | Mengunggah foto atau salinan kuitansi bertanda tangan sebagai dokumentasi digital. Kuitansi fisik tetap menjadi bukti utama |

**Contoh pengujian**

1. Jika catatan bantuan sudah ada dan petugas mengunggah foto kuitansi berformat gambar atau PDF, maka berkas tertaut pada catatan bantuan tersebut.
2. Jika catatan bantuan belum ada, maka aplikasi menolak dan meminta bantuan dicatat terlebih dahulu.

# Fitur 10 - Catatan akses data

| | |
|---|---|
| Pengguna | Admin |
| Usulan prioritas | Menengah |
| Yang dilakukan | Mencatat siapa membuka data pemohon siapa dan kapan, untuk keperluan audit |

**Contoh pengujian**

1. Jika seorang petugas membuka detail satu pemohon, lalu Admin membuka catatan akses, maka tercatat nama petugas, pemohon yang dibuka, dan waktunya.

# Fitur 11 - Berbagi data dengan modul lain

| | |
|---|---|
| Pengguna | Modul lain di aplikasi BMTZ (mis. penyaluran bantuan dan pelaporan) |
| Usulan prioritas | Menengah |
| Yang dilakukan | Menyediakan daftar penerima layak beserta kategori dan golongannya, serta rekap jumlah dan nominal tanpa identitas |

**Contoh pengujian**

1. Jika terdapat 2 pemohon berstatus "Layak" dan 1 "Tidak layak", lalu modul penyaluran meminta daftar penerima layak, maka yang diberikan tepat 2 penerima beserta kategori dan golongannya.
2. Jika modul pelaporan meminta rekap, maka yang diberikan hanya jumlah dan nominal per kategori, tanpa nama, NIK, atau alamat.

# Fitur 12 - Penanda kemungkinan penerimaan ganda (usulan tim)

| | |
|---|---|
| Pengguna | Pihak berwenang BMTZ |
| Usulan prioritas | Rendah |
| Yang dilakukan | Memberi tanda bila nama dan alamat pemohon mirip dengan penerima yang sudah tercatat. Fitur ini belum disebut dalam pembahasan sebelumnya dan menambah satu langkah pemeriksaan, sehingga berlaku bila BMTZ menyetujui |

**Contoh pengujian**

1. Jika penerima tercatat "Siti Aminah, Jl. Mawar No. 5" lalu pemohon baru "Siti Aminah, Jl Mawar 5" masuk antrean, maka aplikasi menandai "kemungkinan penerimaan ganda" dan menampilkan data yang mirip.
2. Jika pemohon tidak mirip penerima mana pun, maka tidak ada penanda.

# Hal yang Mohon Dikonfirmasi

- Kolom wajib pada formulir pemohon dan daftar dokumen untuk tiap jenis bantuan.
- Nama kategori bantuan dan daftar golongan asnaf yang dipakai.
- Pihak yang berwenang memutuskan kelayakan dan menyetujui penyaluran.
- Bentuk laporan dan kebutuhan ekspor.
- Apakah Fitur 10 dan Fitur 12 diperlukan.
