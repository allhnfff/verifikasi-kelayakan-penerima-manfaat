# FR-VKPM-02 Pencatatan hasil survei, izin, dan foto

| Atribut | Isi |
|---|---|
| Prioritas | Must (hasil survei); Should (foto) |
| Sumber | Lembar pendaftaran Kelompok 10 |
| Aktor | Pendamping; petugas verifikasi |
| Deskripsi | Pendamping mencatat hasil survei di lapangan: kunjungan, orang yang ditemui, kondisi sosial-ekonomi, dan catatan. Foto keadaan tempat tinggal hanya dapat ditambahkan bila penerima manfaat mengizinkan dan izin itu dicatat. Petugas menyatakan hasil lengkap atau mengembalikannya. Sistem hanya mencatat; penilaian tetap oleh manusia. |
| Task proses | T-02, T-03 |

**Diagram alur**

![Alur FR-VKPM-02](../vkpm/diagram/img/fr-fitur-02.png){height=5in}

**Acceptance criteria**

- **Given** pemohon berstatus "Ditugaskan", **When** pendamping mengirim hasil survei dengan kolom wajib terisi, **Then** hasil tersimpan terkait pemohon dan menunggu pemeriksaan petugas.
- **Given** izin foto tidak dicentang, **When** pendamping mencoba menambahkan foto, **Then** sistem menolak dan tombol tambah foto tidak aktif.
- **Given** hasil survei dinyatakan tidak lengkap oleh petugas, **When** petugas mengembalikannya dengan catatan, **Then** status tetap "Ditugaskan" dan pendamping melihat catatan pengembalian.
- **Given** petugas menyatakan hasil lengkap, **When** petugas menyimpan, **Then** status pemohon menjadi "Survei selesai".

**Mockup**

![Hasil survei](../vkpm/img/vkpm-02-hasil-survei.png){width=6.3in}

| Elemen | Jenis | Perilaku |
|---|---|---|
| Tanggal kunjungan, Orang yang ditemui, Status tempat tinggal | Kolom | Wajib |
| Kondisi sosial-ekonomi, Catatan pendamping | Kolom teks | Wajib |
| Izin foto | Kotak centang | Bila tidak dicentang, foto tidak dapat ditambahkan |
| Foto | Berkas gambar | JPG atau PNG; maksimal 5 MB; maksimal 5 foto |
| Simpan sebagai draf, Kirim hasil survei | Tombol | Draf dapat dilanjutkan; kirim memeriksa kolom wajib |

Pesan galat: "Kondisi wajib diisi."; "Foto harus JPG atau PNG dan tidak lebih dari 5 MB."

**Test Scenario ringkas** (TS-VKPM-02; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-02 - Pencatatan hasil survei, izin, dan foto`)

| Teknik | Skenario | Hasil diharapkan |
|---|---|---|
| Benar (Right) | Hasil survei dikirim dengan kolom wajib terisi | Tersimpan dan menunggu pemeriksaan |
| Benar (Right) | Foto ditambahkan dengan izin dicentang | Foto tersimpan terkait hasil survei |
| Benar (Right) | Foto ditambahkan tanpa izin | Ditolak |
| Kebalikan (Inverse) | Hasil disimpan lalu dibuka kembali | Seluruh isian sama |
| Batas (Boundary) | Foto 5 MB tepat | Diterima |
| Batas (Boundary) | Foto lebih dari 5 MB | Ditolak |
| Batas (Boundary) | Foto keenam | Ditolak |
| Batas (Boundary) | Catatan: kosong | Ditolak |
| Silang (Cross-check) | Jumlah foto di aplikasi dibandingkan jumlah foto pada rekap pendamping | Sama |

