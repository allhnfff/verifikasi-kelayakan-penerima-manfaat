# TS-VKPM-08 Test Scenario Pencatatan keberatan atas keputusan (FR-VKPM-08)

Status: DRAF. Dasar: acceptance criteria dan test scenario ringkas di SRS 3.2.2. Kolom "Hasil aktual" dan "Status uji" diisi saat pengujian. Data uji: data sintetis.

| ID | Teknik | Skenario | Hasil diharapkan | Hasil aktual | Status uji |
|---|---|---|---|---|---|
| TS-VKPM-08-01 | Benar (Right) | Keberatan dicatat lalu putusan diubah | Keputusan baru berlaku; lama jadi riwayat | | Belum diuji |
| TS-VKPM-08-02 | Benar (Right) | Keberatan dicatat lalu putusan dipertahankan | Status semula; hasil tinjauan tercatat | | Belum diuji |
| TS-VKPM-08-03 | Kebalikan (Inverse) | Keputusan lama dibuka setelah diubah | Tetap dapat dilihat | | Belum diuji |
| TS-VKPM-08-04 | Batas (Boundary) | Alasan: kosong | Ditolak | | Belum diuji |
| TS-VKPM-08-05 | Batas (Boundary) | Tanggal diterima: besok | Ditolak | | Belum diuji |
| TS-VKPM-08-06 | Batas (Boundary) | Keberatan setelah batas waktu | Peringatan tampil (menunggu batas dari BMTZ) | | Belum diuji |
| TS-VKPM-08-07 | Silang (Cross-check) | Jumlah keberatan di rekap dibandingkan daftar | Sama | | Belum diuji |
