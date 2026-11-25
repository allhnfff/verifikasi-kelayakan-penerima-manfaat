import os
from playwright.sync_api import sync_playwright
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
NAVY='#0A2A6B'
def esc(s): return s.replace('&','&amp;')
def text(x,y,lines,size=13,anchor='middle',weight='normal'):
    if isinstance(lines,str): lines=[lines]
    out=''
    y0=y-(len(lines)-1)*size*0.6
    for i,l in enumerate(lines):
        out+='<text x="%s" y="%s" font-size="%s" text-anchor="%s" font-weight="%s" fill="#1c2433">%s</text>'%(x,y0+i*size*1.2+size*0.35,size,anchor,weight,esc(l))
    return out
def task(cx,cy,lines,w=142,h=78,dash=False):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="10" fill="#fff" stroke="%s" stroke-width="2"%s/>'%(cx-w/2,cy-h/2,w,h,NAVY,' stroke-dasharray="5 4"' if dash else '')+text(cx,cy,lines,12.5)
def ev(cx,cy,label,kind='start',above=False):
    sw={'start':2,'end':4,'msg':2}[kind]
    s='<circle cx="%s" cy="%s" r="17" fill="#fff" stroke="%s" stroke-width="%s"/>'%(cx,cy,NAVY,sw)
    if kind=='msg': s+='<rect x="%s" y="%s" width="16" height="11" fill="none" stroke="%s" stroke-width="1.5"/><path d="M%s %s l8 6 l8 -6" fill="none" stroke="%s" stroke-width="1.5"/>'%(cx-8,cy-5.5,NAVY,cx-8,cy-5.5,NAVY)
    return s+text(cx,cy-(34 if not above else 34)-(0 if not above else 8) if above else cy+34,label,11.5)
def gw(cx,cy,label,above=True):
    s='<path d="M%s %s l22 22 l-22 22 l-22 -22z" fill="#fff" stroke="%s" stroke-width="2"/><path d="M%s %s l14 14 m0 -14 l-14 14" stroke="%s" stroke-width="2.5"/>'%(cx,cy-22,NAVY,cx-7,cy-7,NAVY)
    return s+text(cx,cy-34 if above else cy+38,label,11.5)
def arrow(pts,label=None,dashed=False,lx=0,ly=0):
    d='M'+' L'.join('%s %s'%p for p in pts)
    s='<path d="%s" fill="none" stroke="%s" stroke-width="1.8"%s marker-end="url(#a)"/>'%(d,NAVY,' stroke-dasharray="6 5"' if dashed else '')
    if label: s+=text(lx,ly,[label],11.5)
    return s
def svgwrap(w,h,body):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Liberation Sans, Arial"><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="%s"/></marker></defs><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>'%(w,h,w,h,NAVY,body)

