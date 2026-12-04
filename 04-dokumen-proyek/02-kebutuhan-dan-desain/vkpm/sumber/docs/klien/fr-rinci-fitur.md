---
title: "FR Rinci per Fitur, Verifikasi Kelayakan Penerima Manfaat"
---

Dokumen untuk BMTZ. Setiap fitur dijelaskan dengan bahasa kerja: siapa memakai, apa yang terjadi, contoh kejadian, tampilan usulan, dan hal yang masih perlu dikonfirmasi BMTZ. Seluruh status DRAF; data pada gambar adalah data fiktif.

# FR-VKPM-01 Penugasan survei menurut wilayah

**Prioritas:** Must. **Yang memakai:** Petugas verifikasi.

**Apa yang dilakukan fitur ini.** Petugas menugaskan kunjungan survei atas pemohon terdata kepada pendamping yang wilayah pendampingannya mencakup wilayah pemohon. Wilayah pendampingan dibaca dari Kelompok 9; subsistem ini tidak menetapkannya.

**Contoh kejadian.**

- Bila pemohon di Kec. Contoh dan pendamping dengan wilayah Kec. Contoh yang masih berlaku, dan ketika petugas menugaskan survei dengan tanggal kunjungan, maka status pemohon menjadi "Ditugaskan" dan tugas muncul di daftar pendamping tersebut.
- Bila pendamping dengan wilayah di kecamatan lain, dan ketika petugas membuka pilihan pendamping, maka pendamping itu tidak tampil sebagai pilihan.
- Bila pendamping yang masa berlaku wilayahnya sudah habis, dan ketika petugas membuka pilihan pendamping, maka pendamping itu tidak tampil sebagai pilihan.

**Tampilan usulan.**

![Penugasan survei menurut wilayah](../../../img/vkpm-01-penugasan.png){width=6in}

**Alur.**

![Alur FR-VKPM-01](../../../diagram/img/fr-fitur-01.png){height=5in}

**Yang masih perlu dari BMTZ.** Siapa yang menugaskan survei; kontrak data wilayah pendampingan dengan Kelompok 9.

# FR-VKPM-02 Pencatatan hasil survei, izin, dan foto

**Prioritas:** Must (hasil survei); Should (foto). **Yang memakai:** Pendamping; petugas verifikasi.

**Apa yang dilakukan fitur ini.** Pendamping mencatat hasil survei di lapangan: kunjungan, orang yang ditemui, kondisi sosial-ekonomi, dan catatan. Foto keadaan tempat tinggal hanya dapat ditambahkan bila penerima manfaat mengizinkan dan izin itu dicatat. Petugas menyatakan hasil lengkap atau mengembalikannya. Sistem hanya mencatat; penilaian tetap oleh manusia.

**Contoh kejadian.**

- Bila pemohon berstatus "Ditugaskan", dan ketika pendamping mengirim hasil survei dengan kolom wajib terisi, maka hasil tersimpan terkait pemohon dan menunggu pemeriksaan petugas.
- Bila izin foto tidak dicentang, dan ketika pendamping mencoba menambahkan foto, maka sistem menolak dan tombol tambah foto tidak aktif.
- Bila hasil survei dinyatakan tidak lengkap oleh petugas, dan ketika petugas mengembalikannya dengan catatan, maka status tetap "Ditugaskan" dan pendamping melihat catatan pengembalian.
- Bila petugas menyatakan hasil lengkap, dan ketika petugas menyimpan, maka status pemohon menjadi "Survei selesai".

**Tampilan usulan.**

![Pencatatan hasil survei, izin, dan foto](../../../img/vkpm-02-hasil-survei.png){width=6in}

**Alur.**

![Alur FR-VKPM-02](../../../diagram/img/fr-fitur-02.png){height=5in}

**Yang masih perlu dari BMTZ.** Contoh formulir survei yang dipakai sekarang; jumlah foto yang wajar.

# FR-VKPM-03 Pencatatan hasil survei tanpa koneksi dan sinkronisasi

**Prioritas:** Must. **Yang memakai:** Pendamping.

**Apa yang dilakukan fitur ini.** Aplikasi pendamping tetap dapat dipakai untuk mencatat hasil survei dan foto saat tanpa koneksi. Hasil disimpan di perangkat, ditandai "Menunggu dikirim", dikirim otomatis saat koneksi pulih, dan tidak hilang atau terkirim ganda.

**Contoh kejadian.**

