# Kelompok 10: Verifikasi Kelayakan Penerima Manfaat (modul K8) v2.0 draf

Baitulmal Tazkia. Penulis dokumen analisis: Ahmad Faiz Zakaria (Business Analyst). Kode FR: `FR-VKPM-01` sampai `FR-VKPM-12` (singkatan menunggu konfirmasi PM). Semua data pada contoh dan mockup adalah data sintetis.

Berkas ini berada di `04-dokumen-proyek/`. Semua jalur di bawah relatif terhadap folder ini. Format FR yang baru (satu folder per FR, kode `FR-K8-010` sampai `FR-K8-021`) ada di `01-requirements/` dan `02-testing/` pada akar repositori; padanan nomornya ada di `README.md` akar.

Semua dokumen Kelompok 10 berada di subfolder `vkpm/` atau berkode `VKPM`. Dokumen Proyek 8 (PVPM) yang lama sudah dihapus dari branch `main` dan diarsipkan pada tag `arsip-pvpm`.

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
  FR/         FR-VKPM-01 ... 12 (MD, DOCX, PDF per fitur), format lama
  sad-arsitektur/   SAD Kelompok 10 v0.1 (MD dan DOCX)
04-pengujian-dan-penerimaan/
  Test-Scenario/   TS-VKPM-01 ... 12 (MD, DOCX, PDF per fitur; hasil aktual masih kosong), format lama
```

Belum ada: catatan wawancara terisi dan notulen Kelompok 10 (belum ada pertemuan khusus subsistem ini). `catatan-wawancara-vkpm` berisi rencana dan tabel dugaan. Notulen yang sudah ada berada di `03-notulen/` pada akar repositori.

Beberapa dokumen di folder ini (SRS, FR lama, TS lama) masih menulis jalur `04-pengujian-dan-penerimaan/Test-Scenario/` tanpa awalan. Jalur itu sekarang berada di `04-dokumen-proyek/04-pengujian-dan-penerimaan/Test-Scenario/`.

## Konvensi penanda
- **[DUGAAN]** belum dikonfirmasi klien. **[DRAF]** bersumber dari dokumen konfirmasi atau lembar pendaftaran, belum final. **[USULAN]** usulan tim. **MENUNGGU DATA** butuh angka dari klien. `(isi)` placeholder.

## Build ulang
Persiapan (Git, Node, Pandoc, `npm i -g @mermaid-js/mermaid-cli`). Dari `04-dokumen-proyek/02-kebutuhan-dan-desain/vkpm`: `bash tools/build.sh`. Mockup SVG, PNG, dan HTML dibuat `python3 tools/export_mockup.py` (butuh Python, Playwright, `pdftocairo`).

## Git
```
git switch -c docs/nama-perubahan
git add 04-dokumen-proyek
git commit -m "docs: ringkasan perubahan"
git push -u origin docs/nama-perubahan
```
Cek `git config user.name` dan `user.email` sebelum commit. Jangan commit data penerima asli.
