# FR-VKPM-09 Masa berlaku status kelayakan dan verifikasi ulang

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (masa berlaku dan penjadwalan verifikasi ulang) |
| Aktor | Pihak berwenang; petugas verifikasi |
| Deskripsi | Setiap status "Layak" memiliki tanggal mulai dan tanggal berakhir. Sistem menampilkan daftar penerima yang mendekati atau melewati tanggal berakhir, dan petugas menugaskan survei ulang lewat FR-VKPM-01. Penerima yang melewati tanggal berakhir tanpa verifikasi ulang berstatus "Perlu verifikasi ulang". Lama berlaku menunggu konfirmasi BMTZ (usulan awal 12 bulan, peringatan 30 hari). |
| Task proses | T-08 |

**Diagram alur**

![Alur FR-VKPM-09](../vkpm/diagram/img/fr-fitur-09.png){height=5in}

**Acceptance criteria**

- **Given** keputusan "Layak" disimpan pada 10/11/2026 dengan lama berlaku 12 bulan, **When** tanggal berakhir dihitung, **Then** tanggal berakhir adalah 10/11/2027.
- **Given** penerima berlaku sampai 05/12/2026 dan peringatan 30 hari, **When** tanggal hari ini 18/11/2026, **Then** penerima tampil pada daftar jatuh tempo.
- **Given** tanggal berakhir telah lewat tanpa verifikasi ulang, **When** hari berganti, **Then** status menjadi "Perlu verifikasi ulang".
- **Given** survei ulang ditugaskan dan keputusan baru "Layak" disimpan, **When** tanggal berakhir dihitung ulang, **Then** masa berlaku baru dihitung dari keputusan baru.

**Mockup**

![Masa berlaku dan verifikasi ulang](../vkpm/img/vkpm-09-verifikasi-ulang.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Kartu jatuh tempo | Angka | Jumlah jatuh tempo dan sudah lewat |
| Tabel masa berlaku | Tabel | Penerima, mulai, berakhir, status |
| Tugaskan survei ulang | Tautan | Membuka FR-VKPM-01 |
| Pengaturan masa berlaku | Formulir | Lama berlaku dan peringatan |

Pesan galat: "Lama berlaku harus 1 sampai 60 bulan."

**Test Scenario ringkas** (TS-VKPM-09; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-09 - Masa berlaku status kelayakan dan verifikasi ulang`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Layak 12 bulan dari 10/11/2026 | Berakhir 10/11/2027 |
| Benar (Right) | Tanggal berakhir terlewati | Status "Perlu verifikasi ulang" |
| Kebalikan (Inverse) | Verifikasi ulang selesai | Masa berlaku baru; riwayat lama tersimpan |
| Batas (Boundary) | Lama berlaku: 1 bulan | Diterima |
| Batas (Boundary) | Lama berlaku: 0 bulan | Ditolak |
| Batas (Boundary) | Lama berlaku: 61 bulan | Ditolak |
| Batas (Boundary) | Hari jatuh tempo tepat | Tampil sebagai jatuh tempo |
| Silang (Cross-check) | Jumlah "Perlu verifikasi ulang" di rekap dibandingkan daftar | Sama |

