# -*- coding: utf-8 -*-
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fr_render import tbl
from uc_data import UC
PB='\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'
os.makedirs("diagram/uc",exist_ok=True)
def q(s): return s.replace('"',"'")
def flow(u):
    L=["flowchart TD","  classDef alt fill:#fdebd0,stroke:#d68910","  classDef gag fill:#fadbd8,stroke:#c0392b","  S([Mulai])"]
    n=len(u["utama"])
    for i,(j,_,_) in enumerate(u["utama"],1): L.append('  U%d["%d. %s"]'%(i,i,q(j)))
    L.append("  E([Selesai])"); L.append("  S --> U1")
    for i in range(1,n): L.append("  U%d --> U%d"%(i,i+1))
    L.append("  U%d --> E"%n)
    for grp,cls in (("alt","alt"),("gagal","gag")):
        for (k,cond,dari,steps,hasil,kembali) in u[grp]:
            L.append('  %s["%s %s"]:::%s'%(k,k,q(cond),cls)); L.append('  U%d -. "jika" .-> %s'%(dari,k))
            prev=k
            for si,(sj,_,_) in enumerate(steps):
                nid="%s_%d"%(k,si); L.append('  %s["%s"]:::%s'%(nid,q(sj),cls)); L.append("  %s --> %s"%(prev,nid)); prev=nid
            if kembali: L.append("  %s --> U%d"%(prev,kembali))
            else:
                L.append('  %s_x(["%s"]):::%s'%(k,q(hasil),cls)); L.append("  %s --> %s_x"%(prev,k))
    return "\n".join(L)
md='''---
title: "Use Case Lengkap dengan Mockup UI dan Diagram Alur"
subtitle: "Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"
---

| Item | Isi |
|---|---|
| Versi | 0.1 (usulan untuk dikonfirmasi) |
| Tanggal | 6 November 2026 |
| Disusun oleh | Tim pengembang aplikasi BMTZ |
| Status | Usulan. Data pada gambar fiktif. Belum disetujui BMTZ |

# Pengantar

Dokumen ini menguraikan 13 use case aplikasi. Setiap use case memuat aktor, kebutuhan yang dilayani, pra-kondisi, alur utama, alur alternatif, alur kegagalan, dan pasca-kondisi. Alur digambar sebagai diagram alur, dan tiap langkah yang memiliki layar dilengkapi mockup beserta keterangannya.

**Cara membaca diagram alur.** Kotak putih adalah alur utama. Kotak kuning adalah alur alternatif (keadaan lain yang tetap berhasil). Kotak merah adalah alur kegagalan (keadaan yang ditolak aplikasi). Garis putus-putus berarti "jika".

## Daftar use case

'''+tbl(["Kode","Use case","Aktor","Kebutuhan"],[[u["id"],u["nama"],u["aktor"],u["fr"]] for u in UC])+'''
UC-12 dan UC-13 tidak punya layar karena berupa pertukaran data antarbagian aplikasi; sebagai gantinya diberikan contoh keluaran. UC-05 adalah usulan tim yang berlaku bila BMTZ menyetujui.
'''
for u in UC:
    open("diagram/uc/%s.mmd"%u["id"].lower(),"w").write(flow(u))
    md+=PB+"# %s. %s\n\n"%(u["id"],u["nama"])
    md+=tbl(["Item","Isi"],[["Aktor",u["aktor"]],["Kebutuhan",u["fr"]],["Pra-kondisi",u["pra"]],["Pasca-kondisi",u["pasca"]]])
    md+="## Diagram alur\n\n![Alur %s](../../diagram/img/uc/%s.png){ width=80%% }\n\n"%(u["id"],u["id"].lower())
    def steps(lst,pref=""):
        o=""
        for i,(j,k,img) in enumerate(lst,1):
            o+="**%sLangkah %d. %s.** %s\n\n"%(pref,i,j,k)
            if img: o+="![%s](../../diagram/img/ui/%s.png){ width=80%% }\n\n"%(j,img)
        return o
    md+="## Alur utama\n\n"+steps(u["utama"])
    md+="## Alur alternatif\n\n"
    for (k,cond,dari,st,hasil,kem) in u["alt"]:
        md+="### %s. %s\n\nBerawal dari langkah %d alur utama.\n\n"%(k,cond,dari)+steps(st,k+" ")+"Hasil: %s%s.\n\n"%(hasil,"; kembali ke langkah %d alur utama"%kem if kem else "")
    md+="## Alur kegagalan\n\n"
    for (k,cond,dari,st,hasil,kem) in u["gagal"]:
        md+="### %s. %s\n\nBerawal dari langkah %d alur utama.\n\n"%(k,cond,dari)+steps(st,k+" ")+"Hasil: %s%s.\n\n"%(hasil,"; kembali ke langkah %d alur utama"%kem if kem else "")
    if "contoh" in u:
        t,h,r=u["contoh"]; md+="## %s\n\n"%t+tbl(h,r)
md+=PB+"# Hal yang Perlu Dikonfirmasi\n\n- Kesesuaian alur dengan cara kerja petugas dan pihak berwenang BMTZ.\n- Apakah pemeriksaan penerimaan ganda (UC-05) diperlukan.\n- Penanganan bantuan bertahap dan koreksi (UC-06).\n- Batas ukuran dan jenis berkas (UC-02, UC-07).\n- Penguncian akun setelah percobaan masuk berulang (UC-09).\n- Siapa yang boleh membuka catatan akses (UC-11).\n"
open("docs/klien/uc-lengkap.md","w").write(md)
