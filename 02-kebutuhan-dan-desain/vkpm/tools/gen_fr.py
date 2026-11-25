def tbl(head, rows):
    s='| '+' | '.join(head)+' |\n|'+'---|'*len(head)+'\n'
    for r in rows: s+='| '+' | '.join(r)+' |\n'
    return s+'\n'
REG=[]
def fr(code,title,tag,prio,src,aktor,desk,task,ac,img,cap,elems,err,ts):
    s='#### %s %s **[%s]**\n\n'%(code,title,tag)
    s+=tbl(['Atribut','Isi'],[['Prioritas',prio],['Sumber',src],['Aktor',aktor],['Deskripsi',desk],['Task proses',task]])
    s+='**Acceptance criteria**\n\n'+''.join('- **Given** %s, **When** %s, **Then** %s.\n'%a for a in ac)+'\n'
    if img:
        s+='**Mockup**\n\n![%s](img/%s.png){width=6.3in}\n\n'%(cap,img)
        s+=tbl(['Elemen','Jenis','Perilaku'],elems)
        s+='Pesan galat: %s\n\n'%err
    s+='**Test Scenario ringkas** (%s; lengkap di `04-pengujian-dan-penerimaan/Test-Scenario/`)\n\n'%code.replace('FR-','TS-')
    s+=tbl(['Teknik','Skenario','Hasil diharapkan'],ts)
    REG.append((code,title,tag,s,ts))
    return s
R,I,B,C='Benar (Right)','Kebalikan (Inverse)','Batas (Boundary)','Silang (Cross-check)'
out=''
def mod(t): 
    global out; out+='### %s\n\n'%t

mod('Modul M1: Penugasan survei')
out+=fr('FR-VKPM-01','Penugasan survei menurut wilayah','DRAF','Must','Lembar pendaftaran Kelompok 10; Berita Acara modul K8','Petugas verifikasi',
 'Petugas menugaskan kunjungan survei atas pemohon terdata kepada pendamping yang wilayah pendampingannya mencakup wilayah pemohon. Wilayah pendampingan dibaca dari Kelompok 9; subsistem ini tidak menetapkannya.','T-01',
 [('pemohon di Kec. Contoh dan pendamping dengan wilayah Kec. Contoh yang masih berlaku','petugas menugaskan survei dengan tanggal kunjungan','status pemohon menjadi "Ditugaskan" dan tugas muncul di daftar pendamping tersebut'),
  ('pendamping dengan wilayah di kecamatan lain','petugas membuka pilihan pendamping','pendamping itu tidak tampil sebagai pilihan'),
  ('pendamping yang masa berlaku wilayahnya sudah habis','petugas membuka pilihan pendamping','pendamping itu tidak tampil sebagai pilihan')],
 'vkpm-01-penugasan','Tugaskan survei',[['Data calon penerima','Kartu baca saja','Dari Kelompok 9; tidak dapat diubah'],['Pendamping','Pilihan','Hanya pendamping dengan wilayah berlaku dan mencakup pemohon'],['Tanggal kunjungan','Tanggal','Tidak boleh sebelum hari ini'],['Tugaskan survei','Tombol','Mengubah status menjadi Ditugaskan']],
 '"Pilih pendamping."; "Tanggal kunjungan tidak boleh sebelum hari ini."',
 [[R,'Menugaskan pemohon Kec. Contoh ke pendamping Kec. Contoh','Status "Ditugaskan"; tugas muncul di pendamping'],[R,'Pendamping luar wilayah dicari','Tidak tampil'],[I,'Penugasan diubah ke pendamping lain, lalu dilihat riwayatnya','Penugasan lama tercatat, yang baru berlaku'],[B,'Tanggal kunjungan: hari ini','Diterima'],[B,'Tanggal kunjungan: kemarin','Ditolak'],[B,'Wilayah pendamping berakhir hari ini','Masih tampil hari itu, tidak tampil keesokan harinya (menunggu konfirmasi)'],[C,'Jumlah "Ditugaskan" di rekap dibandingkan daftar tugas pendamping','Sama']])
