---
title: "Use Case Lengkap dengan Mockup UI dan Diagram Alur"
subtitle: "Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"
---

| Item | Isi |
|---|---|
| Versi | 0.1 (usulan untuk dikonfirmasi) |
| Tanggal | 6 November 2026 |
| Disusun oleh | Tim pengembang aplikasi BMTZ |
| Status | Usulan. Data pada gambar fiktif. Belum disetujui BMTZ |

# Pengantar

Dokumen ini menguraikan 13 use case aplikasi. Setiap use case memuat aktor, kebutuhan yang dilayani, pra-kondisi, alur utama, alur alternatif, alur kegagalan, dan pasca-kondisi. Alur digambar sebagai diagram alur, dan tiap langkah yang memiliki layar dilengkapi mockup beserta keterangannya.

**Cara membaca diagram alur.** Kotak putih adalah alur utama. Kotak kuning adalah alur alternatif (keadaan lain yang tetap berhasil). Kotak merah adalah alur kegagalan (keadaan yang ditolak aplikasi). Garis putus-putus berarti "jika".

## Daftar use case

| Kode | Use case | Aktor | Kebutuhan |
|---|---|---|---|
| UC-01 | Mendata pemohon | Petugas pendataan | FR-PVPM-01 (Fitur 01) |
| UC-02 | Mengunggah dokumen pendukung | Petugas pendataan | FR-PVPM-02 (Fitur 02) |
| UC-03 | Mengisi hasil asesmen | Petugas pendataan | FR-PVPM-03 (Fitur 03) |
| UC-04 | Menetapkan kelayakan, kategori, dan golongan | Pihak berwenang BMTZ | FR-PVPM-04 (Fitur 04) |
| UC-05 | Memeriksa kemungkinan penerimaan ganda (usulan tim) | Sistem; pihak berwenang BMTZ | FR-PVPM-05 (Fitur 12) |
| UC-06 | Mencatat nominal dan tujuan bantuan | Petugas pendataan | FR-PVPM-06 (Fitur 08) |
| UC-07 | Mengunggah bukti penerimaan (kuitansi) | Petugas pendataan | FR-PVPM-07 (Fitur 09) |
| UC-08 | Mencari, memfilter, dan merekap penerima | Petugas pendataan; pihak berwenang BMTZ | FR-PVPM-08 (Fitur 05) |
| UC-09 | Masuk ke aplikasi (login) | Semua pengguna | FR-PVPM-10 (Fitur 07) |
| UC-10 | Mengelola akun dan peran | Admin | FR-PVPM-09, FR-PVPM-10 (Fitur 06, 07) |
| UC-11 | Melihat catatan akses data | Admin | FR-PVPM-11 (Fitur 10) |
| UC-12 | Mengambil daftar penerima layak (oleh modul lain) | Modul penyaluran bantuan | FR-PVPM-12 (Fitur 11) |
| UC-13 | Mengambil rekap penerima (oleh modul lain) | Modul pelaporan | FR-PVPM-12 (Fitur 11) |


UC-12 dan UC-13 tidak punya layar karena berupa pertukaran data antarbagian aplikasi; sebagai gantinya diberikan contoh keluaran. UC-05 adalah usulan tim yang berlaku bila BMTZ menyetujui.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-01. Mendata pemohon

| Item | Isi |
|---|---|
| Aktor | Petugas pendataan |
| Kebutuhan | FR-PVPM-01 (Fitur 01) |
| Pra-kondisi | Petugas sudah masuk ke aplikasi. |
| Pasca-kondisi | Pemohon tersimpan dengan status Diajukan dan muncul di daftar pemohon. |

## Diagram alur

![Alur UC-01](../../diagram/img/uc/uc-01.png){ width=80% }

## Alur utama

**Langkah 1. Buka daftar.** Petugas membuka menu Penerima dan melihat daftar pemohon.

