# FR-VKPM-10 Daftar, pencarian, dan rekap verifikasi

| Atribut | Isi |
|---|---|
| Prioritas | Should |
| Sumber | Pertemuan klien (pencarian dan rekap); lembar pendaftaran |
| Aktor | Petugas verifikasi; pihak berwenang |
| Deskripsi | Pengguna mencari dan menyaring penerima menurut nama, wilayah, status, asnaf, dan periode, serta melihat rekap jumlah per status dan per asnaf. Hasil dibatasi menurut peran dan wilayah. |
| Task proses | Semua |

**Diagram alur**

![Alur FR-VKPM-10](../vkpm/diagram/img/fr-fitur-10.png){height=5in}

**Acceptance criteria**

- **Given** data terdapat 48 penerima, **When** pengguna menyaring menurut wilayah dan status, **Then** sistem menampilkan hanya yang cocok beserta jumlahnya.
- **Given** periode dengan tanggal akhir sebelum tanggal awal, **When** pengguna menyaring, **Then** sistem menolak dan menjelaskan.
- **Given** pendamping membuka daftar, **When** pendamping mencari penerima di luar wilayahnya, **Then** sistem tidak menampilkan hasil.

**Mockup**

![Daftar dan rekap verifikasi](../vkpm/img/vkpm-10-rekap.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Cari, Wilayah, Status, Periode | Kolom dan pilihan | Menyaring daftar dan rekap |
| Kartu status | Angka | Jumlah per status |
| Layak per asnaf | Angka | Jumlah per asnaf |
| Tabel | Tabel | Nama, wilayah, pendamping, status |

Pesan galat: "Tanggal akhir tidak boleh sebelum tanggal awal."; "Tidak ada data."

**Test Scenario ringkas** (TS-VKPM-10; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-10 - Daftar, pencarian, dan rekap verifikasi`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Filter wilayah dan status | Hanya yang cocok tampil |
| Kebalikan (Inverse) | Filter dilepas | Seluruh data kembali |
| Batas (Boundary) | Periode satu hari | Diterima |
| Batas (Boundary) | Akhir sebelum awal | Ditolak |
| Batas (Boundary) | Kata kunci 100 karakter | Diterima |
| Silang (Cross-check) | Jumlah rekap dibandingkan jumlah baris tabel | Sama |

