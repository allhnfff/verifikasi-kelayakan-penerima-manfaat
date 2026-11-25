# TS-VKPM-07 Test Scenario Keputusan kelayakan beserta pemutus dan dasar (FR-VKPM-07)

Status: DRAF. Dasar: acceptance criteria dan test scenario ringkas di SRS 3.2.2. Kolom "Hasil aktual" dan "Status uji" diisi saat pengujian. Data uji: data sintetis.

| ID | Teknik | Skenario | Hasil diharapkan | Hasil aktual | Status uji |
|---|---|---|---|---|---|
| TS-VKPM-07-01 | Benar (Right) | Putusan "Layak" dengan dasar dan kategori | Status "Layak"; semua data tersimpan | | Belum diuji |
| TS-VKPM-07-02 | Benar (Right) | Seluruh kriteria terpenuhi tanpa keputusan | Status tetap "Dinilai" | | Belum diuji |
| TS-VKPM-07-03 | Kebalikan (Inverse) | Putusan diubah menjadi "Tidak layak" lewat tinjauan keberatan | Kedua putusan tercatat, yang terbaru berlaku | | Belum diuji |
| TS-VKPM-07-04 | Batas (Boundary) | Dasar: kosong | Ditolak | | Belum diuji |
| TS-VKPM-07-05 | Batas (Boundary) | Dasar: 500 karakter | Diterima | | Belum diuji |
| TS-VKPM-07-06 | Batas (Boundary) | Dasar: 501 karakter | Ditolak | | Belum diuji |
| TS-VKPM-07-07 | Silang (Cross-check) | Jumlah "Layak" di rekap dibandingkan daftar | Sama | | Belum diuji |