mod('Modul M2: Hasil survei dan pencatatan luring')
out+=fr('FR-VKPM-02','Pencatatan hasil survei, izin, dan foto','DRAF','Must (hasil survei); Should (foto)','Lembar pendaftaran Kelompok 10','Pendamping; petugas verifikasi',
 'Pendamping mencatat hasil survei di lapangan: kunjungan, orang yang ditemui, kondisi sosial-ekonomi, dan catatan. Foto keadaan tempat tinggal hanya dapat ditambahkan bila penerima manfaat mengizinkan dan izin itu dicatat. Petugas menyatakan hasil lengkap atau mengembalikannya. Sistem hanya mencatat; penilaian tetap oleh manusia.','T-02, T-03',
 [('pemohon berstatus "Ditugaskan"','pendamping mengirim hasil survei dengan kolom wajib terisi','hasil tersimpan terkait pemohon dan menunggu pemeriksaan petugas'),
  ('izin foto tidak dicentang','pendamping mencoba menambahkan foto','sistem menolak dan tombol tambah foto tidak aktif'),
  ('hasil survei dinyatakan tidak lengkap oleh petugas','petugas mengembalikannya dengan catatan','status tetap "Ditugaskan" dan pendamping melihat catatan pengembalian'),
  ('petugas menyatakan hasil lengkap','petugas menyimpan','status pemohon menjadi "Survei selesai"')],
 'vkpm-02-hasil-survei','Hasil survei',[['Tanggal kunjungan, Orang yang ditemui, Status tempat tinggal','Kolom','Wajib'],['Kondisi sosial-ekonomi, Catatan pendamping','Kolom teks','Wajib'],['Izin foto','Kotak centang','Bila tidak dicentang, foto tidak dapat ditambahkan'],['Foto','Berkas gambar','JPG atau PNG; maksimal 5 MB; maksimal 5 foto'],['Simpan sebagai draf, Kirim hasil survei','Tombol','Draf dapat dilanjutkan; kirim memeriksa kolom wajib']],
 '"Kondisi wajib diisi."; "Foto harus JPG atau PNG dan tidak lebih dari 5 MB."',
 [[R,'Hasil survei dikirim dengan kolom wajib terisi','Tersimpan dan menunggu pemeriksaan'],[R,'Foto ditambahkan dengan izin dicentang','Foto tersimpan terkait hasil survei'],[R,'Foto ditambahkan tanpa izin','Ditolak'],[I,'Hasil disimpan lalu dibuka kembali','Seluruh isian sama'],[B,'Foto 5 MB tepat','Diterima'],[B,'Foto lebih dari 5 MB','Ditolak'],[B,'Foto keenam','Ditolak'],[B,'Catatan: kosong','Ditolak'],[C,'Jumlah foto di aplikasi dibandingkan jumlah foto pada rekap pendamping','Sama']])
out+=fr('FR-VKPM-03','Pencatatan hasil survei tanpa koneksi dan sinkronisasi','DRAF','Must','Lembar pendaftaran Kelompok 10 (perangkat tetap bekerja tanpa koneksi)','Pendamping',
 'Aplikasi pendamping tetap dapat dipakai untuk mencatat hasil survei dan foto saat tanpa koneksi. Hasil disimpan di perangkat, ditandai "Menunggu dikirim", dikirim otomatis saat koneksi pulih, dan tidak hilang atau terkirim ganda.','T-02',
 [('pendamping telah memuat tugasnya saat ada koneksi dan kini tanpa koneksi','pendamping mengisi dan menyimpan hasil survei','hasil tersimpan di perangkat dan berstatus "Menunggu dikirim"'),
  ('hasil survei menunggu dikirim','koneksi pulih','hasil dikirim otomatis, tercatat di server satu kali, dan tanda berubah menjadi "Terkirim"'),
  ('pengiriman terputus di tengah jalan','pendamping mengirim ulang','server tidak membuat catatan ganda dan tidak menimpa hasil yang sudah ada tanpa pemberitahuan'),
  ('perangkat hilang atau dikunci','akun pendamping dinonaktifkan','data lokal tidak dapat dibuka tanpa login ulang dan hasil yang sudah terkirim tidak terpengaruh')],
 'vkpm-03-luring','Menunggu dikirim',[['Spanduk mode luring','Pemberitahuan','Tampil saat tidak ada koneksi'],['Daftar menunggu dikirim','Tabel','Hasil, waktu catat, jumlah foto, status kirim'],['Kirim sekarang','Tombol','Mencoba mengirim seluruh antrean'],['Status kirim','Penanda','Menunggu koneksi, Gagal kirim, Terkirim']],
 '"Hasil belum terkirim. Akan dicoba lagi saat ada koneksi."',
 [[R,'Mencatat hasil survei saat tanpa koneksi','Tersimpan di perangkat dan "Menunggu dikirim"'],[R,'Koneksi pulih','Terkirim otomatis dan satu kali'],[I,'Hasil terkirim lalu dibuka dari server','Sama dengan yang dicatat di perangkat'],[B,'Koneksi putus saat mengirim','Hasil tetap di perangkat dan dicoba lagi'],[B,'Pengiriman ganda','Server menolak catatan ganda'],[B,'Tiga hasil dan 15 foto menunggu','Seluruhnya terkirim tanpa ada yang hilang'],[C,'Jumlah hasil di perangkat dibandingkan jumlah di server setelah sinkron','Sama']])

