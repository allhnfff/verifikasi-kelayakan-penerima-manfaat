---
title: "Daftar Fitur, Verifikasi Kelayakan Penerima Manfaat"
---

Fitur subsistem Kelompok 10. Rincian ada di SRS dan dokumen FR lengkap. Seluruh status DRAF.

| Kode | Fitur | Prioritas | Aktor | Ringkasan |
|---|---|---|---|---|
| FR-VKPM-01 | Penugasan survei menurut wilayah | Must | Petugas verifikasi | Petugas menugaskan kunjungan survei atas pemohon terdata kepada pendamping yang wilayah pendampingannya mencakup wilayah pemohon. |
| FR-VKPM-02 | Pencatatan hasil survei, izin, dan foto | Must (hasil survei); Should (foto) | Pendamping; petugas verifikasi | Pendamping mencatat hasil survei di lapangan: kunjungan, orang yang ditemui, kondisi sosial-ekonomi, dan catatan. |
| FR-VKPM-03 | Pencatatan hasil survei tanpa koneksi dan sinkronisasi | Must | Pendamping | Aplikasi pendamping tetap dapat dipakai untuk mencatat hasil survei dan foto saat tanpa koneksi. |
| FR-VKPM-04 | Pengelolaan kriteria kelayakan tertulis | Must | Pihak berwenang | Kriteria kelayakan tertulis BMTZ disimpan sebagai data, bukan di kode program. |
| FR-VKPM-05 | Penilaian kelayakan menurut kriteria | Must | Petugas verifikasi | Petugas menilai pemohon pada setiap kriteria versi berlaku (memenuhi, tidak memenuhi, atau tidak dapat dinilai) berdasarkan hasil survei, dan menulis catatan. |
| FR-VKPM-06 | Penggolongan menurut delapan asnaf | Must | Petugas verifikasi | Untuk penerima yang direncanakan menerima dana zakat, petugas memilih satu dari delapan golongan asnaf (fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, ibnu sabil) dan menulis dasarnya. |
| FR-VKPM-07 | Keputusan kelayakan beserta pemutus dan dasar | Must | Pihak berwenang | Pihak berwenang menetapkan layak atau tidak layak beserta dasar keputusan dan, bila layak, kategori bantuan. |
| FR-VKPM-08 | Pencatatan keberatan atas keputusan | Must | Petugas verifikasi; pihak berwenang | Penerima manfaat dapat menyampaikan keberatan atas keputusan kepada BMTZ. |
| FR-VKPM-09 | Masa berlaku status kelayakan dan verifikasi ulang | Must | Pihak berwenang; petugas verifikasi | Setiap status "Layak" memiliki tanggal mulai dan tanggal berakhir. |
| FR-VKPM-10 | Daftar, pencarian, dan rekap verifikasi | Should | Petugas verifikasi; pihak berwenang | Pengguna mencari dan menyaring penerima menurut nama, wilayah, status, asnaf, dan periode, serta melihat rekap jumlah per status dan per asnaf. |
| FR-VKPM-11 | Peran, hak akses menurut wilayah, dan catatan akses | Must (peran dan akses); Should (catatan akses) | Admin | Admin mengelola akun Google, peran, dan status. |
| FR-VKPM-12 | Layanan data untuk Kelompok 9 dan Kelompok 12 | Must | Sistem Kelompok 9; sistem Kelompok 12 | Subsistem menyediakan API: (1) status kelayakan penerima beserta masa berlaku untuk Kelompok 9; (2) rekap jumlah penerima per asnaf dan per wilayah, tanpa identitas perseorangan dan memakai kode wilayah administrasi, untuk Kelompok 12, beserta waktu pembaruan. |

FR umum (tanpa kode, dipakai bersama): login (akun Google dan TOTP), beranda setelah login, tampilan tabel, tampilan formulir input.