# ---------- BPMN as-is
b=''
def lane(x,y,w,h,label):
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="1.5"/><rect x="%s" y="%s" width="30" height="%s" fill="#eaf0fb" stroke="%s" stroke-width="1.5"/><text transform="translate(%s %s) rotate(-90)" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#1c2433">%s</text>'%(x,y,w,h,NAVY,x,y,h,NAVY,x+19,y+h/2,esc(label))
X0,W=20,1540
b+=lane(X0,30,W,120,'Pemohon')
b+=lane(X0,180,W,130,'Petugas verifikasi')
b+=lane(X0,310,W,130,'Pendamping')
b+=lane(X0,440,W,130,'Pihak berwenang')
b+='<rect x="%s" y="180" width="30" height="390" fill="none" stroke="%s" stroke-width="1.5"/>'%(X0-30,NAVY)
b+='<text transform="translate(%s 375) rotate(-90)" font-size="13" text-anchor="middle" font-weight="bold" fill="#1c2433">Baitulmal Tazkia</text>'%(X0-10)
yP,yT,yD,yB=90,245,375,505
b+=ev(110,yT,['Pemohon terdata','diterima'],'msg')
b+=task(240,yT,['T-01 Menugaskan','survei ke pendamping'])
b+=task(400,yD,['T-02 Mengunjungi dan','mencatat hasil survei','di kertas'])
b+=task(560,yT,['T-03 Memeriksa','kelengkapan hasil','survei'])
b+=gw(690,yT,'Lengkap?')
b+=task(840,yT,['T-04 Menilai kelayakan','menurut kriteria','tertulis'])
b+=task(990,yB,['T-05 Memutuskan','kelayakan dan asnaf'])
b+=task(1140,yT,['T-06 Menyampaikan','keputusan ke pemohon'])
b+=ev(1140,yP,['Pemohon menerima','keputusan'],'msg',True)
b+=gw(1290,yT,'Keberatan?')
b+=task(1290,yB,['T-07 Meninjau','keberatan'])
b+=task(1430,yT,['T-08 Menetapkan masa','berlaku dan jadwal','verifikasi ulang'],w=152)
b+=ev(1530-20,yD-20,['Selesai'],'end')
b+=arrow([(127,yT),(175,yT)])
b+=arrow([(240,yT+39),(240,yD),(335,yD)])
b+=arrow([(400,yD-39),(400,yT+60),(495,yT+60),(495,yT)] [0:0] or [(465,yD-20),(520,yD-20),(520,yT+39)]) if False else ''
b+=arrow([(465,yD),(500,yD),(500,yT+20),(495,yT+20)]) if False else ''
b+=arrow([(465,yD),(560,yD),(560,yT+39)])
b+=arrow([(625,yT),(668,yT)])
b+=arrow([(690,yT+22),(690,yD),(470,yD)],'Tidak',False,716,yD-8) if False else ''
b+=arrow([(712,yT),(775,yT)],'Ya',False,743,yT-8)
b+=arrow([(690,yT+22),(690,yD+60),(400,yD+60),(400,yD+39)],'Tidak',False,640,yD+52)
b+=arrow([(905,yT),(950,yT),(950,yB-20),(925,yB-20)] if False else [(840,yT+39),(840,yB),(925,yB)])
b+=arrow([(1055,yB),(1090,yB),(1090,yT+20),(1075,yT+20)] if False else [(1055,yB),(1075,yB),(1075,yT+40),(1100,yT+40)] if False else [(1055,yB),(1140,yB),(1140,yT+39)])
b+=arrow([(1140,yT-39),(1140,yP+17)],None,True)
b+=arrow([(1205,yT),(1268,yT)])
b+=arrow([(1290,yT+22),(1290,yB-39)],'Ya',False,1308,yT+60)
b+=arrow([(1312,yT),(1365,yT)],'Tidak',False,1338,yT-8)
b+=arrow([(1290,yB-39) if False else (1355,yB),(1430,yB),(1430,yT+39)])
b+=arrow([(1495,yT),(1510,yT),(1510,yD-20),(1513,yD-20)] if False else [(1495,yT),(1530,yT),(1530,yD-37)])
open('bpmn.svg','w').write(svgwrap(1580,600,b))

# ---------- Use case
u=''
UCS=[('UC-02 Mencatat hasil survei'),('UC-03 Mengirim hasil survei luring'),('UC-01 Menugaskan survei'),('UC-05 Menilai kelayakan'),('UC-06 Menggolongkan asnaf'),('UC-10 Mencari dan merekap'),('UC-08 Mencatat dan meninjau keberatan'),('UC-04 Mengelola kriteria'),('UC-07 Memutuskan kelayakan'),('UC-09 Mengelola masa berlaku dan verifikasi ulang'),('UC-12 Mengelola akun dan peran'),('UC-13 Melihat catatan akses'),('UC-11 Login'),('UC-14 Menyerahkan status dan rekap')]
x0,x1=330,830;sp=46;top=70
pos={}
u+='<rect x="%s" y="30" width="%s" height="%s" fill="#f7f9fd" stroke="%s" stroke-width="1.5" rx="8"/>'%(x0-20,x1-x0+40+0,len(UCS)*sp+50,NAVY)
u+=text((x0+x1)/2+0,48,['Verifikasi Kelayakan Penerima Manfaat'],14,weight='bold')
cx=(x0+x1)/2
for i,n in enumerate(UCS):
    cy=top+i*sp+sp/2
    pos[n[:5]]=cy
    u+='<ellipse cx="%s" cy="%s" rx="195" ry="19" fill="#eaf0fb" stroke="%s" stroke-width="1.6"/>'%(cx,cy,NAVY)+text(cx,cy,[n],12.5)
