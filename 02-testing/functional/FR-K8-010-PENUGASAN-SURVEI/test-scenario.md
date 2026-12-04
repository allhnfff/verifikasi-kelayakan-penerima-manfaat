# TS-K8-010 Test Scenario Penugasan survei menurut wilayah (FR-K8-010)

Status: DRAF. Di SRS v2.0 bernama TS-VKPM-01 (FR-VKPM-01). Dasar: acceptance criteria dan test scenario ringkas di SRS 3.2.2. Kolom "Hasil aktual" dan "Status uji" diisi saat pengujian. Data uji: data sintetis.

| ID | Teknik | Skenario | Hasil diharapkan | Hasil aktual | Status uji |
|---|---|---|---|---|---|
| TS-K8-010-01 | Benar (Right) | Menugaskan pemohon Kec. Contoh ke pendamping Kec. Contoh | Status "Ditugaskan"; tugas muncul di pendamping | | Belum diuji |
| TS-K8-010-02 | Benar (Right) | Pendamping luar wilayah dicari | Tidak tampil | | Belum diuji |
| TS-K8-010-03 | Kebalikan (Inverse) | Penugasan diubah ke pendamping lain, lalu dilihat riwayatnya | Penugasan lama tercatat, yang baru berlaku | | Belum diuji |
| TS-K8-010-04 | Batas (Boundary) | Tanggal kunjungan: hari ini | Diterima | | Belum diuji |
| TS-K8-010-05 | Batas (Boundary) | Tanggal kunjungan: kemarin | Ditolak | | Belum diuji |
| TS-K8-010-06 | Batas (Boundary) | Wilayah pendamping berakhir hari ini | Masih tampil hari itu, tidak tampil keesokan harinya (menunggu konfirmasi) | | Belum diuji |
| TS-K8-010-07 | Silang (Cross-check) | Jumlah "Ditugaskan" di rekap dibandingkan daftar tugas pendamping | Sama | | Belum diuji |
