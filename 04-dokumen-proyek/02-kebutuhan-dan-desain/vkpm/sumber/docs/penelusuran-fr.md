---
title: "Penelusuran Kebutuhan, Verifikasi Kelayakan Penerima Manfaat"
---


Penelusuran dua arah: kebutuhan, task proses, rancangan, uji. **Task proses** memakai ID T-xx yang sama dengan gambar BPMN dan flowchart (1.3.1).

| ID | Modul | MoSCoW | Sumber | Task proses | Elemen rancangan | Kasus uji | Status |
|---|---|---|---|---|---|---|---|
| FR Umum 1 sampai 4 | Umum | Must | Pertemuan BA; lembar pendaftaran | Semua | Tampilan bersama | AC FR Umum | Draf |
| FR-VKPM-01 | M1 | Must | Lembar pendaftaran; BA K8 | T-01 | M1; UC-01 | AC FR-VKPM-01 (3) | Draf |
| FR-VKPM-02 | M2 | Must | Lembar pendaftaran | T-02, T-03 | M2; UC-02 | AC FR-VKPM-02 (4) | Draf |
| FR-VKPM-03 | M2 | Must | Lembar pendaftaran | T-02 | M2; UC-03 | AC FR-VKPM-03 (4) | Draf |
| FR-VKPM-04 | M3 | Must | Lembar pendaftaran | T-04 | M3; UC-04 | AC FR-VKPM-04 (3) | Draf |
| FR-VKPM-05 | M3 | Must | Lembar pendaftaran | T-04 | M3; UC-05 | AC FR-VKPM-05 (3) | Draf |
| FR-VKPM-06 | M3 | Must | Lembar pendaftaran | T-04 | M3; UC-06 | AC FR-VKPM-06 (3) | Draf |
| FR-VKPM-07 | M4 | Must | Lembar pendaftaran; BA K8 | T-05 | M4; UC-07 | AC FR-VKPM-07 (3) | Draf |
| FR-VKPM-08 | M4 | Must | Lembar pendaftaran | T-07 | M4; UC-08 | AC FR-VKPM-08 (3) | Draf |
| FR-VKPM-09 | M5 | Must | Lembar pendaftaran | T-08 | M5; UC-09 | AC FR-VKPM-09 (4) | Draf |
| FR-VKPM-10 | M5 | Should | Pertemuan klien; lembar pendaftaran | Semua | M5; UC-10 | AC FR-VKPM-10 (3) | Draf |
| FR-VKPM-11 | M6 | Must | Lembar pendaftaran (RBAC, TOTP) | T-01 sampai T-09 | M6; UC-11 sampai UC-13 | AC FR-VKPM-11 (3) | Draf |
| FR-VKPM-12 | M7 | Must | Lembar pendaftaran | T-09 | M7; UC-14; OpenAPI | AC FR-VKPM-12 (3) | Draf |
| NFR-U1, U2 | Lintas | Must | Workbook | Semua | Dokumen perancangan | Test plan | Draf |
| NFR-U3 | Lintas | Should | Elisitasi (isi) | T-02 | Dokumen perancangan | Test plan | Usulan |
| NFR-P1 sampai P4 | Lintas | Should | Elisitasi (isi) | Semua | Dokumen perancangan | Test plan | Usulan |
| NFR-S1, S2, S3, S4 | Lintas | Must | Workbook; lembar pendaftaran | Semua | Dokumen perancangan | Test plan | Draf |
| NFR-S5 | Lintas | Should | Workbook | Semua | Dokumen perancangan | Test plan | Usulan |
| NFR-S6 | Lintas | Must | Lembar pendaftaran | T-02 | Dokumen perancangan | Test plan | Draf |
| NFR-S7, S8 | Lintas | Must | Workbook | T-05, T-08 | Dokumen perancangan | Test plan | Draf |
| NFR-S9, S10 | Lintas | Should | Workbook | T-02 | Dokumen perancangan | Test plan | Usulan |

## Pemetaan Pemetaan FR ke dokumen FR dan Test Scenario

| FR (SRS) | Nama | Dokumen FR | Test Scenario |
|---|---|---|---|
| FR-VKPM-01 | Penugasan survei menurut wilayah | `FR-VKPM-01` | `TS-VKPM-01` |
| FR-VKPM-02 | Pencatatan hasil survei, izin, dan foto | `FR-VKPM-02` | `TS-VKPM-02` |
| FR-VKPM-03 | Hasil survei tanpa koneksi dan sinkronisasi | `FR-VKPM-03` | `TS-VKPM-03` |
| FR-VKPM-04 | Pengelolaan kriteria kelayakan tertulis | `FR-VKPM-04` | `TS-VKPM-04` |
| FR-VKPM-05 | Penilaian kelayakan menurut kriteria | `FR-VKPM-05` | `TS-VKPM-05` |
| FR-VKPM-06 | Penggolongan menurut delapan asnaf | `FR-VKPM-06` | `TS-VKPM-06` |
| FR-VKPM-07 | Keputusan kelayakan beserta pemutus dan dasar | `FR-VKPM-07` | `TS-VKPM-07` |
| FR-VKPM-08 | Pencatatan keberatan atas keputusan | `FR-VKPM-08` | `TS-VKPM-08` |
| FR-VKPM-09 | Masa berlaku dan verifikasi ulang | `FR-VKPM-09` | `TS-VKPM-09` |
| FR-VKPM-10 | Daftar, pencarian, dan rekap verifikasi | `FR-VKPM-10` | `TS-VKPM-10` |
| FR-VKPM-11 | Peran, hak akses wilayah, dan catatan akses | `FR-VKPM-11` | `TS-VKPM-11` |
| FR-VKPM-12 | Layanan data untuk Kelompok 9 dan 12 | `FR-VKPM-12` | `TS-VKPM-12` |
