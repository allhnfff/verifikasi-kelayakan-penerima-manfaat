# -*- coding: utf-8 -*-
# Data terstruktur 12 fitur (FR). Dipakai untuk dokumen FR lengkap (satu dokumen) dan, nanti,
# satu dokumen per FR untuk repo. Aman untuk klien: tanpa nama kelompok, tanpa kesulitan.
# Semua contoh data fiktif. Semua butir berstatus usulan sampai dikonfirmasi BMTZ.

FITUR = [
 dict(
  no=1, fr="FR-PVPM-01", nama="Pendataan pemohon", prioritas="Tinggi", pengguna="Petugas pendataan",
  sumber="Pertemuan BMTZ 23 Okt 2026: pendataan masih memakai formulir dan dokumen fisik; data yang dibahas mencakup nama, tujuan atau kebutuhan, dan kategori bantuan",
  tujuan="Menggantikan formulir kertas dengan isian di aplikasi sehingga data pemohon tersimpan rapi, mudah dicari, dan tersedia untuk laporan dan audit.",
  pre="Petugas sudah login.",
  post="Pemohon tersimpan dengan status \"Diajukan\" dan muncul di daftar pemohon.",
  alur=[
   "Petugas memilih \"Pemohon baru\".",
   "Petugas memilih jenis pemohon: perorangan atau lembaga.",
   "Petugas mengisi nama, alamat, tujuan atau kebutuhan bantuan, dan kategori bantuan.",
   "Petugas menekan \"Simpan\".",
   "Aplikasi memeriksa kolom wajib dan format, lalu menyimpan data dengan status \"Diajukan\"."],
  alt=[
   ("Pemohon perorangan tidak punya NIK", "Petugas mengosongkan NIK dan mengisi alasan; data tetap tersimpan"),
   ("Pemohon berupa lembaga (mis. pengurus musala)", "NIK tidak diwajibkan; nama lembaga dan penanggung jawab wajib diisi"),
   ("Kolom wajib kosong", "Aplikasi menolak dan menyebutkan kolom yang kurang; data tidak tersimpan"),
   ("NIK bukan 16 angka", "Aplikasi menolak dan menampilkan pesan format NIK")],
  data=[
   ("Jenis pemohon", "Pilihan", "Ya", "Perorangan atau lembaga"),
   ("Nama", "Teks", "Ya", "Tidak boleh kosong"),
   ("NIK", "Angka", "Perorangan, bila ada", "16 angka (usulan; menunggu konfirmasi)"),
   ("Alamat", "Teks", "Ya", ""),
   ("Penanggung jawab", "Teks", "Lembaga", "Wajib untuk pemohon lembaga"),
   ("Tujuan atau kebutuhan bantuan", "Teks", "Ya", ""),
   ("Kategori bantuan", "Pilihan", "Ya", "Mengikuti daftar kategori BMTZ"),
   ("Status", "Otomatis", "-", "Diisi \"Diajukan\" saat pertama disimpan"),
   ("Tanggal diajukan", "Otomatis", "-", "Tanggal penyimpanan")],
  aturan=["Satu pemohon dicatat sekali; data dapat dilengkapi kemudian.", "Data perorangan termasuk data pribadi dan hanya dapat dibuka pihak yang berwenang (Fitur 06)."],
  tests=[
   ("Petugas mengisi formulir \"Siti Aminah\", alamat \"Jl. Mawar No. 5\", tujuan \"biaya sekolah anak\", kategori \"Pendidikan\"", "Data tersimpan dengan status \"Diajukan\" dan muncul di daftar"),
   ("Formulir dikirim tanpa nama", "Aplikasi menolak dengan pesan \"Nama wajib diisi\"; data tidak tersimpan"),
   ("Pemohon lembaga \"Musala Al-Hidayah\" dengan tujuan \"pembangunan musala\" tanpa NIK", "Data tersimpan; NIK tidak diwajibkan"),
   ("NIK diisi 15 angka", "Aplikasi menolak dengan pesan format NIK"),
   ("Kategori bantuan tidak dipilih", "Aplikasi menolak dan menyebutkan kolom kategori")],
  konfirmasi=["Kolom wajib sesuai formulir BMTZ yang berlaku.", "Daftar dan nama kategori bantuan.", "Apakah NIK wajib untuk semua pemohon perorangan."],
  diagram='''flowchart LR
  A(["Mulai"]) --> B["Pilih Pemohon baru"]
  B --> C["Pilih jenis pemohon"]
  C --> D["Isi data pemohon"]
  D --> E{"Kolom wajib lengkap dan valid?"}
  E -- "Tidak" --> F["Tampilkan pesan kolom yang salah"]
  F --> D
  E -- "Ya" --> G["Simpan, status Diajukan"]
  G --> H(["Selesai"])'''),

 dict(
  no=2, fr="FR-PVPM-02", nama="Unggah dokumen pendukung", prioritas="Tinggi", pengguna="Petugas pendataan",
  sumber="Pertemuan BMTZ 23 Okt 2026: dokumen pendukung berupa salinan KTP, SKTM, dan dokumen lain; usulan unggah proposal bantuan, terutama PDF",
  tujuan="Menyimpan dokumen pemohon secara digital pada data pemohon sehingga arsip tertata, mudah ditelusuri, dan kelengkapannya dapat diperiksa.",
  pre="Pemohon sudah tercatat (Fitur 01).",
  post="Berkas tersimpan dan tertaut pada pemohon; kelengkapan dokumen tampil.",
  alur=[
   "Petugas membuka data pemohon dan memilih \"Tambah dokumen\".",
   "Petugas memilih jenis dokumen: KTP, SKTM, proposal, atau lain.",
   "Petugas memilih berkas dari perangkat.",
   "Aplikasi memeriksa jenis dan ukuran berkas.",
   "Aplikasi menyimpan berkas dan menampilkannya pada daftar dokumen pemohon."],
  alt=[
   ("Jenis dokumen \"lain\"", "Petugas wajib mengisi keterangan jenis dokumen"),
   ("Berkas keliru dan perlu diganti", "Petugas mengunggah berkas pengganti; berkas lama tidak hilang dari riwayat (usulan)"),
   ("Jenis berkas tidak diizinkan", "Aplikasi menolak dan menyebutkan jenis berkas yang diizinkan"),
   ("Ukuran berkas melebihi batas", "Aplikasi menolak dan menyebutkan batas ukuran"),
   ("Unggah gagal (koneksi terputus)", "Aplikasi menampilkan pesan agar mencoba lagi; data pemohon tidak hilang")],
  data=[
   ("Jenis dokumen", "Pilihan", "Ya", "KTP, SKTM, proposal, atau lain"),
   ("Berkas", "PDF atau gambar", "Ya", "Batas ukuran menunggu konfirmasi (usulan 5 MB)"),
   ("Keterangan", "Teks", "Jenis \"lain\"", ""),
   ("Tanggal unggah", "Otomatis", "-", ""),
   ("Diunggah oleh", "Otomatis", "-", "Akun petugas yang login")],
  aturan=["Dokumen berisi data pribadi; hanya peran berwenang yang dapat membukanya (Fitur 06).", "Kelengkapan dihitung dari daftar dokumen wajib per jenis bantuan (daftar menunggu konfirmasi)."],
  tests=[
   ("Petugas mengunggah \"proposal-contoh.pdf\" berjenis \"proposal\"", "Berkas tersimpan dan tampil pada daftar dokumen pemohon"),
   ("Petugas mengunggah berkas program (.exe)", "Aplikasi menolak dan menyebutkan jenis yang diizinkan"),
   ("Berkas melebihi batas ukuran", "Aplikasi menolak dan menyebutkan batas ukuran"),
   ("Jenis \"lain\" dipilih tanpa keterangan", "Aplikasi meminta keterangan diisi"),
   ("KTP dan SKTM sudah diunggah, proposal belum (jenis bantuan butuh proposal)", "Kelengkapan menunjukkan proposal belum ada")],
  konfirmasi=["Daftar dokumen wajib untuk tiap jenis bantuan.", "Batas ukuran dan format berkas.", "Apakah berkas lama perlu disimpan saat diganti."],
  diagram='''flowchart LR
  A(["Mulai"]) --> B["Buka data pemohon"]
  B --> C["Pilih jenis dokumen dan berkas"]
  C --> D{"Jenis dan ukuran diizinkan?"}
  D -- "Tidak" --> E["Tampilkan pesan penolakan"]
  E --> C
  D -- "Ya" --> F["Simpan dan tautkan ke pemohon"]
  F --> G["Perbarui kelengkapan dokumen"]
  G --> H(["Selesai"])'''),

 dict(
  no=3, fr="FR-PVPM-03", nama="Pencatatan hasil asesmen", prioritas="Tinggi", pengguna="Petugas pendataan",
  sumber="Pertemuan BMTZ 23 Okt 2026: BMTZ melakukan asesmen atas kondisi pemohon, termasuk kebutuhan bantuan dan kondisi sosial-ekonomi",
  tujuan="Menyimpan hasil penilaian BMTZ sehingga keputusan kelayakan memiliki dasar tercatat yang dapat ditelusuri kembali. Penilaian tetap dilakukan manusia; aplikasi hanya menyimpan hasilnya.",
  pre="Pemohon berstatus \"Diajukan\".",
  post="Hasil asesmen tersimpan pada pemohon; status menjadi \"Diasesmen\".",
  alur=[
   "Petugas membuka data pemohon dan memilih \"Isi hasil asesmen\".",
   "Petugas mengisi tanggal asesmen, kondisi sosial-ekonomi, kebutuhan bantuan, dan catatan.",
   "Petugas menekan \"Simpan\".",
   "Aplikasi menyimpan hasil asesmen dan mengubah status menjadi \"Diasesmen\"."],
  alt=[
   ("Dokumen pendukung belum lengkap", "Pemohon ditandai \"Dokumen belum lengkap\"; asesmen dapat dilanjutkan setelah dokumen dilengkapi (usulan)"),
   ("Catatan kosong", "Aplikasi menolak dan meminta catatan diisi"),
   ("Asesmen perlu dikoreksi", "Petugas mengubah isian; perubahan dan waktunya tercatat")],
  data=[
   ("Tanggal asesmen", "Tanggal", "Ya", "Tidak boleh tanggal yang belum terjadi"),
   ("Penilai", "Otomatis", "-", "Akun petugas yang login"),
   ("Kondisi sosial-ekonomi", "Teks atau pilihan", "Ya", "Indikator menunggu konfirmasi BMTZ"),
   ("Kebutuhan bantuan", "Teks", "Ya", ""),
   ("Catatan", "Teks", "Ya", "")],
  aturan=["Aplikasi tidak menghitung skor dan tidak memutuskan kelayakan.", "Data kondisi ekonomi dan kesehatan keluarga termasuk data pribadi yang sensitif (Fitur 06)."],
  tests=[
   ("Petugas menyimpan hasil asesmen dengan catatan terisi untuk pemohon berstatus \"Diajukan\"", "Status berubah menjadi \"Diasesmen\" dan hasil tersimpan"),
   ("Hasil asesmen disimpan tanpa catatan", "Aplikasi menolak dan meminta catatan diisi"),
   ("Tanggal asesmen diisi tanggal besok", "Aplikasi menolak dan menyebutkan tanggal tidak valid"),
   ("Petugas mengoreksi hasil asesmen", "Perubahan tersimpan dan riwayat perubahan tercatat")],
  konfirmasi=["Tahapan asesmen dan indikator yang dipakai BMTZ.", "Apakah asesmen berupa kunjungan, wawancara, atau penilaian berkas.", "Siapa yang boleh mengisi hasil asesmen."],
  diagram='''flowchart LR
  A(["Mulai"]) --> B["Buka pemohon berstatus Diajukan"]
  B --> C["Isi hasil asesmen"]
  C --> D{"Catatan terisi dan tanggal valid?"}
  D -- "Tidak" --> E["Tampilkan pesan"]
  E --> C
  D -- "Ya" --> F["Simpan hasil asesmen"]
  F --> G["Status menjadi Diasesmen"]
  G --> H(["Selesai"])'''),

 dict(
  no=4, fr="FR-PVPM-04", nama="Penetapan kelayakan dan golongan", prioritas="Tinggi", pengguna="Pihak berwenang BMTZ",
  sumber="Pertemuan BMTZ 23 Okt 2026: BMTZ mengelompokkan calon penerima menurut kategori mustahik atau asnaf; kelayakan tetap menjadi kewenangan BMTZ, aplikasi hanya mencatat",
  tujuan="Mencatat keputusan kelayakan beserta alasan, kategori, dan golongan asnaf sehingga keputusan dapat dipertanggungjawabkan dan ditelusuri saat audit. Aplikasi tidak pernah memutuskan kelayakan sendiri.",
  pre="Pengguna berperan pihak berwenang; ada pemohon berstatus \"Diasesmen\".",
  post="Pemohon berstatus \"Layak\" atau \"Tidak layak\"; putusan, alasan, kategori, golongan, penetap, dan waktu tersimpan.",
  alur=[
   "Pihak berwenang membuka antrean pemohon berstatus \"Diasesmen\".",
   "Pihak berwenang membuka satu pemohon dan melihat data, dokumen, dan hasil asesmen.",
   "Pihak berwenang memilih \"Layak\" atau \"Tidak layak\" dan mengisi alasan.",
   "Bila layak, pihak berwenang memilih kategori bantuan dan, untuk dana zakat, golongan asnaf.",
   "Pihak berwenang menekan \"Simpan\"; aplikasi mencatat keputusan, penetap, dan waktu."],
  alt=[
   ("Dana bukan zakat (mis. infak atau sedekah)", "Golongan asnaf tidak diwajibkan (menunggu konfirmasi)"),
   ("Keputusan perlu ditinjau ulang", "Keputusan baru ditambahkan; keputusan lama tetap tersimpan sebagai riwayat"),
   ("Alasan kosong", "Aplikasi menolak dan meminta alasan"),
   ("Layak dipilih tanpa kategori", "Aplikasi menolak dan meminta kategori dipilih"),
   ("Pengguna tanpa peran berwenang mencoba menetapkan", "Aplikasi menolak akses")],
  data=[
   ("Putusan", "Pilihan", "Ya", "Layak atau tidak layak"),
   ("Alasan", "Teks", "Ya", ""),
   ("Kategori bantuan", "Pilihan", "Bila layak", ""),
   ("Golongan asnaf", "Pilihan", "Bila dana zakat", "Daftar golongan menunggu konfirmasi"),
   ("Penetap", "Otomatis", "-", "Akun yang login"),
   ("Waktu", "Otomatis", "-", "")],
  aturan=["Tidak ada persetujuan otomatis: status berubah hanya karena tindakan pihak berwenang.", "Riwayat keputusan tidak dihapus."],
  tests=[
   ("Pihak berwenang memilih \"Layak\", mengisi alasan, kategori \"Pendidikan\", dan satu golongan asnaf", "Status menjadi \"Layak\"; putusan, alasan, kategori, golongan, penetap, dan waktu tersimpan"),
   ("Seluruh dokumen pemohon lengkap tetapi belum ada keputusan", "Status tetap \"Diasesmen\" (tidak ada persetujuan otomatis)"),
   ("\"Tidak layak\" dipilih tanpa alasan", "Aplikasi menolak dan meminta alasan"),
   ("Petugas pendataan mencoba menetapkan kelayakan", "Aplikasi menolak akses"),
   ("Keputusan diubah dari \"Tidak layak\" menjadi \"Layak\"", "Keputusan baru tersimpan dan keputusan lama tetap ada di riwayat")],
  konfirmasi=["Siapa pihak berwenang yang memutuskan dan siapa yang menyetujui penyaluran.", "Daftar golongan asnaf yang dipakai.", "Apakah keputusan satu tahap atau berjenjang."],
  diagram='''flowchart LR
  A(["Mulai"]) --> B["Buka antrean Diasesmen"]
  B --> C["Tinjau data, dokumen, asesmen"]
  C --> D{"Putusan"}
  D -- "Layak" --> E["Isi alasan, kategori, asnaf"]
  D -- "Tidak layak" --> F["Isi alasan"]
  E --> G["Simpan keputusan"]
  F --> G
  G --> H(["Status Layak atau Tidak layak"])'''),

 dict(
  no=5, fr="FR-PVPM-08", nama="Pencarian, filter, dan rekap", prioritas="Tinggi", pengguna="Petugas pendataan, pihak berwenang BMTZ",
  sumber="Pertemuan BMTZ 23 Okt 2026: sistem diharapkan mendukung pencarian, pemfilteran, dan rekap jumlah penerima serta nominal per kategori dan periode, untuk laporan internal, laporan ke pihak terkait, dan audit",
  tujuan="Memudahkan menemukan data penerima dan menyusun laporan tanpa menghitung manual.",
  pre="Pengguna sudah login.",
  post="Daftar hasil pencarian dan rekap tampil sesuai filter dan hak akses pengguna.",
  alur=[
   "Pengguna membuka menu \"Penerima\" dan mengetik kata kunci.",
   "Pengguna memilih filter: kategori, periode, status, atau golongan asnaf.",
   "Aplikasi menampilkan daftar yang sesuai.",
   "Pengguna membuka \"Rekap\"; aplikasi menampilkan jumlah penerima dan total nominal per kategori dan periode."],
  alt=[
   ("Tidak ada data yang sesuai", "Aplikasi menampilkan \"tidak ada data\""),
   ("Tanggal akhir lebih awal dari tanggal awal", "Aplikasi menolak dan menjelaskan periode tidak valid"),
   ("Pengguna meminta unduhan laporan", "Berlaku bila BMTZ menyetujui ekspor; format menunggu konfirmasi (prioritas Rendah)")],
  data=[
   ("Kata kunci", "Teks", "Tidak", "Mencari nama pemohon"),
   ("Kategori", "Pilihan", "Tidak", ""),
   ("Periode", "Rentang tanggal", "Tidak", "Tanggal awal tidak melebihi tanggal akhir"),
   ("Status", "Pilihan", "Tidak", "Diajukan, Diasesmen, Layak, Tidak layak, Disalurkan"),
   ("Keluaran rekap", "Angka", "-", "Jumlah penerima dan total nominal")],
  aturan=["Hasil hanya memuat data yang boleh dilihat pengguna (Fitur 06).", "Rekap untuk pihak luar tidak memuat nama, NIK, atau alamat."],
  tests=[
   ("Oktober 2026 ada 3 penerima kategori \"Pendidikan\" (total Rp3.000.000) dan 2 kategori \"Kesehatan\"; pengguna memfilter \"Pendidikan\" Oktober 2026", "Aplikasi menampilkan 3 penerima dan total Rp3.000.000"),
   ("Pengguna mencari nama yang tidak ada", "Aplikasi menampilkan \"tidak ada data\""),
   ("Periode diisi dari 31 Oktober sampai 1 Oktober", "Aplikasi menolak dan menjelaskan periode tidak valid"),
   ("Rekap dibuka pada periode tanpa bantuan", "Jumlah dan total ditampilkan 0")],
  konfirmasi=["Bentuk dan format laporan yang dibutuhkan.", "Apakah laporan perlu diunduh (Excel atau PDF).", "Satuan periode: bulan, triwulan, atau tahun."],
  diagram='''flowchart LR
  A(["Mulai"]) --> B["Isi kata kunci dan filter"]
  B --> C{"Periode valid?"}
  C -- "Tidak" --> D["Tampilkan pesan"]
  D --> B
  C -- "Ya" --> E["Tampilkan daftar sesuai hak akses"]
  E --> F["Buka rekap"]
  F --> G["Tampilkan jumlah dan total nominal"]
  G --> H(["Selesai"])'''),

 dict(
  no=6, fr="FR-PVPM-09", nama="Hak akses menurut peran", prioritas="Tinggi", pengguna="Seluruh pengguna",
  sumber="Pertemuan BMTZ 23 Okt 2026: hak akses dan keamanan dokumen perlu dikonfirmasi; data identitas, KTP, dan SKTM bersifat pribadi",
  tujuan="Memastikan data dan dokumen pribadi hanya dibuka oleh pihak yang berwenang.",
  pre="Pengguna sudah login dan memiliki satu peran.",
  post="Akses diizinkan atau ditolak sesuai peran, dan penolakan tidak dapat dilewati.",
  alur=[
   "Pengguna membuka halaman atau data.",
   "Aplikasi memeriksa peran pengguna terhadap tindakan yang diminta.",
   "Bila sesuai, aplikasi menampilkan halaman atau data.",
   "Bila tidak sesuai, aplikasi menolak dan menampilkan pesan tanpa membuka data."],
  alt=[
   ("Pengguna mengetik alamat halaman secara langsung", "Pemeriksaan tetap dilakukan; akses ditolak bila bukan haknya"),
   ("Peran diubah Admin saat pengguna sedang login", "Perubahan berlaku pada permintaan berikutnya"),
   ("Akun dinonaktifkan", "Pengguna tidak dapat masuk dan sesi berakhir")],
  data=[
   ("Peran", "Pilihan", "Ya", "Petugas pendataan, pihak berwenang, Admin (nama peran menunggu konfirmasi)"),
   ("Tindakan", "Daftar", "-", "Lihat, ubah, unggah, buka dokumen, tetapkan, kelola akun")],
  aturan=[
   "Pemeriksaan hak akses dilakukan oleh aplikasi, bukan sekadar menyembunyikan menu.",
   "Matriks berikut adalah usulan awal dan menunggu konfirmasi BMTZ.",
   "MATRIKS"],
  tests=[
   ("Pengguna tanpa peran Admin membuka halaman kelola akun", "Akses ditolak"),
   ("Petugas pendataan membuka halaman penetapan kelayakan lewat alamat langsung", "Akses tetap ditolak"),
   ("Pihak berwenang membuka dokumen KTP pemohon", "Dokumen terbuka dan akses tercatat (Fitur 10)"),
   ("Akun dinonaktifkan saat sedang login", "Permintaan berikutnya ditolak")],
  konfirmasi=["Peran apa saja yang ada di BMTZ dan hak masing-masing.", "Apakah akses dibatasi per wilayah atau per program.", "Siapa yang boleh membuka dokumen KTP dan SKTM."],
  diagram='''flowchart LR
  A(["Pengguna meminta akses"]) --> B{"Sudah login?"}
  B -- "Tidak" --> C["Arahkan ke layar login"]
  B -- "Ya" --> D{"Peran berhak atas tindakan ini?"}
  D -- "Ya" --> E["Tampilkan data"]
  D -- "Tidak" --> F["Tolak dan tampilkan pesan"]
  E --> G(["Selesai"])
  F --> G'''),

 dict(
  no=7, fr="FR-PVPM-10", nama="Pengelolaan akun dan peran", prioritas="Tinggi", pengguna="Admin",
  sumber="Workbook 8.9 dan 8.10; pertemuan klien. Tampilan dan proses masuk (login) mengikuti FR Umum 1: Layar login",
  tujuan="Admin mengelola akun dan peran pengguna proyek ini sehingga akses dapat dikendalikan dan ditelusuri. Proses masuk (login) memakai layar login umum yang sama untuk seluruh aplikasi BMTZ dan tidak diulang di sini.",
  pre="Pengguna berperan Admin sudah login melalui layar login umum.",
  post="Akun baru, perubahan peran, atau status akun tersimpan dan berlaku pada permintaan berikutnya.",
  alur=[
   "Admin membuka menu \"Kelola akun\".",
   "Admin membuat akun baru dengan nama pengguna, kata sandi, dan peran.",
   "Aplikasi menyimpan akun dan menampilkannya pada tabel akun.",
   "Admin dapat mengubah peran, menonaktifkan atau mengaktifkan akun, dan mengatur ulang kata sandi."],
  alt=[
   ("Nama pengguna sudah dipakai", "Aplikasi menolak dan menyebut nama sudah dipakai"),
   ("Kata sandi kurang dari minimum", "Aplikasi menolak (batas menunggu konfirmasi)"),
   ("Peran belum dipilih", "Aplikasi meminta peran dipilih"),
   ("Pengguna lupa kata sandi", "Admin mengatur ulang kata sandi"),
   ("Pengguna non-Admin membuka menu", "Akses ditolak")],
  data=[
   ("Nama pengguna", "Teks", "Ya", "Unik"),
   ("Kata sandi", "Teks tersembunyi", "Ya", "Panjang minimum menunggu konfirmasi; disimpan dalam bentuk terenkripsi satu arah"),
   ("Peran", "Pilihan", "Ya", "Ditetapkan Admin"),
   ("Status akun", "Pilihan", "Ya", "Aktif atau nonaktif")],
  aturan=["Kata sandi tidak pernah ditampilkan atau disimpan sebagai teks biasa.", "Hanya Admin yang dapat mengelola akun."],
  tests=[
   ("Admin membuat akun baru dengan peran \"Petugas pendataan\"", "Akun aktif tampil di tabel akun dan dapat dipakai masuk"),
   ("Admin membuat akun dengan nama pengguna yang sudah dipakai", "Aplikasi menolak dengan pesan nama sudah dipakai"),
   ("Akun sudah dinonaktifkan", "Pemilik akun ditolak saat masuk"),
   ("Pengguna non-Admin membuka menu kelola akun", "Akses ditolak")],
  konfirmasi=["Siapa Admin di pihak BMTZ.", "Aturan kata sandi dan masa berlaku sesi.", "Apakah pengelolaan akun lintas modul dipegang owner pada menu Pengaturan sehingga fitur ini dipindah ke FR umum."],
  diagram='''flowchart LR
  A(["Buka menu Kelola akun"]) --> B["Isi nama pengguna, kata sandi, peran"]
  B --> C{"Data valid dan nama unik?"}
  C -- "Tidak" --> D["Tampilkan pesan galat"]
  D --> B
  C -- "Ya" --> E["Simpan akun"]
  E --> F["Tampil di tabel akun"]
  F --> G(["Selesai"])'''),

 dict(
  no=8, fr="FR-PVPM-06", nama="Pencatatan nominal dan tujuan bantuan", prioritas="Menengah", pengguna="Petugas pendataan",
  sumber="Pertemuan BMTZ 23 Okt 2026: setelah verifikasi, nominal bantuan dapat dicatat pada data penerima beserta tujuan; bantuan terutama berupa uang",
  tujuan="Mencatat besar dan tujuan bantuan pada data penerima sehingga rekap dan laporan dapat disusun. Batas dengan modul penyaluran bantuan menunggu konfirmasi.",
  pre="Pemohon berstatus \"Layak\".",
  post="Catatan bantuan tersimpan; status pemohon menjadi \"Disalurkan\".",
  alur=[
   "Petugas membuka pemohon berstatus \"Layak\" dan memilih \"Catat bantuan\".",
   "Petugas mengisi nominal, tujuan, dan tanggal.",
   "Petugas menekan \"Simpan\".",
   "Aplikasi menyimpan catatan bantuan dan mengubah status menjadi \"Disalurkan\"."],
  alt=[
   ("Bantuan diberikan bertahap", "Beberapa catatan bantuan dapat ditambahkan pada satu pemohon (menunggu konfirmasi)"),
   ("Pemohon berstatus \"Tidak layak\" atau belum diputuskan", "Aplikasi menolak pencatatan"),
   ("Nominal nol, negatif, atau bukan angka", "Aplikasi menolak dan menyebutkan format"),
   ("Nominal salah catat", "Koreksi dicatat sebagai riwayat; catatan lama tidak dihapus")],
  data=[
   ("Nominal", "Angka (rupiah)", "Ya", "Lebih dari 0"),
   ("Tujuan bantuan", "Teks", "Ya", ""),
   ("Tanggal", "Tanggal", "Ya", "Tidak boleh tanggal yang belum terjadi"),
   ("Jenis bantuan", "Pilihan", "Tidak", "Uang; jenis lain menunggu konfirmasi"),
   ("Dicatat oleh", "Otomatis", "-", "Akun yang login")],
  aturan=["Hanya pemohon berstatus \"Layak\" yang dapat dicatat bantuannya.", "Aplikasi mencatat; penyerahan dana tidak dilakukan oleh aplikasi."],
  tests=[
   ("Pemohon berstatus \"Layak\"; petugas menyimpan nominal Rp1.000.000, tujuan \"biaya sekolah\"", "Catatan bantuan tersimpan dan status menjadi \"Disalurkan\""),
   ("Pemohon berstatus \"Tidak layak\"; petugas mencoba mencatat nominal", "Aplikasi menolak"),
   ("Nominal diisi 0", "Aplikasi menolak dengan pesan format nominal"),
   ("Nominal diisi \"satu juta\"", "Aplikasi menolak dan meminta angka")],
  konfirmasi=["Apakah pencatatan nominal ada di aplikasi ini atau di modul penyaluran bantuan.", "Apakah ada bantuan berupa barang atau pembayaran langsung ke pihak lain.", "Apakah satu pemohon dapat menerima bantuan lebih dari sekali."],
  diagram='''flowchart LR
  A(["Mulai"]) --> B["Buka pemohon Layak"]
  B --> C["Isi nominal, tujuan, tanggal"]
  C --> D{"Nominal dan tujuan valid?"}
  D -- "Tidak" --> E["Tampilkan pesan"]
  E --> C
  D -- "Ya" --> F["Simpan catatan bantuan"]
  F --> G["Status menjadi Disalurkan"]
  G --> H(["Selesai"])'''),

 dict(
  no=9, fr="FR-PVPM-07", nama="Dokumentasi kuitansi", prioritas="Menengah", pengguna="Petugas pendataan",
  sumber="Pertemuan BMTZ 23 Okt 2026: bukti penerimaan tetap kuitansi fisik bertanda tangan; salinan atau foto dapat diunggah sebagai dokumentasi digital",
  tujuan="Menyimpan salinan digital kuitansi bertanda tangan agar mudah ditelusuri. Kuitansi fisik tetap menjadi bukti utama.",
  pre="Catatan bantuan sudah ada (Fitur 08).",
  post="Berkas kuitansi tertaut pada catatan bantuan.",
  alur=[
   "Petugas membuka catatan bantuan dan memilih \"Unggah kuitansi\".",
   "Petugas memotret atau memilih berkas kuitansi bertanda tangan.",
   "Aplikasi memeriksa format dan ukuran berkas.",
   "Aplikasi menyimpan berkas dan menautkannya pada catatan bantuan."],
  alt=[
   ("Kuitansi baru difoto belakangan", "Catatan bantuan tetap sah tanpa berkas; berkas dapat ditambahkan kemudian"),
   ("Foto kurang jelas", "Petugas mengganti dengan berkas baru"),
   ("Format bukan gambar atau PDF", "Aplikasi menolak dan menyebutkan format yang diizinkan"),
   ("Catatan bantuan belum ada", "Aplikasi menolak dan meminta bantuan dicatat terlebih dahulu")],
  data=[
   ("Berkas kuitansi", "Gambar atau PDF", "Tidak (dapat menyusul)", "Batas ukuran menunggu konfirmasi"),
   ("Tanggal unggah", "Otomatis", "-", ""),
   ("Diunggah oleh", "Otomatis", "-", "Akun yang login")],
  aturan=["Berkas hanya dokumentasi; keabsahan tetap pada kuitansi fisik.", "Berkas berisi data pribadi dan tunduk pada hak akses (Fitur 06)."],
  tests=[
   ("Catatan bantuan ada; petugas mengunggah foto kuitansi berformat gambar", "Berkas tertaut pada catatan bantuan tersebut"),
   ("Catatan bantuan belum ada; petugas mengunggah kuitansi", "Aplikasi menolak dan meminta bantuan dicatat dulu"),
   ("Berkas berformat .docx diunggah", "Aplikasi menolak dan menyebutkan format yang diizinkan"),
   ("Berkas kuitansi diganti", "Berkas baru tertaut dan berkas lama tercatat di riwayat")],
  konfirmasi=["Format kuitansi yang dipakai BMTZ.", "Jumlah lembar atau salinan yang diunggah.", "Apakah berkas lama perlu disimpan saat diganti."],
  diagram='''flowchart LR
  A(["Mulai"]) --> B["Buka catatan bantuan"]
  B --> C["Pilih atau foto kuitansi"]
  C --> D{"Format dan ukuran diizinkan?"}
  D -- "Tidak" --> E["Tampilkan pesan"]
  E --> C
  D -- "Ya" --> F["Simpan dan tautkan"]
  F --> G(["Selesai"])'''),

 dict(
  no=10, fr="FR-PVPM-11", nama="Catatan akses data", prioritas="Menengah", pengguna="Admin",
  sumber="Pertemuan BMTZ 23 Okt 2026: data diharapkan membantu penelusuran saat audit; ketentuan keamanan data pribadi perlu dikonfirmasi",
  tujuan="Mencatat siapa membuka data atau dokumen pemohon dan kapan, untuk keperluan audit dan perlindungan data pribadi.",
  pre="Pengguna membuka data atau dokumen pemohon.",
  post="Satu catatan akses tersimpan; Admin dapat melihatnya.",
  alur=[
   "Pengguna membuka data atau dokumen seorang pemohon.",
   "Aplikasi otomatis mencatat pengguna, pemohon, jenis akses, dan waktu.",
   "Admin membuka menu \"Catatan akses\" dan menyaring menurut pengguna, pemohon, atau waktu.",
   "Aplikasi menampilkan daftar catatan."],
  alt=[
   ("Pencatatan gagal", "Pembukaan data ditolak atau ditunda sampai pencatatan berhasil (menunggu konfirmasi)"),
   ("Tidak ada catatan pada filter", "Aplikasi menampilkan \"tidak ada data\"")],
  data=[
   ("Pengguna", "Otomatis", "-", "Akun yang membuka"),
   ("Pemohon", "Otomatis", "-", ""),
   ("Jenis akses", "Otomatis", "-", "Lihat data atau buka dokumen"),
   ("Waktu", "Otomatis", "-", "")],
  aturan=["Catatan tidak dapat diubah atau dihapus dari aplikasi.", "Hanya Admin yang dapat melihat catatan akses."],
  tests=[
   ("Petugas membuka detail satu pemohon, lalu Admin membuka catatan akses", "Tercatat nama petugas, pemohon, jenis akses, dan waktu"),
   ("Pengguna non-Admin membuka menu catatan akses", "Akses ditolak"),
   ("Admin menyaring catatan untuk pengguna yang belum pernah membuka data", "Aplikasi menampilkan \"tidak ada data\"")],
  konfirmasi=["Apakah seluruh akses dicatat atau hanya pembukaan dokumen.", "Berapa lama catatan disimpan.", "Apakah fitur ini diperlukan."],
  diagram='''flowchart LR
  A(["Pengguna membuka data pemohon"]) --> B["Aplikasi mencatat pengguna, pemohon, waktu"]
  B --> C["Data ditampilkan"]
  D(["Admin buka Catatan akses"]) --> E["Saring pengguna, pemohon, waktu"]
  E --> F["Tampilkan daftar catatan"]'''),

 dict(
  no=11, fr="FR-PVPM-12", nama="Berbagi data dengan modul lain", prioritas="Menengah", pengguna="Modul lain di aplikasi BMTZ",
  sumber="Pembahasan awal: modul penyaluran bantuan dan pelaporan memerlukan data penerima; cakupan integrasi masih menunggu keputusan",
  tujuan="Menyediakan data penerima yang sudah ditetapkan kepada modul lain tanpa menyalin data secara manual dan tanpa membuka identitas yang tidak perlu.",
  pre="Modul peminta memiliki izin yang sah.",
  post="Modul peminta menerima data sesuai izinnya.",
  alur=[
   "Modul lain meminta data kepada aplikasi.",
   "Aplikasi memeriksa izin modul peminta.",
   "Aplikasi menyiapkan data: (a) daftar penerima berstatus \"Layak\" beserta kategori dan golongan, atau (b) rekap jumlah dan nominal tanpa identitas.",
   "Aplikasi mengirim data kepada modul peminta."],
  alt=[
   ("Izin tidak sah", "Aplikasi menolak permintaan"),
   ("Periode atau filter tidak valid", "Aplikasi menolak dan menjelaskan kesalahan"),
   ("Tidak ada data yang sesuai", "Aplikasi mengirim daftar kosong"),
   ("Aplikasi berhenti sementara", "Modul peminta menerima pesan kesalahan sistem dan dapat mencoba lagi")],
  data=[
   ("Daftar penerima layak", "Keluaran", "-", "Pengenal, nama, alamat, kategori, golongan, tanggal penetapan"),
   ("Rekap tanpa identitas", "Keluaran", "-", "Kategori, periode, jumlah penerima, total nominal; tanpa nama, NIK, atau alamat"),
   ("Filter", "Masukan", "Tidak", "Kategori, golongan, atau periode")],
  aturan=["Modul lain hanya mengambil data lewat antarmuka yang disepakati, tidak membaca penyimpanan data secara langsung.", "Rekap tidak memuat data identitas."],
  tests=[
   ("Ada 2 pemohon \"Layak\" dan 1 \"Tidak layak\"; modul penyaluran meminta daftar penerima layak", "Yang diberikan tepat 2 penerima beserta kategori dan golongannya"),
   ("Modul pelaporan meminta rekap", "Yang diberikan hanya jumlah dan nominal per kategori, tanpa nama, NIK, atau alamat"),
   ("Permintaan datang dari pihak tanpa izin", "Aplikasi menolak"),
   ("Periode diisi tidak valid", "Aplikasi menolak dengan penjelasan")],
  konfirmasi=["Bagian aplikasi BMTZ mana saja yang memerlukan data penerima ini.", "Data apa yang dibutuhkan modul penyaluran dan pelaporan, serta seberapa sering.", "Batas pencatatan nominal antara aplikasi ini dan modul penyaluran."],
  diagram='''flowchart LR
  A(["Modul lain meminta data"]) --> B{"Izin sah?"}
  B -- "Tidak" --> C["Tolak permintaan"]
  B -- "Ya" --> D{"Jenis data"}
  D -- "Penerima layak" --> E["Kirim daftar penerima layak"]
  D -- "Rekap" --> F["Kirim rekap tanpa identitas"]'''),

 dict(
  no=12, fr="FR-PVPM-05", nama="Penanda kemungkinan penerimaan ganda (usulan tim)", prioritas="Rendah", pengguna="Pihak berwenang BMTZ",
  sumber="Usulan tim pengembang; belum disebut dalam pembahasan dengan BMTZ. Menambah satu langkah pemeriksaan sehingga berlaku bila BMTZ menyetujui",
  tujuan="Membantu pihak berwenang menyadari bila seorang pemohon tampak sama dengan penerima yang sudah tercatat, sebelum memutuskan. Penanda hanya peringatan dan bukan keputusan.",
  pre="Pemohon berstatus \"Diasesmen\".",
  post="Pemohon memiliki penanda atau tidak; pihak berwenang tetap memutuskan sendiri.",
  alur=[
   "Pemohon masuk antrean keputusan.",
   "Aplikasi membandingkan nama dan alamat pemohon dengan penerima yang sudah tercatat memakai kemiripan, bukan kecocokan persis.",
   "Bila ada yang mirip, aplikasi memberi penanda dan menyimpan daftar penerima yang mirip.",
   "Pihak berwenang meninjau daftar tersebut sebelum memutuskan."],
  alt=[
   ("Tidak ada yang mirip", "Pemohon masuk antrean tanpa penanda"),
   ("Pemeriksaan gagal karena gangguan", "Pemohon tetap masuk antrean dengan penanda \"pemeriksaan belum selesai\" dan kejadian dicatat"),
   ("Pihak berwenang menilai bukan orang yang sama", "Penanda dapat ditandai \"bukan duplikasi\" disertai alasan")],
  data=[
   ("Penanda penerimaan ganda", "Otomatis", "-", "Ada atau tidak ada"),
   ("Daftar penerima yang mirip", "Otomatis", "-", "Nama, alamat, status"),
   ("Tinjauan pihak berwenang", "Pilihan", "Bila ada penanda", "Bukan duplikasi atau duplikasi, beserta alasan")],
  aturan=["Aplikasi tidak menolak atau menyetujui pemohon berdasarkan penanda.", "Ambang kemiripan ditetapkan pada tahap perancangan teknis."],
  tests=[
   ("Penerima tercatat \"Siti Aminah, Jl. Mawar No. 5\"; pemohon baru \"Siti Aminah, Jl Mawar 5\" masuk antrean", "Aplikasi memberi penanda dan menampilkan data yang mirip"),
   ("Pemohon yang tidak mirip penerima mana pun masuk antrean", "Tidak ada penanda"),
   ("Pemeriksaan gagal karena gangguan", "Pemohon masuk antrean dengan penanda \"pemeriksaan belum selesai\"")],
  konfirmasi=["Apakah BMTZ memerlukan pemeriksaan ini dan bagaimana pemeriksaan penerimaan berulang dilakukan sekarang.", "Siapa yang menindaklanjuti bila ada penanda."],
  diagram='''flowchart LR
  A(["Pemohon masuk antrean"]) --> B["Bandingkan nama dan alamat"]
  B --> C{"Ada yang mirip?"}
  C -- "Ya" --> D["Beri penanda dan simpan daftar"]
  C -- "Tidak" --> E["Masuk antrean tanpa penanda"]
  D --> F["Pihak berwenang meninjau"]
  E --> F
  F --> G(["Memutuskan"])'''),
]

MATRIKS = {
 "peran": ["Petugas pendataan", "Pihak berwenang", "Admin"],
 "baris": [
  ("Lihat dan ubah data pemohon", ["Ya", "Lihat saja", "Tidak"]),
  ("Unggah dokumen", ["Ya", "Tidak", "Tidak"]),
  ("Buka dokumen KTP dan SKTM", ["Menunggu konfirmasi", "Ya", "Tidak"]),
  ("Catat hasil asesmen", ["Ya", "Lihat saja", "Tidak"]),
  ("Tetapkan kelayakan", ["Tidak", "Ya", "Tidak"]),
  ("Catat bantuan dan kuitansi", ["Ya", "Lihat saja", "Tidak"]),
  ("Lihat rekap dan laporan", ["Ya", "Ya", "Tidak"]),
  ("Kelola akun dan peran", ["Tidak", "Tidak", "Ya"]),
  ("Lihat catatan akses", ["Tidak", "Tidak", "Ya"]),
 ],
}
