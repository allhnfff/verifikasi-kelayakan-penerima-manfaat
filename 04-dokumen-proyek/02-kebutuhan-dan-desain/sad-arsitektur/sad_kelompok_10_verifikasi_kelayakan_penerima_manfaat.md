# Software Architecture Document (SAD)

## Kelompok 10: Verifikasi Kelayakan Penerima Manfaat (Modul K8, Gelombang Go-Live 2)

Proyek Terintegrasi Baitulmal Tazkia (BMTZ), mengacu pada Berita Acara Konfirmasi Kebutuhan Sistem BMT-KKS-001

| Item | Isi | 
| ----- | ----- | 
| Dokumen | Software Architecture Document (SAD) | 
| Kelompok | 10 (Pasangan Hulu: Kelompok 9 Pendataan Penerima Manfaat; Hilir: Kelompok 9 & Kelompok 12) | 
| Mata kuliah | Analisis dan Perancangan Sistem Informasi (MISI.506) | 
| Tim pendamping | Tim 4 Pendamping Semester 5 (Portofolio Penerima Manfaat dan Transparansi) | 
| PIC arsitektur | Software Architect Kelompok 10 (Mutiara Adinda) | 
| Versi | 0.1 (draf untuk audit RC-1) | 
| Tanggal | 3 Desember 2026 | 
| Status | DRAF. Keputusan bertanda **\[PERLU KONFIRMASI\]** belum disepakati final dengan narasumber BMTZ atau subsistem terkait (lihat Bab 11) | 
| Lokasi simpan | `[SA]_Software Architect File` dan `/docs` pada repositori GitHub Kelompok 10 | 

### Legenda sumber

Setiap butir pada dokumen ini diberi penanda asal agar mudah ditelusuri saat audit RC-1 dan RC-2.

| Penanda | Arti | 
| ----- | ----- | 
| **\[BRIEF\]** | Berasal dari brief tugas BMT-KKS-001, workbook K8, dan standar arsitektur Tim 4 Pendamping | 
| **\[SRS\]** | Berasal dari `SRS_Verifikasi_Kelayakan_Penerima_Manfaat_v2.0.docx` tanggal 18 November 2026 | 
| **\[SAD\]** | Keputusan arsitektur yang diusulkan dokumen ini (`DC-06`, `DC-07`, dan detail rancangan) | 
| **\[PERLU KONFIRMASI\]** | Belum disepakati final (berstatus `[DUGAAN]`, `[USULAN]`, atau `MENUNGGU DATA` di SRS) | 

## Daftar Isi

 0. Catatan Sumber dan Rekonsiliasi Brief–SRS

 1. Pendahuluan

 2. Identitas dan Posisi Subsistem dalam Ekosistem BMTZ

 3. Arsitektur Sistem Tingkat Tinggi

 4. Pemetaan Tech Stack dan Rasionalisasi

 5. Pemetaan Kebutuhan Fungsional ke Komponen Arsitektur

 6. Keamanan, Autentikasi, dan Kepatuhan UU PDP

 7. Desain Data Logis (PostgreSQL 17)

 8. Kontrak Integrasi REST

 9. Konfigurasi Deployment (Docker dan Docker Compose)

10. Strategi Verifikasi dan Kesiapan Audit RC-1 dan RC-2

11. Keputusan Arsitektur (ADR), Risiko, dan Pertanyaan Terbuka

12. Riwayat Revisi

## 0. Catatan Sumber dan Rekonsiliasi Brief–SRS

Dokumen ini disusun dari brief/ketentuan teknis Tim 4 Pendamping dan `SRS_Verifikasi_Kelayakan_Penerima_Manfaat_v2.0.docx`. Tabel berikut mencatat butir yang perlu diselaraskan antara ketetapan arsitektur dengan bagian SRS yang masih berstatus `[DUGAAN]`, `[USULAN]`, atau `MENUNGGU DATA`.

| No. | Topik | Ketetapan Brief / Teknis \[BRIEF\] | SRS v2.0 Terlampir \[SRS\] | Penanganan di SAD | 
| ----- | ----- | ----- | ----- | ----- | 
| R-01 | Tech stack aplikasi & DB | Java Spring Boot, HTML5/CSS/JS, Thymeleaf, PostgreSQL 17, Maven, Docker & Docker Compose | Bahasa pemrograman dan basis data diserahkan ke arsitek (`DC-07`: belum ditentukan) | Tech stack dari brief ditetapkan melalui ADR-001 dan ADR-002. Dicatat untuk pembaruan `DC-07` pada revisi SRS berikutnya. | 
| R-02 | Teknik pencatatan luring | Traditional Web App (SSR Thymeleaf) dengan skrip klien standar | Pendamping wajib dapat mencatat hasil survei dan foto tanpa koneksi dan menyinkronkannya saat pulih (`FR-VKPM-03`, `DC-06`: teknik ditetapkan arsitek) | SAD menetapkan pendekatan *Hybrid SSR + Progressive Offline Cache* menggunakan *Service Worker* dan *IndexedDB* khusus modul survei pendamping (ADR-003). | 
| R-03 | Autentikasi staf | Login Akun Google (OAuth2/OIDC) dicocokkan dengan tabel peran lokal | Login akun Google disertai verifikasi OTP berbasis TOTP 6 digit (`FR Umum 1`, `NFR-S1`, `STD-04` RFC 6238), masa sesi 8 jam | Kedua mekanisme digabung: Google OAuth2/OIDC sebagai tahap pertama, diikuti tantangan TOTP 6 digit sebelum sesi penuh 8 jam diterbitkan (ADR-004). | 
| R-04 | Komponen tampilan bersama | Setiap kelompok membangun antarmuka subsistemnya | Pemilik tampilan bersama (`FR Umum 1–4`: login, beranda, tabel, formulir) dan pengelolaan akun lintas modul belum ditetapkan (`AS-04`) | SAD menyediakan implementasi mandiri `FR Umum 1–4` di subsistem Kelompok 10 dengan antarmuka standar BMTZ agar siap jalan mandiri maupun digabung kemudian. **\[PERLU KONFIRMASI\]** | 
| R-05 | Kriteria kelayakan tertulis | Disimpan sebagai data terkonfigurasi | Kriteria tertulis dimiliki BMTZ tetapi belum diterima tim (`AS-02`, `MENUNGGU DATA`) | SAD merancang skema *immutable versioned criteria* (`KRITERIA_VERSI` dan `KRITERIA_ITEM`) sehingga kriteria dapat diisi setelah konstruksi tanpa ubah kode (ADR-005). | 
| R-06 | Delapan asnaf & kode wilayah | Rekap memakai delapan asnaf dan kode wilayah Kemendagri | Daftar delapan asnaf menunggu verifikasi acuan BMTZ (`AS-03`, `STD-02`); kode wilayah memakai Kemendagri (`STD-03`) | Delapan asnaf disimpan sebagai tabel referensi terkelola (`KATEGORI_ASNAF`), kode wilayah memakai tabel referensi Kemendagri (`REF_WILAYAH`). **\[PERLU KONFIRMASI\]** | 
| R-07 | Masa berlaku & batas keberatan | Parameter masa berlaku dan keberatan diatur di sistem | Lama masa berlaku (usulan 12 bulan, peringatan 30 hari) dan batas waktu keberatan masih `MENUNGGU DATA` dari BMTZ (`FR-VKPM-08`, `FR-VKPM-09`) | Parameter disimpan pada tabel konfigurasi `PENGATURAN_MASA_BERLAKU` agar dapat diubah oleh Pihak Berwenang tanpa rilis ulang. **\[PERLU KONFIRMASI\]** | 
| R-08 | Kontrak integrasi antarsubsistem | REST Maturity Level 2, JSON, header `X-Correlation-ID` | Kontrak API dengan Kelompok 9 dan 12 berstatus `MENUNGGU DATA` (`IF-01` s.d. `IF-04`, `DC-02`), tanpa foreign key lintas subsistem (`DC-03`) | Kontrak OpenAPI awal ditetapkan di Bab 8 sebagai baseline untuk disepakati bersama Kelompok 9 dan Kelompok 12 sebelum RC-2. **\[PERLU KONFIRMASI\]** | 

## 1. Pendahuluan

### 1.1 Tujuan Dokumen

Dokumen ini mendeskripsikan arsitektur perangkat lunak dan rancangan teknis untuk subsistem **Verifikasi Kelayakan Penerima Manfaat (Kelompok 10 — Modul K8)** pada ekosistem aplikasi terpadu Baitulmal Tazkia (BMTZ) \[SRS 1.1, 1.2\]. Dokumen ini menjadi acuan bagi:

1. Tinjauan arsitektur RC-1 dan audit implementasi RC-2 oleh dosen pembimbing dan Tim 4 Pendamping.

2. Tim pengembang (*developer*) Kelompok 10 dalam membangun modul `M1` sampai `M7` sesuai arsitektur berlapis (`DC-01`).

3. Tim DevOps Kelompok 10 dalam menyiapkan kontainer Docker, konfigurasi environment, dan manajemen rahasia (`NFR-S4`).

