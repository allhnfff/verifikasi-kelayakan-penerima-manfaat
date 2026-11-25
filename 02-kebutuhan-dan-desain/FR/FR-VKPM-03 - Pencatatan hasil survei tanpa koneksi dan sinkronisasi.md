# FR-VKPM-03 Pencatatan hasil survei tanpa koneksi dan sinkronisasi

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Sumber | Lembar pendaftaran Kelompok 10 (perangkat tetap bekerja tanpa koneksi) |
| Aktor | Pendamping |
| Deskripsi | Aplikasi pendamping tetap dapat dipakai untuk mencatat hasil survei dan foto saat tanpa koneksi. Hasil disimpan di perangkat, ditandai "Menunggu dikirim", dikirim otomatis saat koneksi pulih, dan tidak hilang atau terkirim ganda. |
| Task proses | T-02 |

**Diagram alur**

![Alur FR-VKPM-03](../vkpm/diagram/img/fr-fitur-03.png){height=5in}

**Acceptance criteria**

- **Given** pendamping telah memuat tugasnya saat ada koneksi dan kini tanpa koneksi, **When** pendamping mengisi dan menyimpan hasil survei, **Then** hasil tersimpan di perangkat dan berstatus "Menunggu dikirim".
- **Given** hasil survei menunggu dikirim, **When** koneksi pulih, **Then** hasil dikirim otomatis, tercatat di server satu kali, dan tanda berubah menjadi "Terkirim".
- **Given** pengiriman terputus di tengah jalan, **When** pendamping mengirim ulang, **Then** server tidak membuat catatan ganda dan tidak menimpa hasil yang sudah ada tanpa pemberitahuan.
- **Given** perangkat hilang atau dikunci, **When** akun pendamping dinonaktifkan, **Then** data lokal tidak dapat dibuka tanpa login ulang dan hasil yang sudah terkirim tidak terpengaruh.

**Mockup**

![Menunggu dikirim](../vkpm/img/vkpm-03-luring.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Spanduk mode luring | Pemberitahuan | Tampil saat tidak ada koneksi |
| Daftar menunggu dikirim | Tabel | Hasil, waktu catat, jumlah foto, status kirim |
| Kirim sekarang | Tombol | Mencoba mengirim seluruh antrean |
| Status kirim | Penanda | Menunggu koneksi, Gagal kirim, Terkirim |

Pesan galat: "Hasil belum terkirim. Akan dicoba lagi saat ada koneksi."

**Test Scenario ringkas** (TS-VKPM-03; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-03 - Pencatatan hasil survei tanpa koneksi dan sinkronisasi`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Mencatat hasil survei saat tanpa koneksi | Tersimpan di perangkat dan "Menunggu dikirim" |
| Benar (Right) | Koneksi pulih | Terkirim otomatis dan satu kali |
| Kebalikan (Inverse) | Hasil terkirim lalu dibuka dari server | Sama dengan yang dicatat di perangkat |
| Batas (Boundary) | Koneksi putus saat mengirim | Hasil tetap di perangkat dan dicoba lagi |
| Batas (Boundary) | Pengiriman ganda | Server menolak catatan ganda |
| Batas (Boundary) | Tiga hasil dan 15 foto menunggu | Seluruhnya terkirim tanpa ada yang hilang |
| Silang (Cross-check) | Jumlah hasil di perangkat dibandingkan jumlah di server setelah sinkron | Sama |

