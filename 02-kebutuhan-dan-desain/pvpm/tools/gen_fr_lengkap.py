# -*- coding: utf-8 -*-
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from fr_data import FITUR, MATRIKS
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PB = '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'
os.makedirs("diagram", exist_ok=True)

alur_umum = '''flowchart LR
  A["1 Pendataan pemohon"] --> B["2 Unggah dokumen"]
  B --> C["3 Hasil asesmen"]
  C --> D["4 Penetapan kelayakan"]
  D --> E["5 Catat bantuan"]
  E --> F["6 Dokumentasi kuitansi"]
  F --> G["7 Rekap dan laporan"]'''
open("diagram/fr-alur-umum.mmd","w").write(alur_umum)
for f in FITUR:
    open("diagram/fr-fitur-%02d.mmd" % f["no"],"w").write(f["diagram"])

def tbl(head, rows):
    esc=lambda s: str(s).replace("|","\\|")
    out="| "+" | ".join(head)+" |\n|"+"---|"*len(head)+"\n"
    for r in rows: out+="| "+" | ".join(esc(c) if c!="" else "-" for c in r)+" |\n"
    return out+"\n"

def matriks():
    return tbl(["Tindakan"]+MATRIKS["peran"], [[a]+v for a,v in MATRIKS["baris"]])

md = '''---
title: "Kebutuhan Fungsional Lengkap"
subtitle: "Pendataan dan Verifikasi Penerima Manfaat · Baitulmal Tazkia"
---

| Item | Isi |
|---|---|
| Versi | 0.1 (usulan untuk dikonfirmasi) |
| Tanggal | 3 November 2026 |
| Disusun oleh | Tim pengembang aplikasi BMTZ |

''' + PB + '''# Pengantar

## Tujuan dokumen

Dokumen ini merinci seluruh fitur aplikasi pendataan dan verifikasi penerima manfaat Baitulmal Tazkia (BMTZ). Setiap fitur dibahas dalam 15 bagian: pendahuluan, deskripsi fungsional, user stories, tampilan antarmuka, aturan bisnis dan validasi, persyaratan non-fungsional, ketergantungan, asumsi, isu terbuka, pertimbangan masa depan, diagram alur, metodologi testing, skenario RIGHT-BICEP, pengujian nilai batas, dan pemeriksaan silang.

## Cara membaca

- Satu fitur menempati sekitar satu sampai dua halaman.
- Seluruh butir berstatus **usulan** sampai dikonfirmasi BMTZ.
- Semua nama dan data pada skenario pengujian adalah **data fiktif**.
- Keputusan layak atau tidak layak sepenuhnya kewenangan BMTZ; aplikasi hanya mencatat.
- Bentuk "Jika ... maka ..." pada skenario pengujian adalah bahan uji penerimaan bersama BMTZ.

## Peran pengguna

| Peran | Tugas dalam aplikasi |
|---|---|
| Petugas pendataan | Mencatat pemohon, dokumen, hasil asesmen, bantuan, dan kuitansi |
| Pihak berwenang BMTZ | Menetapkan kelayakan dan kategori; melihat rekap |
| Admin | Mengelola akun dan peran; melihat catatan akses |

## Ringkasan fitur

''' + tbl(["No","Kode","Fitur","Prioritas","Pengguna"], [[f["no"],f["fr"],f["nama"],f["prioritas"],f["pengguna"]] for f in FITUR]) + '''
## Alur umum

![Alur umum pendataan sampai rekap](../../diagram/img/fr-alur-umum.png){ width=100% }

## Status pemohon

![Status pemohon](../../diagram/img/status-penerima.png){ width=70% }

## Di luar cakupan

- Kalkulator zakat dan kuitansi donatur.
- Penyerahan dana dan pembayaran.
- Layanan komunikasi pihak ketiga.
- Penilaian kelayakan otomatis; kelayakan selalu diputuskan manusia.

'''

from fr_render import fr_md
for f in FITUR:
    md += PB + fr_md(f, "##", lambda f: "# Fitur %02d - %s\n\n" % (f["no"], f["nama"]))

md += PB + "# Daftar Hal yang Perlu Dikonfirmasi\n\n"
for f in FITUR:
    md += "**Fitur %02d - %s**\n\n" % (f["no"], f["nama"]) + "".join("- %s\n" % k for k in f["konfirmasi"]) + "\n"
open("docs/klien/fr-lengkap.md","w").write(md)