mod('Modul M3: Kriteria dan penilaian')
out+=fr('FR-VKPM-04','Pengelolaan kriteria kelayakan tertulis','DRAF','Must','Lembar pendaftaran Kelompok 10 (kriteria tertulis)','Pihak berwenang',
 'Kriteria kelayakan tertulis BMTZ disimpan sebagai data, bukan di kode program. Perubahan kriteria menerbitkan versi baru; penilaian lama tetap mengacu ke versi saat dinilai. Isi kriteria menunggu BMTZ.','T-04',
 [('kriteria versi 1 berlaku','pihak berwenang menerbitkan versi 2','penilaian berikutnya memakai versi 2 dan penilaian lama tetap mengacu ke versi 1'),
  ('kode kriteria sudah dipakai pada versi yang sama','pihak berwenang menyimpan','sistem menolak dan meminta kode lain'),
  ('pengguna bukan pihak berwenang','mencoba mengubah kriteria','sistem menolak dengan 403')],
 'vkpm-04-kriteria','Kriteria kelayakan',[['Daftar kriteria','Tabel','Kode, uraian, jenis jawaban, wajib dinilai'],['Tambah kriteria','Tombol','Membuka formulir'],['Terbitkan versi baru','Tombol','Mengunci versi dan memberlakukannya untuk penilaian baru']],
 '"Kode kriteria sudah dipakai."; "Uraian wajib diisi."',
 [[R,'Menerbitkan versi baru','Versi baru berlaku; riwayat versi lama tetap'],[I,'Versi baru dibuka kembali','Seluruh kriteria sama'],[B,'Kode: 2 karakter','Diterima'],[B,'Kode: 11 karakter','Ditolak'],[B,'Uraian: kosong','Ditolak'],[C,'Penilaian lama dibandingkan versi kriteria yang tercatat','Sama']])
out+=fr('FR-VKPM-05','Penilaian kelayakan menurut kriteria','DRAF','Must','Lembar pendaftaran Kelompok 10','Petugas verifikasi',
 'Petugas menilai pemohon pada setiap kriteria versi berlaku (memenuhi, tidak memenuhi, atau tidak dapat dinilai) berdasarkan hasil survei, dan menulis catatan. Sistem menampilkan ringkasan jumlah kriteria yang terpenuhi, tetapi tidak menetapkan kelayakan.','T-04',
 [('pemohon berstatus "Survei selesai"','petugas menilai seluruh kriteria wajib dan menyimpan dengan catatan','penilaian tersimpan beserta versi kriteria, penilai, dan waktu'),
  ('ada kriteria wajib belum dinilai','petugas menyimpan','sistem menolak dan menyebut kriteria yang kurang'),
  ('seluruh kriteria terpenuhi','petugas menyimpan','status tidak berubah menjadi "Layak"; keputusan tetap di tangan pihak berwenang')],
 'vkpm-05-penilaian','Penilaian kelayakan',[['Ringkasan hasil survei','Kartu baca saja','Dari FR-VKPM-02'],['Kriteria versi berlaku','Pilihan per baris','Memenuhi, tidak memenuhi, tidak dapat dinilai'],['Ringkasan','Teks','Jumlah kriteria terpenuhi; bukan keputusan'],['Catatan penilai','Kolom teks','Wajib'],['Simpan penilaian','Tombol','Menyimpan penilaian']],
 '"Nilai kriteria KR-01."; "Catatan wajib diisi."',
 [[R,'Seluruh kriteria dinilai dengan catatan','Tersimpan'],[R,'Seluruh kriteria memenuhi','Status tidak otomatis "Layak"'],[I,'Penilaian disimpan lalu dibuka kembali','Seluruh isian sama'],[B,'Satu kriteria wajib kosong','Ditolak'],[B,'Catatan: kosong','Ditolak'],[C,'Ringkasan "2 dari 3" dibandingkan baris yang dinilai','Sama']])
