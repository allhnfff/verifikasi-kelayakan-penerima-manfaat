# FR-VKPM-04 Pengelolaan kriteria kelayakan tertulis

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (kriteria tertulis) |
| Aktor | Pihak berwenang |
| Deskripsi | Kriteria kelayakan tertulis BMTZ disimpan sebagai data, bukan di kode program. Perubahan kriteria menerbitkan versi baru; penilaian lama tetap mengacu ke versi saat dinilai. Isi kriteria menunggu BMTZ. |
| Task proses | T-04 |

**Diagram alur**

![Alur FR-VKPM-04](../vkpm/diagram/img/fr-fitur-04.png){height=5in}

**Acceptance criteria**

- **Given** kriteria versi 1 berlaku, **When** pihak berwenang menerbitkan versi 2, **Then** penilaian berikutnya memakai versi 2 dan penilaian lama tetap mengacu ke versi 1.
- **Given** kode kriteria sudah dipakai pada versi yang sama, **When** pihak berwenang menyimpan, **Then** sistem menolak dan meminta kode lain.
- **Given** pengguna bukan pihak berwenang, **When** mencoba mengubah kriteria, **Then** sistem menolak dengan 403.

**Mockup**

![Kriteria kelayakan](../vkpm/img/vkpm-04-kriteria.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Daftar kriteria | Tabel | Kode, uraian, jenis jawaban, wajib dinilai |
| Tambah kriteria | Tombol | Membuka formulir |
| Terbitkan versi baru | Tombol | Mengunci versi dan memberlakukannya untuk penilaian baru |

Pesan galat: "Kode kriteria sudah dipakai."; "Uraian wajib diisi."

**Test Scenario ringkas** (TS-VKPM-04; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-04 - Pengelolaan kriteria kelayakan tertulis`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Menerbitkan versi baru | Versi baru berlaku; riwayat versi lama tetap |
| Kebalikan (Inverse) | Versi baru dibuka kembali | Seluruh kriteria sama |
| Batas (Boundary) | Kode: 2 karakter | Diterima |
| Batas (Boundary) | Kode: 11 karakter | Ditolak |
| Batas (Boundary) | Uraian: kosong | Ditolak |
| Silang (Cross-check) | Penilaian lama dibandingkan versi kriteria yang tercatat | Sama |

