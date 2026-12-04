# FR-VKPM-05 Penilaian kelayakan menurut kriteria

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 |
| Aktor | Petugas verifikasi |
| Deskripsi | Petugas menilai pemohon pada setiap kriteria versi berlaku (memenuhi, tidak memenuhi, atau tidak dapat dinilai) berdasarkan hasil survei, dan menulis catatan. Sistem menampilkan ringkasan jumlah kriteria yang terpenuhi, tetapi tidak menetapkan kelayakan. |
| Task proses | T-04 |

**Diagram alur**

![Alur FR-VKPM-05](../vkpm/diagram/img/fr-fitur-05.png){height=5in}

**Acceptance criteria**

- **Given** pemohon berstatus "Survei selesai", **When** petugas menilai seluruh kriteria wajib dan menyimpan dengan catatan, **Then** penilaian tersimpan beserta versi kriteria, penilai, dan waktu.
- **Given** ada kriteria wajib belum dinilai, **When** petugas menyimpan, **Then** sistem menolak dan menyebut kriteria yang kurang.
- **Given** seluruh kriteria terpenuhi, **When** petugas menyimpan, **Then** status tidak berubah menjadi "Layak"; keputusan tetap di tangan pihak berwenang.

**Mockup**

![Penilaian kelayakan](../vkpm/img/vkpm-05-penilaian.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Ringkasan hasil survei | Kartu baca saja | Dari FR-VKPM-02 |
| Kriteria versi berlaku | Pilihan per baris | Memenuhi, tidak memenuhi, tidak dapat dinilai |
| Ringkasan | Teks | Jumlah kriteria terpenuhi; bukan keputusan |
| Catatan penilai | Kolom teks | Wajib |
| Simpan penilaian | Tombol | Menyimpan penilaian |

Pesan galat: "Nilai kriteria KR-01."; "Catatan wajib diisi."

**Test Scenario ringkas** (TS-VKPM-05; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-05 - Penilaian kelayakan menurut kriteria`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Seluruh kriteria dinilai dengan catatan | Tersimpan |
| Benar (Right) | Seluruh kriteria memenuhi | Status tidak otomatis "Layak" |
| Kebalikan (Inverse) | Penilaian disimpan lalu dibuka kembali | Seluruh isian sama |
| Batas (Boundary) | Satu kriteria wajib kosong | Ditolak |
| Batas (Boundary) | Catatan: kosong | Ditolak |
| Silang (Cross-check) | Ringkasan "2 dari 3" dibandingkan baris yang dinilai | Sama |