out+=fr('FR-VKPM-06','Penggolongan menurut delapan asnaf','DRAF','Must','Lembar pendaftaran Kelompok 10 (delapan asnaf untuk dana zakat)','Petugas verifikasi',
 'Untuk penerima yang direncanakan menerima dana zakat, petugas memilih satu dari delapan golongan asnaf (fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, ibnu sabil) dan menulis dasarnya. Untuk dana infak atau sedekah, asnaf tidak diisi. Daftar asnaf yang dipakai BMTZ menunggu konfirmasi.','T-04',
 [('sumber dana zakat','petugas memilih asnaf "Miskin" dan menulis dasarnya','penggolongan tersimpan dan status menjadi "Dinilai"'),
  ('sumber dana zakat','petugas menyimpan tanpa asnaf','sistem menolak dan meminta asnaf'),
  ('sumber dana infak','petugas menyimpan tanpa asnaf','sistem menerima')],
 'vkpm-06-asnaf','Penggolongan asnaf',[['Sumber dana','Pilihan','Zakat, infak, sedekah'],['Golongan asnaf','Pilihan','Delapan golongan; wajib bila zakat'],['Dasar penggolongan','Kolom teks','Wajib bila zakat'],['Simpan golongan','Tombol','Menyimpan']],
 '"Pilih golongan asnaf."; "Dasar wajib diisi."',
 [[R,'Zakat dengan asnaf Miskin','Tersimpan'],[R,'Infak tanpa asnaf','Diterima'],[B,'Zakat tanpa asnaf','Ditolak'],[B,'Zakat dengan dua asnaf','Hanya satu yang dapat dipilih'],[B,'Dasar: kosong pada zakat','Ditolak'],[C,'Jumlah per asnaf di rekap dibandingkan jumlah di daftar','Sama']])

mod('Modul M4: Keputusan dan keberatan')
out+=fr('FR-VKPM-07','Keputusan kelayakan beserta pemutus dan dasar','DRAF','Must','Lembar pendaftaran Kelompok 10; Berita Acara modul K8','Pihak berwenang',
 'Pihak berwenang menetapkan layak atau tidak layak beserta dasar keputusan dan, bila layak, kategori bantuan. Sistem mencatat pemutus dan waktu, tidak menetapkan kelayakan secara otomatis. Pemisahan penilai dan pemutus tidak dimasukkan sebagai kebutuhan; dicatat sebagai kandidat CR-01 (5.4).','T-05',
 [('pemohon berstatus "Dinilai"','pihak berwenang memilih "Layak", mengisi dasar, dan kategori "Pendidikan"','status menjadi "Layak" dan putusan, dasar, kategori, pemutus, dan waktu tersimpan'),
  ('pemohon berstatus "Dinilai" dan seluruh kriteria terpenuhi','tidak ada pihak berwenang yang memutuskan','status tidak berubah'),
  ('pihak berwenang memilih "Tidak layak" tanpa dasar','menyimpan','sistem menolak dan meminta dasar')],
 'vkpm-07-keputusan','Putuskan kelayakan',[['Penilaian, Survei','Kartu baca saja','Hanya peran berwenang'],['Putusan, Kategori bantuan, Dasar keputusan','Pilihan dan kolom','Dasar wajib; kategori wajib bila layak'],['Simpan keputusan','Tombol','Mencatat putusan, pemutus, dan waktu']],
 '"Pilih putusan."; "Dasar keputusan wajib diisi."',
 [[R,'Putusan "Layak" dengan dasar dan kategori','Status "Layak"; semua data tersimpan'],[R,'Seluruh kriteria terpenuhi tanpa keputusan','Status tetap "Dinilai"'],[I,'Putusan diubah menjadi "Tidak layak" lewat tinjauan keberatan','Kedua putusan tercatat, yang terbaru berlaku'],[B,'Dasar: kosong','Ditolak'],[B,'Dasar: 500 karakter','Diterima'],[B,'Dasar: 501 karakter','Ditolak'],[C,'Jumlah "Layak" di rekap dibandingkan daftar','Sama']])
