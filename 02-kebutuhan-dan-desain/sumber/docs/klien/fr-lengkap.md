---
title: "Kebutuhan Fungsional Lengkap"
subtitle: "Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"
---

| Item | Isi |
|---|---|
| Versi | 0.1 (usulan untuk dikonfirmasi) |
| Tanggal | 3 November 2026 |
| Disusun oleh | Tim pengembang aplikasi BMTZ |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Pengantar

## Tujuan dokumen

Dokumen ini merinci seluruh fitur aplikasi pendataan dan verifikasi penerima manfaat Baitulmal Tazkia (BMTZ). Setiap fitur dibahas dalam 15 bagian: pendahuluan, deskripsi fungsional, user stories, tampilan antarmuka, aturan bisnis dan validasi, persyaratan non-fungsional, ketergantungan, asumsi, isu terbuka, pertimbangan masa depan, diagram alur, metodologi testing, skenario RIGHT-BICEP, pengujian nilai batas, dan pemeriksaan silang.

## Cara membaca

- Satu fitur menempati sekitar satu sampai dua halaman.
- Seluruh butir berstatus **usulan** sampai dikonfirmasi BMTZ.
- Semua nama dan data pada skenario pengujian adalah **data fiktif**.
- Keputusan layak atau tidak layak sepenuhnya kewenangan BMTZ; aplikasi hanya mencatat.
- Bentuk "Jika ... maka ..." pada skenario pengujian adalah bahan uji penerimaan bersama BMTZ.

## Peran pengguna

| Peran | Tugas dalam aplikasi |
|---|---|
| Petugas pendataan | Mencatat pemohon, dokumen, hasil asesmen, bantuan, dan kuitansi |
| Pihak berwenang BMTZ | Menetapkan kelayakan dan kategori; melihat rekap |
| Admin | Mengelola akun dan peran; melihat catatan akses |

## Ringkasan fitur

| No | Kode | Fitur | Prioritas | Pengguna |
|---|---|---|---|---|
| 1 | FR-PVPM-01 | Pendataan pemohon | Tinggi | Petugas pendataan |
| 2 | FR-PVPM-02 | Unggah dokumen pendukung | Tinggi | Petugas pendataan |
| 3 | FR-PVPM-03 | Pencatatan hasil asesmen | Tinggi | Petugas pendataan |
| 4 | FR-PVPM-04 | Penetapan kelayakan dan golongan | Tinggi | Pihak berwenang BMTZ |
| 5 | FR-PVPM-08 | Pencarian, filter, dan rekap | Tinggi | Petugas pendataan, pihak berwenang BMTZ |
| 6 | FR-PVPM-09 | Hak akses menurut peran | Tinggi | Seluruh pengguna |
| 7 | FR-PVPM-10 | Pengelolaan akun dan peran | Tinggi | Admin |
| 8 | FR-PVPM-06 | Pencatatan nominal dan tujuan bantuan | Menengah | Petugas pendataan |
| 9 | FR-PVPM-07 | Dokumentasi kuitansi | Menengah | Petugas pendataan |
| 10 | FR-PVPM-11 | Catatan akses data | Menengah | Admin |
| 11 | FR-PVPM-12 | Berbagi data dengan modul lain | Menengah | Modul lain di aplikasi BMTZ |
| 12 | FR-PVPM-05 | Penanda kemungkinan penerimaan ganda (usulan tim) | Rendah | Pihak berwenang BMTZ |


## Alur umum

![Alur umum pendataan sampai rekap](../../diagram/img/fr-alur-umum.png){ width=100% }

## Status pemohon

![Status pemohon](../../diagram/img/status-penerima.png){ width=70% }

## Di luar cakupan

- Kalkulator zakat dan kuitansi donatur.
- Penyerahan dana dan pembayaran.
- Layanan komunikasi pihak ketiga.
- Penilaian kelayakan otomatis; kelayakan selalu diputuskan manusia.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 01 - Pendataan pemohon

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-01 |
| Prioritas | Tinggi |
| Pengguna | Petugas pendataan |
| Dasar | Pertemuan BMTZ 23 Okt 2026: pendataan masih memakai formulir dan dokumen fisik; data yang dibahas mencakup nama, tujuan atau kebutuhan, dan kategori bantuan |

**Tujuan.** Menggantikan formulir kertas dengan isian di aplikasi sehingga data pemohon tersimpan rapi, mudah dicari, dan tersedia untuk laporan dan audit.

**Kondisi awal.** Petugas sudah login.

**Kondisi akhir.** Pemohon tersimpan dengan status "Diajukan" dan muncul di daftar pemohon.

## 2. Deskripsi Fungsional

**Alur utama**

1. Petugas memilih "Pemohon baru".
2. Petugas memilih jenis pemohon: perorangan atau lembaga.
3. Petugas mengisi nama, alamat, tujuan atau kebutuhan bantuan, dan kategori bantuan.
4. Petugas menekan "Simpan".
5. Aplikasi memeriksa kolom wajib dan format, lalu menyimpan data dengan status "Diajukan".

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Pemohon perorangan tidak punya NIK | Petugas mengosongkan NIK dan mengisi alasan; data tetap tersimpan |
| Pemohon berupa lembaga (mis. pengurus musala) | NIK tidak diwajibkan; nama lembaga dan penanggung jawab wajib diisi |
| Kolom wajib kosong | Aplikasi menolak dan menyebutkan kolom yang kurang; data tidak tersimpan |
| NIK bukan 16 angka | Aplikasi menolak dan menampilkan pesan format NIK |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Jenis pemohon | Pilihan | Ya | Perorangan atau lembaga |
| Nama | Teks | Ya | Tidak boleh kosong |
| NIK | Angka | Perorangan, bila ada | 16 angka (usulan; menunggu konfirmasi) |
| Alamat | Teks | Ya | - |
| Penanggung jawab | Teks | Lembaga | Wajib untuk pemohon lembaga |
| Tujuan atau kebutuhan bantuan | Teks | Ya | - |
| Kategori bantuan | Pilihan | Ya | Mengikuti daftar kategori BMTZ |
| Status | Otomatis | - | Diisi "Diajukan" saat pertama disimpan |
| Tanggal diajukan | Otomatis | - | Tanggal penyimpanan |

## 3. User Stories

- Sebagai petugas pendataan, saya ingin mengisi data pemohon di aplikasi agar tidak perlu formulir kertas.
- Sebagai petugas pendataan, saya ingin pesan jelas saat isian salah agar bisa langsung memperbaikinya.
- Sebagai pihak berwenang, saya ingin data pemohon tersimpan rapi agar mudah ditinjau.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Daftar pemohon dengan tombol "Pemohon baru".
- Formulir pemohon: pilihan jenis, kolom isian, tombol Simpan dan Batal.
- Pesan kesalahan tampil di bawah kolom yang bermasalah.

![Wireframe 03-formulir-pemohon](../../diagram/img/ui/03-formulir-pemohon.png){ width=100% }

![Wireframe 02-daftar-pemohon](../../diagram/img/ui/02-daftar-pemohon.png){ width=100% }

## 5. Aturan Bisnis / Validasi

- Satu pemohon dicatat sekali; data dapat dilengkapi kemudian.
- Data perorangan termasuk data pribadi dan hanya dapat dibuka pihak yang berwenang (Fitur 06).

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-01-01 | Petugas mengisi formulir "Siti Aminah", alamat "Jl. Mawar No. 5", tujuan "biaya sekolah anak", kategori "Pendidikan" | Data tersimpan dengan status "Diajukan" dan muncul di daftar |
| TC-01-02 | Formulir dikirim tanpa nama | Aplikasi menolak dengan pesan "Nama wajib diisi"; data tidak tersimpan |
| TC-01-03 | Pemohon lembaga "Musala Al-Hidayah" dengan tujuan "pembangunan musala" tanpa NIK | Data tersimpan; NIK tidak diwajibkan |
| TC-01-04 | NIK diisi 15 angka | Aplikasi menolak dengan pesan format NIK |
| TC-01-05 | Kategori bantuan tidak dipilih | Aplikasi menolak dan menyebutkan kolom kategori |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: data pemohon hanya dapat dibuka peran berwenang.
- Kemudahan: formulir dapat diisi tanpa pelatihan panjang.
- Kinerja: batas waktu simpan menunggu konfirmasi.

## 7. Ketergantungan

- Login dan peran (Fitur 06 dan 07).
- Daftar kategori bantuan dari BMTZ.

## 8. Asumsi

- Pemohon dapat berupa perorangan atau lembaga.
- Formulir kertas BMTZ menjadi acuan kolom.

