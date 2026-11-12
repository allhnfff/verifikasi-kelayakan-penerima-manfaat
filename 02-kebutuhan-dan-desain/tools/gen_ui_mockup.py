# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fr_render import tbl
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PB='\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'
L=[
 ("Masuk","01-login","Fitur 07 Login dan pengelolaan akun (FR-PVPM-10)","Semua pengguna",
  [["Nama pengguna","Kolom teks","Wajib"],["Kata sandi","Kolom tersembunyi","Wajib; tidak pernah ditampilkan"],["Masuk","Tombol","Memeriksa akun; bila gagal tampil pesan umum"]],
  ["Nama pengguna atau kata sandi salah."],"Pesan tidak menyebut bagian mana yang salah. Akun nonaktif juga ditolak."),
 ("Beranda","06-beranda","Fitur 06 dan 07 (FR-PVPM-09, FR-PVPM-10)","Semua pengguna",
  [["Kartu ringkasan","Angka","Menyesuaikan peran: petugas melihat pemohon baru, pihak berwenang melihat antrean keputusan"],["Daftar terbaru","Tabel","Memuat pemohon terbaru sesuai hak akses"],["Menu samping","Navigasi","Hanya menampilkan menu yang boleh dipakai peran"]],
  [],"Isi kartu ringkasan masih usulan."),
 ("Daftar pemohon","02-daftar-pemohon","Fitur 01 Pendataan pemohon dan Fitur 05 Pencarian (FR-PVPM-01, FR-PVPM-08)","Petugas pendataan, pihak berwenang",
  [["Cari nama","Kolom teks","Menyaring tabel"],["Kategori, Status, Periode","Pilihan dan rentang tanggal","Periode awal tidak boleh melewati akhir"],["Pemohon baru","Tombol","Membuka formulir pemohon"],["Tabel pemohon","Tabel","Nama, jenis, kategori, status, tanggal, kelengkapan dokumen"],["Buka","Tautan","Membuka detail pemohon"]],
  ["Tanggal akhir tidak boleh sebelum tanggal awal.","Tidak ada data."],"Status: Diajukan, Diasesmen, Layak, Tidak layak, Disalurkan."),
 ("Formulir pemohon","03-formulir-pemohon","Fitur 01 Pendataan pemohon (FR-PVPM-01)","Petugas pendataan",
  [["Jenis pemohon","Pilihan","Perorangan atau lembaga; lembaga tidak mewajibkan NIK"],["Nama, NIK, Alamat, Tujuan","Kolom","Nama, alamat, dan tujuan wajib; NIK 16 angka bila ada"],["Kategori bantuan","Pilihan","Mengikuti daftar kategori BMTZ"],["Simpan, Batal","Tombol","Simpan memeriksa kolom wajib; status awal Diajukan"]],
  ["Nama wajib diisi.","NIK harus 16 angka.","Alamat wajib diisi.","Tujuan wajib diisi.","Pilih kategori bantuan."],"Tampilan ponsel (lebar 360 px) ada di bawah."),
 ("Detail pemohon dan dokumen","07-detail-pemohon","Fitur 02 Unggah dokumen dan Fitur 06 Hak akses (FR-PVPM-02, FR-PVPM-09)","Petugas pendataan, pihak berwenang",
  [["Data pemohon","Kartu baca saja","Hanya terbuka bagi peran yang berhak"],["Daftar dokumen","Tabel","Jenis, berkas, tanggal unggah; penanda kelengkapan"],["Jenis dokumen, Berkas","Pilihan dan pemilih berkas","PDF, JPG, atau PNG; maksimal 5 MB (usulan)"],["Unggah","Tombol","Menyimpan dan menautkan berkas ke pemohon"],["Isi hasil asesmen","Tombol","Membuka formulir asesmen"]],
  ["Berkas harus PDF, JPG, atau PNG dan tidak lebih dari 5 MB.","Isi keterangan jenis dokumen."],"Jenis \"lain\" mewajibkan keterangan. Petugas pendataan belum dapat membuka KTP dan SKTM sampai BMTZ menetapkan (menunggu konfirmasi)."),
 ("Hasil asesmen","08-hasil-asesmen","Fitur 03 Pencatatan hasil asesmen (FR-PVPM-03)","Petugas pendataan",
  [["Tanggal asesmen","Tanggal","Tidak boleh setelah hari ini"],["Penilai","Otomatis","Akun yang login"],["Kondisi, Kebutuhan, Catatan","Kolom teks","Wajib"],["Simpan hasil asesmen","Tombol","Menyimpan dan mengubah status menjadi Diasesmen"]],
  ["Tanggal asesmen tidak boleh setelah hari ini.","Catatan wajib diisi."],"Aplikasi hanya menyimpan hasil; penilaian dilakukan petugas BMTZ."),
 ("Tinjau dan putuskan","04-keputusan","Fitur 04 Penetapan kelayakan (FR-PVPM-04)","Pihak berwenang",
  [["Data, Dokumen, Hasil asesmen","Kartu baca saja","Hanya peran berwenang"],["Putusan, Kategori, Golongan asnaf, Alasan","Pilihan dan kolom","Alasan wajib; golongan wajib bila dana zakat (menunggu konfirmasi)"],["Simpan keputusan","Tombol","Mencatat putusan, penetap, dan waktu"]],
  ["Pilih putusan.","Alasan wajib diisi.","Pilih golongan asnaf."],"Aplikasi tidak memutuskan sendiri. Bila BMTZ menyetujui penanda penerimaan ganda (Fitur 12), penandanya tampil pada layar ini."),
 ("Catat bantuan dan kuitansi","09-catat-bantuan","Fitur 08 Nominal dan tujuan bantuan, Fitur 09 Kuitansi (FR-PVPM-06, FR-PVPM-07)","Petugas pendataan",
  [["Nominal","Kolom angka","Rupiah, lebih dari 0"],["Tanggal, Tujuan bantuan","Tanggal, teks","Tanggal tidak boleh setelah hari ini"],["Simpan","Tombol","Hanya untuk pemohon berstatus Layak; status menjadi Disalurkan"],["Kuitansi","Pemilih berkas","Dapat menyusul; PDF, JPG, PNG; maksimal 5 MB (usulan)"]],
  ["Nominal harus berupa angka lebih dari 0.","Tujuan bantuan wajib diisi."],"Kuitansi fisik tetap bukti utama; berkas hanya dokumentasi."),
 ("Rekap penerima","10-rekap","Fitur 05 Pencarian, filter, dan rekap (FR-PVPM-08)","Pihak berwenang, petugas pendataan",
  [["Periode, Kategori","Rentang tanggal dan pilihan","Awal tidak boleh melewati akhir"],["Tabel rekap","Tabel","Jumlah penerima dan total nominal per kategori"]],
  ["Tanggal akhir tidak boleh sebelum tanggal awal.","Tidak ada data."],"Rekap tidak memuat nama, NIK, atau alamat. Unduhan (Excel atau PDF) menunggu persetujuan BMTZ."),
 ("Kelola akun","11-kelola-akun","Fitur 07 Login dan Fitur 06 Hak akses (FR-PVPM-10, FR-PVPM-09)","Admin",
  [["Tabel akun","Tabel","Nama pengguna, peran, status"],["Akun baru","Formulir","Nama pengguna unik, kata sandi minimal 8 karakter, peran"],["Ubah, Atur ulang sandi, Aktifkan","Tautan","Hanya Admin"]],
  ["Nama pengguna tidak valid atau sudah dipakai.","Kata sandi minimal 8 karakter.","Pilih peran."],"Hanya Admin yang dapat membuka layar ini."),
 ("Catatan akses","12-catatan-akses","Fitur 10 Catatan akses data (FR-PVPM-11)","Admin",
  [["Filter pengguna, pemohon, tanggal","Pilihan dan rentang","Menyaring tabel"],["Tabel catatan","Tabel baca saja","Waktu, pengguna, pemohon, jenis akses; tidak dapat diubah atau dihapus"]],
  ["Tidak ada data."],"Hanya Admin yang dapat membuka layar ini."),
]
md='''---
title: "UI Mockup Aplikasi Pendataan dan Verifikasi Penerima Manfaat"
subtitle: "Baitulmal Tazkia · Wireframe usulan untuk ditinjau"
---

| Item | Isi |
|---|---|
| Versi | 0.1 (usulan untuk dikonfirmasi) |
| Tanggal | 6 November 2026 |
| Disusun oleh | Tim pengembang aplikasi BMTZ |
| Status | Wireframe usulan. Data pada gambar fiktif. Belum disetujui BMTZ |

# Pengantar

Dokumen ini menampilkan rancangan layar aplikasi sesuai dokumen Kebutuhan Fungsional Lengkap. Setiap layar dilengkapi tabel elemen, pesan kesalahan, dan fitur yang dilayaninya. Warna navy dan emas dipakai sebagai patokan tampilan.

- Gambar adalah **wireframe** untuk menyepakati isi dan alur, bukan desain visual akhir.
- Nama dan angka pada gambar adalah data fiktif.
- Aplikasi dipakai pada laptop dan ponsel (lebar minimal 360 px).
- Pilihan, batas ukuran, dan daftar yang bertanda "menunggu konfirmasi" akan disesuaikan dengan BMTZ.

## Daftar layar

'''+tbl(["No","Layar","Fitur yang dilayani","Pengguna"],[[i+1,x[0],x[2],x[3]] for i,x in enumerate(L)])+'''
Fitur 11 (Berbagi data dengan modul lain) tidak memiliki layar karena berupa penyedia data bagi bagian lain aplikasi.

## Peta navigasi

![Peta navigasi layar](../../diagram/img/ui-navigasi.png){ width=100% }
'''
for i,(nm,img,fitur,peng,el,err,cat) in enumerate(L):
    md+=PB+"# Layar %d. %s\n\n"%(i+1,nm)
    md+=tbl(["Item","Isi"],[["Fitur",fitur],["Pengguna",peng]])
    md+="![%s](../../diagram/img/ui/%s.png){ width=100%% }\n\n"%(nm,img)
    if img=="03-formulir-pemohon": md+="Tampilan ponsel:\n\n![Formulir pemohon pada ponsel](../../diagram/img/ui/05-formulir-pemohon-ponsel.png){ width=35% }\n\n"
    md+="## Elemen\n\n"+tbl(["Elemen","Jenis","Perilaku"],el)
    if err: md+="## Pesan kesalahan\n\n"+"".join("- \"%s\"\n"%e for e in err)+"\n"
    md+="## Catatan\n\n%s\n\n"%cat
md+=PB+"# Hal yang Perlu Dikonfirmasi\n\n- Layar dan alur sesuai cara kerja petugas BMTZ.\n- Isi kartu ringkasan pada beranda.\n- Daftar kategori bantuan dan golongan asnaf pada pilihan.\n- Batas ukuran dan jenis berkas.\n- Siapa yang boleh membuka dokumen KTP dan SKTM.\n- Apakah laporan perlu diunduh (Excel atau PDF).\n- Kesamaan tampilan dengan bagian lain aplikasi BMTZ (warna, menu, layar masuk).\n"
open("docs/klien/ui-mockup.md","w").write(md)