- Bila pendamping telah memuat tugasnya saat ada koneksi dan kini tanpa koneksi, dan ketika pendamping mengisi dan menyimpan hasil survei, maka hasil tersimpan di perangkat dan berstatus "Menunggu dikirim".
- Bila hasil survei menunggu dikirim, dan ketika koneksi pulih, maka hasil dikirim otomatis, tercatat di server satu kali, dan tanda berubah menjadi "Terkirim".
- Bila pengiriman terputus di tengah jalan, dan ketika pendamping mengirim ulang, maka server tidak membuat catatan ganda dan tidak menimpa hasil yang sudah ada tanpa pemberitahuan.
- Bila perangkat hilang atau dikunci, dan ketika akun pendamping dinonaktifkan, maka data lokal tidak dapat dibuka tanpa login ulang dan hasil yang sudah terkirim tidak terpengaruh.

**Tampilan usulan.**

![Pencatatan hasil survei tanpa koneksi dan sinkronisasi](../../../img/vkpm-03-luring.png){width=6in}

**Alur.**

![Alur FR-VKPM-03](../../../diagram/img/fr-fitur-03.png){height=5in}

**Yang masih perlu dari BMTZ.** Seberapa sering lokasi survei tanpa sinyal; jenis ponsel pendamping.

# FR-VKPM-04 Pengelolaan kriteria kelayakan tertulis

**Prioritas:** Must. **Yang memakai:** Pihak berwenang.

**Apa yang dilakukan fitur ini.** Kriteria kelayakan tertulis BMTZ disimpan sebagai data, bukan di kode program. Perubahan kriteria menerbitkan versi baru; penilaian lama tetap mengacu ke versi saat dinilai. Isi kriteria menunggu BMTZ.

**Contoh kejadian.**

- Bila kriteria versi 1 berlaku, dan ketika pihak berwenang menerbitkan versi 2, maka penilaian berikutnya memakai versi 2 dan penilaian lama tetap mengacu ke versi 1.
- Bila kode kriteria sudah dipakai pada versi yang sama, dan ketika pihak berwenang menyimpan, maka sistem menolak dan meminta kode lain.
- Bila pengguna bukan pihak berwenang, dan ketika mencoba mengubah kriteria, maka sistem menolak dengan 403.

**Tampilan usulan.**

![Pengelolaan kriteria kelayakan tertulis](../../../img/vkpm-04-kriteria.png){width=6in}

**Alur.**

![Alur FR-VKPM-04](../../../diagram/img/fr-fitur-04.png){height=5in}

**Yang masih perlu dari BMTZ.** Kriteria kelayakan tertulis BMTZ.

# FR-VKPM-05 Penilaian kelayakan menurut kriteria

**Prioritas:** Must. **Yang memakai:** Petugas verifikasi.

**Apa yang dilakukan fitur ini.** Petugas menilai pemohon pada setiap kriteria versi berlaku (memenuhi, tidak memenuhi, atau tidak dapat dinilai) berdasarkan hasil survei, dan menulis catatan. Sistem menampilkan ringkasan jumlah kriteria yang terpenuhi, tetapi tidak menetapkan kelayakan.

**Contoh kejadian.**

- Bila pemohon berstatus "Survei selesai", dan ketika petugas menilai seluruh kriteria wajib dan menyimpan dengan catatan, maka penilaian tersimpan beserta versi kriteria, penilai, dan waktu.
- Bila ada kriteria wajib belum dinilai, dan ketika petugas menyimpan, maka sistem menolak dan menyebut kriteria yang kurang.
- Bila seluruh kriteria terpenuhi, dan ketika petugas menyimpan, maka status tidak berubah menjadi "Layak"; keputusan tetap di tangan pihak berwenang.

**Tampilan usulan.**

![Penilaian kelayakan menurut kriteria](../../../img/vkpm-05-penilaian.png){width=6in}

**Alur.**

![Alur FR-VKPM-05](../../../diagram/img/fr-fitur-05.png){height=5in}

**Yang masih perlu dari BMTZ.** Bentuk jawaban kriteria (ya atau tidak, atau skor).

# FR-VKPM-06 Penggolongan menurut delapan asnaf

**Prioritas:** Must. **Yang memakai:** Petugas verifikasi.

**Apa yang dilakukan fitur ini.** Untuk penerima yang direncanakan menerima dana zakat, petugas memilih satu dari delapan golongan asnaf (fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, ibnu sabil) dan menulis dasarnya. Untuk dana infak atau sedekah, asnaf tidak diisi. Daftar asnaf yang dipakai BMTZ menunggu konfirmasi.

**Contoh kejadian.**

- Bila sumber dana zakat, dan ketika petugas memilih asnaf "Miskin" dan menulis dasarnya, maka penggolongan tersimpan dan status menjadi "Dinilai".
- Bila sumber dana zakat, dan ketika petugas menyimpan tanpa asnaf, maka sistem menolak dan meminta asnaf.
- Bila sumber dana infak, dan ketika petugas menyimpan tanpa asnaf, maka sistem menerima.

**Tampilan usulan.**

