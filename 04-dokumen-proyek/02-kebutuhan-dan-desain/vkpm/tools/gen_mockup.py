#!/usr/bin/env python3
"""Generator mockup Kelompok 10 (Verifikasi Kelayakan Penerima Manfaat). Data fiktif."""
import base64, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'img')
LOGO = base64.b64encode(open(os.path.join(HERE, 'logo.png'), 'rb').read()).decode()

MENU = ['Beranda', 'Penerimaan Donasi dan Akun', 'Kalkulator Zakat dan Kepatuhan',
        'Donasi Berulang dan Kanal Digital', 'Penerimaan Donasi Luring',
        'Penerima Manfaat', 'Pelaporan dan Transparansi']

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:'Liberation Sans',Arial,sans-serif;color:#1c2433;background:#eef2fa;font-size:15px}
.top{height:66px;background:#fff;border-bottom:1px solid #d6dcea;display:flex;align-items:center;padding:0 18px;justify-content:space-between}
.top .l{display:flex;align-items:center;gap:14px;font-weight:bold;font-size:20px}.top img{height:52px}
.top .r{font-size:15px}
.wrap{display:flex;min-height:%(h)spx}
.side{width:190px;background:#012766;color:#fff;padding:14px 9px;flex:none}
.side div{padding:10px 10px;font-size:14.5px;border-radius:7px;margin-bottom:5px}
.side .on{background:#F0A81C;color:#012766;font-weight:bold}
.main{flex:1;padding:0}
.tabs{background:#fff;border-bottom:2px solid #dfe4f0;padding:0 14px;display:flex;gap:6px;font-size:14.5px;color:#5b6479}
.tabs div{padding:14px 12px}.tabs .on{color:#0A2A6B;font-weight:bold;border-bottom:3px solid #F0A81C;margin-bottom:-2px}
.body{padding:16px 18px}
h1{font-size:23px;margin:0 0 12px;color:#1c2433}
.card{background:#fff;border:1px solid #d6dcea;border-radius:10px;padding:14px 16px;margin-bottom:12px}
.card h3{margin:0 0 8px;font-size:16px}
.row{display:flex;gap:12px}.row>*{flex:1}
label{display:block;font-size:13px;color:#5b6479;margin:6px 0 3px}
.in{background:#fff;border:1px solid #a9b3c9;border-radius:6px;padding:8px 10px;min-height:36px;font-size:14.5px}
.ta{min-height:64px}
.btn{display:inline-block;background:#1f8a4c;color:#fff;font-weight:bold;padding:10px 18px;border-radius:6px;margin-top:10px;margin-right:8px;font-size:14.5px}
.btn.n{background:#0A2A6B}.btn.g{background:#fff;color:#0A2A6B;border:1px solid #0A2A6B}.btn.r{background:#b3261e}
.pill{display:inline-block;background:#fdeccc;color:#1c2433;font-size:12.5px;font-weight:bold;padding:3px 10px;border-radius:12px;margin-left:8px;vertical-align:middle}
.pill.g{background:#d8f0e0}.pill.r{background:#f8d9d6}.pill.b{background:#dbe6fb}
table{width:100%%;border-collapse:collapse;font-size:14px}
th{background:#eaeff9;text-align:left;padding:9px 10px;border-bottom:1px solid #cbd3e6;color:#31405e}
td{padding:9px 10px;border-bottom:1px solid #e6eaf3;vertical-align:top}
.note{font-size:12.5px;color:#6b7488;margin-top:8px}
.foot{padding:8px 18px;font-size:12.5px;color:#6b7488}
.banner{background:#fff3cd;border:1px solid #f0d37a;border-radius:8px;padding:10px 14px;margin-bottom:12px;font-size:14px}
.kpi{font-size:30px;font-weight:bold;color:#0A2A6B}.kpil{font-size:13px;color:#5b6479}
.chk{display:inline-block;width:15px;height:15px;border:1.5px solid #6b7488;border-radius:3px;vertical-align:-3px;margin-right:7px}
.chk.x{background:#0A2A6B;border-color:#0A2A6B}
.rad{display:inline-block;width:15px;height:15px;border:1.5px solid #6b7488;border-radius:50%%;vertical-align:-3px;margin-right:7px}
.rad.x{border:5px solid #0A2A6B}
.photo{background:#dfe5f1;border:1px dashed #8a97b3;border-radius:8px;height:92px;display:flex;align-items:center;justify-content:center;color:#5b6479;font-size:13px}
"""

def page(title, tabs, active, body, menu_on='Penerima Manfaat', user='Pengguna Contoh (Petugas verifikasi)', h=520, sidebar=True, width=1100):
    side = ''.join('<div class="%s">%s</div>' % ('on' if m == menu_on else '', m) for m in MENU) if sidebar else ''
    tb = ''.join('<div class="%s">%s</div>' % ('on' if t == active else '', t) for t in tabs)
    tabs_html = '<div class="tabs">%s</div>' % tb if tabs else ''
    return """<html><head><meta charset="utf-8"><style>%s</style></head><body style="width:%dpx">
<div class="top"><div class="l"><img src="data:image/png;base64,%s"><span>%s</span></div><div class="r">%s &nbsp;|&nbsp; Keluar</div></div>
<div class="wrap">%s<div class="main">%s<div class="body">%s</div></div></div>
<div class="foot">Wireframe usulan. Data fiktif. Belum disetujui BMTZ.</div></body></html>""" % (
        CSS % {'h': h}, width, LOGO, title, user,
        '<div class="side">%s</div>' % side if sidebar else '', tabs_html, body)

TABS = ['Antrean survei', 'Penugasan', 'Penilaian', 'Keputusan', 'Verifikasi ulang', 'Rekap', 'Kriteria', 'Peran dan wilayah']
APP = 'Verifikasi Kelayakan Penerima Manfaat'

def inp(label, val='', ta=False, req=False):
    return '<label>%s%s</label><div class="in%s">%s</div>' % (label, ' *' if req else '', ' ta' if ta else '', val)

M = {}

# --- FR Umum 1: login
M['umum-1-login'] = ("""<html><head><meta charset="utf-8"><style>%s
.lg{width:430px;margin:70px auto;background:#fff;border:1px solid #d6dcea;border-radius:12px;padding:30px;text-align:center}
.g1{border:1px solid #a9b3c9;border-radius:6px;padding:11px;font-weight:bold;color:#1c2433;margin:16px 0}
</style></head><body style="width:1100px;height:560px;background:#eef2fa">
<div class="lg"><img src="data:image/png;base64,%s" style="height:70px"><h1 style="margin-top:10px">Masuk ke sistem BMTZ</h1>
<div class="g1">&#9679; Masuk dengan akun Google</div>
<div style="text-align:left">%s</div><div class="btn n" style="width:100%%;text-align:center;margin:12px 0 0">Verifikasi</div>
<div class="note">Hanya staf dengan akun terdaftar. Tidak ada kata sandi di aplikasi ini.</div></div></body></html>""" % (
    CSS % {'h': 500}, LOGO, inp('Kode TOTP (6 angka) *', '482 915')), 560)

# --- FR Umum 2: beranda
M['umum-2-beranda'] = (page('Baitulmal Tazkia', [], '', """<h1>Beranda</h1><div class="row">
<div class="card"><div class="kpi">14</div><div class="kpil">Survei menunggu dikerjakan</div></div>
<div class="card"><div class="kpi">6</div><div class="kpil">Menunggu keputusan</div></div>
<div class="card"><div class="kpi">3</div><div class="kpil">Jatuh tempo verifikasi ulang</div></div></div>
<div class="card"><h3>Aktivitas terbaru</h3><table><tr><td>Hasil survei Keluarga Contoh A dikirim</td><td>Pendamping Contoh</td><td>10.12</td></tr>
<tr><td>Keputusan "Layak" untuk Keluarga Contoh B</td><td>Pihak berwenang Contoh</td><td>09.40</td></tr></table></div>""", menu_on='Beranda', user='Pengguna Contoh (Petugas verifikasi)', h=470), 470)

# --- FR Umum 3: tabel
M['umum-3-tabel'] = (page('Baitulmal Tazkia', TABS[:3], 'Antrean survei', """<h1>Daftar data</h1>
<div class="row" style="margin-bottom:10px"><div class="in">Cari nama atau nomor</div><div class="in">Status: semua &#9662;</div><div class="in">Periode: semua &#9662;</div><div style="flex:0 0 140px"><div class="btn n" style="margin:0">+ Tambah Data</div></div></div>
<div class="card" style="padding:0"><table><tr><th>No</th><th>Nama</th><th>Wilayah</th><th>Status</th><th>Aksi</th></tr>
<tr><td>1</td><td>Keluarga Contoh A</td><td>Desa Contoh 1</td><td><span class="pill">Ditugaskan</span></td><td>Lihat &middot; Ubah</td></tr>
<tr><td>2</td><td>Keluarga Contoh B</td><td>Desa Contoh 2</td><td><span class="pill g">Layak</span></td><td>Lihat</td></tr>
<tr><td>3</td><td>Keluarga Contoh C</td><td>Desa Contoh 1</td><td><span class="pill r">Tidak layak</span></td><td>Lihat</td></tr></table></div>
<div class="note">Menampilkan 1 sampai 3 dari 48 data &nbsp;&nbsp; &laquo; 1 2 3 ... 8 &raquo;</div>""", h=470), 470)

# --- FR Umum 4: formulir
M['umum-4-formulir'] = (page('Baitulmal Tazkia', TABS[:3], 'Antrean survei', """<h1>Formulir input</h1><div class="card">
<div class="row"><div>%s</div><div>%s</div></div>%s%s
<div class="btn">Simpan</div><div class="btn g">Batal</div><div class="note">Kolom bertanda * wajib. Pesan galat tampil di bawah kolom yang salah.</div></div>""" % (
    inp('Kolom isian 1', 'Teks contoh', req=True), inp('Kolom isian 2', 'Pilihan &#9662;', req=True), inp('Keterangan', '', ta=True), inp('Lampiran', 'Pilih berkas')), h=470), 470)

# --- FR-01 penugasan survei
M['vkpm-01-penugasan'] = (page(APP, TABS, 'Penugasan', """<h1>Tugaskan survei <span class="pill">Menunggu penugasan</span></h1>
<div class="row"><div class="card"><h3>Calon penerima manfaat</h3>Keluarga Contoh A<br>Desa Contoh 1, Kec. Contoh, Kab. Contoh<br>Kode wilayah: 32.01.05.2001<br><span class="note">Data dari pendataan (Kelompok 9). Hanya baca.</span></div>
<div class="card"><h3>Penugasan</h3>%s%s%s</div></div>
<div class="card"><h3>Pendamping di wilayah ini (masa berlaku wilayah masih aktif)</h3><table><tr><th></th><th>Pendamping</th><th>Wilayah pendampingan</th><th>Beban survei</th></tr>
<tr><td><span class="rad x"></span></td><td>Pendamping Contoh 1</td><td>Kec. Contoh</td><td>3 aktif</td></tr>
<tr><td><span class="rad"></span></td><td>Pendamping Contoh 2</td><td>Kec. Contoh</td><td>1 aktif</td></tr></table></div>
<div class="btn">Tugaskan survei</div><div class="note">Pendamping di luar wilayah calon penerima tidak muncul di daftar.</div>""" % (
    inp('Pendamping', 'Pendamping Contoh 1 &#9662;', req=True), inp('Tanggal kunjungan', '20/11/2026', req=True), inp('Catatan untuk pendamping', 'Hubungi dahulu sebelum berkunjung', ta=True)), h=640), 640)

# --- FR-02 hasil survei
M['vkpm-02-hasil-survei'] = (page(APP, ['Survei saya', 'Hasil survei', 'Kirim ulang'], 'Hasil survei', """<h1>Hasil survei: Keluarga Contoh A <span class="pill b">Dikerjakan</span></h1>
<div class="row"><div class="card"><h3>Kunjungan</h3>%s%s%s</div><div class="card"><h3>Kondisi keluarga</h3>%s%s</div></div>
<div class="card"><h3>Keadaan tempat tinggal</h3><div><span class="chk x"></span>Penerima manfaat mengizinkan pengambilan foto</div>
<div class="row" style="margin-top:8px"><div class="photo">Foto 1: tampak depan</div><div class="photo">Foto 2: ruang utama</div><div class="photo">+ Tambah foto</div></div>
<div class="note">Foto hanya dapat ditambahkan bila izin dicentang. Tanpa izin, bagian ini dikosongkan.</div></div>
<div class="btn">Simpan sebagai draf</div><div class="btn n">Kirim hasil survei</div>""" % (
    inp('Tanggal kunjungan', '20/11/2026', req=True), inp('Orang yang ditemui', 'Bapak Contoh (kepala keluarga)', req=True), inp('Tempat tinggal', 'Milik sendiri, semi permanen &#9662;', req=True),
    inp('Kondisi sosial-ekonomi', 'Penghasilan tidak tetap; 4 tanggungan', ta=True, req=True), inp('Catatan pendamping', 'Atap bocor di dua titik', ta=True, req=True)), h=740), 740)

# --- FR-03 luring
M['vkpm-03-luring'] = (page(APP, ['Survei saya', 'Hasil survei', 'Menunggu dikirim'], 'Menunggu dikirim', """<div class="banner"><b>Mode luring.</b> Tidak ada koneksi. Hasil survei tetap dapat dicatat dan disimpan di perangkat ini.</div>
<h1>Menunggu dikirim <span class="pill">3 hasil</span></h1><div class="card" style="padding:0"><table><tr><th>Penerima</th><th>Dicatat</th><th>Foto</th><th>Status</th></tr>
<tr><td>Keluarga Contoh A</td><td>20/11/2026 10.12</td><td>2</td><td><span class="pill">Menunggu koneksi</span></td></tr>
<tr><td>Keluarga Contoh D</td><td>20/11/2026 11.30</td><td>0</td><td><span class="pill">Menunggu koneksi</span></td></tr>
<tr><td>Keluarga Contoh E</td><td>19/11/2026 15.05</td><td>3</td><td><span class="pill r">Gagal kirim, coba lagi</span></td></tr></table></div>
<div class="btn n">Kirim sekarang</div><div class="note">Hasil dikirim otomatis saat koneksi pulih. Hasil yang sudah terkirim tidak ditimpa tanpa pemberitahuan.</div>""", user='Pendamping Contoh', h=520), 520)

# --- FR-04 kriteria
M['vkpm-04-kriteria'] = (page(APP, TABS, 'Kriteria', """<h1>Kriteria kelayakan <span class="pill g">Versi 1 berlaku</span></h1>
<div class="card" style="padding:0"><table><tr><th>Kode</th><th>Kriteria (tertulis)</th><th>Jenis jawaban</th><th>Wajib dinilai</th></tr>
<tr><td>KR-01</td><td>Contoh: penghasilan keluarga di bawah batas yang ditetapkan BMTZ</td><td>Memenuhi / tidak memenuhi</td><td>Ya</td></tr>
<tr><td>KR-02</td><td>Contoh: tidak sedang menerima bantuan sejenis</td><td>Memenuhi / tidak memenuhi</td><td>Ya</td></tr>
<tr><td>KR-03</td><td>Contoh: kondisi tempat tinggal</td><td>Memenuhi / tidak memenuhi</td><td>Tidak</td></tr></table></div>
<div class="btn">+ Tambah kriteria</div><div class="btn g">Terbitkan versi baru</div>
<div class="note">Isi kriteria di layar ini adalah contoh. Kriteria tertulis BMTZ ditunggu. Penilaian lama tetap mengacu ke versi saat dinilai.</div>""", user='Pengguna Contoh (Pihak berwenang)', h=520), 520)

# --- FR-05 penilaian
M['vkpm-05-penilaian'] = (page(APP, TABS, 'Penilaian', """<h1>Nilai kelayakan: Keluarga Contoh A <span class="pill">Survei selesai</span></h1>
<div class="row"><div class="card"><h3>Ringkasan hasil survei</h3>Dikunjungi 20/11/2026 oleh Pendamping Contoh 1<br>4 tanggungan; penghasilan tidak tetap<br>Foto: 2 (dengan izin)</div>
<div class="card"><h3>Kriteria versi 1</h3><table><tr><td>KR-01</td><td><span class="pill g">Memenuhi</span></td></tr><tr><td>KR-02</td><td><span class="pill g">Memenuhi</span></td></tr><tr><td>KR-03</td><td><span class="pill r">Tidak memenuhi</span></td></tr></table></div></div>
<div class="card">%s<div class="note">Ringkasan: 2 dari 3 kriteria memenuhi. Sistem hanya menampilkan ringkasan; kelayakan tidak ditetapkan di layar ini.</div></div>
<div class="btn">Simpan penilaian</div>""" % inp('Catatan penilai', 'KR-03 tidak memenuhi, tetapi KR-01 dan KR-02 kuat.', ta=True, req=True), h=580), 580)

# --- FR-06 asnaf
ASN = ['Fakir', 'Miskin', 'Amil', 'Muallaf', 'Riqab', 'Gharimin', 'Fisabilillah', 'Ibnu sabil']
asn_html = ''.join('<div style="width:25%%;display:inline-block;padding:6px 0"><span class="rad%s"></span>%s</div>' % (' x' if a == 'Miskin' else '', a) for a in ASN)
M['vkpm-06-asnaf'] = (page(APP, TABS, 'Penilaian', """<h1>Penggolongan asnaf <span class="pill b">Dana zakat</span></h1>
<div class="card"><h3>Sumber dana yang direncanakan</h3><span class="rad x"></span>Zakat &nbsp;&nbsp; <span class="rad"></span>Infak &nbsp;&nbsp; <span class="rad"></span>Sedekah</div>
<div class="card"><h3>Golongan asnaf (delapan golongan)</h3>%s%s</div>
<div class="btn">Simpan golongan</div><div class="note">Wajib dipilih bila sumber dana zakat. Untuk infak atau sedekah, bagian ini tidak diisi.</div>""" % (
    asn_html, inp('Dasar penggolongan', 'Penghasilan tidak mencukupi kebutuhan pokok.', ta=True, req=True)), h=520), 520)

# --- FR-07 keputusan
M['vkpm-07-keputusan'] = (page(APP, TABS, 'Keputusan', """<h1>Putuskan kelayakan: Keluarga Contoh A <span class="pill">Dinilai</span></h1>
<div class="row"><div class="card"><h3>Penilaian</h3>2 dari 3 kriteria memenuhi<br>Penilai: Petugas Contoh (20/11/2026)<br>Asnaf: Miskin</div><div class="card"><h3>Survei</h3>Pendamping Contoh 1, 20/11/2026<br>Foto: 2 (dengan izin)<br>Catatan: atap bocor di dua titik</div></div>
<div class="card"><h3>Keputusan</h3><div class="row"><div>%s</div><div>%s</div></div>%s<div class="btn">Simpan keputusan</div>
<div class="note">Sistem tidak memutuskan sendiri. Putusan tersimpan bersama pemutus, waktu, dan dasar.</div></div>""" % (
    inp('Putusan', 'Layak &#9662;', req=True), inp('Kategori bantuan', 'Pendidikan &#9662;', req=True), inp('Dasar keputusan', 'Kriteria KR-01 dan KR-02 terpenuhi; hasil survei mendukung.', ta=True, req=True)),
    user='Pengguna Contoh (Pihak berwenang)', h=640), 640)

# --- FR-08 keberatan
M['vkpm-08-keberatan'] = (page(APP, TABS, 'Keputusan', """<h1>Keberatan: Keluarga Contoh C <span class="pill r">Tidak layak</span></h1>
<div class="card"><h3>Keputusan yang diajukan keberatan</h3>Tidak layak, 18/11/2026, oleh Pihak berwenang Contoh<br>Dasar: penghasilan di atas batas pada KR-01</div>
<div class="card"><h3>Catat keberatan</h3><div class="row"><div>%s</div><div>%s</div></div>%s<div class="btn">Catat keberatan</div></div>
<div class="card"><h3>Tinjauan</h3><div class="row"><div>%s</div><div>%s</div></div><div class="btn n">Simpan hasil tinjauan</div>
<div class="note">Hasil tinjauan "Putusan diubah" membuat keputusan baru; keputusan lama tetap tersimpan sebagai riwayat.</div></div>""" % (
    inp('Tanggal keberatan diterima', '21/11/2026', req=True), inp('Diterima melalui', 'Datang ke kantor &#9662;', req=True), inp('Alasan keberatan', 'Penghasilan sudah berkurang sejak Oktober.', ta=True, req=True),
    inp('Peninjau', 'Pihak berwenang Contoh 2 &#9662;', req=True), inp('Hasil tinjauan', 'Putusan dipertahankan &#9662;', req=True)), user='Pengguna Contoh (Pihak berwenang)', h=760), 760)

# --- FR-09 masa berlaku
M['vkpm-09-verifikasi-ulang'] = (page(APP, TABS, 'Verifikasi ulang', """<h1>Masa berlaku dan verifikasi ulang</h1>
<div class="row"><div class="card"><div class="kpi">3</div><div class="kpil">Jatuh tempo 30 hari ke depan</div></div><div class="card"><div class="kpi">1</div><div class="kpil">Sudah lewat masa berlaku</div></div></div>
<div class="card" style="padding:0"><table><tr><th>Penerima</th><th>Layak sejak</th><th>Berlaku sampai</th><th>Status</th><th>Aksi</th></tr>
<tr><td>Keluarga Contoh B</td><td>10/11/2025</td><td>10/11/2026</td><td><span class="pill r">Perlu verifikasi ulang</span></td><td>Tugaskan survei ulang</td></tr>
<tr><td>Keluarga Contoh F</td><td>05/12/2025</td><td>05/12/2026</td><td><span class="pill">Jatuh tempo 17 hari</span></td><td>Tugaskan survei ulang</td></tr>
<tr><td>Keluarga Contoh G</td><td>02/02/2026</td><td>02/02/2027</td><td><span class="pill g">Berlaku</span></td><td>-</td></tr></table></div>
<div class="card"><h3>Pengaturan masa berlaku</h3><div class="row"><div>%s</div><div>%s</div></div><div class="btn">Simpan pengaturan</div></div>""" % (
    inp('Lama masa berlaku (bulan)', '12', req=True), inp('Peringatan sebelum jatuh tempo (hari)', '30', req=True)), user='Pengguna Contoh (Pihak berwenang)', h=660), 660)

# --- FR-10 rekap
M['vkpm-10-rekap'] = (page(APP, TABS, 'Rekap', """<h1>Daftar dan rekap verifikasi</h1>
<div class="row" style="margin-bottom:10px"><div class="in">Cari nama</div><div class="in">Wilayah: semua &#9662;</div><div class="in">Status: semua &#9662;</div><div class="in">Periode: 01/11/2026 - 30/11/2026</div></div>
<div class="row"><div class="card"><h3>Status</h3>Menunggu penugasan: 4<br>Ditugaskan: 7<br>Survei selesai: 5<br>Dinilai: 3<br>Layak: 12 &middot; Tidak layak: 2</div>
<div class="card"><h3>Layak per asnaf</h3>Fakir 3 &middot; Miskin 7<br>Gharimin 1 &middot; Fisabilillah 1<br>Lainnya 0</div></div>
<div class="card" style="padding:0"><table><tr><th>Nama</th><th>Wilayah</th><th>Pendamping</th><th>Status</th></tr>
<tr><td>Keluarga Contoh A</td><td>Desa Contoh 1</td><td>Pendamping Contoh 1</td><td><span class="pill b">Survei selesai</span></td></tr>
<tr><td>Keluarga Contoh B</td><td>Desa Contoh 2</td><td>Pendamping Contoh 2</td><td><span class="pill g">Layak</span></td></tr></table></div>""", h=640), 640)

# --- FR-11 peran
M['vkpm-11-peran'] = (page(APP, TABS, 'Peran dan wilayah', """<h1>Peran dan wilayah</h1>
<div class="card" style="padding:0"><table><tr><th>Akun Google</th><th>Peran</th><th>Wilayah (dari pendataan)</th><th>TOTP</th><th>Status</th></tr>
<tr><td>pendamping.contoh1@contoh.id</td><td>Pendamping</td><td>Kec. Contoh (sampai 31/12/2026)</td><td>Terdaftar</td><td><span class="pill g">Aktif</span></td></tr>
<tr><td>petugas.contoh@contoh.id</td><td>Petugas verifikasi</td><td>Semua wilayah</td><td>Terdaftar</td><td><span class="pill g">Aktif</span></td></tr>
<tr><td>berwenang.contoh@contoh.id</td><td>Pihak berwenang</td><td>Semua wilayah</td><td>Belum</td><td><span class="pill">Menunggu TOTP</span></td></tr></table></div>
<div class="card"><h3>Tambah akun</h3><div class="row"><div>%s</div><div>%s</div></div><div class="btn">Simpan akun</div>
<div class="note">Wilayah pendamping dibaca dari pendataan (Kelompok 9), tidak diisi di sini. Catatan akses tersedia di tab Catatan akses.</div></div>""" % (
    inp('Akun Google', 'nama@contoh.id', req=True), inp('Peran', 'Pendamping &#9662;', req=True)), user='Pengguna Contoh (Admin)', h=620), 620)


def main():
    only = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, (html, h) in M.items():
            if only and name not in only:
                continue
            pg = b.new_page(viewport={'width': 1100, 'height': h}, device_scale_factor=2)
            pg.set_content(html)
            pg.wait_for_timeout(150)
            pg.screenshot(path=os.path.join(OUT, name + '.png'), full_page=True)
            pg.close()
        b.close()

if __name__ == "__main__":
    main()
