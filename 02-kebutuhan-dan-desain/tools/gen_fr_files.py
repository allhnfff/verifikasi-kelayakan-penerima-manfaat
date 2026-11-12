# -*- coding: utf-8 -*-
"""Satu docx per FR (folder FR/) dan satu docx Test Scenario per FR (FR/Test-Scenario/)."""
import sys, os, re, subprocess, zipfile, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fr_render import *
PREFIX = "PVPM"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
os.makedirs("FR/Test-Scenario", exist_ok=True); os.makedirs("/tmp/frmd", exist_ok=True)
IMG = os.path.join(ROOT, "diagram/img")
META = lambda rows: tbl(["Item","Isi"], rows)

def kode(f): return "%s-%02d" % (PREFIX, int(f["fr"].split("-")[-1]))
def fname(f, pre): return "%s-%s - %s" % (pre, kode(f), re.sub(r"[()/:]", "", f["nama"]).strip())

def ts_md(f):
    t = T[f["no"]]; k = kode(f)
    cases = [("Right", j, m) for j, m in f["tests"][:1]] + [("Inverse", j, m) for j, m in t["inv"]] \
          + [("Error", j, m) for j, m in f["tests"][1:]] \
          + [("Boundary", "%s: %s" % (c, v), h) for c, v, h in t["bv"]] \
          + [("Cross-check", c, h) for c, h in t["cross"]]
    rows = [["TC-%02d-%02d" % (f["no"], i+1), u, j, m, "-", "Belum diuji"] for i, (u, j, m) in enumerate(cases)]
    md = '---\ntitle: "Test Scenario FR-%s - %s"\nsubtitle: "Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"\n---\n\n' % (k, f["nama"])
    md += "# 1. Metadata\n\n" + META([["ID Test Scenario","TS-%s" % k],["Fitur",f["nama"]],["Versi","0.1 (draf)"],["Tanggal","4 November 2026"],["Penyusun","Ahmad Faiz Zakaria (Business Analyst)"],["Status","Draf; belum dijalankan"]])
    md += "# 2. Referensi Functional Requirement (FR)\n\n" + META([["Kode FR",f["fr"]],["Dokumen FR","FR-%s - %s.docx" % (k, re.sub(r"[()/:]", "", f["nama"]).strip())],["Prioritas",f["prioritas"]],["Dasar",f["sumber"]]])
    md += "# 3. Lingkungan Pengujian (Test Environment)\n\n" + META([["Lingkungan","Lingkungan uji terpisah dari produksi"],["Data","Data fiktif; tidak memakai data penerima yang sebenarnya"],["Perangkat dan peramban","Menunggu keputusan tim pengembang dan BMTZ"],["Akun uji","Satu akun per peran: Petugas pendataan, Pihak berwenang, Admin"]])
    md += "# 4. Pra-kondisi Pengujian (Pre-conditions)\n\n- %s\n- Lingkungan uji dan akun uji siap.\n- Data fiktif sudah dimuat.\n\n" % f["pre"]
    md += "# 5. Skenario Pengujian (Test Cases)\n\n" + tbl(["ID","Teknik","Jika","Maka (diharapkan)","Hasil aktual","Status"], rows)
    md += "# 6. Pasca-kondisi (Post-conditions)\n\n- %s\n- Data uji dapat dihapus atau dikembalikan ke keadaan awal.\n\n" % f["post"]
    md += "# 7. Hasil Ringkasan Pengujian\n\n" + tbl(["Total kasus","Lulus","Gagal","Belum diuji"], [[len(rows), "-", "-", len(rows)]])
    md += "# Kesimpulan Umum\n\nPengujian belum dijalankan. Bagian ini diisi setelah uji penerimaan bersama BMTZ.\n"
    return md

def build(md, out, toc=False):
    p = "/tmp/frmd/x.md"; open(p, "w").write(md)
    subprocess.run(["pandoc", p, "-o", out, "--from", "markdown", "--resource-path", ROOT,
                    "--reference-doc", "template/reference.docx"], check=True)

for f in sorted(FITUR, key=lambda f: int(f["fr"].split("-")[-1])):
    k = kode(f)
    head = '---\ntitle: "FR-%s - %s"\nsubtitle: "Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"\n---\n\n' % (k, f["nama"])
    head += tbl(["Item","Isi"], [["Versi","0.1 (usulan untuk dikonfirmasi)"],["Tanggal","4 November 2026"],["Disusun oleh","Tim pengembang aplikasi BMTZ"],["Rujukan fitur","Fitur %02d pada Daftar Fitur dan FR Lengkap" % f["no"]],["Test Scenario","TS-%s" % k]])
    body = fr_md(f, "#", lambda f: "", imgpath=IMG)
    build(head + body, "FR/%s.docx" % fname(f, "FR"))
    build(ts_md(f), "FR/Test-Scenario/%s.docx" % fname(f, "TS"))
print(sorted(os.listdir("FR")))
