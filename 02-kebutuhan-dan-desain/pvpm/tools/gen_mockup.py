# -*- coding: utf-8 -*-
"""Wireframe HTML -> PNG. Semua data fiktif. Usulan, belum disetujui BMTZ."""
import os, subprocess
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
CSS='''*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;color:#1c2733;background:#EEF3FB;font-size:14px}
.top{background:#fff;color:#1c2733;padding:8px 20px;height:72px;border-bottom:1px solid #d5deea;display:flex;justify-content:space-between;align-items:center}.top img{height:56px;margin-right:14px}.top .l{display:flex;align-items:center}
.top b{font-size:16px}.wrap{display:flex;min-height:560px}.side{width:210px;background:#012766;padding:14px 0}
.side div{padding:10px 20px;color:#fff}.side .on{background:#F0A81C;color:#0A2A6B;font-weight:bold;margin:0 10px;padding:10px 10px;border-radius:6px}.sub{display:flex;gap:6px;border-bottom:2px solid #d5deea;margin:-20px -20px 16px;padding:0 20px;background:#fff}.sub span{padding:12px 12px;color:#516173;font-size:13px}.sub .on{color:#0A2A6B;font-weight:bold;border-bottom:3px solid #F0A81C;margin-bottom:-2px}
.main{flex:1;padding:20px}h1{font-size:20px;margin:0 0 14px}.card{background:#fff;border:1px solid #d5deea;border-radius:8px;padding:16px;margin-bottom:14px}
label{display:block;font-size:12px;color:#516173;margin:10px 0 4px}.in{border:1px solid #9fb0c4;border-radius:5px;padding:8px 10px;background:#fff;min-height:34px}
.in.err{border-color:#c0392b}.msg{color:#c0392b;font-size:12px;margin-top:3px}.btn{display:inline-block;background:#0A2A6B;color:#fff;padding:9px 18px;border-radius:5px;font-weight:bold}
.btn.sec{background:#fff;color:#0A2A6B;border:1px solid #0A2A6B}.btn.ok{background:#1e8449}.btn.no{background:#a93226}
table{width:100%;border-collapse:collapse;background:#fff}th,td{border-bottom:1px solid #e1e8f1;padding:9px 10px;text-align:left}th{background:#f3f7fc;font-size:12px;color:#516173}
.b{display:inline-block;padding:2px 9px;border-radius:10px;font-size:12px}.b1{background:#e8edf3}.b2{background:#fdebd0}.b3{background:#d5f5e3}.b4{background:#fadbd8}.b5{background:#d6eaf8}
.row{display:flex;gap:14px}.row>*{flex:1}.note{font-size:11px;color:#7a8794;margin-top:10px}.tag{position:absolute}'''
def _sub(b):
    import re
    return re.sub(r'<!--SUB:(\d)--><div class="main">',lambda m:'<div class="main">'+subnav(int(m.group(1))),b)
def page(title, body, w):
    body=_sub(body)
    return '<!doctype html><meta charset="utf-8"><title>%s</title><style>%s</style><body style="width:%dpx">%s<div class="note" style="padding:8px 20px">Wireframe usulan. Data fiktif. Belum disetujui BMTZ.</div></body>'%(title,CSS,w,body)
top=lambda role:'<div class="top"><div class="l"><img src="logo.png"><b>Pendataan dan Verifikasi Penerima Manfaat</b></div><span>Pengguna Contoh (%s) &nbsp;|&nbsp; Keluar</span></div>'%role
def side(on):
    items=["Beranda","Penghimpunan","Kanal dan Operasional","Keuangan dan Transparansi","Penyaluran dan Donatur","Pengaturan"]
    cur=0 if on==0 else 4
    return '<div class="side">'+"".join('<div class="%s">%s</div>'%("on" if i==cur else "",x) for i,x in enumerate(items))+'</div><!--SUB:%d-->'%on