4. Tim pasangan antarsubsistem (Kelompok 9 dan Kelompok 12) dalam menyelaraskan kontrak integrasi REST API (`IF-01` s.d. `IF-04`).

### 1.2 Lingkup

Subsistem ini mendigitalkan alur kerja verifikasi kelayakan calon penerima manfaat (*mustahik*) setelah data permohonan dinyatakan lengkap oleh Kelompok 9, tanpa menggantikan kewenangan manusia dalam mengambil keputusan \[SRS 1.1, 1.2\]:

* **Penugasan survei (`M1` / `FR-VKPM-01`):** menugaskan kunjungan lapangan kepada pendamping yang wilayah pendampingannya masih aktif dan mencakup kode wilayah pemohon (`T-01`).

* **Pencatatan hasil survei & mode luring (`M2` / `FR-VKPM-02`, `FR-VKPM-03`):** mencatat hasil kunjungan lapangan dan foto kondisi tempat tinggal (hanya jika izin dicentang), termasuk penyimpanan lokal saat tanpa koneksi dan sinkronisasi otomatis saat koneksi pulih (`T-02`, `T-03`).

* **Pengelolaan kriteria, penilaian & penggolongan asnaf (`M3` / `FR-VKPM-04`, `FR-VKPM-05`, `FR-VKPM-06`):** menyimpan versi kriteria tertulis BMTZ, menilai pemohon per kriteria (menampilkan ringkasan tanpa memutuskan otomatis), serta menggolongkan ke satu dari delapan asnaf apabila sumber dana zakat (`T-04`).

* **Keputusan kelayakan & peninjauan keberatan (`M4` / `FR-VKPM-07`, `FR-VKPM-08`):** mencatat putusan manual oleh Pihak Berwenang beserta dasar dan pemutusnya, serta mencatat dan meninjau keberatan dengan tetap menyimpan riwayat keputusan lama (`T-05`, `T-07`).

* **Masa berlaku, verifikasi ulang & rekap (`M5` / `FR-VKPM-09`, `FR-VKPM-10`):** menghitung masa berlaku status `Layak`, menampilkan peringatan jatuh tempo, menandai status `Perlu verifikasi ulang`, serta menyediakan pencarian dan rekap internal (`T-08`).

* **Manajemen pengguna, peran, wilayah & catatan akses (`M6` / `FR Umum 1–4`, `FR-VKPM-11`):** autentikasi Google OAuth2 + TOTP, pembatasan akses berbasis peran dan wilayah di server, serta pencatatan log akses data pribadi.

* **Layanan data antarsubsistem (`M7` / `FR-VKPM-12`):** menerima data pemohon dan wilayah pendampingan dari Kelompok 9, menyerahkan status kelayakan beserta masa berlaku ke Kelompok 9, serta menyerahkan rekap agregat per asnaf dan wilayah (tanpa identitas) ke Kelompok 12 (`T-09`).

**Di luar lingkup subsistem \[SRS 1.2\]:**

* Pendataan awal pemohon, pemeriksaan data ganda, dan penetapan wilayah pendampingan (dikerjakan Kelompok 9).

* Portal transparansi publik (dikerjakan Kelompok 12).

* Kunjungan fisik, wawancara, dan penyampaian keputusan kepada pemohon (`T-06`, tetap manual).

* Penetapan kelayakan secara otomatis tanpa keputusan manusia, serta pencatatan nominal/kuitansi penyaluran dana.

### 1.3 Pembaca

| Pembaca | Bagian utama | 
| ----- | ----- | 
| Dosen pembimbing dan Tim 4 Pendamping | Bab 0, 2, 3, 6, 10, 11 | 
| Pengembang (*developer*) Kelompok 10 | Bab 3 sampai 8 | 
| Tim DevOps Kelompok 10 | Bab 4, 6.6, 9, 10 | 
| Penguji dan Quality Control (RC-1 & RC-2) | Bab 5, 7, 8, 10 | 
| Pemilik subsistem pasangan (Kelompok 9 dan Kelompok 12) | Bab 2, 8 | 

### 1.4 Definisi Singkat

| Istilah | Arti | 
| ----- | ----- | 
| SSR | *Server-Side Rendering*. Halaman HTML dirender di server menggunakan Thymeleaf sebelum dikirim ke peramban. | 
| Mode Luring (*Offline-First*) | Kemampuan layar pendamping menyimpan hasil survei dan foto di perangkat (*IndexedDB*) saat tanpa sinyal dan mengirimkannya otomatis saat sinyal pulih. | 
| Idempotensi | Sifat operasi pengiriman ulang yang menghasilkan keadaan akhir yang sama di server tanpa menduplikasi data. | 
| Asnaf | Delapan golongan penerima zakat: fakir, miskin, amil, muallaf, riqab, gharimin, fisabilillah, dan ibnu sabil \[SRS 5.1\]. | 
| TOTP | *Time-Based One-Time Password* (RFC 6238), kode verifikasi 6 angka berbasis waktu dari aplikasi autentikator \[SRS 3.7\]. | 
| PII | *Personally Identifiable Information* / Data Pribadi sesuai UU Nomor 27 Tahun 2022 \[SRS 1.6\]. | 

## 2. Identitas dan Posisi Subsistem dalam Ekosistem BMTZ

### 2.1 Fokus Kelompok 10

Kelompok 10 bertanggung jawab atas bagian kedua dari **Modul K8 (Pendataan dan Verifikasi Penerima Manfaat)** dengan target **Gelombang Go-Live 2** \[SRS 1.2, 1.3.2\]. Fokus utama subsistem ini adalah menjamin keabsahan hasil survei lapangan, akuntabilitas penilaian berbasis kriteria tertulis, otoritas keputusan di tangan manusia, serta keterlacakan riwayat keputusan dan akses data pribadi.

### 2.2 Konteks Kolaborasi dalam Tim 4

| Kelompok | Peran terhadap Kelompok 10 | Arah | Bentuk data | Status | 
| ----- | ----- | ----- | ----- | ----- | 
| **Kelompok 9** (Pendataan Penerima Manfaat — Gelombang 1) | Hulu: pemasok calon penerima terdata dan penetap wilayah pendampingan | Masuk (`IF-01`, `IF-02`) | Data pemohon terdata (ID eksternal, nama, alamat, kode wilayah, penanda ganda, izin data) dan wilayah pendampingan per pendamping beserta masa berlaku | \[SRS\] `MENUNGGU DATA`, kontrak OpenAPI disepakati sebelum RC-2 | 
| **Kelompok 9** (Pendataan Penerima Manfaat — Gelombang 1) | Hilir: penerima hasil akhir status kelayakan | Keluar (`IF-03`) | Status kelayakan (`LAYAK`/`TIDAK_LAYAK`/`PERLU_VERIFIKASI_ULANG`), tanggal keputusan, kategori bantuan, asnaf, masa berlaku | \[SRS\] `MENUNGGU DATA` | 
| **Kelompok 12** (Portal Transparansi Publik — Gelombang 3) | Hilir: penyaji rekap agregat penerima manfaat ke publik | Keluar (`IF-04`) | Rekap jumlah penerima layak per golongan 8 asnaf dan per kode wilayah Kemendagri + waktu pembaruan (**tanpa identitas perseorangan**) | \[SRS\] `MENUNGGU DATA` | 
| **Penyedia Akun Google** | Pihak ketiga: autentikasi identitas staf | Masuk (`IF-05`) | Klaim OAuth2 / OIDC (`sub`, `email`, `email_verified`) sebelum verifikasi TOTP | \[SRS\] Berlaku | 

Sesuai `DC-03`, seluruh pertukaran data dengan Kelompok 9 dan Kelompok 12 dilakukan secara eksklusif melalui kontrak REST API JSON di atas HTTPS, tanpa *foreign key* atau akses langsung ke basis data lintas subsistem \[SRS 1.3.2, 3.6\].

### 2.3 Atribut Mutu Prioritas

Urutan prioritas berikut digunakan untuk menyelesaikan *trade-off* rancangan teknis:

| Prioritas | Atribut | ID SRS | Alasan Arsitektural | 
| ----- | ----- | ----- | ----- | 
| 1 | Keamanan & Privasi Data Pribadi | `NFR-S1`–`S4`, `NFR-S10` | Data kondisi sosial-ekonomi dan foto rumah merupakan data pribadi spesifik menurut UU No. 27 Tahun 2022 \[SRS 1.6\]. | 
| 2 | Ketersediaan & Keandalan Mode Luring | `NFR-S6`, `NFR-S7` | Lokasi survei lapangan sering tanpa sinyal internet; hasil survei dan foto tidak boleh hilang atau ganda saat sinkronisasi. | 
| 3 | Auditabilitas & Integritas Keputusan | `FR-VKPM-04`, `07`, `08`, `11` | Kriteria berversi, riwayat keputusan/keberatan tidak boleh dihapus, dan setiap pembukaan data pribadi tercatat di log akses. | 
| 4 | Kegunaan Mobile (*Field Usability*) | `NFR-U1`–`U3` | Pendamping bekerja menggunakan ponsel di lapangan (lebar minimal `360 px`) dengan target pengisian $\le 10$ menit. | 
| 5 | Kinerja & Pemeliharaan | `NFR-P1`–`P4`, `NFR-S8` | Mendukung 5.000 pemohon (+1.000/tahun), 30 akun, 10 pengguna bersamaan, waktu respons $\le 3$ detik, dan mudah dijalankan lewat Docker. | 

