# Sistem Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia (BMTZ)

Repositori dokumentasi resmi proyek sistem pendataan dan verifikasi penerima manfaat untuk Baitulmal Tazkia (BMTZ) — **Proyek 8 (Kelompok 10)**.

Setelah Berita Acara BMT-KKS-001 (12 November 2026), modul ini dibagi menjadi Kelompok 9 (Pendataan Penerima Manfaat) dan Kelompok 10 (Verifikasi Kelayakan Penerima Manfaat). Dokumen di repositori ini mencakup lingkup **Kelompok 10**: penugasan survei menurut wilayah pendampingan, pencatatan hasil survei beserta foto (dengan izin) termasuk saat tanpa koneksi, penilaian menurut kriteria tertulis, penggolongan delapan asnaf, keputusan kelayakan beserta pemutus dan dasarnya, pencatatan keberatan, masa berlaku status dan verifikasi ulang, serta layanan data untuk Kelompok 9 dan Kelompok 12.

---

## Ringkasan Proyek & Penilaian

- **Proyek**: Proyek 8 — Pendataan dan Verifikasi Penerima Manfaat (Modul Penyaluran dan Donatur)
- **Kelompok**: 10
- **Standar Dokumentasi**: ISO/IEC/IEEE 29148:2018 (Systems and software engineering — Life cycle processes — Requirements engineering)
- **Dosen Pembimbing**: Pak Endy (Endy Muhardin, S.T., M.E.)
- **Penanggung Jawab Dokumentasi (Technical Writer)**: Muhamad Muslim Al Hanif
- **Cakupan dokumen terkini**: Kelompok 10 — Verifikasi Kelayakan Penerima Manfaat. Panduan isi paket: [README-vkpm.md](04-dokumen-proyek/README-vkpm.md)

---

## Navigasi Dokumen Utama

Seluruh artefak dokumen kebutuhan dan pengujian telah disusun terstruktur pada masing-masing tahapan:

### 0. Requirement per FR (format arahan Pak Endy)
Satu folder per FR berisi `bpmn.xml`, `user-story.md`, `field-validation.md`, dan `ui-mockup/`. Test scenario ditaruh terpisah per FR.
- [Folder requirement per FR](01-requirements/functional/)
- [Folder test scenario per FR](02-testing/functional/)
- [FR-K8-010 Penugasan survei menurut wilayah](01-requirements/functional/FR-K8-010-PENUGASAN-SURVEI/user-story.md) (contoh format, draf)
- Padanan nomor FR lama (FR-VKPM) dan baru (FR-K8): lihat bagian [Padanan Nomor FR](#padanan-nomor-fr) di bawah

### 1. Dokumen Kebutuhan Perangkat Lunak (SRS & FR)
Tahap kebutuhan dan spesifikasi teknis sesuai standar ISO/IEC/IEEE 29148:
- **Software Requirements Specification (SRS v2.0, draf)**:
  - [Dokumen Sumber SRS (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/sumber/srs-vkpm.md)
  - [Dokumen SRS Format Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/SRS_Verifikasi_Kelayakan_Penerima_Manfaat_v2.0.docx) | [PDF](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/SRS_Verifikasi_Kelayakan_Penerima_Manfaat_v2.0.pdf)
- **Matriks Penelusuran Kebutuhan (Traceability Matrix / RTM)**:
  - [Penelusuran FR (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/sumber/docs/penelusuran-fr.md) | [Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/penelusuran-fr.docx) | [PDF](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/penelusuran-fr.pdf)
- **Software Architecture Document (SAD v0.1, draf)**:
  - [Dokumen SAD (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/sad-arsitektur/sad_kelompok_10_verifikasi_kelayakan_penerima_manfaat.md) | [Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/sad-arsitektur/SAD%20Kelompok%2010%20-%20Verifikasi%20Kelayakan%20Penerima%20Manfaat.md.docx)
- **Rincian Kebutuhan Fungsional (FR-VKPM-01 s.d. 12)**:
  - [Folder FR per fitur (format lama)](04-dokumen-proyek/02-kebutuhan-dan-desain/FR/)
  - [Daftar dan Rincian FR Lengkap (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/sumber/docs/klien/fr-lengkap.md) | [Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/fr-lengkap.docx) | [PDF](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/fr-lengkap.pdf)
  - [Rincian FR per Fitur (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/sumber/docs/klien/fr-rinci-fitur.md) | [Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/fr-rinci-fitur.docx) | [PDF](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/fr-rinci-fitur.pdf)
  - [Daftar Ringkas Fitur (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/sumber/docs/klien/daftar-fitur.md) | [Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/daftar-fitur.docx) | [PDF](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/daftar-fitur.pdf)
- **Use Case & Wireframe**:
  - [Use Case Lengkap (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/sumber/docs/klien/uc-lengkap.md) | [Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/uc-lengkap.docx) | [PDF](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/uc-lengkap.pdf)
  - [Desain UI & Wireframe (Markdown)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/sumber/docs/klien/ui-mockup.md) | [Word (.docx)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/ui-mockup.docx) | [PDF](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/output/ui-mockup.pdf)
  - [Wireframe (HTML, PNG, SVG)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/Wireframe/)
  - [Diagram Alur & Arsitektur (Mermaid & Image)](04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm/diagram/)

### 2. Dokumen Inisiasi & Analisis Bisnis (BRS)
- [Business Requirements Specification (BRS v1.0)](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/sumber/brs-vkpm.md) | [Word (.docx)](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/output/BRS_VKPM_v1.0.docx) | [PDF](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/output/BRS_VKPM_v1.0.pdf)
- [Catatan Wawancara Narasumber BMTZ (templat, belum ada wawancara tercatat)](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/sumber/catatan-wawancara-vkpm.md) | [Word (.docx)](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/output/catatan-wawancara-vkpm.docx) | [PDF](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/output/catatan-wawancara-vkpm.pdf)
- [Pertanyaan Lanjutan PIC BMTZ](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/sumber/pertanyaan-lanjutan-pic-vkpm.md) | [Word (.docx)](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/output/pertanyaan-lanjutan-pic-vkpm.docx) | [PDF](04-dokumen-proyek/01-inisiasi-dan-perencanaan/vkpm/output/pertanyaan-lanjutan-pic-vkpm.pdf)

### 3. Notulen Rapat & Koordinasi
Catatan hasil rapat koordinasi dan penjaringan kebutuhan:
- **23 Oktober 2026**: [Rapat Kebutuhan Pendataan dan Verifikasi Penerima Manfaat](03-notulen/Notulen_BMTZ_2026-10-23.md)
- **31 Oktober 2026**: [Rapat Koordinasi: Evaluasi Kebutuhan dan Prioritas Fitur](03-notulen/Notulen_BMTZ_2026-10-31_Rapat-Koordinasi.md)
- **10 November 2026**: [Rapat BA: Penyusunan SRS v1.0, FR-PVPM, Mockup, dan Test Scenario](03-notulen/Notulen_BA_2026-11-10_Rapat-BA.md) | [Word (.docx)](03-notulen/Notulen_Rapat_BA_2026-11-10.docx)

### 4. Skenario Pengujian (Quality Control)
Kompilasi skenario uji untuk 12 fitur utama:
- Format baru (per FR): [02-testing/functional/](02-testing/functional/)
- Format lama (TS-VKPM-01 hingga TS-VKPM-12): [04-dokumen-proyek/04-pengujian-dan-penerimaan/Test-Scenario/](04-dokumen-proyek/04-pengujian-dan-penerimaan/Test-Scenario/)

---

## Struktur Folder Repositori

Struktur mengikuti arahan Pak Endy (disampaikan melalui ketua kelas): satu folder per FR di repositori Project Management.

| Folder | Isi Utama |
| --- | --- |
| `01-requirements/functional/` | Satu folder per FR: `bpmn.xml`, `user-story.md`, `field-validation.md`, `ui-mockup/` |
| `02-testing/functional/` | `test-scenario.md` per FR |
| `03-notulen/` | Notulen rapat koordinasi internal dan eksternal BMTZ |
| `04-dokumen-proyek/` | SRS v2.0, BRS, RTM, use case, wireframe, diagram, SAD, FR dan TS format lama (FR-VKPM, TS-VKPM), serta alat build |

Jalur yang tertulis di dalam dokumen lama (SRS, FR lama, TS lama) relatif terhadap folder `04-dokumen-proyek/`. Kondisi repositori sebelum perombakan tersimpan pada tag `arsip-sebelum-rombak`, dan dokumen Proyek 8 (PVPM) yang lama pada tag `arsip-pvpm`.

---

## Padanan Nomor FR

Penomoran FR berurutan dalam satu klaster (K8) dan melanjutkan Kelompok 9, yang menurut kelompok tersebut memakai FR-K8-001 sampai FR-K8-009. Nomor ini menunggu konfirmasi akhir dari Kelompok 9. Dokumen lama (SRS v2.0) tetap memakai kode FR-VKPM.

| FR lama | FR baru | Nama fitur | Penanggung jawab | Status format baru |
| --- | --- | --- | --- | --- |
| FR-VKPM-01 | FR-K8-010 | Penugasan survei menurut wilayah | Ahmad Faiz Zakaria | Draf (contoh format) |
| FR-VKPM-02 | FR-K8-011 | Pencatatan hasil survei, izin, dan foto | Ahmad Faiz Zakaria | Menyusul |
| FR-VKPM-03 | FR-K8-012 | Pencatatan hasil survei tanpa koneksi dan sinkronisasi | Ahmad Faiz Zakaria | Menyusul |
| FR-VKPM-04 | FR-K8-013 | Pengelolaan kriteria kelayakan tertulis | Muhamad Muslim Al Hanif | Menyusul |
| FR-VKPM-05 | FR-K8-014 | Penilaian kelayakan menurut kriteria | Muhamad Muslim Al Hanif | Menyusul |
| FR-VKPM-06 | FR-K8-015 | Penggolongan menurut delapan asnaf | Muhamad Muslim Al Hanif | Menyusul |
| FR-VKPM-07 | FR-K8-016 | Keputusan kelayakan beserta pemutus dan dasar | Muhammad Rizqy Nur Ramadhani | Menyusul |
| FR-VKPM-08 | FR-K8-017 | Pencatatan keberatan atas keputusan | Muhammad Rizqy Nur Ramadhani | Menyusul |
| FR-VKPM-09 | FR-K8-018 | Masa berlaku status kelayakan dan verifikasi ulang | Muhammad Rizqy Nur Ramadhani | Menyusul |
| FR-VKPM-10 | FR-K8-019 | Daftar, pencarian, dan rekap verifikasi | Apiat Abiansyah | Menyusul |
| FR-VKPM-11 | FR-K8-020 | Peran, hak akses menurut wilayah, dan catatan akses | Apiat Abiansyah | Menyusul |
| FR-VKPM-12 | FR-K8-021 | Layanan data untuk Kelompok 9 dan Kelompok 12 | Apiat Abiansyah | Menyusul |

---

## Tim Pengembang (Kelompok 10)

| NIM | Nama | Peran | Tanggung Jawab Utama |
| :--- | --- | --- | --- |
| 241572010013 | **Rizka Sugiarto** | Project Manager | Perencanaan jadwal, alokasi sumber daya, koordinasi tim dan narasumber |
| 241572010005 | **Mutiara Adinda** | Software Analyst | Analisis pemodelan sistem, pemetaan proses bisnis, dan arsitektur data |
| 241572010024 | **Muhammad Ichsan Junaedi** | DevOps | Konfigurasi repositori, otomasi build, dan kesiapan infrastruktur |
| 251572010015 | **Apiat Abiansyah** | Developer 2 | Pengembangan modul dan integrasi teknis sistem |
| 251572010004 | **Ahmad Faiz Zakaria** | Business Analyst | Penjaringan kebutuhan pengguna dan validasi proses bisnis |
| 251572010006 | **Muhamad Muslim Al Hanif** | Technical Writer | Penyusunan, standarisasi, keterbacaan, dan pemeliharaan dokumentasi teknis |
| 251572010028 | **Muhammad Rizqy Nur Ramadhani** | Quality Control | Perancangan skenario pengujian dan verifikasi kesesuaian fitur |

**Dosen Pembimbing**: Pak Endy (Endy Muhardin, S.T., M.E.)
