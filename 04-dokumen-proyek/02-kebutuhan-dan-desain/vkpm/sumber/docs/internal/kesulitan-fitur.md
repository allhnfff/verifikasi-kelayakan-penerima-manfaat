---
title: "Kesulitan Fitur (Internal), Verifikasi Kelayakan Penerima Manfaat"
---

Dokumen internal tim, bukan untuk klien. Penilaian kesulitan adalah **estimasi BA** sebelum arsitek memilih teknologi; ditinjau ulang bersama tim pengembang.

| Fitur | Kesulitan | Alasan | Risiko |
|---|---|---|---|
| FR-VKPM-01 Penugasan survei menurut wilayah | Rendah sampai sedang | Pemilihan pendamping bergantung pada data wilayah Kelompok 9 dan masa berlakunya | Kontrak data wilayah belum ada |
| FR-VKPM-02 Pencatatan hasil survei, izin, dan foto | Sedang | Unggah foto, validasi jenis dan ukuran, dan aturan izin foto | Penyimpanan berkas dan data pribadi |
| FR-VKPM-03 Pencatatan hasil survei tanpa koneksi dan sinkronisasi | Tinggi | Penyimpanan di perangkat, antrean kirim, sinkronisasi tanpa data ganda atau hilang, perlindungan data lokal | Pengujian dengan koneksi putus; teknik luring belum diputuskan arsitek |
| FR-VKPM-04 Pengelolaan kriteria kelayakan tertulis | Sedang | Versi kriteria dan penilaian lama harus tetap mengacu ke versinya | Kriteria BMTZ belum diterima |
| FR-VKPM-05 Penilaian kelayakan menurut kriteria | Sedang | Penilaian dinamis menurut versi kriteria; ringkasan bukan keputusan | Bergantung FR-VKPM-04 |
| FR-VKPM-06 Penggolongan menurut delapan asnaf | Rendah | Pilihan satu dari delapan golongan dengan aturan wajib bersyarat | Daftar asnaf belum dikonfirmasi |
| FR-VKPM-07 Keputusan kelayakan beserta pemutus dan dasar | Sedang | Riwayat keputusan tidak boleh hilang; aturan status | Pemutus dan kategori belum jelas |
| FR-VKPM-08 Pencatatan keberatan atas keputusan | Sedang | Keputusan baru dengan riwayat lama; peninjauan | Jalur keberatan belum dikonfirmasi |
| FR-VKPM-09 Masa berlaku status kelayakan dan verifikasi ulang | Sedang | Penghitungan tanggal berakhir, penjadwalan harian, pengujian dengan tanggal dimajukan | Lama berlaku belum ada |
| FR-VKPM-10 Daftar, pencarian, dan rekap verifikasi | Rendah sampai sedang | Filter dengan pembatasan peran dan wilayah; rekap konsisten dengan tabel | Performa pada data besar |
| FR-VKPM-11 Peran, hak akses menurut wilayah, dan catatan akses | Sedang | Pembatasan akses di server, TOTP, log akses | Integrasi login akun Google bersama subsistem lain |
| FR-VKPM-12 Layanan data untuk Kelompok 9 dan Kelompok 12 | Sedang sampai tinggi | Kontrak API dengan dua kelompok lain, tanpa identitas pada rekap, kode wilayah | Ketergantungan jadwal dengan kelompok lain |

**Urutan kerja yang disarankan.** FR-VKPM-11 (peran dan login) dan FR-VKPM-04 (kriteria) lebih dulu karena fitur lain bergantung padanya; lalu FR-VKPM-01, 02, 05, 06, 07; FR-VKPM-03 (luring) dikerjakan awal oleh pengembang yang paling berpengalaman karena paling berisiko; FR-VKPM-08, 09, 10; FR-VKPM-12 menyusul setelah kontrak API disepakati.