## 3. Arsitektur Sistem Tingkat Tinggi

### 3.1 Gaya Arsitektur

**Keputusan \[SAD\] ADR-001:** *Layered Modular Monolith* berbasis *Traditional Web App* (Spring MVC + Thymeleaf SSR), dilengkapi *REST Integration API* (Richardson Maturity Level 2) dan modul *Progressive Offline Cache* (*Service Worker* + *IndexedDB*) khusus untuk form survei pendamping.

Alasan pemilihan:

1. **Kepatuhan terhadap `DC-01` dan sketsa papan tulis:** Struktur *Controller* $\rightarrow$ *Model/View & Service* $\rightarrow$ *DAO/Repository* terpetakan langsung ke Spring Boot tanpa overhead pemisahan proyek *frontend/backend*.

2. **Penegakan keamanan terpusat (`DC-04`):** Validasi sesi Google + TOTP dan pembatasan wilayah pendamping dilakukan sepenuhnya di server sebelum HTML dirender atau API merespons.

3. **Dukungan luring terarah (`DC-06`):** Hanya layar survei pendamping (`FR-VKPM-02`, `FR-VKPM-03`) yang membutuhkan penyimpanan lokal di perangkat, sehingga cukup ditangani dengan *Service Worker* dan *IndexedDB* tanpa harus membangun aplikasi *mobile native* terpisah.

Alternatif yang dipertimbangkan:

| Alternatif | Alasan tidak dipilih | 
| ----- | ----- | 
| SPA penuh (React/Vue) + Backend terpisah | Tidak sesuai dengan *tech stack* yang ditetapkan (Thymeleaf), menambah kompleksitas *build/deploy* dua kontainer web, dan memperberat sinkronisasi otorisasi SSR. | 
| Microservices per modul (`M1`–`M7`) | Kapasitas tim kecil dan target beban 10 pengguna bersamaan (`NFR-P2`) tidak membutuhkan kompleksitas orkestrasi layanan terdistribusi. | 
| Aplikasi Mobile Native (Android/iOS) | Melampaui ruang lingkup proyek web BMTZ (`3.1.1` mensyaratkan aplikasi web responsif di peramban ponsel dan laptop). | 

### 3.2 Pola Lapisan dari Sketsa Arsitektur

Mengacu pada sketsa arsitektur *Traditional Web App* pada papan tulis perkuliahan, komponen aplikasi dipetakan ke lapisan Spring Boot sebagai berikut:

| Komponen Sketsa | Padanan di Spring Boot | Tanggung jawab | 
| ----- | ----- | ----- | 
| Browser (`HTML + CSS + JS`) | Peramban Ponsel & Laptop | Menampilkan antarmuka responsif; khusus pendamping menjalankan `sw.js` dan `offline-sync.js` (*IndexedDB*) saat luring. | 
| `Controller` | `@Controller` & `@RestController` | Menerima permintaan HTTP/REST, validasi format masukan form/JSON, memanggil *Service*, dan menyiapkan *Model*. | 
| `Model` & `View` | `org.springframework.ui.Model` & Template Thymeleaf (`.html`) | Membawa DTO hasil proses ke template HTML5/CSS3 untuk dirender di server. | 
| `Service` | `@Service` (`@Transactional`) | Pusat seluruh aturan bisnis (`DC-01`), validasi hak akses wilayah (`DC-04`), transisi status pemohon, dan audit trail. | 
| `DAO` | Spring Data JPA `Repository` | Eksekusi kueri SQL terparameterisasi dan manajemen transaksi ke PostgreSQL 17. | 

```
flowchart LR
    subgraph BROWSER["Browser (Ponsel / Laptop)"]
        UI["HTML5 + CSS3 + Vanilla JS"]
        IDB[("IndexedDB & Service Worker<br/>(Khusus Survei Luring M2)")]
        UI <-->|"Simpan & Sync Luring"| IDB
    end

    subgraph WEBAPP["Web App Spring Boot (Layered Monolith)"]
        CTRL["Controller<br/>(@Controller & @RestController)"]
        MODEL["Model / DTO"]
        VIEW["View<br/>(Thymeleaf SSR)"]
        SVC["Service Layer<br/>(Aturan Bisnis, RBAC Wilayah, Audit)"]
        DAO["DAO / Repository<br/>(Spring Data JPA)"]

        CTRL --> MODEL
        MODEL --> VIEW
        CTRL --> SVC
        SVC --> DAO
    end

    UI -->|"HTTP/HTTPS Request"| CTRL
    VIEW -->|"HTML + CSS Response"| UI
    DAO -->|"SQL (JDBC)"| PG[("PostgreSQL 17")]
    PG -->|"ResultSet"| DAO

```

### 3.3 Diagram Arsitektur Sistem

Diagram berikut menggambarkan keseluruhan komponen runtime di dalam Docker Compose serta interaksi dengan pengguna internal, Google OIDC, dan subsistem pasangan (Kelompok 9 dan Kelompok 12).

```
flowchart TB
    subgraph USERS["Pengguna Internal BMTZ"]
        PND["Pendamping Lapangan<br/>(Ponsel, Online & Offline)"]
        PTG["Petugas Verifikasi<br/>(Laptop / Ponsel)"]
        PBW["Pihak Berwenang & Admin<br/>(Laptop)"]
    end

    GOOGLE["Google Identity Provider<br/>(OAuth2 / OIDC - IF-05)"]

    subgraph EXT["Subsistem Pasangan (Tim 4 BMTZ)"]
        K9["Kelompok 9<br/>Pendataan Penerima Manfaat"]
        K12["Kelompok 12<br/>Portal Transparansi Publik"]
    end

    subgraph DOCKER["Docker Compose Environment (Jaringan Internal Backend)"]
        subgraph APP["Container: bmtz-vkpm-app (Java 21 + Spring Boot 3.4)"]
            FILT["Filter: X-Correlation-ID & Security Headers"]
            SEC["Spring Security<br/>Google OAuth2 + Verifikasi TOTP (RFC 6238)"]
            WEB["Web Controllers (MVC)<br/>M1..M6 UI"]
            REST["REST Controllers (/api/v1)<br/>M2 Sync & M7 Integrasi"]
            THYM["Thymeleaf Views + Static (CSS/JS/SW)"]
            SERV["Business Services + AccessAuditAspect<br/>(Penugasan, Survei, Kriteria, Keputusan, Masa Berlaku)"]
            SCHED["Scheduler Harian (00:05 WIB)<br/>Cek Jatuh Tempo Masa Berlaku"]
            REPO["Spring Data JPA Repositories"]

            FILT --> SEC
            SEC --> WEB
            SEC --> REST
            WEB --> THYM
            WEB --> SERV
            REST --> SERV
            SCHED --> SERV
            SERV --> REPO
        end

        DB[("Container: bmtz-vkpm-db<br/>PostgreSQL 17 (Volume: pgdata)")]
        FS[/"Volume Penyimpanan Foto<br/>/var/bmtz/uploads/survei"/]
    end

    PND <-->|"HTTPS (HTML & Sync API)"| FILT
    PTG <-->|"HTTPS (HTML)"| FILT
    PBW <-->|"HTTPS (HTML)"| FILT
    SEC <-.->|"OAuth2 Redirect & Token"| GOOGLE
    THYM -->|"HTML/CSS/JS"| USERS

    K9 -->|"IF-01, IF-02: Kirim Pemohon & Wilayah"| REST
    K9 <--|"IF-03: Ambil Status Kelayakan"| REST
    K12 <--|"IF-04: Ambil Rekap Agregat"| REST

    REPO -->|"JDBC"| DB
    SERV -->|"Simpan / Baca Foto Terproteksi"| FS

```

### 3.4 Struktur Paket Kode