out+=fr('FR-VKPM-08','Pencatatan keberatan atas keputusan','DRAF','Must','Lembar pendaftaran Kelompok 10 (pencatatan keberatan)','Petugas verifikasi; pihak berwenang',
 'Penerima manfaat dapat menyampaikan keberatan atas keputusan kepada BMTZ. Petugas mencatat keberatan (tanggal, cara penerimaan, alasan), lalu pihak berwenang meninjau dan memilih hasil. Keputusan lama tidak dihapus. Batas waktu pengajuan dan jalur tinjauan menunggu konfirmasi BMTZ.','T-07',
 [('keputusan "Tidak layak" sudah tersimpan','petugas mencatat keberatan dengan alasan','status menjadi "Keberatan diajukan" dan keputusan lama tetap tersimpan'),
  ('keberatan diajukan','peninjau memilih "Putusan diubah" dan membuat keputusan baru','keputusan baru berlaku dan keputusan lama menjadi riwayat'),
  ('keberatan diajukan','peninjau memilih "Putusan dipertahankan"','status kembali ke putusan semula dan hasil tinjauan tercatat')],
 'vkpm-08-keberatan','Keberatan atas keputusan',[['Keputusan yang diajukan keberatan','Kartu baca saja','Putusan, tanggal, pemutus, dasar'],['Tanggal diterima, Diterima melalui, Alasan','Kolom','Wajib'],['Peninjau, Hasil tinjauan','Pilihan','Wajib'],['Catat keberatan, Simpan hasil tinjauan','Tombol','Mengubah status dan menulis riwayat']],
 '"Alasan wajib diisi."; "Pilih hasil tinjauan."',
 [[R,'Keberatan dicatat lalu putusan diubah','Keputusan baru berlaku; lama jadi riwayat'],[R,'Keberatan dicatat lalu putusan dipertahankan','Status semula; hasil tinjauan tercatat'],[I,'Keputusan lama dibuka setelah diubah','Tetap dapat dilihat'],[B,'Alasan: kosong','Ditolak'],[B,'Tanggal diterima: besok','Ditolak'],[B,'Keberatan setelah batas waktu','Peringatan tampil (menunggu batas dari BMTZ)'],[C,'Jumlah keberatan di rekap dibandingkan daftar','Sama']])