![Penggolongan menurut delapan asnaf](../../../img/vkpm-06-asnaf.png){width=6in}

**Alur.**

![Alur FR-VKPM-06](../../../diagram/img/fr-fitur-06.png){height=5in}

**Yang masih perlu dari BMTZ.** Daftar asnaf yang dipakai BMTZ; apakah infak dan sedekah digolongkan.

# FR-VKPM-07 Keputusan kelayakan beserta pemutus dan dasar

**Prioritas:** Must. **Yang memakai:** Pihak berwenang.

**Apa yang dilakukan fitur ini.** Pihak berwenang menetapkan layak atau tidak layak beserta dasar keputusan dan, bila layak, kategori bantuan. Sistem mencatat pemutus dan waktu, tidak menetapkan kelayakan secara otomatis. Pemisahan penilai dan pemutus tidak dimasukkan sebagai kebutuhan; dicatat sebagai kandidat CR-01 (5.4).

**Contoh kejadian.**

- Bila pemohon berstatus "Dinilai", dan ketika pihak berwenang memilih "Layak", mengisi dasar, dan kategori "Pendidikan", maka status menjadi "Layak" dan putusan, dasar, kategori, pemutus, dan waktu tersimpan.
- Bila pemohon berstatus "Dinilai" dan seluruh kriteria terpenuhi, dan ketika tidak ada pihak berwenang yang memutuskan, maka status tidak berubah.
- Bila pihak berwenang memilih "Tidak layak" tanpa dasar, dan ketika menyimpan, maka sistem menolak dan meminta dasar.

**Tampilan usulan.**

![Keputusan kelayakan beserta pemutus dan dasar](../../../img/vkpm-07-keputusan.png){width=6in}

**Alur.**

![Alur FR-VKPM-07](../../../diagram/img/fr-fitur-07.png){height=5in}

**Yang masih perlu dari BMTZ.** Siapa pihak yang memutuskan; daftar kategori bantuan.

# FR-VKPM-08 Pencatatan keberatan atas keputusan

**Prioritas:** Must. **Yang memakai:** Petugas verifikasi; pihak berwenang.

**Apa yang dilakukan fitur ini.** Penerima manfaat dapat menyampaikan keberatan atas keputusan kepada BMTZ. Petugas mencatat keberatan (tanggal, cara penerimaan, alasan), lalu pihak berwenang meninjau dan memilih hasil. Keputusan lama tidak dihapus. Batas waktu pengajuan dan jalur tinjauan menunggu konfirmasi BMTZ.

**Contoh kejadian.**

- Bila keputusan "Tidak layak" sudah tersimpan, dan ketika petugas mencatat keberatan dengan alasan, maka status menjadi "Keberatan diajukan" dan keputusan lama tetap tersimpan.
- Bila keberatan diajukan, dan ketika peninjau memilih "Putusan diubah" dan membuat keputusan baru, maka keputusan baru berlaku dan keputusan lama menjadi riwayat.
- Bila keberatan diajukan, dan ketika peninjau memilih "Putusan dipertahankan", maka status kembali ke putusan semula dan hasil tinjauan tercatat.

**Tampilan usulan.**

![Pencatatan keberatan atas keputusan](../../../img/vkpm-08-keberatan.png){width=6in}

**Alur.**

![Alur FR-VKPM-08](../../../diagram/img/fr-fitur-08.png){height=5in}

**Yang masih perlu dari BMTZ.** Batas waktu pengajuan keberatan; siapa yang meninjau.

# FR-VKPM-09 Masa berlaku status kelayakan dan verifikasi ulang

**Prioritas:** Must. **Yang memakai:** Pihak berwenang; petugas verifikasi.

**Apa yang dilakukan fitur ini.** Setiap status "Layak" memiliki tanggal mulai dan tanggal berakhir. Sistem menampilkan daftar penerima yang mendekati atau melewati tanggal berakhir, dan petugas menugaskan survei ulang lewat FR-VKPM-01. Penerima yang melewati tanggal berakhir tanpa verifikasi ulang berstatus "Perlu verifikasi ulang". Lama berlaku menunggu konfirmasi BMTZ (usulan awal 12 bulan, peringatan 30 hari).

**Contoh kejadian.**

- Bila keputusan "Layak" disimpan pada 10/11/2026 dengan lama berlaku 12 bulan, dan ketika tanggal berakhir dihitung, maka tanggal berakhir adalah 10/11/2027.
- Bila penerima berlaku sampai 05/12/2026 dan peringatan 30 hari, dan ketika tanggal hari ini 18/11/2026, maka penerima tampil pada daftar jatuh tempo.
- Bila tanggal berakhir telah lewat tanpa verifikasi ulang, dan ketika hari berganti, maka status menjadi "Perlu verifikasi ulang".
- Bila survei ulang ditugaskan dan keputusan baru "Layak" disimpan, dan ketika tanggal berakhir dihitung ulang, maka masa berlaku baru dihitung dari keputusan baru.