```
bmtz-vkpm/
├── docker-compose.yml
├── Dockerfile
├── .env.example
├── pom.xml
├── openapi/
│   └── vkpm-openapi.yaml                 # Kontrak OpenAPI 3.1 (DC-02, IF-01 s.d. IF-04)
└── src/
    ├── main/
    │   ├── java/id/tazkia/bmtz/vkpm/
    │   │   ├── VkpmApplication.java
    │   │   ├── config/                   # SecurityConfig, TotpVerificationFilter, CorrelationIdFilter, OpenApiConfig
    │   │   ├── common/                   # ProblemDetailsAdvice, AccessAuditAspect, WilayahAccessGuard, PageResponse
    │   │   └── module/
    │   │       ├── auth/                 # M6: Akun Google, peran, setup/verifikasi TOTP, log akses (FR-VKPM-11)
    │   │       ├── pemohon/              # Cache pemohon & wilayah pendamping dari Kelompok 9 (IF-01, IF-02)
    │   │       ├── penugasan/            # M1: Penugasan survei menurut wilayah aktif (FR-VKPM-01)
    │   │       ├── survei/               # M2: Hasil survei, izin & foto, kelengkapan, sync luring (FR-VKPM-02, 03)
    │   │       ├── kriteria/             # M3: Pengelolaan & versioning kriteria tertulis (FR-VKPM-04)
    │   │       ├── penilaian/            # M3: Penilaian kriteria & penggolongan 8 asnaf (FR-VKPM-05, 06)
    │   │       ├── keputusan/            # M4: Keputusan kelayakan & peninjauan keberatan (FR-VKPM-07, 08)
    │   │       ├── masaberlaku/          # M5: Masa berlaku, jatuh tempo, verifikasi ulang, rekap (FR-VKPM-09, 10)
    │   │       └── integrasi/            # M7: REST API untuk Kelompok 9 & Kelompok 12 (FR-VKPM-12)
    │   └── resources/
    │       ├── application.yml
    │       ├── db/migration/             # Skrip Flyway V1__init.sql, V2__ref_data.sql, R__seed_sintetis.sql
    │       ├── static/
    │       │   ├── css/bmtz-theme.css    # Identitas warna #0A2A6B, #012766, #F0A81C & responsif >= 360px
    │       │   ├── js/offline-sync.js    # IndexedDB queue, enkripsi sesi lokal, auto-sync & cleanup
    │       │   └── sw.js                 # Service Worker untuk akses offline formulir survei pendamping
    │       └── templates/
    │           ├── layout/base.html      # Kerangka navigasi bersama sesuai peran (FR Umum 2)
    │           ├── auth/                 # login.html (Google + TOTP 6 digit), totp-setup.html
    │           ├── dashboard/index.html  # Beranda ringkasan per peran
    │           └── vkpm/                 # View modul M1–M6 (penugasan, survei, nilai, putusan, rekap, akun)
    └── test/
        └── java/id/tazkia/bmtz/vkpm/     # JUnit 5, MockMvc, ArchUnit, Testcontainers PostgreSQL 17

```

## 4. Pemetaan Tech Stack dan Rasionalisasi

| Komponen | Versi Usulan | Peran dalam Sistem | Rasionalisasi | 
| ----- | ----- | ----- | ----- | 
| Java | 21 (LTS) | Bahasa pemrograman & runtime | Versi LTS dengan dukungan penuh pada Spring Boot 3, *records* untuk DTO, dan performa GC modern. | 
| Spring Boot | 3.4.x | Kerangka kerja utama | Menyediakan konvensi standar berlapis (`DC-01`), manajemen transaksi deklaratif (`NFR-S7`), dan penjadwalan (`@Scheduled`). | 
| Spring Web MVC | Bagian dari Spring Boot | Controller MVC & REST | Mendukung kombinasi rendering halaman HTML (Thymeleaf) dan endpoint JSON integrasi dalam satu aplikasi. | 
| Thymeleaf | Bagian dari Spring Boot | Template engine SSR | Merender HTML di server dengan *auto-escaping* XSS bawaan dan integrasi langsung dengan peran Spring Security. | 
| HTML5, CSS3, Vanilla JS | Standar Web Modern | Antarmuka & klien luring | Ringan pada peramban ponsel kelas menengah (`NFR-U1`, `NFR-S9`), menggunakan *IndexedDB* dan *Service Worker* tanpa library berat. | 
| Spring Security + OAuth2 Client | Bagian dari Spring Boot | Autentikasi Google & RBAC | Mengelola alur OAuth2/OIDC Google (`IF-05`), proteksi CSRF, sesi 8 jam (`NFR-S1`), dan otorisasi peran. | 
| `dev.samstevens.totp` | 1.7.1 | Verifikasi OTP TOTP | Implementasi standar **RFC 6238** (`STD-04`) untuk pembangkitan secret QR dan validasi kode TOTP 6 digit. | 
| Spring Data JPA (Hibernate) | Bagian dari Spring Boot | Lapisan akses data (DAO) | Menyederhanakan persistensi transaksional dan mendukung kueri agregasi terindeks untuk rekapitulasi. | 
| PostgreSQL | 17 | Basis data relasional | Menjamin integritas ACID (`NFR-S7`), constraint `CHECK` tingkat kolom/tabel, tipe `UUID`, dan indeks komposit. | 
| Flyway | Bagian dari Spring Boot | Migrasi skema basis data | Mengelola perubahan DDL secara terversi dan deterministik (`NFR-S8`). | 
| Apache Maven | 3.9.x | *Build tool* & manajemen dependensi | Standar proyek untuk kompilasi, pengujian otomatis, dan pengemasan *executable JAR*. | 
| Springdoc OpenAPI | 2.7.x | Dokumentasi kontrak API | Menghasilkan spesifikasi OpenAPI 3.1 interaktif untuk kontrak dengan Kelompok 9 dan 12 (`DC-02`). | 
| Docker & Docker Compose | Versi stabil terbaru | Containerisasi & orkestrasi lokal | Memastikan lingkungan pengembangan, pengujian, dan deployment identik (`NFR-S8`). | 

## 5. Pemetaan Kebutuhan Fungsional ke Komponen Arsitektur

### 5.1 FR Umum (`FR Umum 1` – `FR Umum 4`)

| Kebutuhan | Controller | Service | Repository / Komponen | Catatan Implementasi | 
| ----- | ----- | ----- | ----- | ----- | 
| **FR Umum 1** (Layar login Google + TOTP) | `AuthController` (`/login`, `/login/totp`) | `AuthTotpService` | `PenggunaAkunRepository`, `TotpVerifier` | Login Google dilanjutkan input TOTP 6 angka. Pesan galat umum: *"Akun atau kode verifikasi tidak valid."* | 
| **FR Umum 2** (Beranda setelah login) | `DashboardController` (`/beranda`) | `DashboardSummaryService` | `PenugasanSurveiRepository`, `PemohonVerifikasiRepository` | Menu samping dan kartu ringkasan difilter otomatis sesuai peran & wilayah pengguna. | 
| **FR Umum 3** (Tampilan tabel standar) | Seluruh Web Controller daftar | `PageRequest` + spesifikasi filter | Seluruh Repository | Mendukung pencarian kata kunci, filter status/periode, badge status berwarna, dan paginasi. | 
| **FR Umum 4** (Tampilan formulir input) | Seluruh Web Controller form | Jakarta Bean Validation (`@Valid`) | Template fragment `fragments/form.html` | Kolom wajib bertanda `*`, pesan galat tampil spesifik di bawah kolom terkait (`NFR-U2`). | 

### 5.2 Modul M1 & M2: Penugasan dan Survei Lapangan (Online & Offline)

| Kebutuhan | Controller | Service | Repository / Komponen | Catatan Implementasi | 
| ----- | ----- | ----- | ----- | ----- | 
| **FR-VKPM-01** (`T-01`: Penugasan survei menurut wilayah) | `PenugasanWebController` | `PenugasanService` | `PenugasanSurveiRepository`, `PendampingWilayahCacheRepository` | Hanya menampilkan pendamping dengan wilayah yang cocok dengan kode wilayah pemohon dan masih berlaku. Jika kosong, pemohon ditandai `PERLU_WILAYAH_PENDAMPING`. | 
| **FR-VKPM-02** (`T-02`, `T-03`: Hasil survei, izin & foto) | `SurveiWebController` | `SurveiService`, `FotoStorageService` | `HasilSurveiRepository`, `FotoSurveiRepository` | Foto ditolak jika `izinFoto == false`, format bukan JPG/PNG, ukuran > 5 MB, atau jumlah > 5 berkas. Petugas dapat menandai `LENGKAP` atau `DIKEMBALIKAN` dengan catatan. | 
| **FR-VKPM-03** (`T-02`: Survei tanpa koneksi & sinkronisasi) | `SurveiSyncRestController` (`POST /api/v1/survei/sync`) | `SurveiSyncService` | `HasilSurveiRepository`, `offline-sync.js`, `sw.js` | Memakai `client_submission_id` (UUID) sebagai *idempotency key* agar pengiriman ulang saat sinyal putus-nyambung tidak menduplikasi data (`NFR-S6`). | 

### 5.3 Modul M3: Pengelolaan Kriteria, Penilaian, dan Asnaf

| Kebutuhan | Controller | Service | Repository / Komponen | Catatan Implementasi | 
| ----- | ----- | ----- | ----- | ----- | 
| **FR-VKPM-04** (`T-04`: Pengelolaan kriteria tertulis) | `KriteriaWebController` | `KriteriaService` | `KriteriaVersiRepository`, `KriteriaItemRepository` | Menerbitkan versi baru mengunci versi sebelumnya menjadi `ARSIP`. Penilaian lama tetap merujuk versi saat dinilai. | 
| **FR-VKPM-05** (`T-04`: Penilaian menurut kriteria) | `PenilaianWebController` | `PenilaianService` | `PenilaianKelayakanRepository`, `PenilaianDetailRepository` | Memvalidasi seluruh kriteria bertanda `wajib_dinilai = true` terisi. Menampilkan ringkasan *"X dari Y kriteria memenuhi"*, **tidak mengubah status menjadi Layak**. | 
| **FR-VKPM-06** (`T-04`: Penggolongan delapan asnaf) | `PenilaianWebController` | `PenilaianService` | `PenilaianKelayakanRepository`, `KategoriAsnafRepository` | Jika `sumberDana == ZAKAT`, wajib memilih 1 dari 8 asnaf dan mengisi dasar; jika `INFAK`/`SEDEKAH`, kolom asnaf dikosongkan. Mengubah status menjadi `DINILAI`. | 

