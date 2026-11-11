# build.ps1 — Render diagram Mermaid jadi PNG, lalu ubah semua dokumen Markdown jadi DOCX.
# Jalankan dari PowerShell di folder repo:   .\build.ps1
# Prasyarat: Node.js, mermaid-cli (mmdc), Pandoc. Lihat README.md.

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

foreach ($cmd in @("mmdc", "pandoc")) {
  if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) {
    throw "Perintah '$cmd' tidak ditemukan. Pasang dulu (lihat README.md bagian Persiapan)."
  }
}

# 1. Render diagram Mermaid -> diagram/img/*.png
New-Item -ItemType Directory -Force -Path "diagram/img" | Out-Null
Get-ChildItem "diagram" -Filter *.mmd | ForEach-Object {
  $png = "diagram/img/$($_.BaseName).png"
  Write-Host "Render diagram: $($_.Name) -> $png"
  mmdc -i $_.FullName -o $png -b white -s 2
  if ($LASTEXITCODE -ne 0) { throw "mmdc gagal untuk $($_.Name)" }
}

# 2. Konversi dokumen Markdown -> output/*.docx
New-Item -ItemType Directory -Force -Path "output" | Out-Null
Get-ChildItem "docs" -Recurse -Filter *.md | ForEach-Object {
  $docx = "output/$($_.BaseName).docx"
  Write-Host "Konversi dokumen: $($_.Name) -> $docx"
  pandoc $_.FullName -o $docx --from markdown --toc --toc-depth=2 --resource-path="$($_.DirectoryName)" --reference-doc=template/reference.docx
  if ($LASTEXITCODE -ne 0) { throw "pandoc gagal untuk $($_.Name)" }
}

Write-Host ""
Write-Host "Selesai. Hasil ada di folder output/. Untuk PDF: buka DOCX di Word, lalu Save As -> PDF."