def actor(x,y,label):
    return '<g stroke="%s" stroke-width="2" fill="none"><circle cx="%s" cy="%s" r="9"/><path d="M%s %s v26 M%s %s h24 M%s %s l-12 22 M%s %s l12 22"/></g>'%(NAVY,x,y-22,x,y-13,x-12,y-5,x,y+13,x,y+13)+text(x,y+46,label,12,weight='bold')
def links(ax,ay,ids,side='l'):
    s=''
    for i in ids:
        ex=cx-195 if side=='l' else cx+195
        s+='<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.4"/>'%(ax+(14 if side=='l' else -14),ay,ex,pos[i],NAVY)
    return s
acts=[('Pendamping',['UC-02','UC-03'],'l'),('Petugas verifikasi',['UC-01','UC-05','UC-06','UC-10','UC-08'],'l'),('Pihak berwenang',['UC-08','UC-04','UC-07','UC-09','UC-10'],'l'),('Admin',['UC-12','UC-13'],'l'),('Semua staf (login)',['UC-11'],'l')]
ax=110
ys={'Pendamping':pos['UC-02']+22,'Petugas verifikasi':pos['UC-05']-10,'Pihak berwenang':pos['UC-07']-20,'Admin':(pos['UC-12']+pos['UC-13'])/2,'Semua staf (login)':pos['UC-11']}
for n,ids,s in acts:
    u+=links(ax,ys[n],ids)+actor(ax,ys[n],n)
for n,ay in (('Sistem Kelompok 9',pos['UC-14']-14),('Sistem Kelompok 12',pos['UC-14']+30)):
    u+=links(1050,ay,['UC-14'],'r')+actor(1050,ay,n)
open('uc.svg','w').write(svgwrap(1160,len(UCS)*sp+120,u))

with sync_playwright() as p:
    br=p.chromium.launch()
    for name,w,h in (('bpmn',1580,600),('uc',1160,len(UCS)*sp+120)):
        pg=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
        pg.goto('file://'+os.path.abspath(name+'.svg'));pg.screenshot(path=os.path.join(OUT,name+'.png'));pg.close()
    br.close()