### 5.4 Modul M4 & M5: Keputusan, Keberatan, Masa Berlaku, dan Rekap

| Kebutuhan | Controller | Service | Repository / Komponen | Catatan Implementasi | 
| ----- | ----- | ----- | ----- | ----- | 
| **FR-VKPM-07** (`T-05`: Keputusan kelayakan) | `KeputusanWebController` | `KeputusanService` | `KeputusanKelayakanRepository`, `PemohonVerifikasiRepository` | Hanya role `PIHAK_BERWENANG`. Menyimpan putusan, dasar, kategori (bila layak), pemutus, dan waktu dalam satu transaksi atomik (`NFR-S7`). | 
| **FR-VKPM-08** (`T-07`: Pencatatan & tinjauan keberatan) | `KeberatanWebController` | `KeberatanService` | `KeberatanKeputusanRepository`, `KeputusanKelayakanRepository` | Mencatat keberatan (`KEBERATAN_DIAJUKAN`). Jika hasil tinjauan `DIUBAH`, sistem membuat record keputusan baru dan menonaktifkan flag `is_aktif` keputusan lama tanpa menghapusnya. | 
| **FR-VKPM-09** (`T-08`: Masa berlaku & verifikasi ulang) | `MasaBerlakuWebController` & `MasaBerlakuScheduler` | `MasaBerlakuService` | `KeputusanKelayakanRepository`, `PengaturanMasaBerlakuRepository` | Menghitung `tanggal_berakhir` (`tanggal_keputusan + lama_berlaku_bulan`), menampilkan daftar jatuh tempo (default H-30), dan otomatis mengubah status lewat tanggal menjadi `PERLU_VERIFIKASI_ULANG`. | 
| **FR-VKPM-10** (Daftar, pencarian & rekap internal) | `RekapWebController` | `RekapInternalService` | `PemohonVerifikasiRepository` | Filter berdasarkan nama, wilayah, status, asnaf, dan rentang tanggal. Hasil otomatis dibatasi cakupan wilayah peran pengguna. | 

### 5.5 Modul M6 & M7: Peran, Catatan Akses, dan Layanan Data Antarsubsistem

| Kebutuhan | Controller | Service | Repository / Komponen | Catatan Implementasi | 
| ----- | ----- | ----- | ----- | ----- | 
| **FR-VKPM-11** (Peran, hak akses wilayah & catatan akses) | `AdminAkunController`, `LogAksesController` | `AkunManajemenService`, `AuditAksesService` | `PenggunaAkunRepository`, `LogAksesDataRepository` | Kelola akun Google & peran oleh `ADMIN`. `AccessAuditAspect` mencatat setiap akses ke profil/survei pemohon secara *append-only*. | 
| **FR-VKPM-12** (`T-09`: Layanan data Kelompok 9 & 12) | `IntegrasiKelompok9Controller`, `IntegrasiKelompok12Controller` | `IntegrasiService` | `PemohonVerifikasiRepository`, `PendampingWilayahCacheRepository` | Menyediakan status kelayakan ke Kelompok 9 (`IF-03`), menerima data pemohon/wilayah (`IF-01`, `IF-02`), dan menyediakan rekap anonim per asnaf & wilayah ke Kelompok 12 (`IF-04`). | 

## 6. Keamanan, Autentikasi, dan Kepatuhan UU PDP

### 6.1 Autentikasi Staf dengan Akun Google + TOTP (`FR Umum 1`, `NFR-S1`, `STD-04`)

Sesuai ketentuan SRS, aplikasi tidak menyimpan kata sandi pengguna. Proses autentikasi berlangsung dalam dua tahap berurutan:

1. **Tahap 1 — Google OAuth2 / OIDC (`IF-05`):** Staf menekan *"Masuk dengan akun Google"*. Setelah Google memverifikasi identitas, sistem memeriksa klaim `email` pada tabel `pengguna_akun`. Jika akun tidak terdaftar atau `status_aktif = false`, sesi dibatalkan.

2. **Tahap 2 — Verifikasi TOTP 6 Digit (`RFC 6238`):**

   * Jika `totp_aktif = false` (login pertama kali), pengguna diarahkan ke layar pendaftaran TOTP untuk memindai QR Code pada aplikasi autentikator (Google Authenticator / Authy) dan mengonfirmasi 1 kode valid.

   * Jika `totp_aktif = true`, pengguna wajib memasukkan 6 angka TOTP pada layar login.

   * Setelah TOTP valid, `TotpVerificationFilter` memberikan otoritas penuh peran pengguna dengan batas masa sesi **8 jam** (`server.servlet.session.timeout=8h`, `NFR-S1`).

   * Apabila kode TOTP salah atau akun tidak aktif, sistem menampilkan pesan generik: *"Akun atau kode verifikasi tidak valid."* tanpa membocorkan bagian mana yang gagal.

### 6.2 Otorisasi Berbasis Peran dan Wilayah (`DC-04`, `NFR-S2`)

| Peran (`peran`) | Hak Akses Fungsional | Cakupan Data Wilayah | 
| ----- | ----- | ----- | 
| `PENDAMPING` | Melihat daftar tugas survei (`M1`), mencatat hasil survei & foto online/offline (`M2`), melihat rekap tugasnya (`M5`) | **Terbatas:** Hanya pemohon yang ditugaskan kepadanya dan berada dalam wilayah pendampingan aktif (dari cache Kelompok 9). Akses ke pemohon lain langsung ditolak `403 Forbidden`. | 
| `PETUGAS_VERIFIKASI` | Menugaskan survei (`M1`), memeriksa kelengkapan hasil survei (`M2`), melakukan penilaian kriteria & penggolongan asnaf (`M3`), mencatat keberatan (`M4`), pencarian & rekap (`M5`) | Seluruh wilayah BMTZ (menunggu konfirmasi akhir BMTZ sesuai SRS 1.5). | 
| `PIHAK_BERWENANG` | Mengelola & menerbitkan versi kriteria (`M3`), menetapkan keputusan layak/tidak layak (`M4`), meninjau keberatan (`M4`), mengatur masa berlaku (`M5`), melihat rekap (`M5`) | Seluruh wilayah BMTZ. | 
| `ADMIN` | Mengelola akun Google & peran (`M6`), melihat catatan akses (`M6`) | Administrasi sistem (tidak mengubah data penilaian/keputusan). | 

### 6.3 Perlindungan Penyimpanan Luring di Perangkat (`FR-VKPM-03`, `NFR-S10`)

Untuk memastikan hasil survei dan foto yang tersimpan sementara di ponsel pendamping tetap aman saat perangkat berpindah tangan atau hilang:

1. Payload survei dan blob foto di *IndexedDB* dienkripsi menggunakan kunci simetris **Web Crypto API (AES-GCM 256-bit)** yang diturunkan dari token sesi aktif pendamping di memori peramban.

2. Apabila pendamping melakukan *logout* atau akun dinonaktifkan, kunci di memori dihapus sehingga data lokal tidak dapat didekripsi tanpa login ulang (`NFR-S10`).

3. Segera setelah `POST /api/v1/survei/sync` mengembalikan status `200 OK` atau `201 Created`, entri terkait di *IndexedDB* langsung dihapus secara permanen dari perangkat.

### 6.4 Perlindungan Media Foto & Kepatuhan UU PDP (`STD-01`, `NFR-S3`)

1. **Izin Eksplisit Wajib (`FR-VKPM-02`):** Foto tempat tinggal hanya diterima apabila `izin_foto = true`. Baik antarmuka klien, validasi *Service*, maupun *trigger/constraint* basis data menolak penyimpanan berkas foto jika izin tidak dicentang.

2. **Isolasi Direktori Berkas:** Foto disimpan di luar *web root* (`/var/bmtz/uploads/survei/{tahun}/{bulan}/{uuid}.jpg|png`) dengan nama berkas acak UUID untuk mencegah *path traversal* dan tebakan URL. Akses foto hanya dilayani melalui `FotoSurveiController` yang memeriksa peran dan wilayah pemohon terlebih dahulu.

3. **Catatan Akses Tidak Dapat Diubah (`FR-VKPM-11`):** Setiap pembacaan detail profil, hasil survei, foto, atau penilaian pemohon memicu pencatatan ke `log_akses_data`. Peran basis data aplikasi (`bmtz_app`) hanya diberi hak `SELECT` dan `INSERT` pada tabel tersebut (`REVOKE UPDATE, DELETE ON log_akses_data`).

4. **Minimasi Data ke Pihak Luar (`FR-VKPM-12`):** *Endpoint* rekap untuk Kelompok 12 (`IF-04`) hanya mengembalikan agregasi hitungan per kode wilayah dan golongan asnaf tanpa menyertakan nama, NIK, alamat, atau foto pemohon.