mod('Modul M5: Masa berlaku, verifikasi ulang, dan rekap')
out+=fr('FR-VKPM-09','Masa berlaku status kelayakan dan verifikasi ulang','DRAF','Must','Lembar pendaftaran Kelompok 10 (masa berlaku dan penjadwalan verifikasi ulang)','Pihak berwenang; petugas verifikasi',
 'Setiap status "Layak" memiliki tanggal mulai dan tanggal berakhir. Sistem menampilkan daftar penerima yang mendekati atau melewati tanggal berakhir, dan petugas menugaskan survei ulang lewat FR-VKPM-01. Penerima yang melewati tanggal berakhir tanpa verifikasi ulang berstatus "Perlu verifikasi ulang". Lama berlaku menunggu konfirmasi BMTZ (usulan awal 12 bulan, peringatan 30 hari).','T-08',
 [('keputusan "Layak" disimpan pada 10/11/2026 dengan lama berlaku 12 bulan','tanggal berakhir dihitung','tanggal berakhir adalah 10/11/2027'),
  ('penerima berlaku sampai 05/12/2026 dan peringatan 30 hari','tanggal hari ini 18/11/2026','penerima tampil pada daftar jatuh tempo'),
  ('tanggal berakhir telah lewat tanpa verifikasi ulang','hari berganti','status menjadi "Perlu verifikasi ulang"'),
  ('survei ulang ditugaskan dan keputusan baru "Layak" disimpan','tanggal berakhir dihitung ulang','masa berlaku baru dihitung dari keputusan baru')],
 'vkpm-09-verifikasi-ulang','Masa berlaku dan verifikasi ulang',[['Kartu jatuh tempo','Angka','Jumlah jatuh tempo dan sudah lewat'],['Tabel masa berlaku','Tabel','Penerima, mulai, berakhir, status'],['Tugaskan survei ulang','Tautan','Membuka FR-VKPM-01'],['Pengaturan masa berlaku','Formulir','Lama berlaku dan peringatan']],
 '"Lama berlaku harus 1 sampai 60 bulan."',
 [[R,'Layak 12 bulan dari 10/11/2026','Berakhir 10/11/2027'],[R,'Tanggal berakhir terlewati','Status "Perlu verifikasi ulang"'],[I,'Verifikasi ulang selesai','Masa berlaku baru; riwayat lama tersimpan'],[B,'Lama berlaku: 1 bulan','Diterima'],[B,'Lama berlaku: 0 bulan','Ditolak'],[B,'Lama berlaku: 61 bulan','Ditolak'],[B,'Hari jatuh tempo tepat','Tampil sebagai jatuh tempo'],[C,'Jumlah "Perlu verifikasi ulang" di rekap dibandingkan daftar','Sama']])
out+=fr('FR-VKPM-10','Daftar, pencarian, dan rekap verifikasi','DRAF','Should','Pertemuan klien (pencarian dan rekap); lembar pendaftaran','Petugas verifikasi; pihak berwenang',
 'Pengguna mencari dan menyaring penerima menurut nama, wilayah, status, asnaf, dan periode, serta melihat rekap jumlah per status dan per asnaf. Hasil dibatasi menurut peran dan wilayah.','Semua',
 [('data terdapat 48 penerima','pengguna menyaring menurut wilayah dan status','sistem menampilkan hanya yang cocok beserta jumlahnya'),
  ('periode dengan tanggal akhir sebelum tanggal awal','pengguna menyaring','sistem menolak dan menjelaskan'),
  ('pendamping membuka daftar','pendamping mencari penerima di luar wilayahnya','sistem tidak menampilkan hasil')],
 'vkpm-10-rekap','Daftar dan rekap verifikasi',[['Cari, Wilayah, Status, Periode','Kolom dan pilihan','Menyaring daftar dan rekap'],['Kartu status','Angka','Jumlah per status'],['Layak per asnaf','Angka','Jumlah per asnaf'],['Tabel','Tabel','Nama, wilayah, pendamping, status']],
 '"Tanggal akhir tidak boleh sebelum tanggal awal."; "Tidak ada data."',
 [[R,'Filter wilayah dan status','Hanya yang cocok tampil'],[I,'Filter dilepas','Seluruh data kembali'],[B,'Periode satu hari','Diterima'],[B,'Akhir sebelum awal','Ditolak'],[B,'Kata kunci 100 karakter','Diterima'],[C,'Jumlah rekap dibandingkan jumlah baris tabel','Sama']])

mod('Modul M6: Pengguna, peran, dan hak akses')
out+=fr('FR-VKPM-11','Peran, hak akses menurut wilayah, dan catatan akses','DRAF','Must (peran dan akses); Should (catatan akses)','Lembar pendaftaran (RBAC; tabel peran milik subsistem; TOTP)','Admin',
 'Admin mengelola akun Google, peran, dan status. Hak akses diperiksa di server: pendamping hanya membuka penerima di wilayah pendampingannya (dibaca dari Kelompok 9), peran lain menurut tabel peran subsistem. Staf wajib memakai TOTP. Setiap pembukaan data penerima dicatat (siapa, data siapa, kapan).','T-01 sampai T-09',
 [('pendamping dengan wilayah Kec. Contoh','pendamping membuka penerima di Kec. Lain lewat tautan langsung','sistem menolak dengan 403'),
  ('Admin menambah akun dan peran','Admin menyimpan','akun dapat login dan hanya melihat menu perannya'),
  ('pengguna membuka data penerima','Admin melihat catatan akses','tampil pengguna, penerima, dan waktu')],
 'vkpm-11-peran','Peran dan wilayah',[['Daftar akun','Tabel','Akun Google, peran, wilayah, TOTP, status'],['Tambah akun','Formulir','Akun Google dan peran'],['Wilayah','Kolom baca saja','Dibaca dari Kelompok 9'],['Catatan akses','Tab','Siapa membuka data siapa dan kapan; tidak dapat diubah']],
 '"Akun Google tidak valid atau sudah terdaftar."; "Pilih peran."',
 [[R,'Pendamping membuka penerima di wilayahnya','Berhasil'],[R,'Pendamping memanggil endpoint peran tinggi langsung','403'],[B,'Wilayah pendamping habis hari ini','Akses sampai akhir hari (menunggu konfirmasi)'],[B,'Akun nonaktif','Login ditolak'],[C,'Catatan akses dibandingkan aksi yang dilakukan pada uji','Sama']])

