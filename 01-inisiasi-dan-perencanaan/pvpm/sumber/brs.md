---
title: "Business Requirements Specification (BRS)"
subtitle: "Sistem Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"
---

| Item | Isi |
|---|---|
| Kelompok | 7 (mengerjakan Proyek 8) |
| Versi | 0.2 (draf) |
| Tanggal | 24 Oktober 2026 |
| Penulis | Ahmad Faiz Zakaria (Business Analyst) |
| Status | DRAF. Bersumber dari notulen pertemuan 23 Okt 2026 (versi revisi, ID N-xx, lihat SRS 5.5) dan workbook. Bagian bertanda **[DUGAAN]** belum dikonfirmasi klien |

# Riwayat Revisi

| Versi | Tanggal | Perubahan | Penulis |
|---|---|---|---|
| 0.1 | 21 Okt 2026 | Kerangka awal dari workbook | Ahmad Faiz Zakaria |
| 0.2 | 24 Okt 2026 | Disesuaikan dengan notulen 23 Okt 2026: kondisi sekarang memakai formulir dan dokumen fisik, tambahan kategori bantuan, dokumen pendukung, nominal dan kuitansi, rekap per kategori dan periode | Ahmad Faiz Zakaria |

> **Urutan sumber:** (1) notulen pertemuan, (2) workbook, (3) dokumen lain. Bila bentrok, yang lebih atas menang.

# 1. Latar Belakang

Baitulmal Tazkia adalah lembaga pengelola zakat, infak, sedekah, dan wakaf yang berdiri pada 15 Desember 2013 dan berkantor di kawasan Sentul, Bogor. Dana dihimpun dari donatur lalu disalurkan kepada penerima manfaat melalui program pendidikan, kesehatan, ekonomi, dan bantuan kemanusiaan.

Sebelum bantuan disalurkan, lembaga menilai kondisi pemohon dan memutuskan kelayakannya. Pendataan saat ini masih memakai formulir dan dokumen fisik (N-01). Pendataan, asesmen, verifikasi, pencatatan bantuan, dan pelaporan inilah yang menjadi ruang lingkup dokumen ini.

# 2. Masalah Bisnis

Berdasarkan notulen (N-02) pendataan berbasis kertas dirasakan menyulitkan penataan arsip, pencarian data, serta penyusunan laporan dan audit. Poin berikut berasal dari workbook dan **[DUGAAN]** sampai dikonfirmasi:

1. Hasil asesmen tidak selalu tercatat sehingga keputusan kelayakan sulit ditelusuri kembali.
2. Pemeriksaan penerimaan berulang bergantung pada ingatan petugas.
3. Data kondisi ekonomi dan kesehatan dapat dilihat lebih banyak orang daripada yang memerlukannya.
4. Foto penerima pernah dipakai untuk bahan kampanye tanpa izin.

Catatan: notulen menyebut formulir dan dokumen fisik, bukan spreadsheet dan pesan WhatsApp seperti dugaan workbook. Poin workbook tentang penyalinan dari grup pesan ke spreadsheet dihapus dari daftar sampai ada konfirmasi.

Seluruh poin wajib dibuktikan atau dibantah lewat wawancara (lihat `docs/01-elisitasi/catatan-wawancara.md`).

# 3. Tujuan Bisnis

| ID | Tujuan | Ukuran keberhasilan |
|---|---|---|
| BG-01 | Pendataan pemohon, dokumen pendukung, dan hasil asesmen tersimpan digital dan mudah dicari (N-02) | (isi bersama klien) |
| BG-02 | Keputusan kelayakan tetap oleh BMTZ dan tercatat beserta alasan dan statusnya (N-10) | (isi bersama klien) |
| BG-03 | Rekap penerima dan nominal per kategori dan periode tersedia untuk laporan dan audit (N-14, N-15) | (isi bersama klien) |
| BG-04 | Data pribadi pemohon hanya dapat dibuka pihak berwenang | (isi bersama klien) |

# 4. Pemangku Kepentingan

Domain: **Program dan pendampingan**. Nama peran konkret diisi setelah wawancara (bukan sebutan umum seperti "pengguna"). Peserta pertemuan 23 Okt dari BMTZ: Mbak Nadzua dan Mbak Dewi (perwakilan BMT).