5. **Penggunaan Data Sintetis (`DC-05`, `AS-08`):** Seluruh pengembangan dan pengujian memakai data sintetis hingga perjanjian pemrosesan data dan NDA ditandatangani BMTZ.

### 6.5 Pengelolaan Rahasia & Observabilitas (`NFR-S4`)

* Seluruh rahasia (`DB_PASSWORD`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `API_KEY_KELOMPOK_9`, `API_KEY_KELOMPOK_12`) disuntikkan melalui variabel lingkungan (`.env` lokal yang masuk `.gitignore`, atau *Docker/CI secret*).

* Pipeline CI/CD menyertakan pemindai rahasia (*Gitleaks* / *TruffleHog*) untuk menjamin `NFR-S4` terpenuhi.

* Setiap permintaan HTTP/REST melewati `CorrelationIdFilter` yang menyematkan header `X-Correlation-ID` (UUID v4) ke dalam SLF4J MDC untuk keterlacakan log lintas layanan.

## 7. Desain Data Logis (PostgreSQL 17)

### 7.1 Diagram ERD

Seluruh relasi internal menggunakan tipe `UUID` sebagai *Primary Key*. Hubungan dengan subsistem Kelompok 9 hanya menyimpan pengenal eksternal (`external_pemohon_id` dan `email_pendamping`) tanpa *foreign key* lintas subsistem (`DC-03`) \[SRS 3.5\].

```
erDiagram
    REF_WILAYAH ||--o{ PEMOHON_VERIFIKASI : "lokasi"
    REF_WILAYAH ||--o{ PENDAMPING_WILAYAH_CACHE : "cakupan"
    PENGGUNA_AKUN ||--o{ PENUGASAN_SURVEI : "ditugaskan_ke"
    PEMOHON_VERIFIKASI ||--o{ PENUGASAN_SURVEI : "disurvei"
    PENUGASAN_SURVEI ||--o{ HASIL_SURVEI : "menghasilkan"
    HASIL_SURVEI ||--o{ FOTO_SURVEI : "melampirkan"
    KRITERIA_VERSI ||--o{ KRITERIA_ITEM : "memuat"
    PEMOHON_VERIFIKASI ||--o{ PENILAIAN_KELAYAKAN : "dinilai"
    HASIL_SURVEI ||--o{ PENILAIAN_KELAYAKAN : "dasar_survei"
    KRITERIA_VERSI ||--o{ PENILAIAN_KELAYAKAN : "mengacu_versi"
    PENILAIAN_KELAYAKAN ||--o{ PENILAIAN_DETAIL : "rincian"
    KRITERIA_ITEM ||--o{ PENILAIAN_DETAIL : "item"
    PEMOHON_VERIFIKASI ||--o{ KEPUTUSAN_KELAYAKAN : "diputuskan"
    PENILAIAN_KELAYAKAN ||--o{ KEPUTUSAN_KELAYAKAN : "dasar_nilai"
    KEPUTUSAN_KELAYAKAN ||--o{ KEBERATAN_KEPUTUSAN : "diajukan_keberatan"
    PENGGUNA_AKUN ||--o{ LOG_AKSES_DATA : "mengakses"
    PEMOHON_VERIFIKASI ||--o{ LOG_AKSES_DATA : "data_diakses"

    REF_WILAYAH {
        varchar kode_wilayah PK "Kode Kemendagri tanpa titik, mis. 3201052001"
        varchar nama_wilayah
        varchar tingkat "PROVINSI, KABKOTA, KECAMATAN, KELURAHAN"
    }

    PENGGUNA_AKUN {
        uuid id PK
        varchar email_google UK
        varchar nama_lengkap
        varchar peran "PENDAMPING, PETUGAS_VERIFIKASI, PIHAK_BERWENANG, ADMIN"
        varchar totp_secret
        boolean totp_aktif
        boolean status_aktif
        timestamptz dibuat_pada
    }

    PENDAMPING_WILAYAH_CACHE {
        uuid id PK
        varchar email_pendamping "Referensi logis ke Kelompok 9 (tanpa FK)"
        varchar kode_wilayah FK
        date berlaku_mulai
        date berlaku_sampai
        timestamptz disinkron_pada
    }

    PEMOHON_VERIFIKASI {
        uuid id PK
        varchar external_pemohon_id UK "ID pemohon dari Kelompok 9 (tanpa FK)"
        varchar nama_pemohon
        text alamat
        varchar kode_wilayah FK
        varchar kategori_pengajuan
        boolean is_data_ganda
        boolean persetujuan_data
        varchar status_verifikasi
        int siklus_ke
        timestamptz diperbarui_pada
    }

    PENUGASAN_SURVEI {
        uuid id PK
        uuid pemohon_id FK
        uuid pendamping_id FK
        uuid ditugaskan_oleh FK
        date tanggal_kunjungan
        varchar catatan
        varchar status_tugas "AKTIF, DIGANTI, SELESAI"
        timestamptz dibuat_pada
    }

    HASIL_SURVEI {
        uuid id PK
        uuid penugasan_id FK
        uuid client_submission_id UK "Idempotency key untuk sync luring"
        date tanggal_kunjungan
        varchar orang_ditemui
        varchar status_tempat_tinggal
        varchar kondisi_sosial_ekonomi
        varchar catatan_pendamping
        boolean izin_foto
        varchar status_kelengkapan "DRAF, MENUNGGU_PERIKSA, DIKEMBALIKAN, LENGKAP"
        varchar catatan_pengembalian
        timestamptz dikirim_pada
    }

    FOTO_SURVEI {
        uuid id PK
        uuid hasil_survei_id FK
        varchar nama_file_asli
        varchar path_penyimpanan
        varchar mime_type "image/jpeg, image/png"
        bigint ukuran_bytes "Maks 5242880 (5 MB)"
        timestamptz diunggah_pada
    }

    KRITERIA_VERSI {
        uuid id PK
        int nomor_versi UK
        varchar status_versi "DRAF, BERLAKU, ARSIP"
        uuid diterbitkan_oleh FK
        timestamptz diterbitkan_pada
    }

    KRITERIA_ITEM {
        uuid id PK
        uuid versi_id FK
        varchar kode
        varchar uraian
        boolean wajib_dinilai
    }

    PENILAIAN_KELAYAKAN {
        uuid id PK
        uuid pemohon_id FK
        uuid hasil_survei_id FK
        uuid versi_kriteria_id FK
        uuid penilai_id FK
        varchar catatan_penilai
        varchar sumber_dana "ZAKAT, INFAK, SEDEKAH"
        varchar golongan_asnaf "8 golongan asnaf (nullable jika non-zakat)"
        varchar dasar_asnaf
        timestamptz dinilai_pada
    }

    PENILAIAN_DETAIL {
        uuid id PK
        uuid penilaian_id FK
        uuid kriteria_item_id FK
        varchar hasil "MEMENUHI, TIDAK_MEMENUHI, TIDAK_DAPAT_DINILAI"
    }

    KEPUTUSAN_KELAYAKAN {
        uuid id PK
        uuid pemohon_id FK
        uuid penilaian_id FK
        varchar putusan "LAYAK, TIDAK_LAYAK"
        varchar kategori_bantuan
        varchar dasar_keputusan
        uuid pemutus_id FK
        date tanggal_keputusan
        int lama_berlaku_bulan "1..60"
        date tanggal_berakhir
        boolean is_aktif "False jika diganti keputusan baru"
        timestamptz dibuat_pada
    }

    KEBERATAN_KEPUTUSAN {
        uuid id PK
        uuid keputusan_id FK
        date tanggal_diterima
        varchar diterima_melalui "KANTOR, TELEPON, PESAN, LAIN"
        varchar alasan_keberatan
        uuid dicatat_oleh FK
        uuid peninjau_id FK
        varchar hasil_tinjauan "DIPERTAHANKAN, DIUBAH"
        timestamptz ditinjau_pada
    }

    LOG_AKSES_DATA {
        bigserial id PK
        uuid pengguna_id FK
        uuid pemohon_id FK
        varchar aksi
        timestamptz waktu_akses
    }

```

*(Catatan: Selain entitas di atas, terdapat tabel konfigurasi tunggal `pengaturan_masa_berlaku` berisi `lama_berlaku_default_bulan` \[default 12\] dan `peringatan_jatuh_tempo_hari` \[default 30\] sesuai `FR-VKPM-09`).*

### 7.2 Migrasi Skema (Flyway)

| Versi Skrip | Isi Migrasi | 
| ----- | ----- | 
| `V1__init_schema.sql` | Seluruh tabel inti, *check constraints*, *unique constraints* (`client_submission_id`, `(versi_id, kode)`), serta indeks performa. | 
| `V2__audit_permissions.sql` | Pengaturan izin *append-only* pada `log_akses_data` (`REVOKE UPDATE, DELETE`) dan tabel `pengaturan_masa_berlaku`. | 
| `V3__ref_wilayah_kemendagri.sql` | Data referensi kode wilayah administrasi Kementerian Dalam Negeri (`STD-03`). | 
| `R__seed_sintetis.sql` | Data uji sintetis (akun staf contoh, pemohon sintetis, kriteria contoh) yang hanya aktif pada profil Spring `synthetic` (`DC-05`). | 