SUBS=["Daftar pemohon","Pemohon baru","Antrean keputusan","Rekap","Kelola akun","Catatan akses"]
def subnav(n):
    if n==0: return ""
    idx={1:0,2:1,3:2,4:3,5:4,6:5}[n]
    return '<div class="sub">'+"".join('<span class="%s">%s</span>'%("on" if i==idx else "",x) for i,x in enumerate(SUBS))+'</div>'
S={}
S["01-login"]=(520,'''<div style="padding:50px 60px"><div class="card"><div style="text-align:center"><img src="logo.png" style="height:90px"></div><h1 style="text-align:center">Masuk</h1><div class="note" style="margin:-8px 0 8px">Baitulmal Tazkia · Pendataan Penerima Manfaat</div>
<label>Nama pengguna</label><div class="in">petugas.contoh</div><label>Kata sandi</label><div class="in err">••••••</div><div class="msg">Nama pengguna atau kata sandi salah.</div>
<p><span class="btn">Masuk</span></p><div class="note">Lupa kata sandi? Hubungi Admin.</div></div></div>''')
S["02-daftar-pemohon"]=(1100,top("Petugas pendataan")+'<div class="wrap">'+side(1)+'''<div class="main"><h1>Daftar pemohon</h1><div class="card"><div class="row"><div><label>Cari nama</label><div class="in">siti</div></div>
<div><label>Kategori</label><div class="in">Semua ▾</div></div><div><label>Status</label><div class="in">Semua ▾</div></div><div><label>Periode</label><div class="in">1 Okt – 31 Okt 2026</div></div></div></div>
<p style="text-align:right"><span class="btn">+ Pemohon baru</span></p>
<table><tr><th>Nama</th><th>Jenis</th><th>Kategori</th><th>Status</th><th>Diajukan</th><th>Dokumen</th><th></th></tr>
<tr><td>Siti Aminah</td><td>Perorangan</td><td>Pendidikan</td><td><span class="b b1">Diajukan</span></td><td>05/10/2026</td><td>2 dari 3</td><td>Buka</td></tr>
<tr><td>Musala Al-Hidayah</td><td>Lembaga</td><td>Pembangunan</td><td><span class="b b2">Diasesmen</span></td><td>08/10/2026</td><td>3 dari 3</td><td>Buka</td></tr>
<tr><td>Budi Contoh</td><td>Perorangan</td><td>Kesehatan</td><td><span class="b b3">Layak</span></td><td>12/10/2026</td><td>3 dari 3</td><td>Buka</td></tr>
<tr><td>Rina Contoh</td><td>Perorangan</td><td>Ekonomi</td><td><span class="b b4">Tidak layak</span></td><td>15/10/2026</td><td>3 dari 3</td><td>Buka</td></tr>
<tr><td>Agus Contoh</td><td>Perorangan</td><td>Pendidikan</td><td><span class="b b5">Disalurkan</span></td><td>18/10/2026</td><td>3 dari 3</td><td>Buka</td></tr></table>
<div class="note">Menampilkan 5 dari 5 data &nbsp; ‹ 1 ›</div></div></div>''')
S["03-formulir-pemohon"]=(1100,top("Petugas pendataan")+'<div class="wrap">'+side(2)+'''<div class="main"><h1>Pemohon baru</h1><div class="card">
<div class="row"><div><label>Jenis pemohon *</label><div class="in">Perorangan ▾</div></div><div><label>Kategori bantuan *</label><div class="in">Pendidikan ▾</div></div></div>
<div class="row"><div><label>Nama *</label><div class="in err"></div><div class="msg">Nama wajib diisi.</div></div><div><label>NIK</label><div class="in err">123456789012345</div><div class="msg">NIK harus 16 angka.</div></div></div>
<label>Alamat *</label><div class="in">Jl. Mawar No. 5, Bogor</div><label>Tujuan atau kebutuhan bantuan *</label><div class="in" style="min-height:70px">Biaya sekolah anak</div>
<div class="note">* wajib diisi. Untuk lembaga: nama lembaga dan penanggung jawab wajib, NIK tidak diwajibkan.</div>
<p><span class="btn">Simpan</span> &nbsp; <span class="btn sec">Batal</span></p></div></div></div>''')
S["04-keputusan"]=(1100,top("Pihak berwenang")+'<div class="wrap">'+side(3)+'''<div class="main"><h1>Tinjau pemohon: Musala Al-Hidayah <span class="b b2">Diasesmen</span></h1>
<div class="row"><div class="card"><b>Data pemohon</b><p>Lembaga · Pembangunan<br>Penanggung jawab: Pak Contoh<br>Tujuan: pembangunan musala</p></div>
<div class="card"><b>Dokumen</b><p>Proposal.pdf ✔<br>Surat keterangan.pdf ✔<br>Dokumen lain.pdf ✔</p></div></div>
<div class="card"><b>Hasil asesmen</b> (12/10/2026, penilai: Petugas Contoh)<p>Kondisi dan kebutuhan tercatat. Catatan: bangunan lama belum layak pakai.</p></div>
<div class="card"><b>Keputusan</b><div class="row"><div><label>Putusan *</label><div class="in">Layak ▾</div></div><div><label>Kategori bantuan *</label><div class="in">Pembangunan ▾</div></div><div><label>Golongan asnaf</label><div class="in">(bila dana zakat) ▾</div></div></div>
<label>Alasan *</label><div class="in" style="min-height:60px">Memenuhi syarat sesuai hasil asesmen.</div><p><span class="btn ok">Simpan keputusan</span></p>
<div class="note">Aplikasi tidak memutuskan sendiri. Keputusan tersimpan beserta penetap dan waktu.</div></div></div></div>''')
S["05-formulir-pemohon-ponsel"]=(390,top("Petugas")+'''<div style="padding:14px"><h1>Pemohon baru</h1><div class="card"><label>Jenis pemohon *</label><div class="in">Perorangan ▾</div><label>Nama *</label><div class="in">Siti Aminah</div>
<label>NIK</label><div class="in">1234567890123456</div><label>Alamat *</label><div class="in">Jl. Mawar No. 5, Bogor</div><label>Kategori bantuan *</label><div class="in">Pendidikan ▾</div>
<label>Tujuan *</label><div class="in" style="min-height:60px">Biaya sekolah anak</div><p><span class="btn" style="display:block;text-align:center">Simpan</span></p></div></div>''')