![Buka daftar](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

**Langkah 2. Pemohon baru.** Petugas menekan tombol "Pemohon baru"; formulir kosong terbuka.

![Pemohon baru](../../diagram/img/ui/15-form-kosong.png){ width=80% }

**Langkah 3. Isi data.** Petugas memilih jenis pemohon, mengisi nama, NIK, alamat, tujuan, dan kategori bantuan.

![Isi data](../../diagram/img/ui/16-form-terisi.png){ width=80% }

**Langkah 4. Simpan.** Petugas menekan Simpan. Aplikasi memeriksa isian, menyimpan data, dan menampilkan status Diajukan.

![Simpan](../../diagram/img/ui/18-tersimpan.png){ width=80% }

## Alur alternatif

### A1. Pemohon berupa lembaga

Berawal dari langkah 3 alur utama.

**A1 Langkah 1. Pilih Lembaga.** Petugas memilih jenis Lembaga. Kolom penanggung jawab muncul dan NIK tidak diwajibkan.

![Pilih Lembaga](../../diagram/img/ui/17-form-lembaga.png){ width=80% }

Hasil: Data lembaga tersimpan tanpa NIK; kembali ke langkah 4 alur utama.

### A2. Pemohon perorangan tidak punya NIK

Berawal dari langkah 3 alur utama.

**A2 Langkah 1. Kosongkan NIK.** Petugas mengosongkan NIK dan mengisi alasannya; kolom lain tetap diisi.

![Kosongkan NIK](../../diagram/img/ui/16-form-terisi.png){ width=80% }

Hasil: Data tersimpan; kembali ke langkah 4 alur utama.

## Alur kegagalan

### G1. Kolom wajib kosong atau NIK bukan 16 angka

Berawal dari langkah 4 alur utama.

**G1 Langkah 1. Pesan galat.** Aplikasi menolak penyimpanan dan menampilkan pesan di bawah kolom yang salah. Data tidak tersimpan.

![Pesan galat](../../diagram/img/ui/03-formulir-pemohon.png){ width=80% }

Hasil: Petugas memperbaiki isian; kembali ke langkah 3 alur utama.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-02. Mengunggah dokumen pendukung

| Item | Isi |
|---|---|
| Aktor | Petugas pendataan |
| Kebutuhan | FR-PVPM-02 (Fitur 02) |
| Pra-kondisi | Pemohon sudah tercatat (UC-01). |
| Pasca-kondisi | Berkas tersimpan dan tertaut pada pemohon; kelengkapan dokumen diperbarui. |

## Diagram alur

![Alur UC-02](../../diagram/img/uc/uc-02.png){ width=80% }

## Alur utama

**Langkah 1. Buka pemohon.** Petugas membuka detail pemohon dan melihat daftar dokumen beserta kelengkapannya.

![Buka pemohon](../../diagram/img/ui/07-detail-pemohon.png){ width=80% }

**Langkah 2. Pilih jenis dan berkas.** Petugas memilih jenis dokumen (KTP, SKTM, proposal, atau lain) dan memilih berkas.

![Pilih jenis dan berkas](../../diagram/img/ui/07-detail-pemohon.png){ width=80% }

**Langkah 3. Unggah.** Petugas menekan Unggah. Aplikasi memeriksa jenis dan ukuran berkas, lalu menyimpannya.

![Unggah](../../diagram/img/ui/20-unggah-berhasil.png){ width=80% }

## Alur alternatif

### A1. Jenis dokumen "lain"

Berawal dari langkah 2 alur utama.

**A1 Langkah 1. Isi keterangan.** Petugas wajib mengisi keterangan jenis dokumen.

![Isi keterangan](../../diagram/img/ui/07-detail-pemohon.png){ width=80% }

Hasil: Berkas tersimpan beserta keterangan; kembali ke langkah 3 alur utama.

### A2. Berkas keliru dan perlu diganti

Berawal dari langkah 3 alur utama.

**A2 Langkah 1. Unggah pengganti.** Petugas mengunggah berkas pengganti; berkas lama tetap tercatat pada riwayat (usulan).

![Unggah pengganti](../../diagram/img/ui/20-unggah-berhasil.png){ width=80% }

Hasil: Berkas pengganti tertaut.

## Alur kegagalan

### G1. Jenis atau ukuran berkas tidak diizinkan

Berawal dari langkah 3 alur utama.

**G1 Langkah 1. Berkas ditolak.** Aplikasi menolak dan menyebutkan jenis dan batas ukuran yang diizinkan.

![Berkas ditolak](../../diagram/img/ui/19-unggah-ditolak.png){ width=80% }

Hasil: Petugas memilih berkas lain; kembali ke langkah 2 alur utama.

### G2. Unggah gagal karena koneksi terputus

Berawal dari langkah 3 alur utama.

**G2 Langkah 1. Pesan coba lagi.** Aplikasi menampilkan pesan agar mencoba lagi. Data pemohon tidak hilang.

Hasil: Petugas mencoba lagi; kembali ke langkah 2 alur utama.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-03. Mengisi hasil asesmen

| Item | Isi |
|---|---|
| Aktor | Petugas pendataan |
| Kebutuhan | FR-PVPM-03 (Fitur 03) |
| Pra-kondisi | Pemohon berstatus Diajukan. |
| Pasca-kondisi | Hasil asesmen tersimpan pada pemohon dan status menjadi Diasesmen. |

## Diagram alur

![Alur UC-03](../../diagram/img/uc/uc-03.png){ width=80% }

## Alur utama

**Langkah 1. Buka pemohon.** Petugas membuka detail pemohon dan menekan "Isi hasil asesmen".

![Buka pemohon](../../diagram/img/ui/07-detail-pemohon.png){ width=80% }

**Langkah 2. Isi asesmen.** Petugas mengisi tanggal, kondisi sosial-ekonomi, kebutuhan bantuan, dan catatan.

![Isi asesmen](../../diagram/img/ui/21-asesmen-terisi.png){ width=80% }

**Langkah 3. Simpan.** Petugas menekan Simpan. Aplikasi menyimpan hasil dan mengubah status menjadi Diasesmen.

![Simpan](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

## Alur alternatif

### A1. Dokumen pendukung belum lengkap

Berawal dari langkah 1 alur utama.

**A1 Langkah 1. Penanda belum lengkap.** Pemohon ditandai "Dokumen belum lengkap"; asesmen dapat dilanjutkan setelah dokumen dilengkapi (usulan).

![Penanda belum lengkap](../../diagram/img/ui/07-detail-pemohon.png){ width=80% }

Hasil: Asesmen dilanjutkan setelah dokumen lengkap; kembali ke langkah 2 alur utama.

### A2. Asesmen perlu dikoreksi

Berawal dari langkah 3 alur utama.

**A2 Langkah 1. Ubah isian.** Petugas mengubah isian; perubahan dan waktunya tercatat.

![Ubah isian](../../diagram/img/ui/21-asesmen-terisi.png){ width=80% }

Hasil: Perubahan tersimpan.

## Alur kegagalan

### G1. Catatan kosong atau tanggal setelah hari ini

Berawal dari langkah 3 alur utama.

**G1 Langkah 1. Pesan galat.** Aplikasi menolak dan menampilkan pesan pada kolom yang salah.

![Pesan galat](../../diagram/img/ui/08-hasil-asesmen.png){ width=80% }

Hasil: Petugas memperbaiki isian; kembali ke langkah 2 alur utama.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-04. Menetapkan kelayakan, kategori, dan golongan

| Item | Isi |
|---|---|
| Aktor | Pihak berwenang BMTZ |
| Kebutuhan | FR-PVPM-04 (Fitur 04) |
| Pra-kondisi | Pengguna berperan pihak berwenang dan ada pemohon berstatus Diasesmen. |
| Pasca-kondisi | Pemohon berstatus Layak atau Tidak layak; putusan, alasan, kategori, golongan, penetap, dan waktu tersimpan. |

## Diagram alur

![Alur UC-04](../../diagram/img/uc/uc-04.png){ width=80% }

## Alur utama

**Langkah 1. Buka antrean.** Pihak berwenang membuka antrean pemohon berstatus Diasesmen.

![Buka antrean](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

**Langkah 2. Tinjau.** Pihak berwenang membuka satu pemohon dan melihat data, dokumen, dan hasil asesmen.

![Tinjau](../../diagram/img/ui/04-keputusan.png){ width=80% }

**Langkah 3. Isi keputusan.** Pihak berwenang memilih Layak, mengisi alasan, kategori bantuan, dan golongan asnaf bila dana zakat.

![Isi keputusan](../../diagram/img/ui/04-keputusan.png){ width=80% }

**Langkah 4. Simpan.** Pihak berwenang menekan Simpan. Aplikasi mencatat keputusan, penetap, dan waktu.

![Simpan](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

## Alur alternatif

### A1. Pemohon dinyatakan Tidak layak

Berawal dari langkah 3 alur utama.

**A1 Langkah 1. Pilih Tidak layak.** Pihak berwenang memilih Tidak layak dan mengisi alasan; kategori dan golongan tidak diisi.

![Pilih Tidak layak](../../diagram/img/ui/24-keputusan-tidak-layak.png){ width=80% }

Hasil: Status menjadi Tidak layak; kembali ke langkah 4 alur utama.

### A2. Dana bukan zakat

Berawal dari langkah 3 alur utama.

**A2 Langkah 1. Tanpa golongan.** Golongan asnaf tidak diwajibkan (menunggu konfirmasi).

![Tanpa golongan](../../diagram/img/ui/04-keputusan.png){ width=80% }

Hasil: Keputusan tersimpan; kembali ke langkah 4 alur utama.

### A3. Keputusan perlu ditinjau ulang

Berawal dari langkah 4 alur utama.

**A3 Langkah 1. Keputusan baru.** Keputusan baru ditambahkan; keputusan lama tetap tersimpan sebagai riwayat.

![Keputusan baru](../../diagram/img/ui/04-keputusan.png){ width=80% }

Hasil: Keputusan baru berlaku.

## Alur kegagalan

### G1. Alasan atau kategori kosong

Berawal dari langkah 4 alur utama.

**G1 Langkah 1. Pesan galat.** Aplikasi menolak dan meminta alasan atau kategori diisi.

![Pesan galat](../../diagram/img/ui/23-keputusan-gagal.png){ width=80% }

Hasil: Pihak berwenang melengkapi isian; kembali ke langkah 3 alur utama.

### G2. Pengguna tanpa peran berwenang mencoba menetapkan

Berawal dari langkah 2 alur utama.

**G2 Langkah 1. Akses ditolak.** Aplikasi menolak akses dan tidak membuka data.

![Akses ditolak](../../diagram/img/ui/33-akses-ditolak.png){ width=80% }

Hasil: Tidak ada perubahan.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-05. Memeriksa kemungkinan penerimaan ganda (usulan tim)

| Item | Isi |
|---|---|
| Aktor | Sistem; pihak berwenang BMTZ |
| Kebutuhan | FR-PVPM-05 (Fitur 12) |
| Pra-kondisi | Pemohon berstatus Diasesmen. Berlaku bila BMTZ menyetujui pemeriksaan ini. |
| Pasca-kondisi | Pemohon memiliki penanda atau tidak; pihak berwenang tetap memutuskan sendiri. |

## Diagram alur

![Alur UC-05](../../diagram/img/uc/uc-05.png){ width=80% }

## Alur utama

**Langkah 1. Masuk antrean.** Pemohon masuk antrean keputusan.

**Langkah 2. Bandingkan.** Aplikasi membandingkan nama dan alamat dengan penerima tercatat memakai kemiripan, bukan kecocokan persis.

**Langkah 3. Beri penanda.** Bila ada yang mirip, aplikasi memberi penanda dan daftar penerima yang mirip pada halaman tinjau.

![Beri penanda](../../diagram/img/ui/25-penanda-ganda.png){ width=80% }

**Langkah 4. Tinjau.** Pihak berwenang meninjau daftar tersebut sebelum memutuskan.

![Tinjau](../../diagram/img/ui/25-penanda-ganda.png){ width=80% }

## Alur alternatif

### A1. Tidak ada yang mirip

Berawal dari langkah 2 alur utama.

**A1 Langkah 1. Tanpa penanda.** Pemohon masuk antrean tanpa penanda.

![Tanpa penanda](../../diagram/img/ui/04-keputusan.png){ width=80% }

Hasil: Pihak berwenang memutuskan seperti biasa.

### A2. Pihak berwenang menilai bukan orang yang sama

Berawal dari langkah 4 alur utama.

**A2 Langkah 1. Bukan duplikasi.** Pihak berwenang menandai "bukan duplikasi" disertai alasan.

![Bukan duplikasi](../../diagram/img/ui/25-penanda-ganda.png){ width=80% }

Hasil: Penanda dilepas dan alasan tercatat.

## Alur kegagalan

### G1. Pemeriksaan gagal karena gangguan

Berawal dari langkah 2 alur utama.

**G1 Langkah 1. Pemeriksaan belum selesai.** Pemohon tetap masuk antrean dengan penanda "pemeriksaan belum selesai" dan kejadian dicatat.

![Pemeriksaan belum selesai](../../diagram/img/ui/37-penanda-belum-selesai.png){ width=80% }

Hasil: Pihak berwenang meninjau manual; kembali ke langkah 4 alur utama.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-06. Mencatat nominal dan tujuan bantuan

| Item | Isi |
|---|---|
| Aktor | Petugas pendataan |
| Kebutuhan | FR-PVPM-06 (Fitur 08) |
| Pra-kondisi | Pemohon berstatus Layak. |
| Pasca-kondisi | Catatan bantuan tersimpan dan status pemohon menjadi Disalurkan. |

## Diagram alur

![Alur UC-06](../../diagram/img/uc/uc-06.png){ width=80% }

## Alur utama

**Langkah 1. Buka pemohon.** Petugas membuka pemohon berstatus Layak dan menekan "Catat bantuan".

![Buka pemohon](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

**Langkah 2. Isi bantuan.** Petugas mengisi nominal, tujuan, dan tanggal.

![Isi bantuan](../../diagram/img/ui/26-bantuan-terisi.png){ width=80% }

**Langkah 3. Simpan.** Petugas menekan Simpan. Aplikasi menyimpan catatan dan mengubah status menjadi Disalurkan.

![Simpan](../../diagram/img/ui/26-bantuan-terisi.png){ width=80% }

## Alur alternatif

### A1. Bantuan diberikan bertahap

Berawal dari langkah 2 alur utama.

**A1 Langkah 1. Tambah catatan.** Beberapa catatan bantuan dapat ditambahkan pada satu pemohon (menunggu konfirmasi).

![Tambah catatan](../../diagram/img/ui/26-bantuan-terisi.png){ width=80% }

Hasil: Catatan tambahan tersimpan.

### A2. Nominal salah catat

Berawal dari langkah 3 alur utama.

**A2 Langkah 1. Koreksi.** Koreksi dicatat sebagai riwayat; catatan lama tidak dihapus.

![Koreksi](../../diagram/img/ui/26-bantuan-terisi.png){ width=80% }

Hasil: Koreksi tersimpan.

## Alur kegagalan

### G1. Nominal nol, negatif, atau bukan angka

Berawal dari langkah 3 alur utama.

**G1 Langkah 1. Pesan galat.** Aplikasi menolak dan menyebutkan format nominal.

![Pesan galat](../../diagram/img/ui/09-catat-bantuan.png){ width=80% }

Hasil: Petugas memperbaiki nominal; kembali ke langkah 2 alur utama.

### G2. Pemohon bukan berstatus Layak

Berawal dari langkah 1 alur utama.

**G2 Langkah 1. Ditolak.** Aplikasi menolak pencatatan bantuan.

![Ditolak](../../diagram/img/ui/27-bantuan-ditolak.png){ width=80% }

Hasil: Tidak ada perubahan.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-07. Mengunggah bukti penerimaan (kuitansi)

| Item | Isi |
|---|---|
| Aktor | Petugas pendataan |
| Kebutuhan | FR-PVPM-07 (Fitur 09) |
| Pra-kondisi | Catatan bantuan sudah ada (UC-06). |
| Pasca-kondisi | Berkas kuitansi tertaut pada catatan bantuan. |

## Diagram alur

![Alur UC-07](../../diagram/img/uc/uc-07.png){ width=80% }

## Alur utama

**Langkah 1. Buka catatan.** Petugas membuka catatan bantuan dan menekan "Unggah kuitansi".

![Buka catatan](../../diagram/img/ui/26-bantuan-terisi.png){ width=80% }

**Langkah 2. Pilih berkas.** Petugas memotret atau memilih berkas kuitansi bertanda tangan.

![Pilih berkas](../../diagram/img/ui/28-kuitansi-unggah.png){ width=80% }

**Langkah 3. Unggah.** Aplikasi memeriksa format dan ukuran, lalu menyimpan dan menautkan berkas.

![Unggah](../../diagram/img/ui/28-kuitansi-unggah.png){ width=80% }

## Alur alternatif

### A1. Kuitansi baru difoto belakangan

Berawal dari langkah 1 alur utama.

**A1 Langkah 1. Menyusul.** Catatan bantuan tetap sah tanpa berkas; berkas dapat ditambahkan kemudian.

![Menyusul](../../diagram/img/ui/26-bantuan-terisi.png){ width=80% }

Hasil: Berkas diunggah di lain waktu.

### A2. Foto kurang jelas

Berawal dari langkah 3 alur utama.

**A2 Langkah 1. Ganti berkas.** Petugas mengunggah berkas pengganti; berkas lama tercatat di riwayat.

![Ganti berkas](../../diagram/img/ui/28-kuitansi-unggah.png){ width=80% }

Hasil: Berkas baru tertaut.

## Alur kegagalan

### G1. Format bukan gambar atau PDF

Berawal dari langkah 3 alur utama.

**G1 Langkah 1. Berkas ditolak.** Aplikasi menolak dan menyebutkan format yang diizinkan.

![Berkas ditolak](../../diagram/img/ui/29-kuitansi-ditolak.png){ width=80% }

Hasil: Petugas memilih berkas lain; kembali ke langkah 2 alur utama.

### G2. Catatan bantuan belum ada

Berawal dari langkah 1 alur utama.

**G2 Langkah 1. Catat dulu.** Aplikasi meminta bantuan dicatat terlebih dahulu.

![Catat dulu](../../diagram/img/ui/27-bantuan-ditolak.png){ width=80% }

Hasil: Petugas mencatat bantuan (UC-06).


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-08. Mencari, memfilter, dan merekap penerima

| Item | Isi |
|---|---|
| Aktor | Petugas pendataan; pihak berwenang BMTZ |
| Kebutuhan | FR-PVPM-08 (Fitur 05) |
| Pra-kondisi | Pengguna sudah masuk. |
| Pasca-kondisi | Daftar dan rekap tampil sesuai filter dan hak akses pengguna. |

## Diagram alur

![Alur UC-08](../../diagram/img/uc/uc-08.png){ width=80% }

## Alur utama

**Langkah 1. Buka daftar.** Pengguna membuka menu Penerima.

![Buka daftar](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

**Langkah 2. Cari dan filter.** Pengguna mengetik kata kunci dan memilih filter kategori, periode, atau status.

![Cari dan filter](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

**Langkah 3. Lihat hasil.** Aplikasi menampilkan daftar yang sesuai.

![Lihat hasil](../../diagram/img/ui/02-daftar-pemohon.png){ width=80% }

**Langkah 4. Buka rekap.** Pengguna membuka Rekap; aplikasi menampilkan jumlah penerima dan total nominal per kategori.

![Buka rekap](../../diagram/img/ui/10-rekap.png){ width=80% }

## Alur alternatif

### A1. Pengguna meminta unduhan laporan

Berawal dari langkah 4 alur utama.

**A1 Langkah 1. Unduh.** Berlaku bila BMTZ menyetujui; format menunggu konfirmasi (prioritas Rendah).

![Unduh](../../diagram/img/ui/10-rekap.png){ width=80% }

Hasil: Laporan terunduh.

## Alur kegagalan

### G1. Tidak ada data yang sesuai

Berawal dari langkah 2 alur utama.

**G1 Langkah 1. Tidak ada data.** Aplikasi menampilkan "tidak ada data".

![Tidak ada data](../../diagram/img/ui/14-daftar-kosong.png){ width=80% }

Hasil: Pengguna mengubah filter; kembali ke langkah 2 alur utama.

### G2. Tanggal akhir lebih awal dari tanggal awal

Berawal dari langkah 4 alur utama.

**G2 Langkah 1. Periode salah.** Aplikasi menolak dan menjelaskan periode tidak valid.

![Periode salah](../../diagram/img/ui/31-periode-salah.png){ width=80% }

Hasil: Pengguna memperbaiki periode; kembali ke langkah 4 alur utama.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-09. Masuk ke aplikasi (login)

| Item | Isi |
|---|---|
| Aktor | Semua pengguna |
| Kebutuhan | FR-PVPM-10 (Fitur 07) |
| Pra-kondisi | Akun sudah dibuat Admin dan berstatus aktif. |
| Pasca-kondisi | Sesi aktif sampai berakhir atau pengguna keluar. |

## Diagram alur

![Alur UC-09](../../diagram/img/uc/uc-09.png){ width=80% }

## Alur utama

**Langkah 1. Buka layar masuk.** Pengguna membuka layar masuk.

![Buka layar masuk](../../diagram/img/ui/13-login-kosong.png){ width=80% }

**Langkah 2. Isi akun.** Pengguna mengisi nama pengguna dan kata sandi.

![Isi akun](../../diagram/img/ui/13-login-kosong.png){ width=80% }

**Langkah 3. Masuk.** Aplikasi memeriksa akun, membuka sesi, dan menampilkan beranda sesuai peran.

![Masuk](../../diagram/img/ui/06-beranda.png){ width=80% }

## Alur alternatif

### A1. Pengguna lupa kata sandi

Berawal dari langkah 2 alur utama.

**A1 Langkah 1. Hubungi Admin.** Admin mengatur ulang kata sandi dari menu Kelola akun.

![Hubungi Admin](../../diagram/img/ui/11-kelola-akun.png){ width=80% }

Hasil: Pengguna masuk dengan kata sandi baru; kembali ke langkah 2 alur utama.

### A2. Sesi berakhir

Berawal dari langkah 3 alur utama.

**A2 Langkah 1. Kembali ke layar masuk.** Pengguna diarahkan kembali ke layar masuk.

![Kembali ke layar masuk](../../diagram/img/ui/13-login-kosong.png){ width=80% }

Hasil: Pengguna masuk lagi; kembali ke langkah 2 alur utama.

## Alur kegagalan

### G1. Kata sandi salah

Berawal dari langkah 3 alur utama.

**G1 Langkah 1. Pesan umum.** Aplikasi menolak dengan pesan umum tanpa menyebut bagian yang salah.

![Pesan umum](../../diagram/img/ui/01-login.png){ width=80% }

Hasil: Pengguna mencoba lagi; kembali ke langkah 2 alur utama.

### G2. Akun nonaktif atau terkunci

Berawal dari langkah 3 alur utama.

**G2 Langkah 1. Akun tidak dapat dipakai.** Aplikasi menolak masuk. Penguncian sementara setelah percobaan berulang masih usulan.

![Akun tidak dapat dipakai](../../diagram/img/ui/39-akun-nonaktif.png){ width=80% }

Hasil: Pengguna menghubungi Admin.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-10. Mengelola akun dan peran

| Item | Isi |
|---|---|
| Aktor | Admin |
| Kebutuhan | FR-PVPM-09, FR-PVPM-10 (Fitur 06, 07) |
| Pra-kondisi | Pengguna berperan Admin. |
| Pasca-kondisi | Akun dibuat, diubah, atau dinonaktifkan sesuai tindakan Admin. |

## Diagram alur

![Alur UC-10](../../diagram/img/uc/uc-10.png){ width=80% }

## Alur utama

**Langkah 1. Buka Kelola akun.** Admin membuka menu Kelola akun dan melihat daftar akun.

![Buka Kelola akun](../../diagram/img/ui/11-kelola-akun.png){ width=80% }

**Langkah 2. Isi akun baru.** Admin mengisi nama pengguna, kata sandi, dan peran.

![Isi akun baru](../../diagram/img/ui/11-kelola-akun.png){ width=80% }

**Langkah 3. Buat akun.** Admin menekan Buat akun. Akun dapat dipakai masuk pada percobaan berikutnya.

![Buat akun](../../diagram/img/ui/11-kelola-akun.png){ width=80% }

## Alur alternatif

### A1. Mengubah peran atau menonaktifkan akun

Berawal dari langkah 1 alur utama.

**A1 Langkah 1. Ubah atau nonaktifkan.** Admin memilih Ubah atau menonaktifkan akun; berlaku pada permintaan berikutnya.

![Ubah atau nonaktifkan](../../diagram/img/ui/11-kelola-akun.png){ width=80% }

Hasil: Perubahan tersimpan.

### A2. Mengatur ulang kata sandi

Berawal dari langkah 1 alur utama.

**A2 Langkah 1. Atur ulang sandi.** Admin menetapkan kata sandi sementara.

![Atur ulang sandi](../../diagram/img/ui/11-kelola-akun.png){ width=80% }

Hasil: Pengguna masuk dengan kata sandi baru.

## Alur kegagalan

### G1. Nama pengguna dipakai atau isian tidak valid

Berawal dari langkah 3 alur utama.

**G1 Langkah 1. Pesan galat.** Aplikasi menolak dan menampilkan pesan pada kolom yang salah.

![Pesan galat](../../diagram/img/ui/32-akun-gagal.png){ width=80% }

Hasil: Admin memperbaiki isian; kembali ke langkah 2 alur utama.

### G2. Pengguna non-Admin membuka menu

Berawal dari langkah 1 alur utama.

**G2 Langkah 1. Akses ditolak.** Aplikasi menolak akses.

![Akses ditolak](../../diagram/img/ui/33-akses-ditolak.png){ width=80% }

Hasil: Tidak ada perubahan.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-11. Melihat catatan akses data

| Item | Isi |
|---|---|
| Aktor | Admin |
| Kebutuhan | FR-PVPM-11 (Fitur 10) |
| Pra-kondisi | Pengguna berperan Admin. Catatan dibuat otomatis saat data atau dokumen pemohon dibuka. |
| Pasca-kondisi | Admin melihat daftar catatan; catatan tidak berubah. |

## Diagram alur

![Alur UC-11](../../diagram/img/uc/uc-11.png){ width=80% }

## Alur utama

**Langkah 1. Buka catatan akses.** Admin membuka menu Catatan akses.

![Buka catatan akses](../../diagram/img/ui/12-catatan-akses.png){ width=80% }

**Langkah 2. Saring.** Admin menyaring menurut pengguna, pemohon, atau tanggal.

![Saring](../../diagram/img/ui/12-catatan-akses.png){ width=80% }

**Langkah 3. Lihat daftar.** Aplikasi menampilkan waktu, pengguna, pemohon, dan jenis akses.

![Lihat daftar](../../diagram/img/ui/12-catatan-akses.png){ width=80% }

## Alur alternatif

### A1. Admin menelusuri satu pemohon

Berawal dari langkah 2 alur utama.

**A1 Langkah 1. Filter pemohon.** Admin mengisi kolom pemohon untuk melihat siapa saja yang membukanya.

![Filter pemohon](../../diagram/img/ui/12-catatan-akses.png){ width=80% }

Hasil: Daftar sesuai pemohon; kembali ke langkah 3 alur utama.

## Alur kegagalan

### G1. Tidak ada catatan pada filter

Berawal dari langkah 2 alur utama.

**G1 Langkah 1. Tidak ada data.** Aplikasi menampilkan "tidak ada data".

![Tidak ada data](../../diagram/img/ui/40-catatan-kosong.png){ width=80% }

Hasil: Admin mengubah filter; kembali ke langkah 2 alur utama.

### G2. Pengguna non-Admin membuka menu

Berawal dari langkah 1 alur utama.

**G2 Langkah 1. Akses ditolak.** Aplikasi menolak akses.

![Akses ditolak](../../diagram/img/ui/33-akses-ditolak.png){ width=80% }

Hasil: Tidak ada perubahan.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-12. Mengambil daftar penerima layak (oleh modul lain)

| Item | Isi |
|---|---|
| Aktor | Modul penyaluran bantuan |
| Kebutuhan | FR-PVPM-12 (Fitur 11) |
| Pra-kondisi | Modul peminta memiliki izin yang sah. Tidak ada layar: pertukaran data antarbagian aplikasi. |
| Pasca-kondisi | Modul peminta menerima daftar penerima berstatus Layak sesuai izinnya. |

## Diagram alur

![Alur UC-12](../../diagram/img/uc/uc-12.png){ width=80% }

## Alur utama

**Langkah 1. Minta data.** Modul penyaluran meminta daftar penerima layak.

**Langkah 2. Periksa izin.** Aplikasi memeriksa izin modul peminta.

**Langkah 3. Siapkan data.** Aplikasi menyiapkan pengenal, nama, alamat, kategori, golongan, dan tanggal penetapan.

**Langkah 4. Kirim.** Aplikasi mengirim data kepada modul peminta.

## Alur alternatif

### A1. Tidak ada data yang sesuai

Berawal dari langkah 3 alur utama.

**A1 Langkah 1. Daftar kosong.** Aplikasi mengirim daftar kosong tanpa kesalahan.

Hasil: Modul menerima daftar kosong.

## Alur kegagalan

### G1. Izin tidak sah

Berawal dari langkah 2 alur utama.

**G1 Langkah 1. Tolak.** Aplikasi menolak permintaan.

Hasil: Tidak ada data dikirim.

### G2. Filter atau periode tidak valid

Berawal dari langkah 2 alur utama.

**G2 Langkah 1. Pesan kesalahan.** Aplikasi menolak dan menjelaskan kesalahan.

Hasil: Modul memperbaiki permintaan; kembali ke langkah 1 alur utama.

## Contoh keluaran (data fiktif)

| Pengenal | Nama | Kategori | Golongan | Tanggal penetapan |
|---|---|---|---|---|
| P-0001 | Budi Contoh | Kesehatan | Fakir | 12/10/2026 |
| P-0002 | Agus Contoh | Pendidikan | Miskin | 18/10/2026 |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# UC-13. Mengambil rekap penerima (oleh modul lain)

| Item | Isi |
|---|---|
| Aktor | Modul pelaporan |
| Kebutuhan | FR-PVPM-12 (Fitur 11) |
| Pra-kondisi | Modul peminta memiliki izin yang sah. Tidak ada layar. |
| Pasca-kondisi | Modul peminta menerima rekap tanpa nama, NIK, atau alamat. |

## Diagram alur

![Alur UC-13](../../diagram/img/uc/uc-13.png){ width=80% }

## Alur utama

**Langkah 1. Minta rekap.** Modul pelaporan meminta rekap.

**Langkah 2. Periksa izin.** Aplikasi memeriksa izin modul peminta.

**Langkah 3. Siapkan rekap.** Aplikasi menghitung jumlah penerima dan total nominal per kategori dan periode.

**Langkah 4. Kirim.** Aplikasi mengirim rekap tanpa identitas.

## Alur alternatif

### A1. Periode tanpa bantuan

Berawal dari langkah 3 alur utama.

**A1 Langkah 1. Rekap nol.** Jumlah dan total nominal dikirim bernilai 0.

Hasil: Modul menerima rekap nol.

## Alur kegagalan

### G1. Izin tidak sah

Berawal dari langkah 2 alur utama.

**G1 Langkah 1. Tolak.** Aplikasi menolak permintaan.

Hasil: Tidak ada data dikirim.

### G2. Periode tidak valid

Berawal dari langkah 2 alur utama.

**G2 Langkah 1. Pesan kesalahan.** Aplikasi menolak dan menjelaskan kesalahan.

Hasil: Modul memperbaiki permintaan; kembali ke langkah 1 alur utama.

## Contoh keluaran (data fiktif)

| Kategori | Periode | Jumlah penerima | Total nominal |
|---|---|---|---|
| Pendidikan | Okt 2026 | 3 | Rp3.000.000 |
| Kesehatan | Okt 2026 | 2 | Rp2.500.000 |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Hal yang Perlu Dikonfirmasi

- Kesesuaian alur dengan cara kerja petugas dan pihak berwenang BMTZ.
- Apakah pemeriksaan penerimaan ganda (UC-05) diperlukan.
- Penanganan bantuan bertahap dan koreksi (UC-06).
- Batas ukuran dan jenis berkas (UC-02, UC-07).
- Penguncian akun setelah percobaan masuk berulang (UC-09).
- Siapa yang boleh membuka catatan akses (UC-11).