mod('Modul M7: Layanan data antarsubsistem')
out+=fr('FR-VKPM-12','Layanan data untuk Kelompok 9 dan Kelompok 12','DRAF','Must','Lembar pendaftaran (pasangan Kelompok 9; rekap per asnaf dan wilayah ke Kelompok 12); kode wilayah Kemendagri','Sistem Kelompok 9; sistem Kelompok 12',
 'Subsistem menyediakan API: (1) status kelayakan penerima beserta masa berlaku untuk Kelompok 9; (2) rekap jumlah penerima per asnaf dan per wilayah, tanpa identitas perseorangan dan memakai kode wilayah administrasi, untuk Kelompok 12, beserta waktu pembaruan. Subsistem juga membaca pemohon dan wilayah pendampingan dari Kelompok 9. Kontrak rinci ada di OpenAPI.','T-09',
 [('Kelompok 12 memiliki kredensial sah','mengambil rekap per asnaf dan wilayah','respons memuat jumlah dan waktu pembaruan, tanpa nama, NIK, atau alamat'),
  ('Kelompok 9 memiliki kredensial sah','mengambil status penerima','respons memuat status kelayakan, tanggal keputusan, dan masa berlaku'),
  ('kredensial tidak sah','memanggil API','sistem menjawab 401 atau 403')],
 None,None,None,None,
 [[R,'Rekap per asnaf dan wilayah dipanggil','Jumlah sesuai data; tanpa identitas'],[R,'Status penerima dipanggil Kelompok 9','Status sesuai keputusan terakhir'],[B,'Periode tidak valid','400'],[B,'Kredensial salah','401 atau 403'],[C,'Jumlah rekap API dibandingkan rekap layar (FR-VKPM-10)','Sama']])
open('p3b.md','w').write(out)

import os
D=os.environ.get('FROUT')
if D:
    for code,title,tag,s,ts in REG:
        n=code[-2:]
        fd=os.path.join(D,'02-kebutuhan-dan-desain','FR',code); os.makedirs(fd,exist_ok=True)
        body=s.replace('](img/','](../../vkpm/img/').replace('`04-pengujian-dan-penerimaan/Test-Scenario/`','`04-pengujian-dan-penerimaan/Test-Scenario/TS-VKPM-%s/`'%n)
        open(os.path.join(fd,code+'.md'),'w').write(body)
        td=os.path.join(D,'04-pengujian-dan-penerimaan','Test-Scenario','TS-VKPM-'+n); os.makedirs(td,exist_ok=True)
        t='# TS-VKPM-%s Test Scenario %s (%s)\n\nStatus: DRAF. Dasar: acceptance criteria dan test scenario ringkas di SRS 3.2.2. Kolom "Hasil aktual" dan "Status uji" diisi saat pengujian. Data uji: data sintetis.\n\n'%(n,title,code)
        t+='| ID | Teknik | Skenario | Hasil diharapkan | Hasil aktual | Status uji |\n|---|---|---|---|---|---|\n'
        for i,r in enumerate(ts,1): t+='| TS-VKPM-%s-%02d | %s | %s | %s | | Belum diuji |\n'%(n,i,r[0],r[1],r[2])
        open(os.path.join(td,'TS-VKPM-%s.md'%n),'w').write(t)