### 7.3 State Machine Status Pemohon (`3.9.2 SRS`)

```
stateDiagram-v2
    [*] --> MenungguPenugasan : Data pemohon diterima dari Kelompok 9 (IF-01)
    MenungguPenugasan --> PerluWilayahPendamping : Tidak ada pendamping aktif di wilayah pemohon
    PerluWilayahPendamping --> Ditugaskan : Wilayah pendamping diperbarui & ditugaskan
    MenungguPenugasan --> Ditugaskan : Petugas menugaskan survei (FR-VKPM-01)
    Ditugaskan --> Ditugaskan : Hasil survei dikembalikan karena tidak lengkap
    Ditugaskan --> SurveiSelesai : Petugas menyatakan hasil survei lengkap (FR-VKPM-02)
    SurveiSelesai --> Dinilai : Petugas menyimpan penilaian & golongan asnaf (FR-VKPM-05, 06)
    Dinilai --> Layak : Pihak berwenang memutuskan Layak (FR-VKPM-07)
    Dinilai --> TidakLayak : Pihak berwenang memutuskan Tidak Layak (FR-VKPM-07)
    Layak --> KeberatanDiajukan : Keberatan dicatat (FR-VKPM-08)
    TidakLayak --> KeberatanDiajukan : Keberatan dicatat (FR-VKPM-08)
    KeberatanDiajukan --> Layak : Putusan dipertahankan / diubah menjadi Layak
    KeberatanDiajukan --> TidakLayak : Putusan dipertahankan / diubah menjadi Tidak Layak
    Layak --> PerluVerifikasiUlang : Melewati tanggal berakhir masa berlaku (FR-VKPM-09)
    PerluVerifikasiUlang --> Ditugaskan : Petugas menugaskan survei ulang (siklus + 1)

```

## 8. Kontrak Integrasi REST

### 8.1 Prinsip Integrasi (`DC-02`, `DC-03`, `FR-VKPM-12`)

* **REST Maturity Level 2:** URI berbasis *resource*, metode HTTP semantik (`GET`, `POST`, `PUT`), dan kode status HTTP standar (`200`, `201`, `400`, `401`, `403`, `404`, `409`, `422`).

* **Format Pertukaran & Keamanan:** JSON (`application/json`) dan `multipart/form-data` (khusus unggah foto sinkronisasi survei) di atas HTTPS.

* **Autentikasi Antarsubsistem:** Menggunakan header `Authorization: Bearer <service-token>` yang diverifikasi terhadap token terdaftar milik Kelompok 9 atau Kelompok 12.

* **Standar Galat:** Menggunakan **RFC 7807 Problem Details** (`application/problem+json`) disertai `X-Correlation-ID`.

### 8.2 Daftar Endpoint REST API

| Metode | URI | Pihak Pemanggil | ID IF | Fungsi | Status Sukses | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| `POST` | `/api/v1/integrasi/pemohon` | Kelompok 9 | `IF-01` | Menerima calon penerima manfaat yang datanya sudah lengkap dari Kelompok 9 | `201 Created` / `200 OK` | 
| `PUT` | `/api/v1/integrasi/wilayah-pendamping` | Kelompok 9 | `IF-02` | Menyinkronkan daftar wilayah pendampingan per pendamping beserta masa berlakunya | `200 OK` | 
| `GET` | `/api/v1/integrasi/status-kelayakan/{externalPemohonId}` | Kelompok 9 | `IF-03` | Mengambil status kelayakan terakhir, tanggal keputusan, kategori, asnaf, dan masa berlaku | `200 OK` | 
| `GET` | `/api/v1/integrasi/rekap-transparansi` | Kelompok 12 | `IF-04` | Mengambil rekap jumlah penerima `LAYAK` per golongan 8 asnaf dan kode wilayah Kemendagri (**tanpa PII**) | `200 OK` | 
| `POST` | `/api/v1/survei/sync` | Klien Pendamping (Luring) | Internal | Mengirimkan hasil survei dan lampiran foto yang tertahan di perangkat saat koneksi pulih | `201 Created` / `200 OK` (idempoten) | 

### 8.3 Contoh Kontrak Payload

#### A. Respons `GET /api/v1/integrasi/status-kelayakan/{externalPemohonId}` (`IF-03` untuk Kelompok 9)

```
{
  "externalPemohonId": "PM-2026-00142",
  "statusKelayakan": "LAYAK",
  "tanggalKeputusan": "2026-11-25",
  "kategoriBantuan": "Pendidikan",
  "sumberDana": "ZAKAT",
  "golonganAsnaf": "MISKIN",
  "berlakuMulai": "2026-11-25",
  "berlakuSampai": "2027-11-25",
  "diperbaruiPada": "2026-11-25T14:20:10Z"
}

```

#### B. Respons `GET /api/v1/integrasi/rekap-transparansi?periode=2026-11` (`IF-04` untuk Kelompok 12 — Tanpa Identitas)

```
{
  "periode": "2026-11",
  "waktuPembaruan": "2026-12-03T09:00:00Z",
  "rekap": [
    {
      "kodeWilayah": "3201052001",
      "namaWilayah": "Desa Babakan Madang",
      "golonganAsnaf": "MISKIN",
      "jumlahPenerimaLayak": 14
    },
    {
      "kodeWilayah": "3201052001",
      "namaWilayah": "Desa Babakan Madang",
      "golonganAsnaf": "FAKIR",
      "jumlahPenerimaLayak": 6
    }
  ]
}

```

## 9. Konfigurasi Deployment (Docker dan Docker Compose)

### 9.1 Dockerfile Multi-Stage

```
# Tahap 1: Build executable JAR menggunakan Maven
FROM maven:3.9.9-eclipse-temurin-21-alpine AS build
WORKDIR /build
COPY pom.xml .
RUN mvn -q -B dependency:go-offline
COPY src ./src
RUN mvn -q -B -DskipTests package

# Tahap 2: Runtime image JRE ringan dengan pengguna non-root
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
RUN addgroup -S bmtz && adduser -S bmtz -G bmtz \
 && mkdir -p /var/bmtz/uploads/survei \
 && chown -R bmtz:bmtz /var/bmtz
COPY --from=build /build/target/*.jar /app/app.jar
USER bmtz
EXPOSE 8080
ENTRYPOINT ["java", "-XX:MaxRAMPercentage=75", "-jar", "/app/app.jar"]

```

### 9.2 `docker-compose.yml`

```
name: bmtz-k10-vkpm

services:
  postgres:
    image: postgres:17-alpine
    container_name: k10-vkpm-db
    restart: unless-stopped
    environment:
      POSTGRES_DB: ${DB_NAME:-bmtz_vkpm}
      POSTGRES_USER: ${DB_USER:-bmtz_user}
      POSTGRES_PASSWORD: ${DB_PASSWORD:?DB_PASSWORD wajib diisi di .env}
    volumes:
      - pgdata_vkpm:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - vkpm_backend

  app:
    build:
      context: .
      dockerfile: Dockerfile
    image: bmtz/k10-verifikasi-kelayakan:0.1.0
    container_name: k10-vkpm-app
    restart: unless-stopped
    depends_on:
      postgres:
        condition: service_healthy
    env_file:
      - .env
    environment:
      SPRING_PROFILES_ACTIVE: ${SPRING_PROFILES_ACTIVE:-prod}
      SPRING_DATASOURCE_URL: jdbc:postgresql://postgres:5432/${DB_NAME:-bmtz_vkpm}
      SPRING_DATASOURCE_USERNAME: ${DB_USER:-bmtz_user}
      SPRING_DATASOURCE_PASSWORD: ${DB_PASSWORD}
      APP_UPLOAD_DIR: /var/bmtz/uploads/survei
    ports:
      - "8080:8080"
    volumes:
      - survei_uploads:/var/bmtz/uploads/survei
    networks:
      - vkpm_backend

volumes:
  pgdata_vkpm:
  survei_uploads:

networks:
  vkpm_backend:

```

### 9.3 Berkas `.env.example` dan Cara Menjalankan

File `.env.example` (dikomit ke Git, sedangkan `.env` wajib di-`.gitignore`):

```
SPRING_PROFILES_ACTIVE=synthetic
DB_NAME=bmtz_vkpm
DB_USER=bmtz_user
DB_PASSWORD=ganti-dengan-password-kuat
GOOGLE_CLIENT_ID=ganti-dengan-google-client-id
GOOGLE_CLIENT_SECRET=ganti-dengan-google-client-secret
API_KEY_KELOMPOK_9=ganti-dengan-token-integrasi-k9
API_KEY_KELOMPOK_12=ganti-dengan-token-integrasi-k12

```

Perintah menjalankan lingkungan:

```
cp .env.example .env
docker compose up -d --build
docker compose ps

```

* Antarmuka Web VKPM: `http://localhost:8080`

* Dokumentasi Kontrak OpenAPI: `http://localhost:8080/swagger-ui.html`

## 10. Strategi Verifikasi dan Kesiapan Audit RC-1 dan RC-2

### 10.1 Jenis Pengujian

