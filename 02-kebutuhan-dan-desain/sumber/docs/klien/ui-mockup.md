---
title: "UI Mockup Aplikasi Pendataan dan Verifikasi Penerima Manfaat"
subtitle: "Baitulmal Tazkia · Wireframe usulan untuk ditinjau"
---

| Item | Isi |
|---|---|
| Versi | 0.1 (usulan untuk dikonfirmasi) |
| Tanggal | 6 November 2026 |
| Disusun oleh | Tim pengembang aplikasi BMTZ |
| Status | Wireframe usulan. Data pada gambar fiktif. Belum disetujui BMTZ |

# Pengantar

Dokumen ini menampilkan rancangan layar aplikasi sesuai dokumen Kebutuhan Fungsional Lengkap. Setiap layar dilengkapi tabel elemen, pesan kesalahan, dan fitur yang dilayaninya. Warna navy dan emas dipakai sebagai patokan tampilan.

- Gambar adalah **wireframe** untuk menyepakati isi dan alur, bukan desain visual akhir.
- Nama dan angka pada gambar adalah data fiktif.
- Aplikasi dipakai pada laptop dan ponsel (lebar minimal 360 px).
- Pilihan, batas ukuran, dan daftar yang bertanda "menunggu konfirmasi" akan disesuaikan dengan BMTZ.

## Daftar layar

| No | Layar | Fitur yang dilayani | Pengguna |
|---|---|---|---|
| 1 | Masuk | Fitur 07 Login dan pengelolaan akun (FR-PVPM-10) | Semua pengguna |
| 2 | Beranda | Fitur 06 dan 07 (FR-PVPM-09, FR-PVPM-10) | Semua pengguna |
| 3 | Daftar pemohon | Fitur 01 Pendataan pemohon dan Fitur 05 Pencarian (FR-PVPM-01, FR-PVPM-08) | Petugas pendataan, pihak berwenang |
| 4 | Formulir pemohon | Fitur 01 Pendataan pemohon (FR-PVPM-01) | Petugas pendataan |
| 5 | Detail pemohon dan dokumen | Fitur 02 Unggah dokumen dan Fitur 06 Hak akses (FR-PVPM-02, FR-PVPM-09) | Petugas pendataan, pihak berwenang |
| 6 | Hasil asesmen | Fitur 03 Pencatatan hasil asesmen (FR-PVPM-03) | Petugas pendataan |
| 7 | Tinjau dan putuskan | Fitur 04 Penetapan kelayakan (FR-PVPM-04) | Pihak berwenang |
| 8 | Catat bantuan dan kuitansi | Fitur 08 Nominal dan tujuan bantuan, Fitur 09 Kuitansi (FR-PVPM-06, FR-PVPM-07) | Petugas pendataan |
| 9 | Rekap penerima | Fitur 05 Pencarian, filter, dan rekap (FR-PVPM-08) | Pihak berwenang, petugas pendataan |
| 10 | Kelola akun | Fitur 07 Login dan Fitur 06 Hak akses (FR-PVPM-10, FR-PVPM-09) | Admin |
| 11 | Catatan akses | Fitur 10 Catatan akses data (FR-PVPM-11) | Admin |


Fitur 11 (Berbagi data dengan modul lain) tidak memiliki layar karena berupa penyedia data bagi bagian lain aplikasi.

## Peta navigasi

![Peta navigasi layar](../../diagram/img/ui-navigasi.png){ width=100% }

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 1. Masuk

| Item | Isi |
|---|---|
| Fitur | Fitur 07 Login dan pengelolaan akun (FR-PVPM-10) |
| Pengguna | Semua pengguna |

