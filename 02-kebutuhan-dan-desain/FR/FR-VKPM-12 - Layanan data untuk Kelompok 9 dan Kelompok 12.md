# FR-VKPM-12 Layanan data untuk Kelompok 9 dan Kelompok 12

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran (pasangan Kelompok 9; rekap per asnaf dan wilayah ke Kelompok 12); kode wilayah Kemendagri |
| Aktor | Sistem Kelompok 9; sistem Kelompok 12 |
| Deskripsi | Subsistem menyediakan API: (1) status kelayakan penerima beserta masa berlaku untuk Kelompok 9; (2) rekap jumlah penerima per asnaf dan per wilayah, tanpa identitas perseorangan dan memakai kode wilayah administrasi, untuk Kelompok 12, beserta waktu pembaruan. Subsistem juga membaca pemohon dan wilayah pendampingan dari Kelompok 9. Kontrak rinci ada di OpenAPI. |
| Task proses | T-09 |

**Diagram alur**

![Alur FR-VKPM-12](../vkpm/diagram/img/fr-fitur-12.png){height=5in}

**Acceptance criteria**

- **Given** Kelompok 12 memiliki kredensial sah, **When** mengambil rekap per asnaf dan wilayah, **Then** respons memuat jumlah dan waktu pembaruan, tanpa nama, NIK, atau alamat.
- **Given** Kelompok 9 memiliki kredensial sah, **When** mengambil status penerima, **Then** respons memuat status kelayakan, tanggal keputusan, dan masa berlaku.
- **Given** kredensial tidak sah, **When** memanggil API, **Then** sistem menjawab 401 atau 403.

**Test Scenario ringkas** (TS-VKPM-12; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-12 - Layanan data untuk Kelompok 9 dan Kelompok 12`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Rekap per asnaf dan wilayah dipanggil | Jumlah sesuai data; tanpa identitas |
| Benar (Right) | Status penerima dipanggil Kelompok 9 | Status sesuai keputusan terakhir |
| Batas (Boundary) | Periode tidak valid | 400 |
| Batas (Boundary) | Kredensial salah | 401 atau 403 |
| Silang (Cross-check) | Jumlah rekap API dibandingkan rekap layar (FR-VKPM-10) | Sama |

