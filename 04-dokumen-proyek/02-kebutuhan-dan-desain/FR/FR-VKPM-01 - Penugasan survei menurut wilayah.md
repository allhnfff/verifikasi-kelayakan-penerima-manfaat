# FR-VKPM-01 Penugasan survei menurut wilayah

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10; Berita Acara modul K8 |
| Aktor | Petugas verifikasi |
| Deskripsi | Petugas menugaskan kunjungan survei atas pemohon terdata kepada pendamping yang wilayah pendampingannya mencakup wilayah pemohon. Wilayah pendampingan dibaca dari Kelompok 9; subsistem ini tidak menetapkannya. |
| Task proses | T-01 |

**Diagram alur**

![Alur FR-VKPM-01](../vkpm/diagram/img/fr-fitur-01.png){height=5in}

**Acceptance criteria**

- **Given** pemohon di Kec. Contoh dan pendamping dengan wilayah Kec. Contoh yang masih berlaku, **When** petugas menugaskan survei dengan tanggal kunjungan, **Then** status pemohon menjadi "Ditugaskan" dan tugas muncul di daftar pendamping tersebut.
- **Given** pendamping dengan wilayah di kecamatan lain, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.
- **Given** pendamping yang masa berlaku wilayahnya sudah habis, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.

**Mockup**

![Tugaskan survei](../vkpm/img/vkpm-01-penugasan.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Data calon penerima | Kartu baca saja | Dari Kelompok 9; tidak dapat diubah |
| Pendamping | Pilihan | Hanya pendamping dengan wilayah berlaku dan mencakup pemohon |
| Tanggal kunjungan | Tanggal | Tidak boleh sebelum hari ini |
| Tugaskan survei | Tombol | Mengubah status menjadi Ditugaskan |

Pesan galat: "Pilih pendamping."; "Tanggal kunjungan tidak boleh sebelum hari ini."

**Test Scenario ringkas** (TS-VKPM-01; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-01 - Penugasan survei menurut wilayah`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Menugaskan pemohon Kec. Contoh ke pendamping Kec. Contoh | Status "Ditugaskan"; tugas muncul di pendamping |
| Benar (Right) | Pendamping luar wilayah dicari | Tidak tampil |
| Kebalikan (Inverse) | Penugasan diubah ke pendamping lain, lalu dilihat riwayatnya | Penugasan lama tercatat, yang baru berlaku |
| Batas (Boundary) | Tanggal kunjungan: hari ini | Diterima |
| Batas (Boundary) | Tanggal kunjungan: kemarin | Ditolak |
| Batas (Boundary) | Wilayah pendamping berakhir hari ini | Masih tampil hari itu, tidak tampil keesokan harinya (menunggu konfirmasi) |
| Silang (Cross-check) | Jumlah "Ditugaskan" di rekap dibandingkan daftar tugas pendamping | Sama |

