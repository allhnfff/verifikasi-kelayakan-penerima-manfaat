# FR-VKPM-08 Pencatatan keberatan atas keputusan

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (pencatatan keberatan) |
| Aktor | Petugas verifikasi; pihak berwenang |
| Deskripsi | Penerima manfaat dapat menyampaikan keberatan atas keputusan kepada BMTZ. Petugas mencatat keberatan (tanggal, cara penerimaan, alasan), lalu pihak berwenang meninjau dan memilih hasil. Keputusan lama tidak dihapus. Batas waktu pengajuan dan jalur tinjauan menunggu konfirmasi BMTZ. |
| Task proses | T-07 |

**Diagram alur**

![Alur FR-VKPM-08](../vkpm/diagram/img/fr-fitur-08.png){height=5in}

**Acceptance criteria**

- **Given** keputusan "Tidak layak" sudah tersimpan, **When** petugas mencatat keberatan dengan alasan, **Then** status menjadi "Keberatan diajukan" dan keputusan lama tetap tersimpan.
- **Given** keberatan diajukan, **When** peninjau memilih "Putusan diubah" dan membuat keputusan baru, **Then** keputusan baru berlaku dan keputusan lama menjadi riwayat.
- **Given** keberatan diajukan, **When** peninjau memilih "Putusan dipertahankan", **Then** status kembali ke putusan semula dan hasil tinjauan tercatat.

**Mockup**

![Keberatan atas keputusan](../vkpm/img/vkpm-08-keberatan.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Keputusan yang diajukan keberatan | Kartu baca saja | Putusan, tanggal, pemutus, dasar |
| Tanggal diterima, Diterima melalui, Alasan | Kolom | Wajib |
| Peninjau, Hasil tinjauan | Pilihan | Wajib |
| Catat keberatan, Simpan hasil tinjauan | Tombol | Mengubah status dan menulis riwayat |

Pesan galat: "Alasan wajib diisi."; "Pilih hasil tinjauan."

**Test Scenario ringkas** (TS-VKPM-08; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-08 - Pencatatan keberatan atas keputusan`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Keberatan dicatat lalu putusan diubah | Keputusan baru berlaku; lama jadi riwayat |
| Benar (Right) | Keberatan dicatat lalu putusan dipertahankan | Status semula; hasil tinjauan tercatat |
| Kebalikan (Inverse) | Keputusan lama dibuka setelah diubah | Tetap dapat dilihat |
| Batas (Boundary) | Alasan: kosong | Ditolak |
| Batas (Boundary) | Tanggal diterima: besok | Ditolak |
| Batas (Boundary) | Keberatan setelah batas waktu | Peringatan tampil (menunggu batas dari BMTZ) |
| Silang (Cross-check) | Jumlah keberatan di rekap dibandingkan daftar | Sama |