![Masuk](../../diagram/img/ui/01-login.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Nama pengguna | Kolom teks | Wajib |
| Kata sandi | Kolom tersembunyi | Wajib; tidak pernah ditampilkan |
| Masuk | Tombol | Memeriksa akun; bila gagal tampil pesan umum |

## Pesan kesalahan

- "Nama pengguna atau kata sandi salah."

## Catatan

Pesan tidak menyebut bagian mana yang salah. Akun nonaktif juga ditolak.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 2. Beranda

| Item | Isi |
|---|---|
| Fitur | Fitur 06 dan 07 (FR-PVPM-09, FR-PVPM-10) |
| Pengguna | Semua pengguna |

![Beranda](../../diagram/img/ui/06-beranda.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Kartu ringkasan | Angka | Menyesuaikan peran: petugas melihat pemohon baru, pihak berwenang melihat antrean keputusan |
| Daftar terbaru | Tabel | Memuat pemohon terbaru sesuai hak akses |
| Menu samping | Navigasi | Hanya menampilkan menu yang boleh dipakai peran |

## Catatan

Isi kartu ringkasan masih usulan.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 3. Daftar pemohon

| Item | Isi |
|---|---|
| Fitur | Fitur 01 Pendataan pemohon dan Fitur 05 Pencarian (FR-PVPM-01, FR-PVPM-08) |
| Pengguna | Petugas pendataan, pihak berwenang |

![Daftar pemohon](../../diagram/img/ui/02-daftar-pemohon.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Cari nama | Kolom teks | Menyaring tabel |
| Kategori, Status, Periode | Pilihan dan rentang tanggal | Periode awal tidak boleh melewati akhir |
| Pemohon baru | Tombol | Membuka formulir pemohon |
| Tabel pemohon | Tabel | Nama, jenis, kategori, status, tanggal, kelengkapan dokumen |
| Buka | Tautan | Membuka detail pemohon |

## Pesan kesalahan

- "Tanggal akhir tidak boleh sebelum tanggal awal."
- "Tidak ada data."

## Catatan

Status: Diajukan, Diasesmen, Layak, Tidak layak, Disalurkan.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 4. Formulir pemohon

| Item | Isi |
|---|---|
| Fitur | Fitur 01 Pendataan pemohon (FR-PVPM-01) |
| Pengguna | Petugas pendataan |

![Formulir pemohon](../../diagram/img/ui/03-formulir-pemohon.png){ width=100% }

Tampilan ponsel:

![Formulir pemohon pada ponsel](../../diagram/img/ui/05-formulir-pemohon-ponsel.png){ width=35% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Jenis pemohon | Pilihan | Perorangan atau lembaga; lembaga tidak mewajibkan NIK |
| Nama, NIK, Alamat, Tujuan | Kolom | Nama, alamat, dan tujuan wajib; NIK 16 angka bila ada |
| Kategori bantuan | Pilihan | Mengikuti daftar kategori BMTZ |
| Simpan, Batal | Tombol | Simpan memeriksa kolom wajib; status awal Diajukan |

## Pesan kesalahan

- "Nama wajib diisi."
- "NIK harus 16 angka."
- "Alamat wajib diisi."
- "Tujuan wajib diisi."
- "Pilih kategori bantuan."

## Catatan

Tampilan ponsel (lebar 360 px) ada di bawah.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 5. Detail pemohon dan dokumen

| Item | Isi |
|---|---|
| Fitur | Fitur 02 Unggah dokumen dan Fitur 06 Hak akses (FR-PVPM-02, FR-PVPM-09) |
| Pengguna | Petugas pendataan, pihak berwenang |

![Detail pemohon dan dokumen](../../diagram/img/ui/07-detail-pemohon.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Data pemohon | Kartu baca saja | Hanya terbuka bagi peran yang berhak |
| Daftar dokumen | Tabel | Jenis, berkas, tanggal unggah; penanda kelengkapan |
| Jenis dokumen, Berkas | Pilihan dan pemilih berkas | PDF, JPG, atau PNG; maksimal 5 MB (usulan) |
| Unggah | Tombol | Menyimpan dan menautkan berkas ke pemohon |
| Isi hasil asesmen | Tombol | Membuka formulir asesmen |

## Pesan kesalahan

- "Berkas harus PDF, JPG, atau PNG dan tidak lebih dari 5 MB."
- "Isi keterangan jenis dokumen."

## Catatan

Jenis "lain" mewajibkan keterangan. Petugas pendataan belum dapat membuka KTP dan SKTM sampai BMTZ menetapkan (menunggu konfirmasi).


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 6. Hasil asesmen

| Item | Isi |
|---|---|
| Fitur | Fitur 03 Pencatatan hasil asesmen (FR-PVPM-03) |
| Pengguna | Petugas pendataan |

![Hasil asesmen](../../diagram/img/ui/08-hasil-asesmen.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Tanggal asesmen | Tanggal | Tidak boleh setelah hari ini |
| Penilai | Otomatis | Akun yang login |
| Kondisi, Kebutuhan, Catatan | Kolom teks | Wajib |
| Simpan hasil asesmen | Tombol | Menyimpan dan mengubah status menjadi Diasesmen |

## Pesan kesalahan

- "Tanggal asesmen tidak boleh setelah hari ini."
- "Catatan wajib diisi."

## Catatan

Aplikasi hanya menyimpan hasil; penilaian dilakukan petugas BMTZ.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 7. Tinjau dan putuskan

| Item | Isi |
|---|---|
| Fitur | Fitur 04 Penetapan kelayakan (FR-PVPM-04) |
| Pengguna | Pihak berwenang |

![Tinjau dan putuskan](../../diagram/img/ui/04-keputusan.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Data, Dokumen, Hasil asesmen | Kartu baca saja | Hanya peran berwenang |
| Putusan, Kategori, Golongan asnaf, Alasan | Pilihan dan kolom | Alasan wajib; golongan wajib bila dana zakat (menunggu konfirmasi) |
| Simpan keputusan | Tombol | Mencatat putusan, penetap, dan waktu |

## Pesan kesalahan

- "Pilih putusan."
- "Alasan wajib diisi."
- "Pilih golongan asnaf."

## Catatan

Aplikasi tidak memutuskan sendiri. Bila BMTZ menyetujui penanda penerimaan ganda (Fitur 12), penandanya tampil pada layar ini.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 8. Catat bantuan dan kuitansi

| Item | Isi |
|---|---|
| Fitur | Fitur 08 Nominal dan tujuan bantuan, Fitur 09 Kuitansi (FR-PVPM-06, FR-PVPM-07) |
| Pengguna | Petugas pendataan |

![Catat bantuan dan kuitansi](../../diagram/img/ui/09-catat-bantuan.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Nominal | Kolom angka | Rupiah, lebih dari 0 |
| Tanggal, Tujuan bantuan | Tanggal, teks | Tanggal tidak boleh setelah hari ini |
| Simpan | Tombol | Hanya untuk pemohon berstatus Layak; status menjadi Disalurkan |
| Kuitansi | Pemilih berkas | Dapat menyusul; PDF, JPG, PNG; maksimal 5 MB (usulan) |

## Pesan kesalahan

- "Nominal harus berupa angka lebih dari 0."
- "Tujuan bantuan wajib diisi."

## Catatan

Kuitansi fisik tetap bukti utama; berkas hanya dokumentasi.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 9. Rekap penerima

| Item | Isi |
|---|---|
| Fitur | Fitur 05 Pencarian, filter, dan rekap (FR-PVPM-08) |
| Pengguna | Pihak berwenang, petugas pendataan |

![Rekap penerima](../../diagram/img/ui/10-rekap.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Periode, Kategori | Rentang tanggal dan pilihan | Awal tidak boleh melewati akhir |
| Tabel rekap | Tabel | Jumlah penerima dan total nominal per kategori |

## Pesan kesalahan

- "Tanggal akhir tidak boleh sebelum tanggal awal."
- "Tidak ada data."

## Catatan

Rekap tidak memuat nama, NIK, atau alamat. Unduhan (Excel atau PDF) menunggu persetujuan BMTZ.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 10. Kelola akun

| Item | Isi |
|---|---|
| Fitur | Fitur 07 Login dan Fitur 06 Hak akses (FR-PVPM-10, FR-PVPM-09) |
| Pengguna | Admin |

![Kelola akun](../../diagram/img/ui/11-kelola-akun.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Tabel akun | Tabel | Nama pengguna, peran, status |
| Akun baru | Formulir | Nama pengguna unik, kata sandi minimal 8 karakter, peran |
| Ubah, Atur ulang sandi, Aktifkan | Tautan | Hanya Admin |

## Pesan kesalahan

- "Nama pengguna tidak valid atau sudah dipakai."
- "Kata sandi minimal 8 karakter."
- "Pilih peran."

## Catatan

Hanya Admin yang dapat membuka layar ini.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Layar 11. Catatan akses

| Item | Isi |
|---|---|
| Fitur | Fitur 10 Catatan akses data (FR-PVPM-11) |
| Pengguna | Admin |

![Catatan akses](../../diagram/img/ui/12-catatan-akses.png){ width=100% }

## Elemen

| Elemen | Jenis | Perilaku |
|---|---|---|
| Filter pengguna, pemohon, tanggal | Pilihan dan rentang | Menyaring tabel |
| Tabel catatan | Tabel baca saja | Waktu, pengguna, pemohon, jenis akses; tidak dapat diubah atau dihapus |

## Pesan kesalahan

- "Tidak ada data."

## Catatan

Hanya Admin yang dapat membuka layar ini.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Hal yang Perlu Dikonfirmasi

- Layar dan alur sesuai cara kerja petugas BMTZ.
- Isi kartu ringkasan pada beranda.
- Daftar kategori bantuan dan golongan asnaf pada pilihan.
- Batas ukuran dan jenis berkas.
- Siapa yang boleh membuka dokumen KTP dan SKTM.
- Apakah laporan perlu diunduh (Excel atau PDF).
- Kesamaan tampilan dengan bagian lain aplikasi BMTZ (warna, menu, layar masuk).
