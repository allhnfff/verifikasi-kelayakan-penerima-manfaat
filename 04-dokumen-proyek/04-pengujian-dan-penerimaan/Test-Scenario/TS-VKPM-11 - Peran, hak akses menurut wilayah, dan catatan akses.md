# TS-VKPM-11 Test Scenario Peran, hak akses menurut wilayah, dan catatan akses (FR-VKPM-11)

Status: DRAF. Dasar: acceptance criteria dan test scenario ringkas di SRS 3.2.2. Kolom "Hasil aktual" dan "Status uji" diisi saat pengujian. Data uji: data sintetis.

| ID | Teknik | Skenario | Hasil diharapkan | Hasil aktual | Status uji |
|---|---|---|---|---|---|
| TS-VKPM-11-01 | Benar (Right) | Pendamping membuka penerima di wilayahnya | Berhasil | | Belum diuji |
| TS-VKPM-11-02 | Benar (Right) | Pendamping memanggil endpoint peran tinggi langsung | 403 | | Belum diuji |
| TS-VKPM-11-03 | Batas (Boundary) | Wilayah pendamping habis hari ini | Akses sampai akhir hari (menunggu konfirmasi) | | Belum diuji |
| TS-VKPM-11-04 | Batas (Boundary) | Akun nonaktif | Login ditolak | | Belum diuji |
| TS-VKPM-11-05 | Silang (Cross-check) | Catatan akses dibandingkan aksi yang dilakukan pada uji | Sama | | Belum diuji |