S["06-beranda"]=(1100,top("Pihak berwenang")+'<div class="wrap">'+side(0)+'''<div class="main"><h1>Beranda</h1>
<div class="row"><div class="card"><b style="font-size:26px">12</b><br>Pemohon berstatus Diajukan</div><div class="card"><b style="font-size:26px">4</b><br>Menunggu keputusan</div><div class="card"><b style="font-size:26px">7</b><br>Disalurkan bulan ini</div></div>
<div class="card"><b>Terbaru</b><table><tr><th>Nama</th><th>Status</th><th>Tanggal</th></tr><tr><td>Siti Aminah</td><td><span class="b b1">Diajukan</span></td><td>05/10/2026</td></tr><tr><td>Musala Al-Hidayah</td><td><span class="b b2">Diasesmen</span></td><td>08/10/2026</td></tr></table></div>
<div class="note">Ringkasan menyesuaikan peran. Petugas melihat pemohon baru; pihak berwenang melihat antrean keputusan; Admin melihat akun.</div></div></div>''')
S["07-detail-pemohon"]=(1100,top("Petugas pendataan")+'<div class="wrap">'+side(1)+'''<div class="main"><h1>Siti Aminah <span class="b b1">Diajukan</span></h1>
<div class="card"><b>Data pemohon</b><p>Perorangan · Pendidikan<br>Jl. Mawar No. 5, Bogor<br>Tujuan: biaya sekolah anak</p></div>
<div class="card"><b>Dokumen</b> (2 dari 3 lengkap; proposal belum ada)<table><tr><th>Jenis</th><th>Berkas</th><th>Diunggah</th></tr><tr><td>KTP</td><td>ktp-contoh.pdf</td><td>05/10/2026</td></tr><tr><td>SKTM</td><td>sktm-contoh.pdf</td><td>05/10/2026</td></tr></table>
<div class="row" style="margin-top:12px"><div><label>Jenis dokumen *</label><div class="in">Proposal ▾</div></div><div><label>Berkas *</label><div class="in">Pilih berkas (PDF, JPG, PNG, maks. 5 MB)</div></div></div><p><span class="btn">Unggah</span></p></div>
<p><span class="btn sec">Isi hasil asesmen</span></p></div></div>''')
S["08-hasil-asesmen"]=(1100,top("Petugas pendataan")+'<div class="wrap">'+side(1)+'''<div class="main"><h1>Hasil asesmen: Siti Aminah</h1><div class="card">
<div class="row"><div><label>Tanggal asesmen *</label><div class="in err">07/11/2026</div><div class="msg">Tanggal asesmen tidak boleh setelah hari ini.</div></div><div><label>Penilai</label><div class="in" style="background:#f3f7fc">Petugas Contoh (otomatis)</div></div></div>
<label>Kondisi sosial-ekonomi *</label><div class="in" style="min-height:60px">Orang tua bekerja serabutan, tiga anak bersekolah.</div>
<label>Kebutuhan bantuan *</label><div class="in">Biaya sekolah</div><label>Catatan *</label><div class="in err" style="min-height:50px"></div><div class="msg">Catatan wajib diisi.</div>
<p><span class="btn">Simpan hasil asesmen</span> &nbsp; <span class="btn sec">Batal</span></p><div class="note">Aplikasi hanya menyimpan hasil. Penilaian dilakukan petugas BMTZ.</div></div></div></div>''')
S["09-catat-bantuan"]=(1100,top("Petugas pendataan")+'<div class="wrap">'+side(1)+'''<div class="main"><h1>Catat bantuan: Budi Contoh <span class="b b3">Layak</span></h1><div class="card">
<div class="row"><div><label>Nominal (Rp) *</label><div class="in err">0</div><div class="msg">Nominal harus berupa angka lebih dari 0.</div></div><div><label>Tanggal *</label><div class="in">20/10/2026</div></div></div>
<label>Tujuan bantuan *</label><div class="in">Biaya berobat</div><p><span class="btn">Simpan</span></p></div>
<div class="card"><b>Kuitansi</b> (dapat menyusul)<div class="row" style="margin-top:8px"><div class="in">Pilih atau foto kuitansi bertanda tangan (PDF, JPG, PNG, maks. 5 MB)</div><div style="flex:0 0 120px"><span class="btn sec">Unggah</span></div></div></div></div></div>''')
S["10-rekap"]=(1100,top("Pihak berwenang")+'<div class="wrap">'+side(4)+'''<div class="main"><h1>Rekap penerima</h1><div class="card"><div class="row"><div><label>Periode awal</label><div class="in">01/10/2026</div></div><div><label>Periode akhir</label><div class="in">31/10/2026</div></div><div><label>Kategori</label><div class="in">Semua ▾</div></div></div></div>
<table><tr><th>Kategori</th><th>Jumlah penerima</th><th>Total nominal</th></tr><tr><td>Pendidikan</td><td>3</td><td>Rp3.000.000</td></tr><tr><td>Kesehatan</td><td>2</td><td>Rp2.500.000</td></tr><tr><td><b>Jumlah</b></td><td><b>5</b></td><td><b>Rp5.500.000</b></td></tr></table>
<div class="note">Rekap tidak memuat nama, NIK, atau alamat. Unduhan menunggu persetujuan BMTZ.</div></div></div>''')
S["11-kelola-akun"]=(1100,top("Admin")+'<div class="wrap">'+side(5)+'''<div class="main"><h1>Kelola akun</h1>
<table><tr><th>Nama pengguna</th><th>Peran</th><th>Status</th><th></th></tr><tr><td>petugas.contoh</td><td>Petugas pendataan</td><td><span class="b b3">Aktif</span></td><td>Ubah · Atur ulang sandi</td></tr><tr><td>berwenang.contoh</td><td>Pihak berwenang</td><td><span class="b b3">Aktif</span></td><td>Ubah · Atur ulang sandi</td></tr><tr><td>lama.contoh</td><td>Petugas pendataan</td><td><span class="b b4">Nonaktif</span></td><td>Aktifkan</td></tr></table>
<div class="card" style="margin-top:14px"><b>Akun baru</b><div class="row"><div><label>Nama pengguna *</label><div class="in">baru.contoh</div></div><div><label>Kata sandi *</label><div class="in">••••••••</div></div><div><label>Peran *</label><div class="in">Petugas pendataan ▾</div></div></div><p><span class="btn">Buat akun</span></p></div></div></div>''')
S["12-catatan-akses"]=(1100,top("Admin")+'<div class="wrap">'+side(6)+'''<div class="main"><h1>Catatan akses</h1><div class="card"><div class="row"><div><label>Pengguna</label><div class="in">Semua ▾</div></div><div><label>Pemohon</label><div class="in">Semua</div></div><div><label>Tanggal</label><div class="in">01/10/2026 – 31/10/2026</div></div></div></div>
<table><tr><th>Waktu</th><th>Pengguna</th><th>Pemohon</th><th>Jenis akses</th></tr><tr><td>20/10/2026 09:12</td><td>petugas.contoh</td><td>Siti Aminah</td><td>Lihat data</td></tr><tr><td>20/10/2026 09:15</td><td>berwenang.contoh</td><td>Siti Aminah</td><td>Buka dokumen</td></tr></table>
<div class="note">Catatan hanya dapat dibaca; tidak dapat diubah atau dihapus.</div></div></div>''')