## 9. Isu Terbuka

- Kolom wajib sesuai formulir BMTZ yang berlaku.
- Daftar dan nama kategori bantuan.
- Apakah NIK wajib untuk semua pemohon perorangan.

## 10. Pertimbangan Masa Depan

- Impor data lama dari arsip.
- Pengisian lewat ponsel di lapangan.

## 11. Diagram Alur / Flowchart

![Alur Fitur 01](../../diagram/img/fr-fitur-01.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Petugas mengisi formulir "Siti Aminah", alamat "Jl. Mawar No. 5", tujuan "biaya sekolah anak", kategori "Pendidikan" | Data tersimpan dengan status "Diajukan" dan muncul di daftar |
| Inverse | Pemohon "Siti Aminah" disimpan, lalu dicari lewat daftar | Data yang tampil sama dengan yang dimasukkan |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Formulir dikirim tanpa nama | Aplikasi menolak dengan pesan "Nama wajib diisi"; data tidak tersimpan |
| Error | Pemohon lembaga "Musala Al-Hidayah" dengan tujuan "pembangunan musala" tanpa NIK | Data tersimpan; NIK tidak diwajibkan |
| Error | NIK diisi 15 angka | Aplikasi menolak dengan pesan format NIK |
| Error | Kategori bantuan tidak dipilih | Aplikasi menolak dan menyebutkan kolom kategori |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| NIK | 15 angka | Ditolak |
| NIK | 16 angka | Diterima |
| NIK | 17 angka | Ditolak |
| Nama | kosong | Ditolak |
| Nama | 1 huruf | Diterima bila tidak ada batas minimum (menunggu konfirmasi) |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Jumlah pemohon di daftar dibandingkan jumlah formulir kertas pada hari yang sama | Sama |
| Isian dibandingkan formulir kertas asli | Semua kolom sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 02 - Unggah dokumen pendukung

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-02 |
| Prioritas | Tinggi |
| Pengguna | Petugas pendataan |
| Dasar | Pertemuan BMTZ 23 Okt 2026: dokumen pendukung berupa salinan KTP, SKTM, dan dokumen lain; usulan unggah proposal bantuan, terutama PDF |

**Tujuan.** Menyimpan dokumen pemohon secara digital pada data pemohon sehingga arsip tertata, mudah ditelusuri, dan kelengkapannya dapat diperiksa.

**Kondisi awal.** Pemohon sudah tercatat (Fitur 01).

**Kondisi akhir.** Berkas tersimpan dan tertaut pada pemohon; kelengkapan dokumen tampil.

## 2. Deskripsi Fungsional

**Alur utama**

1. Petugas membuka data pemohon dan memilih "Tambah dokumen".
2. Petugas memilih jenis dokumen: KTP, SKTM, proposal, atau lain.
3. Petugas memilih berkas dari perangkat.
4. Aplikasi memeriksa jenis dan ukuran berkas.
5. Aplikasi menyimpan berkas dan menampilkannya pada daftar dokumen pemohon.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Jenis dokumen "lain" | Petugas wajib mengisi keterangan jenis dokumen |
| Berkas keliru dan perlu diganti | Petugas mengunggah berkas pengganti; berkas lama tidak hilang dari riwayat (usulan) |
| Jenis berkas tidak diizinkan | Aplikasi menolak dan menyebutkan jenis berkas yang diizinkan |
| Ukuran berkas melebihi batas | Aplikasi menolak dan menyebutkan batas ukuran |
| Unggah gagal (koneksi terputus) | Aplikasi menampilkan pesan agar mencoba lagi; data pemohon tidak hilang |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Jenis dokumen | Pilihan | Ya | KTP, SKTM, proposal, atau lain |
| Berkas | PDF atau gambar | Ya | Batas ukuran menunggu konfirmasi (usulan 5 MB) |
| Keterangan | Teks | Jenis "lain" | - |
| Tanggal unggah | Otomatis | - | - |
| Diunggah oleh | Otomatis | - | Akun petugas yang login |

## 3. User Stories

- Sebagai petugas pendataan, saya ingin mengunggah KTP, SKTM, dan proposal agar arsip tidak berupa kertas.
- Sebagai pihak berwenang, saya ingin melihat kelengkapan dokumen sebelum memutuskan.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Bagian "Dokumen" pada halaman pemohon.
- Tombol Tambah dokumen, pilihan jenis, pemilih berkas.
- Daftar dokumen dengan penanda lengkap atau belum.

## 5. Aturan Bisnis / Validasi

- Dokumen berisi data pribadi; hanya peran berwenang yang dapat membukanya (Fitur 06).
- Kelengkapan dihitung dari daftar dokumen wajib per jenis bantuan (daftar menunggu konfirmasi).

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-02-01 | Petugas mengunggah "proposal-contoh.pdf" berjenis "proposal" | Berkas tersimpan dan tampil pada daftar dokumen pemohon |
| TC-02-02 | Petugas mengunggah berkas program (.exe) | Aplikasi menolak dan menyebutkan jenis yang diizinkan |
| TC-02-03 | Berkas melebihi batas ukuran | Aplikasi menolak dan menyebutkan batas ukuran |
| TC-02-04 | Jenis "lain" dipilih tanpa keterangan | Aplikasi meminta keterangan diisi |
| TC-02-05 | KTP dan SKTM sudah diunggah, proposal belum (jenis bantuan butuh proposal) | Kelengkapan menunjukkan proposal belum ada |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: berkas tidak dapat diakses tanpa login dan hak.
- Kapasitas: batas ukuran dan total penyimpanan menunggu konfirmasi.

## 7. Ketergantungan

- Fitur 01 (pemohon).
- Fitur 06 (hak akses).
- Tempat penyimpanan berkas.

## 8. Asumsi

- Dokumen utama berupa PDF atau gambar.

## 9. Isu Terbuka

- Daftar dokumen wajib untuk tiap jenis bantuan.
- Batas ukuran dan format berkas.
- Apakah berkas lama perlu disimpan saat diganti.

## 10. Pertimbangan Masa Depan

- Pratinjau berkas di dalam aplikasi.
- Pengingat dokumen yang belum lengkap.

## 11. Diagram Alur / Flowchart

![Alur Fitur 02](../../diagram/img/fr-fitur-02.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Petugas mengunggah "proposal-contoh.pdf" berjenis "proposal" | Berkas tersimpan dan tampil pada daftar dokumen pemohon |
| Inverse | Berkas diunggah lalu dibuka kembali | Isi berkas sama dengan yang diunggah |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Petugas mengunggah berkas program (.exe) | Aplikasi menolak dan menyebutkan jenis yang diizinkan |
| Error | Berkas melebihi batas ukuran | Aplikasi menolak dan menyebutkan batas ukuran |
| Error | Jenis "lain" dipilih tanpa keterangan | Aplikasi meminta keterangan diisi |
| Error | KTP dan SKTM sudah diunggah, proposal belum (jenis bantuan butuh proposal) | Kelengkapan menunjukkan proposal belum ada |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Ukuran berkas | tepat di batas | Diterima |
| Ukuran berkas | 1 byte di atas batas | Ditolak |
| Ukuran berkas | 0 byte | Ditolak |
| Jumlah dokumen per pemohon | 0 | Kelengkapan menunjukkan belum ada |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Jumlah dokumen di aplikasi dibandingkan berkas fisik di map pemohon | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 03 - Pencatatan hasil asesmen

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-03 |
| Prioritas | Tinggi |
| Pengguna | Petugas pendataan |
| Dasar | Pertemuan BMTZ 23 Okt 2026: BMTZ melakukan asesmen atas kondisi pemohon, termasuk kebutuhan bantuan dan kondisi sosial-ekonomi |

**Tujuan.** Menyimpan hasil penilaian BMTZ sehingga keputusan kelayakan memiliki dasar tercatat yang dapat ditelusuri kembali. Penilaian tetap dilakukan manusia; aplikasi hanya menyimpan hasilnya.

**Kondisi awal.** Pemohon berstatus "Diajukan".

**Kondisi akhir.** Hasil asesmen tersimpan pada pemohon; status menjadi "Diasesmen".

## 2. Deskripsi Fungsional

**Alur utama**

1. Petugas membuka data pemohon dan memilih "Isi hasil asesmen".
2. Petugas mengisi tanggal asesmen, kondisi sosial-ekonomi, kebutuhan bantuan, dan catatan.
3. Petugas menekan "Simpan".
4. Aplikasi menyimpan hasil asesmen dan mengubah status menjadi "Diasesmen".

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Dokumen pendukung belum lengkap | Pemohon ditandai "Dokumen belum lengkap"; asesmen dapat dilanjutkan setelah dokumen dilengkapi (usulan) |
| Catatan kosong | Aplikasi menolak dan meminta catatan diisi |
| Asesmen perlu dikoreksi | Petugas mengubah isian; perubahan dan waktunya tercatat |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Tanggal asesmen | Tanggal | Ya | Tidak boleh tanggal yang belum terjadi |
| Penilai | Otomatis | - | Akun petugas yang login |
| Kondisi sosial-ekonomi | Teks atau pilihan | Ya | Indikator menunggu konfirmasi BMTZ |
| Kebutuhan bantuan | Teks | Ya | - |
| Catatan | Teks | Ya | - |

## 3. User Stories

- Sebagai petugas pendataan, saya ingin mencatat hasil asesmen agar ada dasar tertulis keputusan.
- Sebagai pihak berwenang, saya ingin membaca hasil asesmen saat memutuskan.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Formulir hasil asesmen pada halaman pemohon.
- Kolom tanggal, kondisi, kebutuhan, dan catatan.
- Riwayat perubahan asesmen.

## 5. Aturan Bisnis / Validasi

- Aplikasi tidak menghitung skor dan tidak memutuskan kelayakan.
- Data kondisi ekonomi dan kesehatan keluarga termasuk data pribadi yang sensitif (Fitur 06).

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-03-01 | Petugas menyimpan hasil asesmen dengan catatan terisi untuk pemohon berstatus "Diajukan" | Status berubah menjadi "Diasesmen" dan hasil tersimpan |
| TC-03-02 | Hasil asesmen disimpan tanpa catatan | Aplikasi menolak dan meminta catatan diisi |
| TC-03-03 | Tanggal asesmen diisi tanggal besok | Aplikasi menolak dan menyebutkan tanggal tidak valid |
| TC-03-04 | Petugas mengoreksi hasil asesmen | Perubahan tersimpan dan riwayat perubahan tercatat |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: data kondisi ekonomi bersifat sensitif.
- Jejak: perubahan tercatat beserta waktunya.

## 7. Ketergantungan

- Fitur 01 dan 02.
- Fitur 06.

## 8. Asumsi

- BMTZ melakukan asesmen di luar aplikasi; aplikasi hanya menyimpan hasilnya.

## 9. Isu Terbuka

- Tahapan asesmen dan indikator yang dipakai BMTZ.
- Apakah asesmen berupa kunjungan, wawancara, atau penilaian berkas.
- Siapa yang boleh mengisi hasil asesmen.

## 10. Pertimbangan Masa Depan

- Formulir asesmen terstruktur bila BMTZ punya indikator baku.
- Lampiran foto kunjungan (perlu izin).

## 11. Diagram Alur / Flowchart

![Alur Fitur 03](../../diagram/img/fr-fitur-03.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Petugas menyimpan hasil asesmen dengan catatan terisi untuk pemohon berstatus "Diajukan" | Status berubah menjadi "Diasesmen" dan hasil tersimpan |
| Inverse | Hasil asesmen disimpan, lalu dibuka kembali | Seluruh isian sama |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Hasil asesmen disimpan tanpa catatan | Aplikasi menolak dan meminta catatan diisi |
| Error | Tanggal asesmen diisi tanggal besok | Aplikasi menolak dan menyebutkan tanggal tidak valid |
| Error | Petugas mengoreksi hasil asesmen | Perubahan tersimpan dan riwayat perubahan tercatat |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Tanggal asesmen | hari ini | Diterima |
| Tanggal asesmen | besok | Ditolak |
| Catatan | kosong | Ditolak |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Hasil asesmen di aplikasi dibandingkan catatan asesmen kertas BMTZ | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 04 - Penetapan kelayakan dan golongan

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-04 |
| Prioritas | Tinggi |
| Pengguna | Pihak berwenang BMTZ |
| Dasar | Pertemuan BMTZ 23 Okt 2026: BMTZ mengelompokkan calon penerima menurut kategori mustahik atau asnaf; kelayakan tetap menjadi kewenangan BMTZ, aplikasi hanya mencatat |

**Tujuan.** Mencatat keputusan kelayakan beserta alasan, kategori, dan golongan asnaf sehingga keputusan dapat dipertanggungjawabkan dan ditelusuri saat audit. Aplikasi tidak pernah memutuskan kelayakan sendiri.

**Kondisi awal.** Pengguna berperan pihak berwenang; ada pemohon berstatus "Diasesmen".

**Kondisi akhir.** Pemohon berstatus "Layak" atau "Tidak layak"; putusan, alasan, kategori, golongan, penetap, dan waktu tersimpan.

## 2. Deskripsi Fungsional

**Alur utama**

1. Pihak berwenang membuka antrean pemohon berstatus "Diasesmen".
2. Pihak berwenang membuka satu pemohon dan melihat data, dokumen, dan hasil asesmen.
3. Pihak berwenang memilih "Layak" atau "Tidak layak" dan mengisi alasan.
4. Bila layak, pihak berwenang memilih kategori bantuan dan, untuk dana zakat, golongan asnaf.
5. Pihak berwenang menekan "Simpan"; aplikasi mencatat keputusan, penetap, dan waktu.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Dana bukan zakat (mis. infak atau sedekah) | Golongan asnaf tidak diwajibkan (menunggu konfirmasi) |
| Keputusan perlu ditinjau ulang | Keputusan baru ditambahkan; keputusan lama tetap tersimpan sebagai riwayat |
| Alasan kosong | Aplikasi menolak dan meminta alasan |
| Layak dipilih tanpa kategori | Aplikasi menolak dan meminta kategori dipilih |
| Pengguna tanpa peran berwenang mencoba menetapkan | Aplikasi menolak akses |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Putusan | Pilihan | Ya | Layak atau tidak layak |
| Alasan | Teks | Ya | - |
| Kategori bantuan | Pilihan | Bila layak | - |
| Golongan asnaf | Pilihan | Bila dana zakat | Daftar golongan menunggu konfirmasi |
| Penetap | Otomatis | - | Akun yang login |
| Waktu | Otomatis | - | - |

## 3. User Stories

- Sebagai pihak berwenang, saya ingin menetapkan layak atau tidak layak beserta alasan agar keputusan dapat dipertanggungjawabkan.
- Sebagai pihak berwenang, saya ingin riwayat keputusan terjaga agar audit mudah.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Antrean pemohon berstatus Diasesmen.
- Halaman tinjau: data, dokumen, hasil asesmen.
- Kotak keputusan: pilihan putusan, alasan, kategori, golongan, tombol Simpan.

![Wireframe 04-keputusan](../../diagram/img/ui/04-keputusan.png){ width=100% }

## 5. Aturan Bisnis / Validasi

- Tidak ada persetujuan otomatis: status berubah hanya karena tindakan pihak berwenang.
- Riwayat keputusan tidak dihapus.

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-04-01 | Pihak berwenang memilih "Layak", mengisi alasan, kategori "Pendidikan", dan satu golongan asnaf | Status menjadi "Layak"; putusan, alasan, kategori, golongan, penetap, dan waktu tersimpan |
| TC-04-02 | Seluruh dokumen pemohon lengkap tetapi belum ada keputusan | Status tetap "Diasesmen" (tidak ada persetujuan otomatis) |
| TC-04-03 | "Tidak layak" dipilih tanpa alasan | Aplikasi menolak dan meminta alasan |
| TC-04-04 | Petugas pendataan mencoba menetapkan kelayakan | Aplikasi menolak akses |
| TC-04-05 | Keputusan diubah dari "Tidak layak" menjadi "Layak" | Keputusan baru tersimpan dan keputusan lama tetap ada di riwayat |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: hanya peran berwenang yang dapat menetapkan.
- Jejak: penetap dan waktu selalu tercatat.

## 7. Ketergantungan

- Fitur 01 sampai 03.
- Fitur 06 dan 07.

## 8. Asumsi

- Keputusan satu tahap, kecuali BMTZ menyatakan berjenjang.

## 9. Isu Terbuka

- Siapa pihak berwenang yang memutuskan dan siapa yang menyetujui penyaluran.
- Daftar golongan asnaf yang dipakai.
- Apakah keputusan satu tahap atau berjenjang.

## 10. Pertimbangan Masa Depan

- Persetujuan berjenjang.
- Notifikasi hasil kepada petugas.

## 11. Diagram Alur / Flowchart

![Alur Fitur 04](../../diagram/img/fr-fitur-04.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Pihak berwenang memilih "Layak", mengisi alasan, kategori "Pendidikan", dan satu golongan asnaf | Status menjadi "Layak"; putusan, alasan, kategori, golongan, penetap, dan waktu tersimpan |
| Inverse | Keputusan "Layak" diubah menjadi "Tidak layak" lalu dilihat riwayatnya | Kedua keputusan tercatat, yang terbaru berlaku |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Seluruh dokumen pemohon lengkap tetapi belum ada keputusan | Status tetap "Diasesmen" (tidak ada persetujuan otomatis) |
| Error | "Tidak layak" dipilih tanpa alasan | Aplikasi menolak dan meminta alasan |
| Error | Petugas pendataan mencoba menetapkan kelayakan | Aplikasi menolak akses |
| Error | Keputusan diubah dari "Tidak layak" menjadi "Layak" | Keputusan baru tersimpan dan keputusan lama tetap ada di riwayat |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Alasan | kosong | Ditolak |
| Alasan | 1 karakter | Diterima bila tidak ada batas minimum (menunggu konfirmasi) |
| Golongan asnaf | kosong pada dana zakat | Ditolak |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Jumlah layak di rekap dibandingkan jumlah layak di daftar penerima | Sama |
| Keputusan dibandingkan berita acara BMTZ | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 05 - Pencarian, filter, dan rekap

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-08 |
| Prioritas | Tinggi |
| Pengguna | Petugas pendataan, pihak berwenang BMTZ |
| Dasar | Pertemuan BMTZ 23 Okt 2026: sistem diharapkan mendukung pencarian, pemfilteran, dan rekap jumlah penerima serta nominal per kategori dan periode, untuk laporan internal, laporan ke pihak terkait, dan audit |

**Tujuan.** Memudahkan menemukan data penerima dan menyusun laporan tanpa menghitung manual.

**Kondisi awal.** Pengguna sudah login.

**Kondisi akhir.** Daftar hasil pencarian dan rekap tampil sesuai filter dan hak akses pengguna.

## 2. Deskripsi Fungsional

**Alur utama**

1. Pengguna membuka menu "Penerima" dan mengetik kata kunci.
2. Pengguna memilih filter: kategori, periode, status, atau golongan asnaf.
3. Aplikasi menampilkan daftar yang sesuai.
4. Pengguna membuka "Rekap"; aplikasi menampilkan jumlah penerima dan total nominal per kategori dan periode.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Tidak ada data yang sesuai | Aplikasi menampilkan "tidak ada data" |
| Tanggal akhir lebih awal dari tanggal awal | Aplikasi menolak dan menjelaskan periode tidak valid |
| Pengguna meminta unduhan laporan | Berlaku bila BMTZ menyetujui ekspor; format menunggu konfirmasi (prioritas Rendah) |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Kata kunci | Teks | Tidak | Mencari nama pemohon |
| Kategori | Pilihan | Tidak | - |
| Periode | Rentang tanggal | Tidak | Tanggal awal tidak melebihi tanggal akhir |
| Status | Pilihan | Tidak | Diajukan, Diasesmen, Layak, Tidak layak, Disalurkan |
| Keluaran rekap | Angka | - | Jumlah penerima dan total nominal |

## 3. User Stories

- Sebagai petugas pendataan, saya ingin mencari pemohon dengan nama agar tidak membuka arsip satu per satu.
- Sebagai pihak berwenang, saya ingin rekap per kategori dan periode agar laporan cepat disusun.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Kotak pencarian dan filter di atas daftar.
- Halaman rekap: pilihan periode, tabel jumlah dan nominal.
- Tombol unduh bila disetujui.

![Wireframe 02-daftar-pemohon](../../diagram/img/ui/02-daftar-pemohon.png){ width=100% }

## 5. Aturan Bisnis / Validasi

- Hasil hanya memuat data yang boleh dilihat pengguna (Fitur 06).
- Rekap untuk pihak luar tidak memuat nama, NIK, atau alamat.

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-05-01 | Oktober 2026 ada 3 penerima kategori "Pendidikan" (total Rp3.000.000) dan 2 kategori "Kesehatan"; pengguna memfilter "Pendidikan" Oktober 2026 | Aplikasi menampilkan 3 penerima dan total Rp3.000.000 |
| TC-05-02 | Pengguna mencari nama yang tidak ada | Aplikasi menampilkan "tidak ada data" |
| TC-05-03 | Periode diisi dari 31 Oktober sampai 1 Oktober | Aplikasi menolak dan menjelaskan periode tidak valid |
| TC-05-04 | Rekap dibuka pada periode tanpa bantuan | Jumlah dan total ditampilkan 0 |

## 6. Persyaratan Non-Fungsional (NFR)

- Kinerja: pencarian cepat pada data yang terus bertambah; angka menunggu konfirmasi.
- Keamanan: hasil mengikuti hak akses.

## 7. Ketergantungan

- Fitur 01, 04, 08.
- Fitur 06.

## 8. Asumsi

- Periode laporan berupa rentang tanggal.

## 9. Isu Terbuka

- Bentuk dan format laporan yang dibutuhkan.
- Apakah laporan perlu diunduh (Excel atau PDF).
- Satuan periode: bulan, triwulan, atau tahun.

## 10. Pertimbangan Masa Depan

- Unduhan Excel dan PDF.
- Grafik ringkasan.

## 11. Diagram Alur / Flowchart

![Alur Fitur 05](../../diagram/img/fr-fitur-05.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Oktober 2026 ada 3 penerima kategori "Pendidikan" (total Rp3.000.000) dan 2 kategori "Kesehatan"; pengguna memfilter "Pendidikan" Oktober 2026 | Aplikasi menampilkan 3 penerima dan total Rp3.000.000 |
| Inverse | Filter diterapkan lalu dikosongkan | Daftar kembali ke seluruh data |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Pengguna mencari nama yang tidak ada | Aplikasi menampilkan "tidak ada data" |
| Error | Periode diisi dari 31 Oktober sampai 1 Oktober | Aplikasi menolak dan menjelaskan periode tidak valid |
| Error | Rekap dibuka pada periode tanpa bantuan | Jumlah dan total ditampilkan 0 |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Periode | tanggal awal sama dengan tanggal akhir | Diterima, hasil satu hari |
| Periode | tanggal akhir sehari sebelum tanggal awal | Ditolak |
| Hasil | 0 data | Tampil "tidak ada data" |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Total rekap dibandingkan penjumlahan manual dari daftar | Sama |
| Jumlah penerima di rekap dibandingkan hitungan di daftar terfilter | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 06 - Hak akses menurut peran

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-09 |
| Prioritas | Tinggi |
| Pengguna | Seluruh pengguna |
| Dasar | Pertemuan BMTZ 23 Okt 2026: hak akses dan keamanan dokumen perlu dikonfirmasi; data identitas, KTP, dan SKTM bersifat pribadi |

**Tujuan.** Memastikan data dan dokumen pribadi hanya dibuka oleh pihak yang berwenang.

**Kondisi awal.** Pengguna sudah login dan memiliki satu peran.

**Kondisi akhir.** Akses diizinkan atau ditolak sesuai peran, dan penolakan tidak dapat dilewati.

## 2. Deskripsi Fungsional

**Alur utama**

1. Pengguna membuka halaman atau data.
2. Aplikasi memeriksa peran pengguna terhadap tindakan yang diminta.
3. Bila sesuai, aplikasi menampilkan halaman atau data.
4. Bila tidak sesuai, aplikasi menolak dan menampilkan pesan tanpa membuka data.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Pengguna mengetik alamat halaman secara langsung | Pemeriksaan tetap dilakukan; akses ditolak bila bukan haknya |
| Peran diubah Admin saat pengguna sedang login | Perubahan berlaku pada permintaan berikutnya |
| Akun dinonaktifkan | Pengguna tidak dapat masuk dan sesi berakhir |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Peran | Pilihan | Ya | Petugas pendataan, pihak berwenang, Admin (nama peran menunggu konfirmasi) |
| Tindakan | Daftar | - | Lihat, ubah, unggah, buka dokumen, tetapkan, kelola akun |

## 3. User Stories

- Sebagai Admin, saya ingin menetapkan peran agar tiap orang hanya melihat yang perlu.
- Sebagai pemohon, data saya hanya dibuka pihak berwenang.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Pesan "Anda tidak berhak mengakses" saat ditolak.
- Menu hanya menampilkan yang boleh dipakai peran.

## 5. Aturan Bisnis / Validasi

- Pemeriksaan hak akses dilakukan oleh aplikasi, bukan sekadar menyembunyikan menu.
- Matriks berikut adalah usulan awal dan menunggu konfirmasi BMTZ.

| Tindakan | Petugas pendataan | Pihak berwenang | Admin |
|---|---|---|---|
| Lihat dan ubah data pemohon | Ya | Lihat saja | Tidak |
| Unggah dokumen | Ya | Tidak | Tidak |
| Buka dokumen KTP dan SKTM | Menunggu konfirmasi | Ya | Tidak |
| Catat hasil asesmen | Ya | Lihat saja | Tidak |
| Tetapkan kelayakan | Tidak | Ya | Tidak |
| Catat bantuan dan kuitansi | Ya | Lihat saja | Tidak |
| Lihat rekap dan laporan | Ya | Ya | Tidak |
| Kelola akun dan peran | Tidak | Tidak | Ya |
| Lihat catatan akses | Tidak | Tidak | Ya |


**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-06-01 | Pengguna tanpa peran Admin membuka halaman kelola akun | Akses ditolak |
| TC-06-02 | Petugas pendataan membuka halaman penetapan kelayakan lewat alamat langsung | Akses tetap ditolak |
| TC-06-03 | Pihak berwenang membuka dokumen KTP pemohon | Dokumen terbuka dan akses tercatat (Fitur 10) |
| TC-06-04 | Akun dinonaktifkan saat sedang login | Permintaan berikutnya ditolak |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: pemeriksaan di sisi server, bukan sekadar menyembunyikan menu.
- Data pribadi dilindungi sesuai UU No. 27 Tahun 2022; angka batas kinerja menunggu konfirmasi BMTZ.

## 7. Ketergantungan

- Fitur 07 (login).
- Daftar peran dari BMTZ.

## 8. Asumsi

- Satu pengguna memiliki satu peran.

## 9. Isu Terbuka

- Peran apa saja yang ada di BMTZ dan hak masing-masing.
- Apakah akses dibatasi per wilayah atau per program.
- Siapa yang boleh membuka dokumen KTP dan SKTM.

## 10. Pertimbangan Masa Depan

- Pembatasan per wilayah atau program.
- Peran tambahan seperti auditor.

## 11. Diagram Alur / Flowchart

![Alur Fitur 06](../../diagram/img/fr-fitur-06.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Pengguna tanpa peran Admin membuka halaman kelola akun | Akses ditolak |
| Inverse | Peran dicabut dari pengguna lalu pengguna mencoba tindakan sebelumnya | Akses ditolak |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Petugas pendataan membuka halaman penetapan kelayakan lewat alamat langsung | Akses tetap ditolak |
| Error | Pihak berwenang membuka dokumen KTP pemohon | Dokumen terbuka dan akses tercatat (Fitur 10) |
| Error | Akun dinonaktifkan saat sedang login | Permintaan berikutnya ditolak |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Peran | pengguna tanpa peran | Ditolak pada semua tindakan |
| Peran | peran terendah mencoba tindakan peran tertinggi | Ditolak |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Isi matriks hak akses dibandingkan perilaku aplikasi, tindakan demi tindakan | Sama |
| Akses lewat menu dibandingkan akses lewat alamat langsung | Hasil sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 07 - Pengelolaan akun dan peran

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-10 |
| Prioritas | Tinggi |
| Pengguna | Admin |
| Dasar | Workbook 8.9 dan 8.10; pertemuan klien. Tampilan dan proses masuk (login) mengikuti FR Umum 1: Layar login |

**Tujuan.** Admin mengelola akun dan peran pengguna proyek ini sehingga akses dapat dikendalikan dan ditelusuri. Proses masuk (login) memakai layar login umum yang sama untuk seluruh aplikasi BMTZ dan tidak diulang di sini.

**Kondisi awal.** Pengguna berperan Admin sudah login melalui layar login umum.

**Kondisi akhir.** Akun baru, perubahan peran, atau status akun tersimpan dan berlaku pada permintaan berikutnya.

## 2. Deskripsi Fungsional

**Alur utama**

1. Admin membuka menu "Kelola akun".
2. Admin membuat akun baru dengan nama pengguna, kata sandi, dan peran.
3. Aplikasi menyimpan akun dan menampilkannya pada tabel akun.
4. Admin dapat mengubah peran, menonaktifkan atau mengaktifkan akun, dan mengatur ulang kata sandi.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Nama pengguna sudah dipakai | Aplikasi menolak dan menyebut nama sudah dipakai |
| Kata sandi kurang dari minimum | Aplikasi menolak (batas menunggu konfirmasi) |
| Peran belum dipilih | Aplikasi meminta peran dipilih |
| Pengguna lupa kata sandi | Admin mengatur ulang kata sandi |
| Pengguna non-Admin membuka menu | Akses ditolak |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Nama pengguna | Teks | Ya | Unik |
| Kata sandi | Teks tersembunyi | Ya | Panjang minimum menunggu konfirmasi; disimpan dalam bentuk terenkripsi satu arah |
| Peran | Pilihan | Ya | Ditetapkan Admin |
| Status akun | Pilihan | Ya | Aktif atau nonaktif |

## 3. User Stories

- Sebagai Admin, saya ingin membuat dan menonaktifkan akun agar akses terkendali.
- Sebagai Admin, saya ingin menetapkan peran akun agar setiap pengguna hanya melihat yang menjadi haknya.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Menu Kelola akun untuk Admin (tabel akun dan formulir akun baru).
- Layar login mengikuti FR Umum 1.

![Wireframe 01-login](../../diagram/img/ui/01-login.png){ width=100% }

## 5. Aturan Bisnis / Validasi

- Kata sandi tidak pernah ditampilkan atau disimpan sebagai teks biasa.
- Hanya Admin yang dapat mengelola akun.

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-07-01 | Admin membuat akun baru dengan peran "Petugas pendataan" | Akun aktif tampil di tabel akun dan dapat dipakai masuk |
| TC-07-02 | Admin membuat akun dengan nama pengguna yang sudah dipakai | Aplikasi menolak dengan pesan nama sudah dipakai |
| TC-07-03 | Akun sudah dinonaktifkan | Pemilik akun ditolak saat masuk |
| TC-07-04 | Pengguna non-Admin membuka menu kelola akun | Akses ditolak |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: kata sandi disimpan terenkripsi satu arah.
- Sesi berakhir otomatis; lamanya menunggu konfirmasi.

## 7. Ketergantungan

- FR Umum 1: Layar login.
- Fitur 06.

## 8. Asumsi

- Akun dibuat Admin; tidak ada pendaftaran mandiri.

## 9. Isu Terbuka

- Siapa Admin di pihak BMTZ.
- Aturan kata sandi dan masa berlaku sesi.
- Apakah pengelolaan akun lintas modul dipegang owner pada menu Pengaturan sehingga fitur ini dipindah ke FR umum.

## 10. Pertimbangan Masa Depan

- Masuk dengan akun bersama (single sign-on).
- Verifikasi dua langkah.

## 11. Diagram Alur / Flowchart

![Alur Fitur 07](../../diagram/img/fr-fitur-07.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Admin membuat akun baru dengan peran "Petugas pendataan" | Akun aktif tampil di tabel akun dan dapat dipakai masuk |
| Inverse | Akun dinonaktifkan lalu diaktifkan kembali | Pengguna dapat masuk lagi |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Admin membuat akun dengan nama pengguna yang sudah dipakai | Aplikasi menolak dengan pesan nama sudah dipakai |
| Error | Akun sudah dinonaktifkan | Pemilik akun ditolak saat masuk |
| Error | Pengguna non-Admin membuka menu kelola akun | Akses ditolak |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Kata sandi | kurang satu karakter dari minimum | Ditolak (batas menunggu konfirmasi) |
| Kata sandi | tepat minimum | Diterima |
| Nama pengguna | 3, 4, dan 30 karakter | 3 ditolak; 4 dan 30 diterima (usulan) |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Daftar akun di aplikasi dibandingkan daftar petugas resmi BMTZ | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 08 - Pencatatan nominal dan tujuan bantuan

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-06 |
| Prioritas | Menengah |
| Pengguna | Petugas pendataan |
| Dasar | Pertemuan BMTZ 23 Okt 2026: setelah verifikasi, nominal bantuan dapat dicatat pada data penerima beserta tujuan; bantuan terutama berupa uang |

**Tujuan.** Mencatat besar dan tujuan bantuan pada data penerima sehingga rekap dan laporan dapat disusun. Batas dengan modul penyaluran bantuan menunggu konfirmasi.

**Kondisi awal.** Pemohon berstatus "Layak".

**Kondisi akhir.** Catatan bantuan tersimpan; status pemohon menjadi "Disalurkan".

## 2. Deskripsi Fungsional

**Alur utama**

1. Petugas membuka pemohon berstatus "Layak" dan memilih "Catat bantuan".
2. Petugas mengisi nominal, tujuan, dan tanggal.
3. Petugas menekan "Simpan".
4. Aplikasi menyimpan catatan bantuan dan mengubah status menjadi "Disalurkan".

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Bantuan diberikan bertahap | Beberapa catatan bantuan dapat ditambahkan pada satu pemohon (menunggu konfirmasi) |
| Pemohon berstatus "Tidak layak" atau belum diputuskan | Aplikasi menolak pencatatan |
| Nominal nol, negatif, atau bukan angka | Aplikasi menolak dan menyebutkan format |
| Nominal salah catat | Koreksi dicatat sebagai riwayat; catatan lama tidak dihapus |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Nominal | Angka (rupiah) | Ya | Lebih dari 0 |
| Tujuan bantuan | Teks | Ya | - |
| Tanggal | Tanggal | Ya | Tidak boleh tanggal yang belum terjadi |
| Jenis bantuan | Pilihan | Tidak | Uang; jenis lain menunggu konfirmasi |
| Dicatat oleh | Otomatis | - | Akun yang login |

## 3. User Stories

- Sebagai petugas pendataan, saya ingin mencatat nominal dan tujuan bantuan agar rekap akurat.
- Sebagai pihak berwenang, saya ingin melihat bantuan yang sudah dicatat.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Tombol "Catat bantuan" pada pemohon berstatus Layak.
- Formulir nominal, tujuan, tanggal.

## 5. Aturan Bisnis / Validasi

- Hanya pemohon berstatus "Layak" yang dapat dicatat bantuannya.
- Aplikasi mencatat; penyerahan dana tidak dilakukan oleh aplikasi.

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-08-01 | Pemohon berstatus "Layak"; petugas menyimpan nominal Rp1.000.000, tujuan "biaya sekolah" | Catatan bantuan tersimpan dan status menjadi "Disalurkan" |
| TC-08-02 | Pemohon berstatus "Tidak layak"; petugas mencoba mencatat nominal | Aplikasi menolak |
| TC-08-03 | Nominal diisi 0 | Aplikasi menolak dengan pesan format nominal |
| TC-08-04 | Nominal diisi "satu juta" | Aplikasi menolak dan meminta angka |

## 6. Persyaratan Non-Fungsional (NFR)

- Akurasi: nominal disimpan tanpa pembulatan.
- Jejak: koreksi menjadi riwayat.

## 7. Ketergantungan

- Fitur 04.
- Modul penyaluran bantuan (batas menunggu konfirmasi).

## 8. Asumsi

- Bantuan terutama berupa uang.

## 9. Isu Terbuka

- Apakah pencatatan nominal ada di aplikasi ini atau di modul penyaluran bantuan.
- Apakah ada bantuan berupa barang atau pembayaran langsung ke pihak lain.
- Apakah satu pemohon dapat menerima bantuan lebih dari sekali.

## 10. Pertimbangan Masa Depan

- Bantuan bertahap atau berupa barang.
- Pencocokan dengan modul penyaluran.

## 11. Diagram Alur / Flowchart

![Alur Fitur 08](../../diagram/img/fr-fitur-08.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Pemohon berstatus "Layak"; petugas menyimpan nominal Rp1.000.000, tujuan "biaya sekolah" | Catatan bantuan tersimpan dan status menjadi "Disalurkan" |
| Inverse | Nominal Rp1.000.000 disimpan lalu dibuka kembali | Tampil Rp1.000.000 tanpa pembulatan |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Pemohon berstatus "Tidak layak"; petugas mencoba mencatat nominal | Aplikasi menolak |
| Error | Nominal diisi 0 | Aplikasi menolak dengan pesan format nominal |
| Error | Nominal diisi "satu juta" | Aplikasi menolak dan meminta angka |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Nominal | 0 | Ditolak |
| Nominal | 1 | Diterima |
| Nominal | negatif | Ditolak |
| Tanggal | besok | Ditolak |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Total nominal di rekap dibandingkan pembukuan penyaluran BMTZ | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 09 - Dokumentasi kuitansi

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-07 |
| Prioritas | Menengah |
| Pengguna | Petugas pendataan |
| Dasar | Pertemuan BMTZ 23 Okt 2026: bukti penerimaan tetap kuitansi fisik bertanda tangan; salinan atau foto dapat diunggah sebagai dokumentasi digital |

**Tujuan.** Menyimpan salinan digital kuitansi bertanda tangan agar mudah ditelusuri. Kuitansi fisik tetap menjadi bukti utama.

**Kondisi awal.** Catatan bantuan sudah ada (Fitur 08).

**Kondisi akhir.** Berkas kuitansi tertaut pada catatan bantuan.

## 2. Deskripsi Fungsional

**Alur utama**

1. Petugas membuka catatan bantuan dan memilih "Unggah kuitansi".
2. Petugas memotret atau memilih berkas kuitansi bertanda tangan.
3. Aplikasi memeriksa format dan ukuran berkas.
4. Aplikasi menyimpan berkas dan menautkannya pada catatan bantuan.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Kuitansi baru difoto belakangan | Catatan bantuan tetap sah tanpa berkas; berkas dapat ditambahkan kemudian |
| Foto kurang jelas | Petugas mengganti dengan berkas baru |
| Format bukan gambar atau PDF | Aplikasi menolak dan menyebutkan format yang diizinkan |
| Catatan bantuan belum ada | Aplikasi menolak dan meminta bantuan dicatat terlebih dahulu |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Berkas kuitansi | Gambar atau PDF | Tidak (dapat menyusul) | Batas ukuran menunggu konfirmasi |
| Tanggal unggah | Otomatis | - | - |
| Diunggah oleh | Otomatis | - | Akun yang login |

## 3. User Stories

- Sebagai petugas pendataan, saya ingin mengunggah foto kuitansi agar salinannya mudah dicari.
- Sebagai pihak berwenang, saya ingin melihat kuitansi saat audit.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Tombol Unggah kuitansi pada catatan bantuan.
- Pratinjau nama berkas dan tanggal unggah.

## 5. Aturan Bisnis / Validasi

- Berkas hanya dokumentasi; keabsahan tetap pada kuitansi fisik.
- Berkas berisi data pribadi dan tunduk pada hak akses (Fitur 06).

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-09-01 | Catatan bantuan ada; petugas mengunggah foto kuitansi berformat gambar | Berkas tertaut pada catatan bantuan tersebut |
| TC-09-02 | Catatan bantuan belum ada; petugas mengunggah kuitansi | Aplikasi menolak dan meminta bantuan dicatat dulu |
| TC-09-03 | Berkas berformat .docx diunggah | Aplikasi menolak dan menyebutkan format yang diizinkan |
| TC-09-04 | Berkas kuitansi diganti | Berkas baru tertaut dan berkas lama tercatat di riwayat |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: berkas mengikuti hak akses.
- Kapasitas: batas ukuran menunggu konfirmasi.

## 7. Ketergantungan

- Fitur 08.
- Fitur 06.

## 8. Asumsi

- Kuitansi fisik tetap bukti utama.

## 9. Isu Terbuka

- Format kuitansi yang dipakai BMTZ.
- Jumlah lembar atau salinan yang diunggah.
- Apakah berkas lama perlu disimpan saat diganti.

## 10. Pertimbangan Masa Depan

- Pembacaan otomatis isi kuitansi.

## 11. Diagram Alur / Flowchart

![Alur Fitur 09](../../diagram/img/fr-fitur-09.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Catatan bantuan ada; petugas mengunggah foto kuitansi berformat gambar | Berkas tertaut pada catatan bantuan tersebut |
| Inverse | Kuitansi diunggah lalu dibuka kembali | Gambar sama dengan yang diunggah |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Catatan bantuan belum ada; petugas mengunggah kuitansi | Aplikasi menolak dan meminta bantuan dicatat dulu |
| Error | Berkas berformat .docx diunggah | Aplikasi menolak dan menyebutkan format yang diizinkan |
| Error | Berkas kuitansi diganti | Berkas baru tertaut dan berkas lama tercatat di riwayat |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Ukuran berkas | tepat di batas | Diterima |
| Ukuran berkas | 1 byte di atas batas | Ditolak |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Jumlah kuitansi di aplikasi dibandingkan jumlah bantuan yang tercatat | Sama, kecuali yang ditandai menyusul |
| Nominal di kuitansi dibandingkan nominal di catatan bantuan | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 10 - Catatan akses data

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-11 |
| Prioritas | Menengah |
| Pengguna | Admin |
| Dasar | Pertemuan BMTZ 23 Okt 2026: data diharapkan membantu penelusuran saat audit; ketentuan keamanan data pribadi perlu dikonfirmasi |

**Tujuan.** Mencatat siapa membuka data atau dokumen pemohon dan kapan, untuk keperluan audit dan perlindungan data pribadi.

**Kondisi awal.** Pengguna membuka data atau dokumen pemohon.

**Kondisi akhir.** Satu catatan akses tersimpan; Admin dapat melihatnya.

## 2. Deskripsi Fungsional

**Alur utama**

1. Pengguna membuka data atau dokumen seorang pemohon.
2. Aplikasi otomatis mencatat pengguna, pemohon, jenis akses, dan waktu.
3. Admin membuka menu "Catatan akses" dan menyaring menurut pengguna, pemohon, atau waktu.
4. Aplikasi menampilkan daftar catatan.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Pencatatan gagal | Pembukaan data ditolak atau ditunda sampai pencatatan berhasil (menunggu konfirmasi) |
| Tidak ada catatan pada filter | Aplikasi menampilkan "tidak ada data" |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Pengguna | Otomatis | - | Akun yang membuka |
| Pemohon | Otomatis | - | - |
| Jenis akses | Otomatis | - | Lihat data atau buka dokumen |
| Waktu | Otomatis | - | - |

## 3. User Stories

- Sebagai Admin, saya ingin melihat siapa membuka data pemohon agar penyalahgunaan dapat ditelusuri.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Menu Catatan akses dengan filter pengguna, pemohon, waktu.
- Tabel catatan hanya baca.

## 5. Aturan Bisnis / Validasi

- Catatan tidak dapat diubah atau dihapus dari aplikasi.
- Hanya Admin yang dapat melihat catatan akses.

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-10-01 | Petugas membuka detail satu pemohon, lalu Admin membuka catatan akses | Tercatat nama petugas, pemohon, jenis akses, dan waktu |
| TC-10-02 | Pengguna non-Admin membuka menu catatan akses | Akses ditolak |
| TC-10-03 | Admin menyaring catatan untuk pengguna yang belum pernah membuka data | Aplikasi menampilkan "tidak ada data" |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: catatan tidak dapat diubah atau dihapus.
- Retensi: lama simpan menunggu konfirmasi.

## 7. Ketergantungan

- Fitur 06 dan 07.

## 8. Asumsi

- Fitur ini disetujui BMTZ.

## 9. Isu Terbuka

- Apakah seluruh akses dicatat atau hanya pembukaan dokumen.
- Berapa lama catatan disimpan.
- Apakah fitur ini diperlukan.

## 10. Pertimbangan Masa Depan

- Peringatan untuk pola akses tidak wajar.

## 11. Diagram Alur / Flowchart

![Alur Fitur 10](../../diagram/img/fr-fitur-10.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Petugas membuka detail satu pemohon, lalu Admin membuka catatan akses | Tercatat nama petugas, pemohon, jenis akses, dan waktu |
| Inverse | Satu data dibuka lalu dicari pada catatan akses | Catatan yang sesuai ditemukan |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Pengguna non-Admin membuka menu catatan akses | Akses ditolak |
| Error | Admin menyaring catatan untuk pengguna yang belum pernah membuka data | Aplikasi menampilkan "tidak ada data" |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Rentang waktu filter | satu hari | Hanya catatan hari itu |
| Hasil | 0 catatan | Tampil "tidak ada data" |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Jumlah catatan akses dibandingkan jumlah pembukaan data pada uji | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 11 - Berbagi data dengan modul lain

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-12 |
| Prioritas | Menengah |
| Pengguna | Modul lain di aplikasi BMTZ |
| Dasar | Pembahasan awal: modul penyaluran bantuan dan pelaporan memerlukan data penerima; cakupan integrasi masih menunggu keputusan |

**Tujuan.** Menyediakan data penerima yang sudah ditetapkan kepada modul lain tanpa menyalin data secara manual dan tanpa membuka identitas yang tidak perlu.

**Kondisi awal.** Modul peminta memiliki izin yang sah.

**Kondisi akhir.** Modul peminta menerima data sesuai izinnya.

## 2. Deskripsi Fungsional

**Alur utama**

1. Modul lain meminta data kepada aplikasi.
2. Aplikasi memeriksa izin modul peminta.
3. Aplikasi menyiapkan data: (a) daftar penerima berstatus "Layak" beserta kategori dan golongan, atau (b) rekap jumlah dan nominal tanpa identitas.
4. Aplikasi mengirim data kepada modul peminta.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Izin tidak sah | Aplikasi menolak permintaan |
| Periode atau filter tidak valid | Aplikasi menolak dan menjelaskan kesalahan |
| Tidak ada data yang sesuai | Aplikasi mengirim daftar kosong |
| Aplikasi berhenti sementara | Modul peminta menerima pesan kesalahan sistem dan dapat mencoba lagi |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Daftar penerima layak | Keluaran | - | Pengenal, nama, alamat, kategori, golongan, tanggal penetapan |
| Rekap tanpa identitas | Keluaran | - | Kategori, periode, jumlah penerima, total nominal; tanpa nama, NIK, atau alamat |
| Filter | Masukan | Tidak | Kategori, golongan, atau periode |

## 3. User Stories

- Sebagai modul penyaluran bantuan, saya ingin daftar penerima layak agar tidak mengetik ulang.
- Sebagai modul pelaporan, saya ingin rekap tanpa identitas agar aman ditampilkan.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Tidak ada layar khusus; fitur ini berupa penyedia data bagi modul lain.

## 5. Aturan Bisnis / Validasi

- Modul lain hanya mengambil data lewat antarmuka yang disepakati, tidak membaca penyimpanan data secara langsung.
- Rekap tidak memuat data identitas.

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-11-01 | Ada 2 pemohon "Layak" dan 1 "Tidak layak"; modul penyaluran meminta daftar penerima layak | Yang diberikan tepat 2 penerima beserta kategori dan golongannya |
| TC-11-02 | Modul pelaporan meminta rekap | Yang diberikan hanya jumlah dan nominal per kategori, tanpa nama, NIK, atau alamat |
| TC-11-03 | Permintaan datang dari pihak tanpa izin | Aplikasi menolak |
| TC-11-04 | Periode diisi tidak valid | Aplikasi menolak dengan penjelasan |

## 6. Persyaratan Non-Fungsional (NFR)

- Keamanan: setiap permintaan diperiksa izinnya.
- Privasi: rekap tidak memuat identitas.
- Ketersediaan: menunggu konfirmasi.

## 7. Ketergantungan

- Fitur 04, 05, 08.
- Kesepakatan cara bagian-bagian aplikasi BMTZ saling terhubung.

## 8. Asumsi

- Modul lain mengambil data lewat antarmuka yang disepakati.

## 9. Isu Terbuka

- Bagian aplikasi BMTZ mana saja yang memerlukan data penerima ini.
- Data apa yang dibutuhkan modul penyaluran dan pelaporan, serta seberapa sering.
- Batas pencatatan nominal antara aplikasi ini dan modul penyaluran.

## 10. Pertimbangan Masa Depan

- Pembaruan data otomatis ke modul lain.

## 11. Diagram Alur / Flowchart

![Alur Fitur 11](../../diagram/img/fr-fitur-11.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Ada 2 pemohon "Layak" dan 1 "Tidak layak"; modul penyaluran meminta daftar penerima layak | Yang diberikan tepat 2 penerima beserta kategori dan golongannya |
| Inverse | Data diberikan ke modul lain lalu dibandingkan dengan data sumber | Sama persis |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Modul pelaporan meminta rekap | Yang diberikan hanya jumlah dan nominal per kategori, tanpa nama, NIK, atau alamat |
| Error | Permintaan datang dari pihak tanpa izin | Aplikasi menolak |
| Error | Periode diisi tidak valid | Aplikasi menolak dengan penjelasan |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Daftar penerima layak | 0 penerima | Daftar kosong, tanpa kesalahan |
| Periode | awal sama dengan akhir | Diterima |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Jumlah penerima yang diberikan dibandingkan jumlah berstatus Layak di aplikasi | Sama |
| Total nominal rekap dibandingkan fitur Rekap (Fitur 05) | Sama |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Fitur 12 - Penanda kemungkinan penerimaan ganda (usulan tim)

## 1. Pendahuluan

| Item | Isi |
|---|---|
| Kode | FR-PVPM-05 |
| Prioritas | Rendah |
| Pengguna | Pihak berwenang BMTZ |
| Dasar | Usulan tim pengembang; belum disebut dalam pembahasan dengan BMTZ. Menambah satu langkah pemeriksaan sehingga berlaku bila BMTZ menyetujui |

**Tujuan.** Membantu pihak berwenang menyadari bila seorang pemohon tampak sama dengan penerima yang sudah tercatat, sebelum memutuskan. Penanda hanya peringatan dan bukan keputusan.

**Kondisi awal.** Pemohon berstatus "Diasesmen".

**Kondisi akhir.** Pemohon memiliki penanda atau tidak; pihak berwenang tetap memutuskan sendiri.

## 2. Deskripsi Fungsional

**Alur utama**

1. Pemohon masuk antrean keputusan.
2. Aplikasi membandingkan nama dan alamat pemohon dengan penerima yang sudah tercatat memakai kemiripan, bukan kecocokan persis.
3. Bila ada yang mirip, aplikasi memberi penanda dan menyimpan daftar penerima yang mirip.
4. Pihak berwenang meninjau daftar tersebut sebelum memutuskan.

**Alur pengecualian**

| Kondisi | Respons aplikasi |
|---|---|
| Tidak ada yang mirip | Pemohon masuk antrean tanpa penanda |
| Pemeriksaan gagal karena gangguan | Pemohon tetap masuk antrean dengan penanda "pemeriksaan belum selesai" dan kejadian dicatat |
| Pihak berwenang menilai bukan orang yang sama | Penanda dapat ditandai "bukan duplikasi" disertai alasan |

**Data**

| Kolom | Jenis | Wajib | Aturan |
|---|---|---|---|
| Penanda penerimaan ganda | Otomatis | - | Ada atau tidak ada |
| Daftar penerima yang mirip | Otomatis | - | Nama, alamat, status |
| Tinjauan pihak berwenang | Pilihan | Bila ada penanda | Bukan duplikasi atau duplikasi, beserta alasan |

## 3. User Stories

- Sebagai pihak berwenang, saya ingin diberi tahu bila pemohon mirip penerima sebelumnya agar tidak ada penerimaan ganda tanpa disadari.

## 4. Tampilan Antarmuka Pengguna (UI)

Berikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).

- Penanda peringatan pada antrean keputusan.
- Daftar penerima yang mirip pada halaman tinjau.

## 5. Aturan Bisnis / Validasi

- Aplikasi tidak menolak atau menyetujui pemohon berdasarkan penanda.
- Ambang kemiripan ditetapkan pada tahap perancangan teknis.

**Skenario pengujian**

| ID | Jika | Maka |
|---|---|---|
| TC-12-01 | Penerima tercatat "Siti Aminah, Jl. Mawar No. 5"; pemohon baru "Siti Aminah, Jl Mawar 5" masuk antrean | Aplikasi memberi penanda dan menampilkan data yang mirip |
| TC-12-02 | Pemohon yang tidak mirip penerima mana pun masuk antrean | Tidak ada penanda |
| TC-12-03 | Pemeriksaan gagal karena gangguan | Pemohon masuk antrean dengan penanda "pemeriksaan belum selesai" |

## 6. Persyaratan Non-Fungsional (NFR)

- Kinerja: pemeriksaan tidak memperlambat antrean secara berarti.
- Ketepatan: ambang kemiripan ditetapkan saat desain teknis.

## 7. Ketergantungan

- Fitur 01 dan 04.

## 8. Asumsi

- BMTZ menyetujui pemeriksaan tambahan ini.

## 9. Isu Terbuka

- Apakah BMTZ memerlukan pemeriksaan ini dan bagaimana pemeriksaan penerimaan berulang dilakukan sekarang.
- Siapa yang menindaklanjuti bila ada penanda.

## 10. Pertimbangan Masa Depan

- Pembandingan memakai NIK bila tersedia.

## 11. Diagram Alur / Flowchart

![Alur Fitur 12](../../diagram/img/fr-fitur-12.png){ width=100% }

## 12. Metodologi Testing

Pengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.

## 13. Test Scenario (RIGHT-BICEP)

| Unsur | Jika | Maka |
|---|---|---|
| Right | Penerima tercatat "Siti Aminah, Jl. Mawar No. 5"; pemohon baru "Siti Aminah, Jl Mawar 5" masuk antrean | Aplikasi memberi penanda dan menampilkan data yang mirip |
| Inverse | Penanda diberikan lalu ditandai "bukan duplikasi" disertai alasan | Penanda hilang dari antrean dan alasan tercatat |
| Cross-check | Lihat bagian 15 | Lihat bagian 15 |
| Boundary | Lihat bagian 14 | Lihat bagian 14 |
| Error | Pemohon yang tidak mirip penerima mana pun masuk antrean | Tidak ada penanda |
| Error | Pemeriksaan gagal karena gangguan | Pemohon masuk antrean dengan penanda "pemeriksaan belum selesai" |
| Performance | Respons dan beban normal | Batas waktu menunggu konfirmasi BMTZ |

## 14. Boundary Value Testing

| Kolom | Nilai uji | Hasil yang diharapkan |
|---|---|---|
| Kemiripan | tepat di ambang | Diberi penanda (ambang ditetapkan saat desain teknis) |
| Kemiripan | sedikit di bawah ambang | Tidak diberi penanda |

## 15. Cross Check Using Other Means

| Cara pemeriksaan | Hasil yang diharapkan |
|---|---|
| Hasil penanda dibandingkan penilaian petugas BMTZ atas sampel data | Sebagian besar kasus sama; selisih dibahas |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Daftar Hal yang Perlu Dikonfirmasi

**Fitur 01 - Pendataan pemohon**

- Kolom wajib sesuai formulir BMTZ yang berlaku.
- Daftar dan nama kategori bantuan.
- Apakah NIK wajib untuk semua pemohon perorangan.

**Fitur 02 - Unggah dokumen pendukung**

- Daftar dokumen wajib untuk tiap jenis bantuan.
- Batas ukuran dan format berkas.
- Apakah berkas lama perlu disimpan saat diganti.

**Fitur 03 - Pencatatan hasil asesmen**

- Tahapan asesmen dan indikator yang dipakai BMTZ.
- Apakah asesmen berupa kunjungan, wawancara, atau penilaian berkas.
- Siapa yang boleh mengisi hasil asesmen.

**Fitur 04 - Penetapan kelayakan dan golongan**

- Siapa pihak berwenang yang memutuskan dan siapa yang menyetujui penyaluran.
- Daftar golongan asnaf yang dipakai.
- Apakah keputusan satu tahap atau berjenjang.

**Fitur 05 - Pencarian, filter, dan rekap**

- Bentuk dan format laporan yang dibutuhkan.
- Apakah laporan perlu diunduh (Excel atau PDF).
- Satuan periode: bulan, triwulan, atau tahun.

**Fitur 06 - Hak akses menurut peran**

- Peran apa saja yang ada di BMTZ dan hak masing-masing.
- Apakah akses dibatasi per wilayah atau per program.
- Siapa yang boleh membuka dokumen KTP dan SKTM.

**Fitur 07 - Pengelolaan akun dan peran**

- Siapa Admin di pihak BMTZ.
- Aturan kata sandi dan masa berlaku sesi.
- Apakah pengelolaan akun lintas modul dipegang owner pada menu Pengaturan sehingga fitur ini dipindah ke FR umum.

**Fitur 08 - Pencatatan nominal dan tujuan bantuan**

- Apakah pencatatan nominal ada di aplikasi ini atau di modul penyaluran bantuan.
- Apakah ada bantuan berupa barang atau pembayaran langsung ke pihak lain.
- Apakah satu pemohon dapat menerima bantuan lebih dari sekali.

**Fitur 09 - Dokumentasi kuitansi**

- Format kuitansi yang dipakai BMTZ.
- Jumlah lembar atau salinan yang diunggah.
- Apakah berkas lama perlu disimpan saat diganti.

**Fitur 10 - Catatan akses data**

- Apakah seluruh akses dicatat atau hanya pembukaan dokumen.
- Berapa lama catatan disimpan.
- Apakah fitur ini diperlukan.

**Fitur 11 - Berbagi data dengan modul lain**

- Bagian aplikasi BMTZ mana saja yang memerlukan data penerima ini.
- Data apa yang dibutuhkan modul penyaluran dan pelaporan, serta seberapa sering.
- Batas pencatatan nominal antara aplikasi ini dan modul penyaluran.

**Fitur 12 - Penanda kemungkinan penerimaan ganda (usulan tim)**

- Apakah BMTZ memerlukan pemeriksaan ini dan bagaimana pemeriksaan penerimaan berulang dilakukan sekarang.
- Siapa yang menindaklanjuti bila ada penanda.

