---
title: "BRS Verifikasi Kelayakan Penerima Manfaat"
---

| Item | Isi |
|---|---|
| Subsistem | Verifikasi Kelayakan Penerima Manfaat (Kelompok 10), modul K8 |
| Pasangan | Kelompok 9, Pendataan Penerima Manfaat |
| Versi | 1.0 (draf) |
| Tanggal | 24 November 2026 |
| Penulis | Ahmad Faiz Zakaria (Business Analyst) |
| Status | DRAF. Butir **[DUGAAN]** belum dikonfirmasi BMTZ; **[DRAF]** bersumber dari dokumen konfirmasi atau lembar pendaftaran; **[USULAN]** adalah usulan tim |

# 1. Latar belakang

BMTZ menyalurkan bantuan kepada penerima manfaat. Sebelum bantuan disalurkan, BMTZ perlu memastikan bahwa pemohon memang layak menurut kriteria tertulis, dan bahwa dana zakat jatuh kepada golongan asnaf yang tepat. Pada Berita Acara BMT-KKS-001 (12 November 2026), BMTZ mengonfirmasi modul K8 Pendataan dan Verifikasi Penerima Manfaat, yang kemudian dibagi menjadi Kelompok 9 (pendataan) dan Kelompok 10 (verifikasi kelayakan, dokumen ini).

# 2. Tujuan bisnis

| ID | Tujuan | Ukuran keberhasilan (usulan) |
|---|---|---|
| BG-01 | Keputusan kelayakan konsisten menurut kriteria tertulis | Setiap keputusan memuat penilaian per kriteria dan dasar keputusan |
| BG-02 | Hasil survei lapangan tidak hilang dan dapat ditelusuri | Seluruh hasil survei tersimpan di sistem, termasuk yang dicatat tanpa koneksi |
| BG-03 | Penggolongan asnaf tercatat untuk dana zakat | Setiap penerima zakat memiliki satu golongan asnaf beserta dasarnya |
| BG-04 | Status kelayakan tidak kedaluwarsa tanpa diketahui | Seluruh penerima yang jatuh tempo muncul di daftar verifikasi ulang |
| BG-05 | Keberatan penerima tercatat dan ditinjau | Setiap keberatan memiliki tanggal, alasan, peninjau, dan hasil |

# 3. Masalah yang diduga **[DUGAAN]**

- Penugasan dan hasil survei dicatat di kertas atau pesan, sehingga sulit dilacak dan mudah hilang.
- Lokasi survei kadang tanpa koneksi internet.
- Dasar keputusan kelayakan tidak selalu tercatat.
- Tidak ada jadwal yang menjaga masa berlaku status kelayakan.

Dugaan di atas bersumber dari workbook dan lembar pendaftaran, belum dari wawancara dengan BMTZ.

# 4. Pemangku kepentingan

| Pihak | Kepentingan | Status |
|---|---|---|
| Pihak berwenang BMTZ | Memutuskan kelayakan dan meninjau keberatan | DUGAAN |
| Petugas verifikasi BMTZ | Menugaskan survei, memeriksa hasil, menilai | DUGAAN |
| Pendamping | Melakukan survei di wilayahnya | DUGAAN |
| Penerima manfaat | Diverifikasi dan menerima keputusan | DUGAAN |
| Kelompok 9 | Penyedia data pemohon dan wilayah pendampingan; penerima status kelayakan | Berlaku |
| Kelompok 12 | Penerima rekap per asnaf dan wilayah tanpa identitas | Berlaku |

# 5. Kebutuhan bisnis

| ID | Kebutuhan bisnis | Tujuan | Prioritas | Status |
|---|---|---|---|---|
| BR-01 | Survei ditugaskan kepada pendamping menurut wilayah pendampingannya | BG-02 | Must | DRAF |
| BR-02 | Hasil survei dan foto (dengan izin) dicatat, dan alat pencatat tetap bekerja tanpa koneksi | BG-02 | Must | DRAF |
| BR-03 | Kelayakan dinilai menurut kriteria tertulis | BG-01 | Must | DRAF |
| BR-04 | Penerima zakat digolongkan menurut delapan asnaf | BG-03 | Must | DRAF |
| BR-05 | Keputusan kelayakan dicatat bersama pemutus dan dasarnya | BG-01 | Must | DRAF |
| BR-06 | Keberatan atas keputusan dicatat dan ditinjau | BG-05 | Must | DRAF |
| BR-07 | Status kelayakan memiliki masa berlaku dan verifikasi ulang terjadwal | BG-04 | Must | DRAF |
| BR-08 | Hak akses menurut peran dan wilayah; login staf lewat akun Google dengan TOTP | BG-01 | Must | DRAF |
| BR-09 | Status kelayakan diserahkan ke Kelompok 9 dan rekap tanpa identitas ke Kelompok 12 | BG-01 | Must | DRAF |

# 6. Lingkup

**Dalam lingkup:** BR-01 sampai BR-09; penjabarannya ada di SRS (FR-VKPM-01 sampai 12).

**Tetap manual:** kunjungan fisik pendamping, wawancara lapangan, penyampaian keputusan kepada pemohon, dan keputusan kelayakan itu sendiri.

**Di luar lingkup:** pencatatan nominal dan kuitansi penyaluran serta pembayaran (tidak termasuk enam modul yang dikonfirmasi); penetapan kelayakan otomatis tanpa keputusan pihak berwenang.

# 7. Asumsi dan risiko awal

| ID | Butir | Dampak | Tindakan |
|---|---|---|---|
| R-01 | Kriteria kelayakan tertulis BMTZ belum diterima | Isi kriteria berupa contoh | Minta dokumen ke PIC; kriteria disimpan sebagai data |
| R-02 | Kontrak API dengan Kelompok 9 belum disepakati | Data pemohon dan wilayah pendamping tertunda | Pakai data sintetis; rundingkan kontrak |
| R-03 | Daftar asnaf yang dipakai BMTZ belum dikonfirmasi | Pilihan asnaf dapat berubah | Daftar disimpan sebagai data |
| R-04 | Lama masa berlaku dan batas waktu keberatan belum ada | Aturan masa berlaku dan peringatan | Usulan awal 12 bulan dan 30 hari; tunggu BMTZ |
| R-05 | Tanggal gelombang 2 belum diketahui | Jadwal pengerjaan | Tanyakan ke PM |
| R-06 | Hasil survei dan foto adalah data pribadi | Risiko kebocoran | Pembatasan akses, izin foto, NDA, data sintetis selama pengembangan |

# 8. Hal yang menunggu konfirmasi

Kriteria tertulis, daftar asnaf, lama berlaku, batas waktu keberatan, pejabat pemutus, peran dan jumlah akun, tanggal gelombang. Daftar pertanyaan ada di dokumen Pertanyaan Lanjutan PIC.
