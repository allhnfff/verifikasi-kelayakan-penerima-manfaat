# TS-VKPM-12 Test Scenario Layanan data untuk Kelompok 9 dan Kelompok 12 (FR-VKPM-12)

Status: DRAF. Dasar: acceptance criteria dan test scenario ringkas di SRS 3.2.2. Kolom "Hasil aktual" dan "Status uji" diisi saat pengujian. Data uji: data sintetis.

| ID | Teknik | Skenario | Hasil diharapkan | Hasil aktual | Status uji |
|---|---|---|---|---|---|
| TS-VKPM-12-01 | Benar (Right) | Rekap per asnaf dan wilayah dipanggil | Jumlah sesuai data; tanpa identitas | | Belum diuji |
| TS-VKPM-12-02 | Benar (Right) | Status penerima dipanggil Kelompok 9 | Status sesuai keputusan terakhir | | Belum diuji |
| TS-VKPM-12-03 | Batas (Boundary) | Periode tidak valid | 400 | | Belum diuji |
| TS-VKPM-12-04 | Batas (Boundary) | Kredensial salah | 401 atau 403 | | Belum diuji |
| TS-VKPM-12-05 | Silang (Cross-check) | Jumlah rekap API dibandingkan rekap layar (FR-VKPM-10) | Sama | | Belum diuji |
