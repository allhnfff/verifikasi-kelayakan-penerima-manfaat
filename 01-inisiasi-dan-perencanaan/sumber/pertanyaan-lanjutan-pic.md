---
title: "Pertanyaan Lanjutan untuk PIC BMTZ"
subtitle: "Pendataan dan Verifikasi Penerima Manfaat · Bahan wawancara"
---

| Item | Isi |
|---|---|
| Versi | 0.1 |
| Tanggal | 24 Oktober 2026 |
| Penyusun | Ahmad Faiz Zakaria (Business Analyst) |
| Dasar | Notulen pertemuan 23 Okt 2026 (versi revisi), bagian V dan VI (N-17), dan dugaan D1 sampai D3 |

Prioritas: **A** = menentukan batas lingkup atau struktur SRS, **B** = menentukan data dan layar, **C** = angka dan administrasi. Jawaban dicatat verbatim di `catatan-wawancara.md`. Gunakan pertanyaan terbuka untuk hal yang belum diketahui dan pertanyaan tertutup untuk hal yang dihitung.

# A. Lingkup dan proses

| ID | Pertanyaan | Mengisi bagian SRS | Prioritas |
|---|---|---|---|
| Q-01 | Mohon ceritakan langkah dari pemohon datang sampai bantuan diterima. Siapa mengerjakan tiap langkah? | 1.3.1 (model as-is, ID task) | A |
| Q-02 | Siapa yang memutuskan kelayakan, dan siapa yang menyetujui penyaluran? Orangnya sama atau berbeda? | 1.5, FR-04 | A |
| Q-03 | Apa bentuk asesmen: kunjungan ke rumah, wawancara, atau penilaian berkas? Apakah selalu dilakukan sebelum bantuan disetujui? | FR-03, D2 | A |
| Q-04 | Apakah pencatatan nominal dan kuitansi dikerjakan tim ini atau kelompok Penyaluran? | 1.7 AS-05, FR-06, FR-07 | A |
| Q-05 | Apakah ada pemeriksaan agar satu penerima tidak menerima bantuan berulang? Bagaimana caranya sekarang? | FR-05, CR-01 | A |
| Q-06 | Siapa yang mengisi formulir: pemohon atau petugas? Apakah pemohon perlu mengakses sistem? | 1.5, T-01 | A |
| Q-07 | Bagaimana arah satu aplikasi terpadu untuk modul penerima manfaat: masuk ke aplikasi yang mana, dan apakah login dipakai bersama? | 1.7 AS-04, 3.1 | A |

# B. Data, dokumen, dan kategori

| ID | Pertanyaan | Mengisi bagian SRS | Prioritas |
|---|---|---|---|
| Q-08 | Boleh minta contoh formulir pemohon, daftar persyaratan, dan kuitansi (data pribadi dihapus)? | 3.9.1 | B |
| Q-09 | Kolom apa yang wajib diisi? Apakah beda untuk pemohon individu dan lembaga? | 3.1.1 | B |
| Q-10 | Dokumen apa yang wajib untuk tiap jenis bantuan? | FR-02 | B |
| Q-11 | Apa daftar kategori bantuan dan asnaf yang dipakai? Apakah nama "sosial/kemanusiaan" dan "sosial/dakwah" sama atau terpisah? | FR-04, 5.1 | B |
| Q-12 | Apa isi status verifikasi (mis. diajukan, diverifikasi, ditolak)? | 3.9.2 | B |
| Q-13 | Apakah bantuan selalu berupa uang? Bagaimana untuk bantuan barang atau pembayaran langsung ke sekolah? | FR-06 | B |
| Q-14 | Apakah setiap penerima punya NIK? Apa yang dipakai untuk pemohon lembaga? | D1, AS-03 | B |
| Q-15 | Laporan apa yang dibuat, untuk siapa, dan seberapa sering? Apakah perlu diunduh (Excel atau PDF)? | FR-08 | B |

# C. Data pribadi, skala, dan administrasi

| ID | Pertanyaan | Mengisi bagian SRS | Prioritas |
|---|---|---|---|
| Q-16 | Siapa boleh melihat dokumen KTP dan SKTM? Apakah akses dibedakan per wilayah atau per program? | FR-09, NFR-S3 | C |
| Q-17 | Berapa lama data dan dokumen disimpan setelah bantuan selesai? Adakah persetujuan tertulis dari penerima? | NFR-S5, 3.5 | C |
| Q-18 | Berapa pemohon per bulan (rata-rata dan puncak), dan berapa staf yang memakai sistem? | NFR-P1, P2 | C |
| Q-19 | Apakah petugas bekerja di luar kantor dan apakah koneksi internet di sana memadai? | D3, NFR-S6 | C |
| Q-20 | Aturan apa yang dipakai BMTZ untuk pengelolaan zakat dan golongan asnaf? | 3.7 STD-02 | C |
| Q-21 | Siapa PIC tetap yang dapat dihubungi (Nabil atau Kak Jadar; ejaan dan perannya)? Kapan dan lewat apa pertemuan berikutnya? | Koordinasi | C |
