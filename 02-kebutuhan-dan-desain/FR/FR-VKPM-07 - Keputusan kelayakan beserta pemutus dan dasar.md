# FR-VKPM-07 Keputusan kelayakan beserta pemutus dan dasar

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10; Berita Acara modul K8 |
| Aktor | Pihak berwenang |
| Deskripsi | Pihak berwenang menetapkan layak atau tidak layak beserta dasar keputusan dan, bila layak, kategori bantuan. Sistem mencatat pemutus dan waktu, tidak menetapkan kelayakan secara otomatis. Pemisahan penilai dan pemutus tidak dimasukkan sebagai kebutuhan; dicatat sebagai kandidat CR-01 (5.4). |
| Task proses | T-05 |

**Diagram alur**

![Alur FR-VKPM-07](../vkpm/diagram/img/fr-fitur-07.png){height=5in}

**Acceptance criteria**

- **Given** pemohon berstatus "Dinilai", **When** pihak berwenang memilih "Layak", mengisi dasar, dan kategori "Pendidikan", **Then** status menjadi "Layak" dan putusan, dasar, kategori, pemutus, dan waktu tersimpan.
- **Given** pemohon berstatus "Dinilai" dan seluruh kriteria terpenuhi, **When** tidak ada pihak berwenang yang memutuskan, **Then** status tidak berubah.
- **Given** pihak berwenang memilih "Tidak layak" tanpa dasar, **When** menyimpan, **Then** sistem menolak dan meminta dasar.

**Mockup**

![Putuskan kelayakan](../vkpm/img/vkpm-07-keputusan.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Penilaian, Survei | Kartu baca saja | Hanya peran berwenang |
| Putusan, Kategori bantuan, Dasar keputusan | Pilihan dan kolom | Dasar wajib; kategori wajib bila layak |
| Simpan keputusan | Tombol | Mencatat putusan, pemutus, dan waktu |

Pesan galat: "Pilih putusan."; "Dasar keputusan wajib diisi."

**Test Scenario ringkas** (TS-VKPM-07; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-07 - Keputusan kelayakan beserta pemutus dan dasar`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Putusan "Layak" dengan dasar dan kategori | Status "Layak"; semua data tersimpan |
| Benar (Right) | Seluruh kriteria terpenuhi tanpa keputusan | Status tetap "Dinilai" |
| Kebalikan (Inverse) | Putusan diubah menjadi "Tidak layak" lewat tinjauan keberatan | Kedua putusan tercatat, yang terbaru berlaku |
| Batas (Boundary) | Dasar: kosong | Ditolak |
| Batas (Boundary) | Dasar: 500 karakter | Diterima |
| Batas (Boundary) | Dasar: 501 karakter | Ditolak |
| Silang (Cross-check) | Jumlah "Layak" di rekap dibandingkan daftar | Sama |