| Jenis Pengujian | Alat / Framework | Cakupan Verifikasi | 
| ----- | ----- | ----- | 
| Unit Test | JUnit 5 & Mockito | Logika validasi izin foto, pembatasan wilayah penugasan, transisi status, kalkulasi masa berlaku (`TS-VKPM-01` s.d. `12`). | 
| Integration Test DB | Testcontainers (`postgres:17-alpine`) | Migrasi Flyway, *unique constraint* idempotensi `client_submission_id`, transaksi atomik keputusan (`NFR-S7`), dan proteksi *append-only* `log_akses_data`. | 
| Web & Security Test | Spring `MockMvc` + Spring Security Test | Login Google + TOTP (`FR Umum 1`), akses lintas wilayah oleh pendamping menghasilkan `403 Forbidden` (`NFR-S2`), validasi form input. | 
| Architecture Test | ArchUnit | Memastikan lapisan `controller` tidak memanggil `repository` secara langsung (`DC-01`) dan tidak ada ketergantungan sirkular antarmodul. | 
| Offline & Sync Test | Playwright / Uji Browser Ponsel | Simulasi memutus jaringan (*Offline mode*), mengisi survei + 3 foto (`NFR-U3`), memulihkan jaringan, dan memastikan pengiriman tunggal serta penghapusan cache lokal (`NFR-S6`, `NFR-S10`). | 
| Contract API Test | Spring `MockMvc` + OpenAPI Validator | Memverifikasi struktur respons `IF-03` (Kelompok 9) dan `IF-04` (Kelompok 12 tidak mengandung PII). | 

### 10.2 Daftar Periksa Audit RC-1 (Tinjauan Arsitektur)

* \[x\] Posisi subsistem Kelompok 10 di antara Kelompok 9 dan Kelompok 12 terpetakan jelas (Bab 2).

* \[x\] Seluruh bagian SRS yang berstatus `[DUGAAN]`, `[USULAN]`, dan `MENUNGGU DATA` direkonsiliasi di Bab 0.

* \[x\] Diagram arsitektur berlapis dan diagram sistem (Mermaid) selaras dengan sketsa *Traditional Web App* (Bab 3).

* \[x\] *Tech stack* (Java Spring Boot, Thymeleaf, PostgreSQL 17, Maven, Docker) terdokumentasi beserta rasionalisasinya (Bab 4).

* \[x\] Pemetaan seluruh kebutuhan `Must` (`FR Umum 1–4` dan `FR-VKPM-01` s.d. `12`) ke komponen arsitektur lengkap (Bab 5).

* \[x\] Rancangan ERD PostgreSQL 17 bebas dari *foreign key* lintas subsistem (`DC-03`) dan mendukung *versioning* kriteria serta riwayat keputusan (Bab 7).

### 10.3 Daftar Periksa Audit RC-2 (Bukti Implementasi)

* \[ \] `docker compose up -d --build` berjalan mulus dari klon repositori bersih (`NFR-S8`).

* \[ \] Migrasi Flyway V1–V3 berjalan tanpa error pada PostgreSQL 17.

* \[ \] Seluruh pengujian otomatis (JUnit, Testcontainers, ArchUnit) lulus.

* \[ \] Demonstrasi sinkronisasi survei luring (20 hasil survei dan 60 foto sesuai `NFR-S6`) berjalan tanpa duplikasi data.

* \[ \] Pemindai rahasia memastikan tidak ada kredensial atau berkas `.env` pada riwayat Git (`NFR-S4`).

## 11. Keputusan Arsitektur (ADR), Risiko, dan Pertanyaan Terbuka

### 11.1 Ringkasan Architecture Decision Records (ADR)

| ID | Keputusan Arsitektur | Status | Rasionalisasi Singkat | 
| ----- | ----- | ----- | ----- | 
| **ADR-001** | *Layered Modular Monolith* dengan Spring Boot + Thymeleaf SSR | Diterima | Memenuhi `DC-01`, memudahkan penegakan otorisasi wilayah terpusat (`DC-04`), dan efisien untuk tim kecil. | 
| **ADR-002** | PostgreSQL 17 dengan migrasi skema Flyway | Diterima | Menjamin integritas relasional, transaksi atomik (`NFR-S7`), dan reproduktibilitas skema (`NFR-S8`). | 
| **ADR-003** | *Hybrid SSR + Service Worker & IndexedDB* terenkripsi untuk modul survei | Diterima | Memenuhi kebutuhan kerja luring pendamping (`FR-VKPM-03`, `DC-06`) dan perlindungan data lokal (`NFR-S10`) tanpa aplikasi native terpisah. | 
| **ADR-004** | Autentikasi dua tahap: Google OAuth2/OIDC + TOTP 6 digit (RFC 6238) | Diterima | Memenuhi `FR Umum 1`, `NFR-S1`, dan `STD-04` tanpa menyimpan kata sandi staf di database lokal. | 
| **ADR-005** | *Immutable Versioned Criteria* & *Soft-Deactivation* Keputusan | Diterima | Mengantisipasi `AS-02` dan menjamin penilaian/keputusan lama tetap dapat diaudit saat aturan atau status berubah (`FR-VKPM-04`, `08`). | 
| **ADR-006** | Kontrak integrasi REST JSON dengan *Idempotency Key* (`UUID`) | Perlu konfirmasi | Menjamin komunikasi aman dengan Kelompok 9 & 12 (`DC-03`) serta mencegah duplikasi saat sinkronisasi luring (`NFR-S6`). | 

### 11.2 Daftar Risiko Teknis dan Mitigasi

| No. | Risiko | Dampak | Kemungkinan | Mitigasi Arsitektural | 
| ----- | ----- | ----- | ----- | ----- | 
| RK-01 | Kriteria kelayakan tertulis dari BMTZ terlambat diserahkan (`AS-02`) | Tinggi | Tinggi | Kriteria disimpan sebagai data dinamis berversi di database (`FR-VKPM-04`), bukan di-hardcode. | 
| RK-02 | Kontrak API dengan Kelompok 9 dan 12 berubah menjelang integrasi (`AS-01`) | Tinggi | Sedang | Mengisolasi lapisan integrasi pada paket `module.integrasi` + menyediakan *mock/stub* data sintetis. | 
| RK-03 | Koneksi internet terputus di tengah unggah banyak foto survei | Tinggi | Tinggi | Pemecahan pengiriman per satu hasil survei dengan `client_submission_id` unik sehingga gagal kirim cukup diulang pada item yang gagal. | 
| RK-04 | Kapasitas penyimpanan peramban ponsel (*IndexedDB*) terbatas saat menampung banyak foto | Sedang | Sedang | Batas maksimal 5 foto $\times$ 5 MB (`NFR-P4`) divalidasi di klien sebelum masuk antrean, dan cache langsung dihapus setelah sinkronisasi sukses (`NFR-S10`). | 
| RK-05 | Keterbatasan waktu pengembangan gelombang Go-Live 2 | Tinggi | Sedang | Memprioritaskan 11 FR berlabel `Must` (`FR-VKPM-01`..`09`, `11`, `12`) sebelum mengerjakan `FR-VKPM-10` (`Should`). | 

### 11.3 Pertanyaan Terbuka untuk Keputusan

| Kode | Pertanyaan Terbuka | Pihak Terkait | Dampak ke Arsitektur | 
| ----- | ----- | ----- | ----- | 
| Q-SAD-01 | Apakah daftar kriteria kelayakan tertulis final dan acuan delapan asnaf BMTZ sudah tersedia? | BA, Narasumber BMTZ | Pengisian data awal `kriteria_versi` (Bab 5.3, Bab 7.1). | 
| Q-SAD-02 | Berapa lama masa berlaku status `Layak` dan batas waktu pengajuan keberatan yang resmi berlaku di BMTZ? | BA, Narasumber BMTZ | Nilai awal pada tabel `pengaturan_masa_berlaku` dan validasi keberatan (Bab 5.4). | 
| Q-SAD-03 | Apakah skema payload JSON untuk `IF-01`, `IF-02`, `IF-03`, dan `IF-04` di Bab 8 sudah disepakati bersama Kelompok 9 dan Kelompok 12? | Kelompok 9, Kelompok 12, Tim 4 | Finalisasi `openapi/vkpm-openapi.yaml` (Bab 8). | 
| Q-SAD-04 | Siapa pemilik implementasi modul tampilan bersama (`FR Umum 1–4`) pada aplikasi gabungan seluruh kelompok? | Tim 4 Pendamping, Koordinator Proyek | Integrasi rute login dan menu navigasi lintas modul (`AS-04`). | 
| Q-SAD-05 | Apakah perjanjian pemrosesan data dan NDA sudah ditandatangani BMTZ sebelum pengujian dengan data riil? | PM, Narasumber BMTZ | Peralihan profil aplikasi dari `synthetic` ke `prod` (`DC-05`, `AS-08`). | 

## 12. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penulis | 
| ----- | ----- | ----- | ----- | 
| 0.1 | 3 Desember 2026 | Penyusunan draf awal SAD Kelompok 10 (Bab 0 sampai Bab 12) berdasarkan `SRS_Verifikasi_Kelayakan_Penerima_Manfaat_v2.0.docx` dan ketetapan *tech stack* proyek BMTZ. | Mutiara Adinda | 