# ---------- flowchart usulan (horizontal, dua baris)
f=''
def box(cx,cy,lines,w=170,h=70,dash=False): return task(cx,cy,lines,w,h,dash)
xs=[110,330,550,770,990]
y1,y2,y3=90,260,420
f+=ev(xs[0],y1,['Pemohon terdata','dari Kelompok 9'],'start')
f+=box(xs[1],y1,['T-01 Menugaskan survei','ke pendamping menurut','wilayah'])
f+=box(xs[2],y1,['T-02 Pendamping mencatat','hasil survei; foto bila','diizinkan; boleh luring'])
f+=gw(xs[3],y1,'T-03 Lengkap?')
f+=box(xs[4],y1,['T-04 Menilai menurut','kriteria tertulis;','asnaf bila zakat'])
f+=gw(xs[4],y2,'T-05 Layak?',False)
f+=box(xs[3],y2,['T-06 Keputusan','disampaikan ke pemohon','(tetap manual)'])
f+=gw(xs[2],y2,'Keberatan?')
f+=box(xs[2],y3,['T-07 Pihak berwenang','meninjau keberatan'],dash=True)
f+=box(xs[1],y2,['T-08 Menetapkan masa','berlaku dan jadwal','verifikasi ulang'],dash=True)
f+=box(xs[0]+20,y2,['T-09 Status ke Kelompok 9;','rekap tanpa identitas','ke Kelompok 12'],w=190)
f+=ev(xs[0]+20,y3,['Selesai'],'end')
A=lambda *a,**k: arrow(*a,**k)
f+=A([(xs[0]+17,y1),(xs[1]-85,y1)])
f+=A([(xs[1]+85,y1),(xs[2]-85,y1)])
f+=A([(xs[2]+85,y1),(xs[3]-22,y1)])
f+=A([(xs[3]+22,y1),(xs[4]-85,y1)],'Ya',False,xs[3]+60,y1-8)
f+=A([(xs[3],y1+22),(xs[3],y1+80),(xs[2],y1+80),(xs[2],y1+35)],'Tidak',False,xs[3]-40,y1+72)
f+=A([(xs[4],y1+35),(xs[4],y2-22)])
f+=A([(xs[4]-22,y2),(xs[3]+85,y2)],'Putusan',False,xs[4]-62,y2-10)
f+=A([(xs[3]-85,y2),(xs[2]+22,y2)])
f+=A([(xs[2],y2+22),(xs[2],y3-35)],'Ya',False,xs[2]+16,y2+40)
f+=A([(xs[2]+85,y3),(xs[3]-30,y3),(xs[3]-30,y2+35)])
f+=A([(xs[2]-22,y2),(xs[1]+85,y2)],'Tidak',False,xs[2]-48,y2-10)
f+=A([(xs[1]-85,y2),(xs[0]+20+95,y2)])
f+=A([(xs[0]+20,y2+35),(xs[0]+20,y3-17)])
open('flow.svg','w').write(svgwrap(1100,480,f))

# ---------- peta modul
g=''
def mb(cx,cy,t1,t2,w=200,h=80,fill='#fff'): 
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="10" fill="%s" stroke="%s" stroke-width="2"/>'%(cx-w/2,cy-h/2,w,h,fill,NAVY)+text(cx,cy-12,[t1],13,weight='bold')+text(cx,cy+12,t2,11.5)
cx=[130,370,610,850]; ry=[70,200,330]
g+=mb(cx[0],ry[0],'Hulu','Kelompok 9 Pendataan',fill='#fdeccc')
g+=mb(cx[1],ry[0],'M1','Penugasan survei')
g+=mb(cx[2],ry[0],'M2','Hasil survei dan luring')
g+=mb(cx[3],ry[0],'M3','Kriteria dan penilaian')
g+=mb(cx[3],ry[1],'M4','Keputusan dan keberatan')
g+=mb(cx[2],ry[1],'M5','Masa berlaku dan rekap')
g+=mb(cx[1],ry[1],'M7','Layanan data ke 9 dan 12')
g+=mb(cx[0],ry[1],'Hilir','Kelompok 9 dan 12',fill='#fdeccc')
g+=mb(cx[1]+120,ry[2],'M6','Peran, wilayah, dan catatan akses',w=420)
for a,b in ((0,1),(1,2),(2,3)): g+=arrow([(cx[a]+100,ry[0]),(cx[b]-100,ry[0])])
g+=arrow([(cx[3],ry[0]+40),(cx[3],ry[1]-40)])
g+=arrow([(cx[3]-100,ry[1]),(cx[2]+100,ry[1])])
g+=arrow([(cx[2]-100,ry[1]),(cx[1]+100,ry[1])])
g+=arrow([(cx[1]-100,ry[1]),(cx[0]+100,ry[1])])
g+=arrow([(cx[2],ry[1]-40),(cx[1]+30,ry[0]+40)],None,True)
g+=text(cx[2]+110,ry[2]+4,['M6 dipakai semua modul'],11.5,'start')
open('mods.svg','w').write(svgwrap(980,390,g))
with sync_playwright() as p:
    br=p.chromium.launch()
    for name,w,h in (('flow',1100,480),('mods',980,390)):
        pg=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
        pg.goto('file://'+os.path.abspath(name+'.svg'));pg.screenshot(path=os.path.join(OUT,name+'.png'));pg.close()
    br.close()