def FLD(l,v="",err=None,tall=0,ro=False):
    st=' style="min-height:%dpx"'%tall if tall else (' style="background:#f3f7fc"' if ro else '')
    return '<label>%s</label><div class="in%s"%s>%s</div>%s'%(l," err" if err else "",st,v,'<div class="msg">%s</div>'%err if err else "")
def R(*c): return '<div class="row">'+"".join("<div>%s</div>"%x for x in c)+"</div>"
def shell(role,on,title,inner,badge=""):
    return (1100,top(role)+'<div class="wrap">'+side(on)+'<div class="main"><h1>%s %s</h1>%s</div></div>'%(title,badge,inner))
btn=lambda t,c="":'<span class="btn %s">%s</span>'%(c,t)
BADGE=lambda t,c:'<span class="b %s">%s</span>'%(c,t)
S["13-login-kosong"]=(520,'<div style="padding:50px 60px"><div class="card"><div style="text-align:center"><img src="logo.png" style="height:90px"></div><h1 style="text-align:center">Masuk</h1>'+FLD("Nama pengguna","petugas.contoh")+FLD("Kata sandi","••••••••")+'<p>'+btn("Masuk")+'</p></div></div>')
S["39-akun-nonaktif"]=(520,'<div style="padding:50px 60px"><div class="card"><div style="text-align:center"><img src="logo.png" style="height:90px"></div><h1 style="text-align:center">Masuk</h1>'+FLD("Nama pengguna","lama.contoh")+FLD("Kata sandi","••••••••",err="Akun tidak dapat dipakai. Hubungi Admin.")+'<p>'+btn("Masuk")+'</p></div></div>')
S["14-daftar-kosong"]=shell("Petugas pendataan",1,"Daftar pemohon",'<div class="card">'+R(FLD("Cari nama","zzz"),FLD("Kategori","Semua ▾"),FLD("Status","Semua ▾"),FLD("Periode","1 Okt – 31 Okt 2026"))+'</div><div class="card" style="text-align:center;padding:40px">Tidak ada data yang sesuai.</div>')
S["15-form-kosong"]=shell("Petugas pendataan",2,"Pemohon baru",'<div class="card">'+R(FLD("Jenis pemohon *","Pilih ▾"),FLD("Kategori bantuan *","Pilih ▾"))+R(FLD("Nama *"),FLD("NIK"))+FLD("Alamat *")+FLD("Tujuan atau kebutuhan bantuan *","",tall=70)+'<p>'+btn("Simpan")+' &nbsp; '+btn("Batal","sec")+'</p></div>')
S["16-form-terisi"]=shell("Petugas pendataan",2,"Pemohon baru",'<div class="card">'+R(FLD("Jenis pemohon *","Perorangan ▾"),FLD("Kategori bantuan *","Pendidikan ▾"))+R(FLD("Nama *","Siti Aminah"),FLD("NIK","1234567890123456"))+FLD("Alamat *","Jl. Mawar No. 5, Bogor")+FLD("Tujuan atau kebutuhan bantuan *","Biaya sekolah anak",tall=70)+'<p>'+btn("Simpan")+' &nbsp; '+btn("Batal","sec")+'</p></div>')
S["17-form-lembaga"]=shell("Petugas pendataan",2,"Pemohon baru",'<div class="card">'+R(FLD("Jenis pemohon *","Lembaga ▾"),FLD("Kategori bantuan *","Pembangunan ▾"))+R(FLD("Nama lembaga *","Musala Al-Hidayah"),FLD("Penanggung jawab *","Pak Contoh"))+FLD("Alamat *","Jl. Melati No. 2, Bogor")+FLD("Tujuan atau kebutuhan bantuan *","Pembangunan musala",tall=60)+'<div class="note">NIK tidak diwajibkan untuk lembaga.</div><p>'+btn("Simpan")+'</p></div>')
S["18-tersimpan"]=shell("Petugas pendataan",1,"Siti Aminah",'<div class="card" style="background:#d5f5e3;border-color:#1e8449">Data pemohon tersimpan. Status: Diajukan.</div><div class="card"><b>Data pemohon</b><p>Perorangan · Pendidikan<br>Jl. Mawar No. 5, Bogor<br>Tujuan: biaya sekolah anak</p></div><div class="card"><b>Dokumen</b> (0 dari 3)<br>Belum ada dokumen. '+btn("Tambah dokumen","sec")+'</div>',BADGE("Diajukan","b1"))
S["19-unggah-ditolak"]=shell("Petugas pendataan",1,"Siti Aminah",'<div class="card"><b>Dokumen</b> (2 dari 3)'+R(FLD("Jenis dokumen *","Proposal ▾"),FLD("Berkas *","aplikasi-contoh.exe",err="Berkas harus PDF, JPG, atau PNG dan tidak lebih dari 5 MB."))+'<p>'+btn("Unggah")+'</p></div>',BADGE("Diajukan","b1"))
S["20-unggah-berhasil"]=shell("Petugas pendataan",1,"Siti Aminah",'<div class="card" style="background:#d5f5e3;border-color:#1e8449">Berkas tersimpan.</div><div class="card"><b>Dokumen</b> (3 dari 3 lengkap)<table><tr><th>Jenis</th><th>Berkas</th><th>Diunggah</th></tr><tr><td>KTP</td><td>ktp-contoh.pdf</td><td>05/10/2026</td></tr><tr><td>SKTM</td><td>sktm-contoh.pdf</td><td>05/10/2026</td></tr><tr><td>Proposal</td><td>proposal-contoh.pdf</td><td>06/11/2026</td></tr></table></div><p>'+btn("Isi hasil asesmen","sec")+'</p>',BADGE("Diajukan","b1"))
S["21-asesmen-terisi"]=shell("Petugas pendataan",1,"Hasil asesmen: Siti Aminah",'<div class="card">'+R(FLD("Tanggal asesmen *","12/10/2026"),FLD("Penilai","Petugas Contoh (otomatis)",ro=True))+FLD("Kondisi sosial-ekonomi *","Orang tua bekerja serabutan, tiga anak bersekolah.",tall=60)+FLD("Kebutuhan bantuan *","Biaya sekolah")+FLD("Catatan *","Kondisi sesuai keterangan pemohon.",tall=50)+'<p>'+btn("Simpan hasil asesmen")+' &nbsp; '+btn("Batal","sec")+'</p></div>')
def tinjau(extra="",form=None):
    f=form or ('<div class="card"><b>Keputusan</b>'+R(FLD("Putusan *","Layak ▾"),FLD("Kategori bantuan *","Pendidikan ▾"),FLD("Golongan asnaf","Fakir ▾"))+FLD("Alasan *","Memenuhi syarat sesuai hasil asesmen.",tall=50)+'<p>'+btn("Simpan keputusan","ok")+'</p></div>')
    return '<div class="row"><div class="card"><b>Data pemohon</b><p>Perorangan · Pendidikan<br>Siti Aminah, Jl. Mawar No. 5</p></div><div class="card"><b>Dokumen</b><p>KTP ✔ SKTM ✔ Proposal ✔</p></div></div><div class="card"><b>Hasil asesmen</b> (12/10/2026)<p>Orang tua bekerja serabutan, tiga anak bersekolah.</p></div>'+extra+f
