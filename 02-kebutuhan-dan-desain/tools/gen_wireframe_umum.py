# -*- coding: utf-8 -*-
import base64,os
NAVY="#0A2A6B";DEEP="#012766";GOLD="#F0A81C";BG="#EEF3FB";LINE="#D3DCEE";TXT="#1D2A44";MUT="#5C6B8A";RED="#C0392B";GRN="#1E8449"
LOGO=base64.b64encode(open("logo2.png","rb").read()).decode()
W,H=1280,800
def t(x,y,s,sz=14,c=TXT,w="normal",a="start"): return f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
def r(x,y,w,h,f="#fff",s=LINE,rx=8,sw=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def g(i,inner): return f'<g id="{i}">{inner}</g>'
def logo(x,y,h=44): return f'<image x="{x}" y="{y}" width="{h*260/376:.0f}" height="{h}" href="data:image/png;base64,{LOGO}"/>'
def btn(x,y,w,l,kind="p",h=40):
    if kind=="p": return g("btn-"+l,r(x,y,w,h,NAVY,NAVY)+t(x+w/2,y+h/2+5,l,14,"#fff","bold","middle"))
    if kind=="g": return g("btn-"+l,r(x,y,w,h,GOLD,GOLD)+t(x+w/2,y+h/2+5,l,14,NAVY,"bold","middle"))
    return g("btn-"+l,r(x,y,w,h,"#fff",NAVY)+t(x+w/2,y+h/2+5,l,14,NAVY,"bold","middle"))
def field(x,y,w,l,v="",ph=False,err=None,req=True,kind="text"):
    s=RED if err else "#98A3C0"
    o=t(x,y,l+(" *" if req else ""),12,MUT)+r(x,y+8,w,40,"#fff",s,6,1.5 if err else 1)
    o+=t(x+12,y+33,v if v else "",14,MUT if ph else TXT)
    if kind=="select": o+=t(x+w-24,y+33,"▾",14,MUT)
    if err: o+=t(x,y+66,err,12,RED)
    return g("field-"+l,o)

HB=96
def chrome(items,on,title,crumb,body,user="Admin Contoh",role="Owner"):
    o=f'<rect width="{W}" height="{H}" fill="{BG}"/>'
    o+=g("sidebar",f'<rect x="0" y="0" width="240" height="{H}" fill="{DEEP}"/><rect x="0" y="0" width="240" height="{HB}" fill="#fff"/><line x1="0" y1="{HB}" x2="240" y2="{HB}" stroke="{LINE}"/>'+logo(88,8,80))
    for i,l in enumerate(items):
        y=HB+24+i*48; a=(i==on)
        o+=g("menu-"+l,(r(12,y,216,40,GOLD,GOLD,6) if a else "")+t(30,y+25,l,14,NAVY if a else "#fff","bold" if a else "normal"))
    o+=g("menu-Keluar",t(30,H-34,"⎋  Keluar",14,"#C9D5F0"))
    o+=g("topbar",f'<rect x="240" y="0" width="{W-240}" height="{HB}" fill="#fff"/><line x1="240" y1="{HB}" x2="{W}" y2="{HB}" stroke="{LINE}"/>'+r(268,30,360,36,BG,LINE,18)+t(292,53,"Cari menu atau data…",13,MUT)+f'<circle cx="{W-250}" cy="48" r="18" fill="{NAVY}"/>'+t(W-250,54,user[0],15,"#fff","bold","middle")+t(W-222,45,user,14,TXT,"bold")+t(W-222,63,role,12,MUT))
    o+=f'<g transform="translate(0,{HB-72})">'+t(268,108,crumb,12,MUT)+t(268,140,title,24,NAVY,"bold")+body+'</g>'
    o+=t(268,H-14,"Wireframe usulan. Data fiktif. Belum divalidasi.",11,MUT)
    return o
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'

S={}
OWN=['Beranda', 'Penghimpunan', 'Kanal dan Operasional', 'Keuangan dan Transparansi', 'Penyaluran dan Donatur', 'Pengaturan']; KEU=['Beranda', 'Keuangan dan Transparansi']
def login(err=False):
    o=f'<rect width="{W}" height="{H}" fill="{BG}"/>'
    o+=g("panel-kiri",f'<rect x="0" y="0" width="520" height="{H}" fill="{DEEP}"/><rect x="60" y="300" width="400" height="6" fill="{GOLD}"/>'+t(60,260,"Sistem Pengelolaan Donasi",26,"#fff","bold")+t(60,350,"Transparan, aman, dan mudah digunakan.",15,"#C9D5F0"))
    o+=g("kartu-login",r(640,70,500,660,"#fff",LINE,12)+logo(852,96,110)+t(890,258,"Masuk",26,NAVY,"bold","middle")+t(890,284,"Gunakan akun yang diberikan administrator.",13,MUT,"normal","middle"))
    o+=field(680,320,420,"Nama pengguna","staf.contoh",err="Nama pengguna atau kata sandi salah." if err else None)
    o+=field(680,400+(14 if err else 0),420,"Kata sandi","••••••••")
    y=490+(14 if err else 0)
    o+=btn(680,y,420,"Masuk")+t(890,y+66,"Lupa kata sandi? Hubungi administrator.",13,MUT,"normal","middle")
    o+=t(60,H-14,"Wireframe usulan. Data fiktif. Belum divalidasi.",11,MUT)
    return o
S["01-login"]=svg(login()); S["01b-login-galat"]=svg(login(True))
def welcome(name,sub):
    return g("sambutan",r(268,160,980,90,NAVY,NAVY,10)+t(296,200,"Selamat datang, "+name,22,"#fff","bold")+t(296,228,sub,13,"#C9D5F0")+f'<rect x="268" y="244" width="980" height="6" fill="{GOLD}"/>')
def cards(lst):
    return "".join(g("kartu-"+l,r(268+i*249,272,233,92)+t(286+i*249,302,l,13,MUT)+t(286+i*249,340,v,22,NAVY,"bold")) for i,(l,v) in enumerate(lst))
def chart(title,x=268,w=560):
    bars="".join(r(x+32+i*62,430+(150-h),40,h,NAVY,NAVY,3) for i,h in enumerate([60,80,70,100,120,150]))
    return g("grafik",r(x,384,w,330)+t(x+20,414,title,15,NAVY,"bold")+bars+"".join(t(x+52+i*62,606,m,12,MUT,"normal","middle") for i,m in enumerate(["Jun","Jul","Agu","Sep","Okt","Nov"]))+f'<line x1="{x+20}" y1="580" x2="{x+w-20}" y2="580" stroke="{LINE}"/>')
def acts(lst,title="Aktivitas terbaru"):
    return g("aktivitas",r(848,384,400,330)+t(868,414,title,15,NAVY,"bold")+"".join(f'<circle cx="876" cy="{452+i*62}" r="6" fill="{GOLD}"/>'+t(894,457+i*62,a1,13)+t(894,475+i*62,a2,12,MUT) for i,(a1,a2) in enumerate(lst)))
b=welcome("Admin Contoh","Ringkasan seluruh modul. Anda melihat semua modul sebagai owner.")+cards([("Total Donasi","Rp105.500.000"),("Total Donatur","12.380"),("Penyaluran","Rp95.750.000"),("Penerima Manfaat","2.500")])+chart("Donasi 6 bulan terakhir")+acts([("Donasi baru dari Siti A.","Rp100.000"),("Pendaftaran penerima baru","Menunggu verifikasi"),("Laporan Oktober tersedia","Siap diunduh"),("Penyaluran bantuan dicatat","Rp2.000.000")])
S["02-beranda-owner"]=svg(chrome(OWN,0,"Beranda","Beranda",b))
b=welcome("Staf Keuangan Contoh","Ringkasan khusus modul Keuangan dan Transparansi.")+cards([("Pemasukan","Rp100.000.000"),("Pengeluaran","Rp80.000.000"),("Saldo","Rp20.000.000"),("Menunggu rekonsiliasi","7")])+chart("Arus kas 6 bulan terakhir")+acts([("Rekonsiliasi Oktober selesai","Cocok 100%"),("Dana peruntukan diperbarui","Pendidikan"),("Laporan publik dirilis","Triwulan III")])
S["02b-beranda-keuangan"]=svg(chrome(KEU,0,"Beranda","Beranda",b,"Staf Keuangan Contoh","Keuangan"))
# daftar proyek dalam modul
def pcard(x,y,n,d,akses):
    c=("#D5F5E3",GRN) if akses=="Dapat mengedit" else ("#E3E7F3",MUT)
    return g("proyek-"+n,r(x,y,310,190)+f'<rect x="{x}" y="{y}" width="310" height="8" rx="4" fill="{GOLD}"/>'+t(x+20,y+44,n[:34],15,NAVY,"bold")+(t(x+20,y+66,n[34:],15,NAVY,"bold") if len(n)>34 else "")+t(x+20,y+96,d,12,MUT)+r(x+20,y+122,128,26,c[0],c[0],13)+t(x+84,y+140,akses,12,c[1],"bold","middle")+btn(x+190,y+136,100,"Buka","s",36))
b=t(268,172,"Pilih proyek yang ingin dikelola.",14,MUT)
b+=pcard(268,196,"Pendataan dan Verifikasi Penerima Manfaat","Data pemohon dan keputusan verifikasi.","Dapat mengedit")
b+=pcard(594,196,"Penyaluran Bantuan dan Pemantauan Program","Realisasi bantuan dan progres program.","Hanya melihat")
b+=pcard(920,196,"Hubungan Donatur dan Komunikasi","Data donatur dan pesan.","Hanya melihat")
b+=t(268,430,"Hanya proyek yang diizinkan untuk akun Anda yang tampil di sini.",12,MUT)
S["03-daftar-proyek"]=svg(chrome(OWN,4,"Penyaluran dan Donatur","Beranda  ›  Penyaluran dan Donatur",b))
# tabel
b=g("filter",r(268,160,980,64)+r(284,172,300,40,BG,LINE,6)+t(298,197,"Cari nama atau nomor…",13,MUT)+r(600,172,180,40,"#fff","#98A3C0",6)+t(612,197,"Status: Semua ▾",13,TXT)+r(796,172,180,40,"#fff","#98A3C0",6)+t(808,197,"Periode: Semua ▾",13,TXT))
b+=btn(1088,172,144,"+ Tambah Data","g")
cols=[("Nama",288),("Kategori",520),("Status",720),("Tanggal",880),("Aksi",1090)]
b+=g("tabel",r(268,244,980,430)+f'<rect x="269" y="245" width="978" height="40" fill="#F2F5FB"/>'+"".join(t(x,271,l,12,MUT,"bold") for l,x in cols))
rows=[("Siti Aminah","Kategori A","Menunggu","05/11/2026"),("Budi Santoso","Kategori B","Disetujui","04/11/2026"),("Rina Wulandari","Kategori A","Ditolak","03/11/2026"),("Agus Pratama","Kategori C","Disetujui","02/11/2026"),("Dewi Lestari","Kategori B","Menunggu","01/11/2026"),("Hadi Kurniawan","Kategori A","Disetujui","30/10/2026")]
col={"Menunggu":("#FDEBD0","#9A6200"),"Disetujui":("#D5F5E3",GRN),"Ditolak":("#FADBD8",RED)}
for i,(n,k,s,d) in enumerate(rows):
    y=285+i*55; b+=f'<line x1="269" y1="{y+55}" x2="1247" y2="{y+55}" stroke="{LINE}"/>'+t(288,y+32,n,14)+t(520,y+32,k,14)+r(720,y+16,92,26,col[s][0],col[s][0],13)+t(766,y+34,s,12,col[s][1],"bold","middle")+t(880,y+32,d,14)+t(1090,y+32,"Lihat",14,NAVY,"bold")+t(1140,y+32,"Ubah",14,NAVY,"bold")
b+=t(268,704,"Menampilkan 1–6 dari 48 data",12,MUT)+g("paginasi",r(1068,684,40,30,"#fff",LINE,6)+t(1088,704,"‹",14,MUT,"normal","middle")+r(1114,684,40,30,NAVY,NAVY,6)+t(1134,704,"1",14,"#fff","bold","middle")+r(1160,684,40,30,"#fff",LINE,6)+t(1180,704,"2",14,TXT,"normal","middle")+r(1206,684,40,30,"#fff",LINE,6)+t(1226,704,"›",14,MUT,"normal","middle"))
S["04-tabel"]=svg(chrome(OWN,4,"Daftar Data","Beranda  ›  Modul  ›  Proyek  ›  Daftar Data",b))
# form
b=g("kartu-form",r(268,160,980,500))+t(296,196,"Data Utama",16,NAVY,"bold")
b+=field(296,216,440,"Nama lengkap","Siti Aminah")+field(756,216,470,"Nomor HP","081200000000")
b+=field(296,306,440,"Email","",ph=True,req=False)+field(756,306,470,"Kategori","Kategori A",kind="select")
b+=field(296,396,440,"Tanggal","05/11/2026")+field(756,396,470,"Status","Menunggu",kind="select")
b+=t(296,496,"Keterangan",12,MUT)+r(296,504,930,60,"#fff","#98A3C0",6)+t(308,530,"Catatan tambahan (opsional)",14,MUT)
b+=t(296,590,"Lampiran",12,MUT)+r(296,598,930,44,BG,"#98A3C0",6)+t(310,625,"Pilih berkas… (PDF/JPG/PNG)",14,MUT)
b+=btn(1000,676,110,"Batal","s")+btn(1124,676,124,"Simpan")
S["05-form"]=svg(chrome(OWN,4,"Tambah Data","Beranda  ›  Modul  ›  Proyek  ›  Tambah Data",b))
# pengaturan anggota
b=btn(1068,160,180,"+ Tambah Anggota","g")+t(268,180,"Kelola akun dan peran. Hanya owner yang dapat membuka halaman ini.",13,MUT)
cols=[("Nama",288),("Peran",520),("Modul yang dapat diakses",720),("Status",1000),("Aksi",1130)]
b+=g("tabel-anggota",r(268,208,980,300)+f'<rect x="269" y="209" width="978" height="40" fill="#F2F5FB"/>'+"".join(t(x,235,l,12,MUT,"bold") for l,x in cols))
rows=[("Admin Contoh","Owner","Semua modul","Aktif"),("Staf Keuangan Contoh","Staf Keuangan","Keuangan dan Transparansi","Aktif"),("Staf Penghimpunan Contoh","Staf Penghimpunan","Penghimpunan","Aktif"),("Staf Donasi Contoh","Staf Donasi","Penyaluran dan Donatur","Nonaktif")]
for i,(n,p,m,s) in enumerate(rows):
    y=249+i*55; c=("#D5F5E3",GRN) if s=="Aktif" else ("#E3E7F3",MUT)
    b+=f'<line x1="269" y1="{y+55}" x2="1247" y2="{y+55}" stroke="{LINE}"/>'+t(288,y+32,n,14)+t(520,y+32,p,14)+t(720,y+32,m,14)+r(1000,y+16,80,26,c[0],c[0],13)+t(1040,y+34,s,12,c[1],"bold","middle")+t(1130,y+32,"Atur akses",14,NAVY,"bold")
b+=g("pengaturan-lain",r(268,530,980,130)+t(288,562,"Pengaturan lain",15,NAVY,"bold")+"".join(r(288+i*236,580,220,56,BG,LINE,8)+t(398+i*236,614,l,14,NAVY,"bold","middle") for i,l in enumerate(["Data vendor","Data donatur","Pengaturan sistem","Log aktivitas"])))
S["06-pengaturan-anggota"]=svg(chrome(OWN,5,"Pengaturan","Beranda  ›  Pengaturan",b))
# hak akses
b=t(268,172,"Anggota: Staf Keuangan Contoh  ·  Peran: Staf Keuangan",14,TXT,"bold")
cols=[("Modul / Proyek",288),("Tidak ada",760),("Hanya melihat",880),("Dapat mengedit",1030)]
b+=g("matriks-akses",r(268,196,980,420)+f'<rect x="269" y="197" width="978" height="40" fill="#F2F5FB"/>'+"".join(t(x,223,l,12,MUT,"bold") for l,x in cols))
items=[("Keuangan dan Transparansi",None),("Rekonsiliasi dan Settlement",1),("Pengelolaan Dana per Peruntukan",2),("Pelaporan Publik dan Transparansi Dana",1),("Penghimpunan",0),("Kanal dan Operasional",0),("Penyaluran dan Donatur",0)]
for i,(n,v) in enumerate(items):
    y=237+i*54; head=v is None or v==0 and False
    lvl={"Rekonsiliasi dan Settlement":1,"Pengelolaan Dana per Peruntukan":2,"Pelaporan Publik dan Transparansi Dana":1}
    sub=n in lvl
    sel=lvl.get(n,0 if not sub else 0)
    if not sub: sel={"Keuangan dan Transparansi":1}.get(n,0)
    b+=f'<line x1="269" y1="{y+54}" x2="1247" y2="{y+54}" stroke="{LINE}"/>'+t(308 if sub else 288,y+32,n,14,TXT,"normal" if sub else "bold")
    for j,x in enumerate([770,900,1060]):
        on=(j==sel); b+=f'<circle cx="{x}" cy="{y+27}" r="9" fill="{NAVY if on else "#fff"}" stroke="{NAVY if on else "#98A3C0"}" stroke-width="1.5"/>'+(f'<circle cx="{x}" cy="{y+27}" r="3.5" fill="#fff"/>' if on else "")
b+=btn(1000,636,110,"Batal","s")+btn(1124,636,124,"Simpan")
S["07-atur-hak-akses"]=svg(chrome(OWN,5,"Atur Hak Akses","Beranda  ›  Pengaturan  ›  Atur Hak Akses",b))
# tanpa akses
b=g("kartu-tolak",r(468,210,580,320)+f'<circle cx="758" cy="290" r="38" fill="#FDEBD0"/>'+t(758,305,"!",40,"#9A6200","bold","middle")+t(758,370,"Anda tidak memiliki akses",22,NAVY,"bold","middle")+t(758,400,"Halaman ini bukan bagian dari peran akun Anda.",14,MUT,"normal","middle")+t(758,422,"Hubungi owner jika Anda memerlukan akses.",14,MUT,"normal","middle"))+btn(668,456,180,"Kembali ke Beranda")
S["08-tanpa-akses"]=svg(chrome(KEU,0,"Akses Ditolak","Beranda",b,"Staf Keuangan Contoh","Keuangan"))
import os
os.makedirs("svg",exist_ok=True); os.makedirs("png",exist_ok=True)
for k,v in S.items(): open(f"svg/{k}.svg","w").write(v)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch()
    for k in S:
        pg=br.new_page(viewport={"width":W,"height":H},device_scale_factor=1)
        pg.goto("file://"+os.path.abspath(f"svg/{k}.svg")); pg.screenshot(path=f"png/{k}.png"); pg.close()
    br.close()
print(list(S))
