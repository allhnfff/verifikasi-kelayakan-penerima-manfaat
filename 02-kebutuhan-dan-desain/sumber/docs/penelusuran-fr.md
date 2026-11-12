---
title: "Penelusuran Kebutuhan ke Dokumen (Internal)"
subtitle: "Pendataan dan Verifikasi Penerima Manfaat"
---

| Item | Isi |
|---|---|
| Versi | 0.2 |
| Tanggal | 11 November 2026 |
| Penulis | Ahmad Faiz Zakaria (Business Analyst) |
| Status | Internal tim; tidak untuk klien. Kolom BG adalah usulan penulis |

Tabel ini menautkan tiap FR dengan tujuan bisnis (BRS), butir notulen, elemen BPMN, dokumen FR, Test Scenario, dan diagramnya. Rujukan lengkap kebutuhan ada di RTM SRS (5.3). Bila FR atau fitur berubah, perbarui `tools/fr_data.py` lalu jalankan `tools/gen_fr_lengkap.py` dan `tools/gen_fr_files.py`.

| FR | Nama | BG (BRS 3) | MoSCoW | Notulen | Task BPMN | Use case | Berkas |
|---|---|---|---|---|---|---|---|
| FR-PVPM-01 (Fitur 01) | Pendataan pemohon | BG-01 | Must | N-01, N-04, N-13 | T-01 | UC-01 | FR-PVPM-01, TS-PVPM-01, fr-fitur-01 |
| FR-PVPM-02 (Fitur 02) | Unggah dokumen pendukung | BG-01 | Must | N-05, N-06, N-07 | T-01, T-02 | UC-02 | FR-PVPM-02, TS-PVPM-02, fr-fitur-02 |
| FR-PVPM-03 (Fitur 03) | Pencatatan hasil asesmen | BG-01 | Must | N-08, N-10 | T-03 | UC-03 | FR-PVPM-03, TS-PVPM-03, fr-fitur-03 |
| FR-PVPM-04 (Fitur 04) | Penetapan kelayakan dan golongan | BG-02 | Must | N-09, N-10, N-17 | T-04 | UC-04 | FR-PVPM-04, TS-PVPM-04, fr-fitur-04 |
| FR-PVPM-05 (Fitur 12) | Penanda kemungkinan penerimaan ganda (usulan tim) | BG-02 (CR-01) | Could | Workbook 3.2, 3.7 | T-03, T-04 (usulan) | UC-05 | FR-PVPM-05, TS-PVPM-05, fr-fitur-12 |
| FR-PVPM-06 (Fitur 08) | Pencatatan nominal dan tujuan bantuan | BG-03 | Should | N-11 | T-05 | UC-06 | FR-PVPM-06, TS-PVPM-06, fr-fitur-08 |
| FR-PVPM-07 (Fitur 09) | Dokumentasi kuitansi | BG-01, BG-03 | Should | N-12 | T-07 | UC-07 | FR-PVPM-07, TS-PVPM-07, fr-fitur-09 |
| FR-PVPM-08 (Fitur 05) | Pencarian, filter, dan rekap | BG-03 | Must | N-02, N-14, N-15 | T-08 | UC-08 | FR-PVPM-08, TS-PVPM-08, fr-fitur-05 |
| FR-PVPM-09 (Fitur 06) | Hak akses menurut peran | BG-04 | Must | N-17; workbook 3.6 | T-01 sampai T-08 | UC-10 | FR-PVPM-09, TS-PVPM-09, fr-fitur-06 |
| FR-PVPM-10 (Fitur 07) | Pengelolaan akun dan peran | BG-04 | Must | N-17; workbook 8.9, 8.10 | T-01 sampai T-08 | UC-10 | FR-PVPM-10, TS-PVPM-10, fr-fitur-07 |
| FR-PVPM-11 (Fitur 10) | Catatan akses data | BG-04 | Should | Workbook 2.1, 3.6; N-15 | T-01 sampai T-08 | UC-11 | FR-PVPM-11, TS-PVPM-11, fr-fitur-10 |
| FR-PVPM-12 (Fitur 11) | Berbagi data dengan modul lain | BG-03 | Must | Workbook 3.5; N-14, N-15 | T-04, T-08 | UC-12, UC-13 | FR-PVPM-12, TS-PVPM-12, fr-fitur-11 |

Berkas: `FR/FR-PVPM-nn - ...docx`, `FR/Test-Scenario/TS-PVPM-nn - ...docx`, `diagram/fr-fitur-NN.mmd`.

# Dokumen dasar yang terkait

| Dokumen | Letak | Hubungan dengan FR |
|---|---|---|
| BRS v0.2 | `docs/02-brs/brs.md` | Tujuan bisnis BG-01 sampai BG-04 menjadi dasar FR |
| SRS v1.0 | `docs/srs.md` | RTM 5.3 dan pemetaan 5.3.1 memuat FR, Fitur, dan berkas |
| Alur sekarang dan usulan | `diagram/alur-sekarang.mmd`, `diagram/alur-usulan.mmd` | Urutan proses yang dilayani FR |
| BPMN as-is | `diagram/proses-as-is.bpmn` | Task T-01 sampai T-08 pada kolom Task BPMN |
| Use case | `diagram/use-case.mmd` | UC-01 sampai UC-13 pada kolom Use case |
| Status pemohon | `diagram/status-penerima.mmd` | Status yang diubah FR-PVPM-01, 03, 04, 06 |
| Daftar fitur klien | `docs/klien/daftar-fitur.md` | Fitur 01 sampai 12 sebagai bahasa klien |
| Rincian fitur klien | `docs/klien/fr-rinci-fitur.md` | Ringkasan per fitur untuk klien |
| FR lengkap | `docs/klien/fr-lengkap.md` | Gabungan 12 FR dalam satu dokumen |
| Estimasi kesulitan | `docs/internal/kesulitan-fitur.md` | Internal; rujukan per Fitur |
| Pertanyaan lanjutan PIC | `docs/01-elisitasi/pertanyaan-lanjutan-pic.md` | Sumber Isu Terbuka (bagian 9 tiap FR) |
