# FR-VKPM-11 Peran, hak akses menurut wilayah, dan catatan akses

| Atribut | Isi |
|---|---|
| Prioritas | Must (peran dan akses); Should (catatan akses) |
| Sumber | Lembar pendaftaran (RBAC; tabel peran milik subsistem; TOTP) |
| Aktor | Admin |
| Deskripsi | Admin mengelola akun Google, peran, dan status. Hak akses diperiksa di server: pendamping hanya membuka penerima di wilayah pendampingannya (dibaca dari Kelompok 9), peran lain menurut tabel peran subsistem. Staf wajib memakai TOTP. Setiap pembukaan data penerima dicatat (siapa, data siapa, kapan). |
| Task proses | T-01 sampai T-09 |

**Diagram alur**

![Alur FR-VKPM-11](../vkpm/diagram/img/fr-fitur-11.png){height=5in}

**Acceptance criteria**

- **Given** pendamping dengan wilayah Kec. Contoh, **When** pendamping membuka penerima di Kec. Lain lewat tautan langsung, **Then** sistem menolak dengan 403.
- **Given** Admin menambah akun dan peran, **When** Admin menyimpan, **Then** akun dapat login dan hanya melihat menu perannya.
- **Given** pengguna membuka data penerima, **When** Admin melihat catatan akses, **Then** tampil pengguna, penerima, dan waktu.

**Mockup**

![Peran dan wilayah](../vkpm/img/vkpm-11-peran.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Daftar akun | Tabel | Akun Google, peran, wilayah, TOTP, status |
| Tambah akun | Formulir | Akun Google dan peran |
| Wilayah | Kolom baca saja | Dibaca dari Kelompok 9 |
| Catatan akses | Tab | Siapa membuka data siapa dan kapan; tidak dapat diubah |

Pesan galat: "Akun Google tidak valid atau sudah terdaftar."; "Pilih peran."

**Test Scenario ringkas** (TS-VKPM-11; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-11 - Peran, hak akses menurut wilayah, dan catatan akses`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Pendamping membuka penerima di wilayahnya | Berhasil |
| Benar (Right) | Pendamping memanggil endpoint peran tinggi langsung | 403 |
| Batas (Boundary) | Wilayah pendamping habis hari ini | Akses sampai akhir hari (menunggu konfirmasi) |
| Batas (Boundary) | Akun nonaktif | Login ditolak |
| Silang (Cross-check) | Catatan akses dibandingkan aksi yang dilakukan pada uji | Sama |

