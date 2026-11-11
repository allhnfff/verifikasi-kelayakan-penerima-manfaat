#!/usr/bin/env bash
# build.sh — versi bash dari build.ps1 (untuk Git Bash / Linux / macOS).
# Jalankan:  bash build.sh
# Opsi: MMDC_ARGS="--puppeteerConfigFile pp.json" bash build.sh   (bila Chromium butuh konfigurasi khusus)
set -euo pipefail
cd "$(dirname "$0")"

for cmd in mmdc pandoc; do
  command -v "$cmd" >/dev/null 2>&1 || { echo "Perintah '$cmd' tidak ditemukan. Lihat README.md bagian Persiapan." >&2; exit 1; }
done

mkdir -p diagram/img output

for f in diagram/*.mmd; do
  name="$(basename "$f" .mmd)"
  echo "Render diagram: $name"
  # shellcheck disable=SC2086
  mmdc -i "$f" -o "diagram/img/$name.png" -b white -s 2 ${MMDC_ARGS:-}
done

find docs -name '*.md' | while read -r md; do
  name="$(basename "$md" .md)"
  echo "Konversi dokumen: $name"
  pandoc "$md" -o "output/$name.docx" --from markdown --toc --toc-depth=2 --resource-path="$(dirname "$md")" --reference-doc=template/reference.docx
done

echo "Selesai. Hasil ada di folder output/."
