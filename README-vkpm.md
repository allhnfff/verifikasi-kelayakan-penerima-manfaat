# Kelompok 10: Verifikasi Kelayakan Penerima Manfaat (modul K8) v2.0 draf

Baitulmal Tazkia. Penulis dokumen analisis: Ahmad Faiz Zakaria (Business Analyst). Kode FR: `FR-VKPM-01` sampai `FR-VKPM-12` (singkatan menunggu konfirmasi PM). Semua data pada contoh dan mockup adalah data sintetis.

Folder ini **ditambahkan** ke repo (gabung folder, jangan ganti). Semua berada di subfolder `vkpm/` atau berkode VKPM, jadi tidak menimpa dokumen Proyek 8 (PVPM) yang lama.

```
01-inisiasi-dan-perencanaan/vkpm/
  sumber/   brs-vkpm.md, catatan-wawancara-vkpm.md, pertanyaan-lanjutan-pic-vkpm.md
  output/   DOCX dan PDF dari ketiganya
02-kebutuhan-dan-desain/
  vkpm/
    sumber/srs-vkpm.md                      SRS v2.0
    sumber/docs/klien/                      daftar-fitur, fr-lengkap, fr-rinci-fitur, uc-lengkap, ui-mockup
    sumber/docs/internal/kesulitan-fitur.md (internal tim, bukan untuk klien)
    sumber/docs/penelusuran-fr.md           RTM
    output/                                 seluruh dokumen dalam DOCX dan PDF
    diagram/                                *.mmd (sumber) dan img/*.png (hasil render), proses-as-is-bpmn (PNG, SVG)
    Wireframe/                              html/, png/, svg/ (15 layar)
    img/                                    gambar yang dipakai dokumen
    template/reference.docx                 template Word
    tools/                                  generator mockup dan diagram, build.sh
  FR/         FR-VKPM-01 ... 12 (MD, DOCX, PDF per fitur)
04-pengujian-dan-penerimaan/
  Test-Scenario/   TS-VKPM-01 ... 12 (MD, DOCX, PDF per fitur; hasil aktual masih kosong)
```

Belum ada: catatan wawancara terisi dan notulen Kelompok 10 (belum ada pertemuan khusus subsistem ini). `catatan-wawancara-vkpm` berisi rencana dan tabel dugaan. Notulen yang sudah ada tetap di `03-pelaksanaan-dan-monitoring/notulen`.

## Konvensi penanda
- **[DUGAAN]** belum dikonfirmasi klien. **[DRAF]** bersumber dari dokumen konfirmasi atau lembar pendaftaran, belum final. **[USULAN]** usulan tim. **MENUNGGU DATA** butuh angka dari klien. `(isi)` placeholder.

## Build ulang
Persiapan seperti README repo (Git, Node, Pandoc, `npm i -g @mermaid-js/mermaid-cli`). Dari `02-kebutuhan-dan-desain/vkpm`: `bash tools/build.sh`. Mockup SVG, PNG, dan HTML dibuat `python3 tools/export_mockup.py` (butuh Python, Playwright, `pdftocairo`).

## Git
```
git checkout -b docs/kelompok10-vkpm
git add 01-inisiasi-dan-perencanaan 02-kebutuhan-dan-desain 04-pengujian-dan-penerimaan README-vkpm.md
git commit -m "docs: SRS, BRS, diagram, mockup, FR, dan TS Kelompok 10 (verifikasi kelayakan)"
git push -u origin docs/kelompok10-vkpm
```
Cek `git config user.name` dan `user.email` sebelum commit. Jangan commit data penerima asli.