| Peran | Nama / jabatan | Kepentingan | Pengaruh | Strategi |
|---|---|---|---|---|
| Penanggung jawab Baitulmal Tazkia | (isi) | | | |
| Perwakilan BMT (peserta pertemuan) | Mbak Nadzua, Mbak Dewi (jabatan belum dikonfirmasi) | Sumber kebutuhan | | |
| Petugas pendataan | (isi) | Mencatat data, dokumen, asesmen, bantuan | | |
| Pihak berwenang verifikasi dan penyaluran | (isi; N-17) | Memutuskan kelayakan dan menyetujui penyaluran | | |
| Penerima manfaat | (calon) | Data pribadinya dilindungi | | |

# 5. Ruang Lingkup

## 5.1 Dalam lingkup

- Pendataan pemohon (individu atau lembaga) beserta tujuan dan kategori bantuan.
- Unggah dokumen pendukung: KTP, SKTM, proposal (PDF), dan dokumen lain.
- Pencatatan hasil asesmen dan status verifikasi; keputusan kelayakan tetap oleh BMTZ.
- Pencatatan nominal dan tujuan bantuan serta dokumentasi digital kuitansi bertanda tangan.
- Pencarian, filter, dan rekap penerima dan nominal per kategori dan periode.
- Pembatasan akses menurut peran.

## 5.2 Di luar lingkup

- Kalkulator zakat dan kuitansi donatur (sisi muzaki; proses dan dokumennya berbeda).
- CRM, WhatsApp Business, dan layanan komunikasi pihak ketiga.
- Penyerahan dana dan pembayaran.
- Pemeriksaan saldo dana, penyajian ke publik, dan penjadwalan relawan (kelompok lain).

## 5.3 Dugaan batas yang perlu dikonfirmasi

- Pencatatan nominal dan kuitansi dibahas di notulen sebagai bagian pendataan. Workbook menempatkan penyerahan bantuan di kelompok Penyaluran. Batas ini dikonfirmasi ke PIC dan kelompok sebelah.

# 6. Ketergantungan

| Arah | Pihak | Catatan |
|---|---|---|
| Hilir | Penyaluran Bantuan dan Pemantauan Program | Mengambil daftar penerima layak beserta kategori dan asnaf lewat API |
| Hilir | Pelaporan Publik dan Transparansi Dana | Mengambil rekap tanpa identitas lewat API |
| Arah umum | Satu aplikasi terpadu (N-03) | Cakupan integrasi belum ditetapkan |

# 7. Alur Proses

## 7.1 Alur sekarang (as-is) **[DUGAAN]**

Sumber: N-01, N-04, N-05, N-08 sampai N-12. Garis putus-putus: task yang tetap manual.

![Alur sekarang](../../diagram/img/alur-sekarang.png){ width=100% }

## 7.2 Alur usulan (to-be) **[DRAF]**

Urutan dan pelaksana sama dengan as-is; yang berubah hanya media kerja.

![Alur usulan](../../diagram/img/alur-usulan.png){ width=100% }

# 8. Asumsi, Batasan, dan Risiko

| ID | Jenis | Uraian | Pemilik | Tinjau ulang |
|---|---|---|---|---|
| A-01 | Batasan | Selama perjanjian pemrosesan data dan NDA belum ditandatangani, seluruh pengembangan memakai data sintetis | Tim | (isi) |
| A-02 | Batasan | Kredensial produksi tidak boleh masuk repository | DevOps | (isi) |
| A-03 | Asumsi | Notulen belum persetujuan final; seluruh butir berstatus draf | BA | Tiap minggu |
| R-01 | Risiko | Dokumen KTP, SKTM, dan data kondisi ekonomi termasuk data pribadi (UU No. 27 Tahun 2022) | Tim | (isi) |
| R-02 | Risiko | Arah satu aplikasi dapat mengubah batas subsistem | PM | Tiap minggu |
| R-03 | Risiko | Batas dengan kelompok Penyaluran belum jelas (nominal dan kuitansi) | PM, BA | Minggu depan |

# 9. Persetujuan

| Peran | Nama | Tanda tangan | Tanggal |
|---|---|---|---|
| Narasumber Baitulmal Tazkia | | | |
| Business Analyst | Ahmad Faiz Zakaria | | |
