# FR-VKPM-06 Penggolongan menurut delapan asnaf

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (delapan asnaf untuk dana zakat) |
| Aktor | Petugas verifikasi |
| Deskripsi | Untuk penerima yang direncanakan menerima dana zakat, petugas memilih satu dari delapan golongan asnaf (fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, ibnu sabil) dan menulis dasarnya. Untuk dana infak atau sedekah, asnaf tidak diisi. Daftar asnaf yang dipakai BMTZ menunggu konfirmasi. |
| Task proses | T-04 |

**Diagram alur**

![Alur FR-VKPM-06](../vkpm/diagram/img/fr-fitur-06.png){height=5in}

**Acceptance criteria**

- **Given** sumber dana zakat, **When** petugas memilih asnaf "Miskin" dan menulis dasarnya, **Then** penggolongan tersimpan dan status menjadi "Dinilai".
- **Given** sumber dana zakat, **When** petugas menyimpan tanpa asnaf, **Then** sistem menolak dan meminta asnaf.
- **Given** sumber dana infak, **When** petugas menyimpan tanpa asnaf, **Then** sistem menerima.

**Mockup**

![Penggolongan asnaf](../vkpm/img/vkpm-06-asnaf.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Sumber dana | Pilihan | Zakat, infak, sedekah |
| Golongan asnaf | Pilihan | Delapan golongan; wajib bila zakat |
| Dasar penggolongan | Kolom teks | Wajib bila zakat |
| Simpan golongan | Tombol | Menyimpan |

Pesan galat: "Pilih golongan asnaf."; "Dasar wajib diisi."

**Test Scenario ringkas** (TS-VKPM-06; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-06 - Penggolongan menurut delapan asnaf`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Zakat dengan asnaf Miskin | Tersimpan |
| Benar (Right) | Infak tanpa asnaf | Diterima |
| Batas (Boundary) | Zakat tanpa asnaf | Ditolak |
| Batas (Boundary) | Zakat dengan dua asnaf | Hanya satu yang dapat dipilih |
| Batas (Boundary) | Dasar: kosong pada zakat | Ditolak |
| Silang (Cross-check) | Jumlah per asnaf di rekap dibandingkan jumlah di daftar | Sama |

