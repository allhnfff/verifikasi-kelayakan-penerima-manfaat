# FR-K8-010 Penugasan survei menurut wilayah

Status: DRAF. Kelompok 10, Verifikasi Kelayakan Penerima Manfaat (klaster K8). Nomor melanjutkan Kelompok 9 (FR-K8-001 sampai 009). Di SRS v2.0 fitur ini bernama FR-VKPM-01.

| Atribut | Isi |
|---|---|
| Prioritas | Must |
| Aktor | Petugas verifikasi (pelaku utama); Pendamping (penerima tugas) |
| Sumber | Lembar pendaftaran Kelompok 10; Berita Acara BMT-KKS-001 modul K8 |
| Task proses | T-01 Menugaskan survei ke pendamping |
| Bergantung pada | Data pemohon dan wilayah pendampingan beserta masa berlakunya dari Kelompok 9 (belum ada kontrak API) |

## User story

- **US-01.** Sebagai **petugas verifikasi**, saya ingin menugaskan kunjungan survei atas pemohon kepada pendamping yang wilayah pendampingannya mencakup wilayah pemohon, supaya survei dilakukan oleh pendamping yang memang bertugas di wilayah itu.
- **US-02.** Sebagai **petugas verifikasi**, saya ingin pendamping yang wilayahnya tidak mencakup pemohon, atau yang masa berlaku wilayahnya sudah habis, tidak muncul sebagai pilihan, supaya saya tidak salah menugaskan.
- **US-03.** Sebagai **pendamping**, saya ingin melihat tugas survei yang ditujukan kepada saya pada daftar "Survei saya", supaya saya tahu pemohon mana yang harus dikunjungi dan kapan.
- **US-04.** Sebagai **petugas verifikasi**, saya ingin mengganti pendamping sebelum hasil survei dikirim, dengan penugasan lama tetap tercatat, supaya perubahan penugasan dapat ditelusuri.

## Alur

- **Prakondisi:** petugas sudah login; ada pemohon berstatus "Menunggu penugasan" dari Kelompok 9.
- **Alur utama:**
  1. Petugas membuka pemohon.
  2. Sistem menampilkan pendamping yang wilayah pendampingannya berlaku dan mencakup wilayah pemohon.
  3. Petugas memilih pendamping dan mengisi tanggal kunjungan.
  4. Petugas menekan "Tugaskan survei"; sistem menyimpan.
  5. Status pemohon menjadi "Ditugaskan".
- **Alur alternatif:**
  - Penugasan ulang ke pendamping lain sebelum hasil survei dikirim.
  - Penugasan survei ulang untuk verifikasi ulang (lihat FR-K8-018, di SRS v2.0: FR-VKPM-09).
- **Alur kegagalan:**
  - Tidak ada pendamping yang wilayahnya mencakup pemohon: sistem menampilkan pesan dan menandai pemohon "Perlu wilayah pendamping".
  - Pendamping belum dipilih atau tanggal kunjungan tidak valid: sistem menampilkan pesan galat dan petugas memperbaiki isian (pesan ada di `field-validation.md`).
- **Pascakondisi:** pendamping melihat tugas pada daftar "Survei saya".

Diagram alur: [bpmn.xml](bpmn.xml).

## Acceptance criteria

1. **Given** pemohon di Kec. Contoh dan pendamping dengan wilayah Kec. Contoh yang masih berlaku, **When** petugas menugaskan survei dengan tanggal kunjungan, **Then** status pemohon menjadi "Ditugaskan" dan tugas muncul di daftar pendamping tersebut.
2. **Given** pendamping dengan wilayah di kecamatan lain, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.
3. **Given** pendamping yang masa berlaku wilayahnya sudah habis, **When** petugas membuka pilihan pendamping, **Then** pendamping itu tidak tampil sebagai pilihan.
4. **Given** tidak ada pendamping yang wilayahnya mencakup pemohon, **When** petugas membuka pilihan pendamping, **Then** sistem menandai pemohon "Perlu wilayah pendamping". *(dari alur kegagalan di atas)*
5. **Given** petugas mengisi tanggal kunjungan sebelum hari ini, **When** petugas menekan "Tugaskan survei", **Then** penugasan ditolak dengan pesan "Tanggal kunjungan tidak boleh sebelum hari ini." *(dari aturan field)*

## UI mockup

Satu layar: **Tugaskan survei** (kartu data calon penerima, formulir penugasan, daftar pendamping di wilayah).

![Tugaskan survei](ui-mockup/penugasan-survei.png)

Rincian field dan aturannya ada di [field-validation.md](field-validation.md).

## Catatan dan hal yang belum pasti

- Wilayah pendampingan per pendamping dan masa berlakunya ditetapkan Kelompok 9; fitur ini hanya membacanya. Kontrak datanya belum disepakati, jadi pengembangan awal memakai data sintetis.
- Perilaku saat wilayah pendamping berakhir hari ini (masih tampil hari itu, tidak tampil keesokan harinya) menunggu konfirmasi.
- Seluruh alur di atas masih **dugaan** sampai dikonfirmasi BMTZ. Mockup adalah wireframe usulan dengan data fiktif.

Skenario pengujian: `02-testing/functional/FR-K8-010-PENUGASAN-SURVEI/test-scenario.md`.