S["23-keputusan-gagal"]=shell("Pihak berwenang",3,"Tinjau pemohon: Siti Aminah",tinjau(form='<div class="card"><b>Keputusan</b>'+R(FLD("Putusan *","Layak ▾"),FLD("Kategori bantuan *","Pilih ▾",err="Pilih kategori bantuan."),FLD("Golongan asnaf","(bila dana zakat) ▾"))+FLD("Alasan *","",err="Alasan wajib diisi.",tall=50)+'<p>'+btn("Simpan keputusan","ok")+'</p></div>'),BADGE("Diasesmen","b2"))
S["24-keputusan-tidak-layak"]=shell("Pihak berwenang",3,"Tinjau pemohon: Rina Contoh",tinjau(form='<div class="card"><b>Keputusan</b>'+R(FLD("Putusan *","Tidak layak ▾"),FLD("Kategori bantuan","-",ro=True),FLD("Golongan asnaf","-",ro=True))+FLD("Alasan *","Penghasilan keluarga di atas batas yang ditetapkan BMTZ.",tall=50)+'<p>'+btn("Simpan keputusan","no")+'</p></div>'),BADGE("Diasesmen","b2"))
S["25-penanda-ganda"]=shell("Pihak berwenang",3,"Tinjau pemohon: Siti Aminah",tinjau(extra='<div class="card" style="background:#fdebd0;border-color:#d68910"><b>Kemungkinan penerimaan ganda</b><p>Nama dan alamat mirip dengan penerima tercatat: Siti Aminah, Jl Mawar 5 (status Disalurkan, 18/10/2026).<br><span class="btn sec">Bukan duplikasi</span> &nbsp; <span class="btn sec">Duplikasi</span></p><div class="note">Penanda hanya peringatan. Keputusan tetap ada pada pihak berwenang.</div></div>'),BADGE("Diasesmen","b2"))
S["37-penanda-belum-selesai"]=shell("Pihak berwenang",3,"Tinjau pemohon: Siti Aminah",tinjau(extra='<div class="card" style="background:#fdebd0;border-color:#d68910"><b>Pemeriksaan penerimaan ganda belum selesai</b><p>Terjadi gangguan saat memeriksa. Tinjau secara manual sebelum memutuskan.</p></div>'),BADGE("Diasesmen","b2"))
S["26-bantuan-terisi"]=shell("Petugas pendataan",1,"Catat bantuan: Budi Contoh",'<div class="card">'+R(FLD("Nominal (Rp) *","1.000.000"),FLD("Tanggal *","20/10/2026"))+FLD("Tujuan bantuan *","Biaya berobat")+'<p>'+btn("Simpan")+'</p></div><div class="card"><b>Kuitansi</b> (dapat menyusul)<p>'+btn("Unggah kuitansi","sec")+'</p></div>',BADGE("Layak","b3"))
S["27-bantuan-ditolak"]=shell("Petugas pendataan",1,"Catat bantuan: Rina Contoh",'<div class="card" style="background:#fadbd8;border-color:#c0392b">Bantuan tidak dapat dicatat. Hanya pemohon berstatus Layak yang dapat dicatat bantuannya.</div>',BADGE("Tidak layak","b4"))
S["28-kuitansi-unggah"]=shell("Petugas pendataan",1,"Catat bantuan: Budi Contoh",'<div class="card" style="background:#d5f5e3;border-color:#1e8449">Kuitansi tersimpan dan tertaut pada catatan bantuan.</div><div class="card"><b>Bantuan</b><p>Rp1.000.000 · Biaya berobat · 20/10/2026</p><b>Kuitansi</b><table><tr><th>Berkas</th><th>Diunggah</th></tr><tr><td>kuitansi-contoh.jpg</td><td>20/10/2026</td></tr></table>'+btn("Ganti berkas","sec")+'</div>',BADGE("Disalurkan","b5"))
S["29-kuitansi-ditolak"]=shell("Petugas pendataan",1,"Catat bantuan: Budi Contoh",'<div class="card"><b>Kuitansi</b>'+FLD("Berkas","kuitansi-contoh.docx",err="Berkas harus PDF, JPG, atau PNG dan tidak lebih dari 5 MB.")+'<p>'+btn("Unggah")+'</p></div>',BADGE("Disalurkan","b5"))
S["30-rekap-kosong"]=shell("Pihak berwenang",4,"Rekap penerima",'<div class="card">'+R(FLD("Periode awal","01/01/2026"),FLD("Periode akhir","31/01/2026"),FLD("Kategori","Semua ▾"))+'</div><table><tr><th>Kategori</th><th>Jumlah penerima</th><th>Total nominal</th></tr><tr><td><b>Jumlah</b></td><td><b>0</b></td><td><b>Rp0</b></td></tr></table><div class="note">Tidak ada data pada periode ini.</div>')
S["31-periode-salah"]=shell("Pihak berwenang",4,"Rekap penerima",'<div class="card">'+R(FLD("Periode awal","31/10/2026"),FLD("Periode akhir","01/10/2026",err="Tanggal akhir tidak boleh sebelum tanggal awal."),FLD("Kategori","Semua ▾"))+'<p>'+btn("Tampilkan")+'</p></div>')
S["32-akun-gagal"]=shell("Admin",5,"Kelola akun",'<div class="card"><b>Akun baru</b>'+R(FLD("Nama pengguna *","petugas.contoh",err="Nama pengguna tidak valid atau sudah dipakai."),FLD("Kata sandi *","•••",err="Kata sandi minimal 8 karakter."),FLD("Peran *","Pilih ▾",err="Pilih peran."))+'<p>'+btn("Buat akun")+'</p></div>')
S["33-akses-ditolak"]=shell("Petugas pendataan",1,"Akses ditolak",'<div class="card" style="background:#fadbd8;border-color:#c0392b">Anda tidak berhak membuka halaman ini.<p>'+btn("Kembali ke beranda","sec")+'</p></div>')
S["40-catatan-kosong"]=shell("Admin",6,"Catatan akses",'<div class="card">'+R(FLD("Pengguna","lama.contoh ▾"),FLD("Pemohon","Semua"),FLD("Tanggal","01/10/2026 – 31/10/2026"))+'</div><div class="card" style="text-align:center;padding:30px">Tidak ada data yang sesuai.</div>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,(w,body) in S.items():
        open("diagram/ui/%s.html"%k,"w").write(page(k,body,w))
        pg=b.new_page(viewport={"width":w,"height":600},device_scale_factor=2)
        pg.goto("file://"+os.path.abspath("diagram/ui/%s.html"%k))
        pg.screenshot(path="diagram/img/ui/%s.png"%k,full_page=True); pg.close()
    b.close()
print(sorted(os.listdir("diagram/img/ui")))