**Tampilan usulan.**

![Masa berlaku status kelayakan dan verifikasi ulang](../../../img/vkpm-09-verifikasi-ulang.png){width=6in}

**Alur.**

![Alur FR-VKPM-09](../../../diagram/img/fr-fitur-09.png){height=5in}

**Yang masih perlu dari BMTZ.** Lama masa berlaku; berapa hari sebelum jatuh tempo diingatkan.

# FR-VKPM-10 Daftar, pencarian, dan rekap verifikasi

**Prioritas:** Should. **Yang memakai:** Petugas verifikasi; pihak berwenang.

**Apa yang dilakukan fitur ini.** Pengguna mencari dan menyaring penerima menurut nama, wilayah, status, asnaf, dan periode, serta melihat rekap jumlah per status dan per asnaf. Hasil dibatasi menurut peran dan wilayah.

**Contoh kejadian.**

- Bila data terdapat 48 penerima, dan ketika pengguna menyaring menurut wilayah dan status, maka sistem menampilkan hanya yang cocok beserta jumlahnya.
- Bila periode dengan tanggal akhir sebelum tanggal awal, dan ketika pengguna menyaring, maka sistem menolak dan menjelaskan.
- Bila pendamping membuka daftar, dan ketika pendamping mencari penerima di luar wilayahnya, maka sistem tidak menampilkan hasil.

**Tampilan usulan.**

![Daftar, pencarian, dan rekap verifikasi](../../../img/vkpm-10-rekap.png){width=6in}

**Alur.**

![Alur FR-VKPM-10](../../../diagram/img/fr-fitur-10.png){height=5in}

**Yang masih perlu dari BMTZ.** Rekap tambahan yang dibutuhkan pihak berwenang.

# FR-VKPM-11 Peran, hak akses menurut wilayah, dan catatan akses

**Prioritas:** Must (peran dan akses); Should (catatan akses). **Yang memakai:** Admin.

**Apa yang dilakukan fitur ini.** Admin mengelola akun Google, peran, dan status. Hak akses diperiksa di server: pendamping hanya membuka penerima di wilayah pendampingannya (dibaca dari Kelompok 9), peran lain menurut tabel peran subsistem. Staf wajib memakai TOTP. Setiap pembukaan data penerima dicatat (siapa, data siapa, kapan).

**Contoh kejadian.**

- Bila pendamping dengan wilayah Kec. Contoh, dan ketika pendamping membuka penerima di Kec. Lain lewat tautan langsung, maka sistem menolak dengan 403.
- Bila Admin menambah akun dan peran, dan ketika Admin menyimpan, maka akun dapat login dan hanya melihat menu perannya.
- Bila pengguna membuka data penerima, dan ketika Admin melihat catatan akses, maka tampil pengguna, penerima, dan waktu.

**Tampilan usulan.**

![Peran, hak akses menurut wilayah, dan catatan akses](../../../img/vkpm-11-peran.png){width=6in}

**Alur.**

![Alur FR-VKPM-11](../../../diagram/img/fr-fitur-11.png){height=5in}

**Yang masih perlu dari BMTZ.** Daftar peran dan jumlah akun; lama simpan catatan akses.

# FR-VKPM-12 Layanan data untuk Kelompok 9 dan Kelompok 12

**Prioritas:** Must. **Yang memakai:** Sistem Kelompok 9; sistem Kelompok 12.

**Apa yang dilakukan fitur ini.** Subsistem menyediakan API: (1) status kelayakan penerima beserta masa berlaku untuk Kelompok 9; (2) rekap jumlah penerima per asnaf dan per wilayah, tanpa identitas perseorangan dan memakai kode wilayah administrasi, untuk Kelompok 12, beserta waktu pembaruan. Subsistem juga membaca pemohon dan wilayah pendampingan dari Kelompok 9. Kontrak rinci ada di OpenAPI.

**Contoh kejadian.**

- Bila Kelompok 12 memiliki kredensial sah, dan ketika mengambil rekap per asnaf dan wilayah, maka respons memuat jumlah dan waktu pembaruan, tanpa nama, NIK, atau alamat.
- Bila Kelompok 9 memiliki kredensial sah, dan ketika mengambil status penerima, maka respons memuat status kelayakan, tanggal keputusan, dan masa berlaku.
- Bila kredensial tidak sah, dan ketika memanggil API, maka sistem menjawab 401 atau 403.

**Alur.**

![Alur FR-VKPM-12](../../../diagram/img/fr-fitur-12.png){height=5in}

**Yang masih perlu dari BMTZ.** Kontrak API dengan Kelompok 9 dan Kelompok 12.

