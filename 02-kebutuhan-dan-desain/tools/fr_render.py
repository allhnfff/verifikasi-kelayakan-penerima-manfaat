# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fr_data import FITUR, MATRIKS
from fr_extra import EXTRA
from fr_test import T

def tbl(head, rows):
    esc=lambda s: str(s).replace("|","\\|")
    out="| "+" | ".join(head)+" |\n|"+"---|"*len(head)+"\n"
    for r in rows: out+="| "+" | ".join(esc(c) if c!="" else "-" for c in r)+" |\n"
    return out+"\n"
def matriks():
    return tbl(["Tindakan"]+MATRIKS["peran"], [[a]+v for a,v in MATRIKS["baris"]])
bl=lambda L:"".join("- %s\n"%x for x in L)+"\n"

def fr_md(f, H="##", HEAD=lambda f:"", imgpath="../../diagram/img"):
    md=""
    e=EXTRA[f["no"]]
    e=EXTRA[f["no"]]
    md += HEAD(f)
    md += H+" 1. Pendahuluan\n\n"
    md += tbl(["Item","Isi"],[["Kode",f["fr"]],["Prioritas",f["prioritas"]],["Pengguna",f["pengguna"]],["Dasar",f["sumber"]]])
    md += "**Tujuan.** %s\n\n**Kondisi awal.** %s\n\n**Kondisi akhir.** %s\n\n" % (f["tujuan"], f["pre"], f["post"])
    md += H+" 2. Deskripsi Fungsional\n\n**Alur utama**\n\n" + "".join("%d. %s\n" % (i+1,s) for i,s in enumerate(f["alur"])) + "\n"
    md += "**Alur pengecualian**\n\n" + tbl(["Kondisi","Respons aplikasi"], f["alt"])
    md += "**Data**\n\n" + tbl(["Kolom","Jenis","Wajib","Aturan"], f["data"])
    md += H+" 3. User Stories\n\n" + bl(e["stories"])
    UIMAP={1:["03-formulir-pemohon","02-daftar-pemohon"],4:["04-keputusan"],5:["02-daftar-pemohon"],7:["01-login"]}
    md += H+" 4. Tampilan Antarmuka Pengguna (UI)\n\nBerikut elemen yang diusulkan dan wireframe usulan (data fiktif, belum disetujui BMTZ).\n\n" + bl(e["ui"])
    for u in UIMAP.get(f["no"],[]):
        md += "![Wireframe %s](%s/ui/%s.png){ width=100%% }\n\n" % (u, imgpath, u)
    md += H+" 5. Aturan Bisnis / Validasi\n\n"
    for a in f["aturan"]:
        md += ("\n"+matriks()) if a=="MATRIKS" else "- %s\n" % a
    md += "\n**Skenario pengujian**\n\n" + tbl(["ID","Jika","Maka"], [["TC-%02d-%02d"%(f["no"],i+1),j,m] for i,(j,m) in enumerate(f["tests"])])
    md += H+" 6. Persyaratan Non-Fungsional (NFR)\n\n" + bl(e["nfr"])
    md += H+" 7. Ketergantungan\n\n" + bl(e["dep"])
    md += H+" 8. Asumsi\n\n" + bl(e["asm"])
    md += H+" 9. Isu Terbuka\n\n" + bl(f["konfirmasi"])
    md += H+" 10. Pertimbangan Masa Depan\n\n" + bl(e["future"])
    md += H+" 11. Diagram Alur / Flowchart\n\n![Alur Fitur %02d](%s/fr-fitur-%02d.png){ width=100%% }\n\n" % (f["no"], imgpath, f["no"])
    t=T[f["no"]]
    md += H+" 12. Metodologi Testing\n\nPengujian memakai daftar periksa RIGHT-BICEP: hasil benar (Right), kebalikan (Inverse), pemeriksaan silang (Cross-check), nilai batas (Boundary), kondisi kesalahan (Error), dan kinerja (Performance). Ditambah pengujian nilai batas dan pemeriksaan silang. Pengujian dilakukan pada data fiktif dan dijalankan bersama BMTZ sebagai uji penerimaan. Hasil dicatat pada dokumen Test Scenario terpisah.\n\n"
    md += H+" 13. Test Scenario (RIGHT-BICEP)\n\n"
    rows=[["Right","%s" % f["tests"][0][0],f["tests"][0][1]]]
    rows+=[["Inverse",j,m] for j,m in t["inv"]]
    rows+=[["Cross-check","Lihat bagian 15","Lihat bagian 15"],["Boundary","Lihat bagian 14","Lihat bagian 14"]]
    rows+=[["Error",j,m] for j,m in f["tests"][1:]]
    rows+=[["Performance","Respons dan beban normal","Batas waktu menunggu konfirmasi BMTZ"]]
    md += tbl(["Unsur","Jika","Maka"], rows)
    md += H+" 14. Boundary Value Testing\n\n" + tbl(["Kolom","Nilai uji","Hasil yang diharapkan"], t["bv"])
    md += H+" 15. Cross Check Using Other Means\n\n" + tbl(["Cara pemeriksaan","Hasil yang diharapkan"], t["cross"])


    return md
