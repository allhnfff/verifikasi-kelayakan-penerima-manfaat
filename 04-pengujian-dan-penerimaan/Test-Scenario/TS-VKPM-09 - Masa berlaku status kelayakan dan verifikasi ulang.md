# TS-VKPM-09 Test Scenario Masa berlaku status kelayakan dan verifikasi ulang (FR-VKPM-09)

Status: DRAF. Dasar: acceptance criteria dan test scenario ringkas di SRS 3.2.2. Kolom "Hasil aktual" dan "Status uji" diisi saat pengujian. Data uji: data sintetis.

| ID | Teknik | Skenario | Hasil diharapkan | Hasil aktual | Status uji |
|---|---|---|---|---|---|
| TS-VKPM-09-01 | Benar (Right) | Layak 12 bulan dari 10/11/2026 | Berakhir 10/11/2027 | | Belum diuji |
| TS-VKPM-09-02 | Benar (Right) | Tanggal berakhir terlewati | Status "Perlu verifikasi ulang" | | Belum diuji |
| TS-VKPM-09-03 | Kebalikan (Inverse) | Verifikasi ulang selesai | Masa berlaku baru; riwayat lama tersimpan | | Belum diuji |
| TS-VKPM-09-04 | Batas (Boundary) | Lama berlaku: 1 bulan | Diterima | | Belum diuji |
| TS-VKPM-09-05 | Batas (Boundary) | Lama berlaku: 0 bulan | Ditolak | | Belum diuji |
| TS-VKPM-09-06 | Batas (Boundary) | Lama berlaku: 61 bulan | Ditolak | | Belum diuji |
| TS-VKPM-09-07 | Batas (Boundary) | Hari jatuh tempo tepat | Tampil sebagai jatuh tempo | | Belum diuji |
| TS-VKPM-09-08 | Silang (Cross-check) | Jumlah "Perlu verifikasi ulang" di rekap dibandingkan daftar | Sama | | Belum diuji |
