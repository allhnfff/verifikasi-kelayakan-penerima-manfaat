#!/usr/bin/env bash
# build.sh untuk folder vkpm (Git Bash / Linux / macOS). Jalankan dari folder vkpm:  bash tools/build.sh
# Butuh: mmdc (mermaid-cli), pandoc. Mockup/BPMN/flowchart SRS (opsional): python3 + playwright, lalu
#   python3 tools/export_mockup.py   (Wireframe/html, png, svg)
#   python3 tools/draw.py            (img/bpmn, uc, flow, mods)
set -euo pipefail
cd "$(dirname "$0")/.."
for cmd in mmdc pandoc; do command -v "$cmd" >/dev/null 2>&1 || { echo "Perintah '$cmd' tidak ditemukan." >&2; exit 1; }; done
mkdir -p diagram/img output
for f in diagram/*.mmd; do
  n="$(basename "$f" .mmd)"; echo "Render diagram: $n"
  mmdc -i "$f" -o "diagram/img/$n.png" -c tools/cfg.json -p tools/pp.json -b white -s 2 ${MMDC_ARGS:-}
done
find sumber -name '*.md' | while read -r md; do
  n="$(basename "$md" .md)"; d="$(dirname "$md")"; echo "Konversi: $n"
  (cd "$d" && pandoc "$n.md" -o "$OLDPWD/output/$n.docx" --reference-doc="$OLDPWD/template/reference.docx" --resource-path=. --toc --toc-depth=2)
done
echo "Selesai. DOCX ada di output/. PDF: buka DOCX di Word lalu Save As PDF."
