# Audit "AI slop": Portofolio Iksan Maulana

*Analisis oleh Claude Opus 5.5 (High) via Antigravity CLI, 9 Desember 2026 ~22:40 WIB.*
*Bahan: `~/workspace/portfolio-website/dist/index.html` (v3.7, 3.229 baris), screenshot desktop full-page, screenshot mobile full-page, dan ketiga skill antislop (`antislop`, `antislop-ui`, `antislop-copywriting`).*
*Catatan: kalimat pengganti di bawah hanya memakai fakta yang sudah ada di HTML. Kalau sebuah kalimat butuh fakta baru, tertulis `[isi: ...]` — bagian itu harus diisi Iksan sendiri, jangan dikarang.*

Saya membaca seluruh `dist/index.html` (3.229 baris), dua screenshot (dipotong per bagian supaya detailnya terbaca), dan ketiga rubrik. Yang bagus cuma satu hal, dan itu penting: beberapa detail di halaman ini terasa ditulis manusia, seperti "diminta langsung sama wali kelas", "jadwal 210 pertemuan", "setiap bagian endingnya voting, penonton yang menentukan lanjutannya", dan screenshot asli KelasX/SKB 25. Em dash juga tidak ada sama sekali. Selebihnya di bawah.

---

## Temuan (dari yang paling parah)

### 1. [STRUKTUR + COPY] Empat fakta yang sama diulang tujuh kali
- **Masalah:** Isi halaman sebenarnya cuma empat fakta: KelasX/23 siswa, SKB 25/187 siswa, LIFEOS, dan BayangkanAja. Keempatnya diulang di hampir setiap section. Angka 23 muncul 5 kali dan 187 muncul 4 kali.
- **Bukti:**
  - Hero: "KelasX dipakai 23 teman sekelas setiap hari. Website sekolah saya dipakai 187 siswa."
  - Subjudul Tentang: "teman sekelas, satu sekolah, sampai penonton YouTube"
  - Bio Tentang: "KelasX, dipakai 23 teman sekelas setiap hari… Website SKB 25, dipakai 187 siswa… LIFEOS… BayangkanAja"
  - Pengalaman: "KelasX & SKB 25, website kelas & website resmi sekolah"
  - Statistik: "187 siswa SKB 25 + 23 siswa KelasX"
  - Subjudul Karya: "KelasX paling ramai, dipakai 23 teman sekelas setiap hari"
  - Lalu kartu proyek mengulang lagi.
  - "Saya tes semuanya di HP sampai rapi" (hero) juga diulang di bio: "lalu saya tes sendiri di HP sampai rapi".
- **Kenapa terasa AI:** Ini ciri paling jelas. Template portofolio AI punya slot tetap (Hero, About, Experience, Stats, Projects), lalu AI mengisi setiap slot dengan fakta yang sama karena tidak ada bahan lain. Pembaca manusia sudah sadar di layar ketiga bahwa dia membaca hal yang sama. Melanggar R-05 dan C-3 (section ada karena template, bukan karena konten).
- **Perbaikan konkret:** Setiap fakta cukup punya satu tempat.
  - Hero: ganti dengan *"Saya siswa Kelas X di SKB 25 Jakarta. Saya membuat website untuk kelas saya dan untuk sekolah."*
  - Subjudul Tentang: hapus.
  - Bio: buang daftar proyeknya, ganti dengan hal yang tidak ada di tempat lain: *"Saya mulai membuat website waktu [isi: kejadian nyata yang memicu, misalnya masalah jadwal kelas]. Bagian yang paling saya suka: [isi]. Yang masih susah buat saya: [isi]."*
  - Statistik: hapus (lihat #2).
  - Angka 23 dan 187 cukup muncul di kartu proyek masing-masing.

### 2. [COPY] Strip statistik: angka digelembungkan, kemungkinan besar dihitung dobel
- **Masalah:** Ada empat angka besar yang tidak tahan diperiksa.
- **Bukti (`.stats-strip`, section Tentang):**
  - "210+ Pengguna / 187 siswa SKB 25 + 23 siswa KelasX". 187 + 23 = 210 pas, jadi tanda "+" tidak ada isinya. Lebih parah: menurut hero sendiri, KelasX adalah kelas Iksan di SKB 25. Jadi 23 siswa itu hampir pasti sudah termasuk dalam 187.
  - Kartu SKB 25 menulis "**buat** 187 siswa", tapi hero dan bio menulis "**dipakai** 187 siswa". Jumlah siswa terdaftar tidak sama dengan jumlah pengguna.
  - "10+ Teknologi dipakai". Isinya Git, GitHub, Vercel, Vite (alat, bukan keahlian), dan Python yang ditandai "lagi dipelajari".
  - "4 Proyek selesai" menghitung channel YouTube yang masih berjalan.
- **Kenapa terasa AI:** Baris empat angka besar dengan "+" adalah pola "Hero + fake stats" (R-05). Angka yang tidak tahan diperiksa jatuh ke R-17, R-38, dan C-5. Recruiter yang menjumlah 187 + 23 akan langsung curiga ke seluruh halaman.
- **Perbaikan konkret:** Hapus `.stats-strip`. Kalau tetap mau ada angka, cukup satu kalimat di kartu KelasX: *"Dipakai 23 siswa kelas saya setiap hari."* Di kartu SKB 25, pakai kata yang jujur: *"untuk 187 siswa Paket A, B, dan C"*. Jangan tulis "dipakai 187 siswa" kecuali ada data kunjungan.

### 3. [DESAIN] Kostum terminal dan trio font default AI
- **Masalah:** Hero dibuat seperti layar terminal, dan semua font yang dipakai adalah font default model AI.
- **Bukti:**
  - Google Fonts memuat `Inter` + `Space Grotesk` + `JetBrains Mono`.
  - Hero memakai `.hero-typewriter-row`: prefix `&gt;` oranye, teks mono yang diketik-hapus, dan `.hero-typewriter-cursor` berkedip tanpa henti.
  - Label huruf kapital mono dengan tracking lebar: `.contact-card-label` ("EMAIL", "LOKASI", "STATUS", `letter-spacing: 0.08em`), `.live-badge` "LIVE", `.poster-tag` "WEB DEV".
- **Kenapa terasa AI:** R-06 menyebut ketiga font ini satu per satu sebagai pilihan default AI. Prompt `>` plus kursor berkedip adalah kostum "saya developer" yang muncul di ribuan portofolio buatan AI. Tidak ada alasan tertulis kenapa Iksan butuh tiga font.
- **Perbaikan konkret:**
  - Pakai satu keluarga font dengan alasan. Contoh: *Plus Jakarta Sans* untuk semua teks, dengan alasan "dirancang untuk identitas kota Jakarta, cocok dengan SKB 25 Jakarta".
  - Buang JetBrains Mono, kecuali untuk teks domain (`kelasx.my.id`).
  - Ganti typewriter dengan satu baris statis: *"Web developer dan pembuat channel BayangkanAja"*.
  - Label kontak pakai huruf biasa: "Email", bukan "EMAIL".

### 4. [DESAIN] Kulit "dev portfolio" bawaan: langit malam, navy-ungu, glass di 6 elemen, glow oranye
- **Masalah:** Tren visual ditumpuk tanpa alasan tertulis.
- **Bukti:**
  - Latar `#050510` (hitam kebiruan-ungu) + `<canvas id="starfield">` dengan bintang berkedip.
  - Permukaan kartu memakai gradient navy: `linear-gradient(145deg, rgba(16, 24, 46, 0.72)…)` di `.about-bio-card`, `.timeline-card`, `.project-card`, `.contact-form-card`.
  - Teks utama `#F0F0FF` dan muted `#C0C0DC`, keduanya berwarna lavender.
  - Sisa warna Tailwind: `#dbeafe` (tombol sekunder), `#cbd5e1`, `#e2e8f0`.
  - `backdrop-filter` ada di **6** elemen: navbar, drawer mobile, `.btn-secondary`, `.portfolio-tablist`, `.project-preview-mockup`, `.contact-card`.
  - Glow oranye di `.btn-primary`, `.portfolio-tab[aria-selected]`, `.form-submit-btn`, dan kartu lanyard (`0 0 38px rgba(255,122,0,0.14)`).
- **Kenapa terasa AI:** Ini persis "Trend-Stacking" di rubrik.
  - Dark mode tanpa alasan brand (R-21).
  - Background dekoratif (R-07).
  - Glassmorphism melewati batas 1-2 elemen (R-10).
  - Glow di tombol, tab, dan kartu sekaligus (R-13), shadow di semua kartu (R-12).
  - Komentar CSS bilang "Biru/ungu generik dihapus (R-01, R-29)", padahal semua warna netralnya masih biru-ungu. Oranye brand-nya tidak masalah; yang membuatnya terlihat generik adalah latarnya.
- **Perbaikan konkret:**
  - Hapus canvas starfield, atau tulis satu baris alasan yang benar-benar nyambung ke Iksan. Kalau tidak bisa ditulis, hapus.
  - Ganti `--col-bg` ke netral `#0f0f0f` dan permukaan ke solid `#181818` + border 1px, tanpa gradient.
  - `backdrop-filter` cukup di navbar.
  - Hapus `box-shadow` oranye di tombol dan tab. Biarkan warna oranye solid yang bekerja.
  - Ganti `#dbeafe`, `#cbd5e1`, `#e2e8f0` dengan `var(--col-white)` atau `var(--col-muted)`.

### 5. [DESAIN] Preview proyek: titik jendela palsu, "LIVE" di semua kartu, dua preview kosong
- **Masalah:** Bingkai browser palsu dipasang di semua kartu, dan dua kartu tidak punya gambar sama sekali.
- **Bukti:**
  - Semua kartu punya `.project-window-dots` (tiga titik ala macOS) dan label "LIVE", termasuk BayangkanAja yang berupa channel YouTube. Di YouTube, "LIVE" dibaca sebagai siaran langsung.
  - Preview LIFEOS dan BayangkanAja (`.project-preview-mockup`) hanya kotak gelap kosong setinggi 196px dengan chip domain dan ikon. Di screenshot mobile terlihat jelas sebagai area hitam kosong.
- **Kenapa terasa AI:** Titik jendela adalah kostum "Fake Terminal/Window" (R-05). Kotak kosong sebagai gambar produk adalah pola "Skeleton Preview as Product Shot" di Part 1. Label status yang ditempel di semua kartu, termasuk yang statusnya salah, melanggar R-09.
- **Perbaikan konkret:**
  - Hapus `.project-window-dots` dan "LIVE" dari semua kartu.
  - LIFEOS: pasang screenshot asli halaman utamanya, seperti yang sudah dilakukan untuk KelasX dan SKB 25.
  - BayangkanAja: pasang thumbnail asli "Part 3 Pulau Kosong".
  - Kalau tetap mau penanda live, tulis domainnya sebagai teks biasa di bawah judul: *"kelasx.my.id"*.

### 6. [COPY] Kalimat hero dan subjudul Tentang: ritme staccato, reveal dengan titik dua, rentang palsu
- **Masalah:** Ritmenya mekanis, dan ada satu klaim yang salah logika.
- **Bukti:**
  - Hero: "Kelas X di SKB 25, Jakarta. KelasX dipakai 23 teman sekelas setiap hari. Website sekolah saya dipakai 187 siswa. Saya tes semuanya di HP sampai rapi." Empat kalimat pendek dengan panjang yang hampir sama. Kalimat pertama tanpa subjek. "Kelas X" dan "KelasX" bersebelahan sehingga membingungkan. "Saya tes semuanya di HP" terdengar seperti syarat prompt ("pastikan mobile-friendly") yang dijadikan prestasi.
  - Subjudul Tentang: "Website-nya dipakai orang beneran: teman sekelas, satu sekolah, sampai penonton YouTube." Ada reveal setelah titik dua, rule of three, dan rentang palsu "…sampai…". Penonton YouTube juga tidak memakai *website* siapa pun. Kata "orang beneran" terdengar defensif, seolah ada yang menuduh palsu.
- **Kenapa terasa AI:** Ini masuk Staccato Drama, Deferred Subject/Teaser Reveal, Rule of Three, dan False Ranges (R-02: "text must feel natural and human").
- **Perbaikan konkret:**
  - Hero: *"Saya siswa Kelas X di SKB 25 Jakarta. Saya membuat website kelas saya, KelasX, dan website sekolah yang diminta wali kelas."*
  - Subjudul Tentang: hapus. Ganti judul `<h2>` "Iksan Maulana" (yang mengulang H1) menjadi *"Tentang"*, sama dengan menu navbar.

### 7. [COPY] AI disebut di luar footer, bertentangan dengan keputusan pemilik
- **Masalah:** Pemilik memutuskan AI hanya disebut di footer, tapi AI muncul di tiga tempat lain.
- **Bukti:**
  - Typewriter hero: `roles = ['Web Developer', 'Bikin web bareng AI', 'Content Creator']`.
  - Kartu ID: `.poster-footer-slogan` "Dibangun dengan bantuan AI." (ukuran 0.5rem = 8px, nyaris tidak terbaca).
  - Meta description: "…yang membangun website dengan bantuan AI."
- **Kenapa terasa AI:** Ini bukan pola slop klasik, tapi melanggar arahan pemilik. "Bikin web bareng AI" juga berganti register dari "saya" ke bahasa gaul, sehingga terbaca seperti tagline yang disisipkan.
- **Perbaikan konkret:**
  - Hapus role kedua dari typewriter (atau hapus typewriter-nya, lihat #3).
  - Ganti slogan kartu dengan *"kelasx.my.id · skb25.my.id"*.
  - Meta description: *"Portofolio Iksan Maulana, siswa Kelas X SKB 25 Jakarta: KelasX, website SKB 25, LIFEOS, dan BayangkanAja."*

### 8. [STRUKTUR] Layar pertama menyebut nama 8 kali dan "developer" 5 kali
- **Masalah:** Kartu ID penuh label, tapi informasinya hampir nol.
- **Bukti:**
  - H1 "IKSAN MAULANA".
  - Tali lanyard: "IKSAN MAULANA • IKSAN MAULANA • …" (5 kali).
  - Kartu: `.poster-name-ribbon` "IKSAN MAULANA", `.poster-tag` "WEB DEV", `.poster-headline` "DEVELOPER", `.poster-vertical-role` "WEB DEVELOPER", `.poster-footer-title` "PORTFOLIO".
  - Ditambah typewriter "Web Developer".
- **Kenapa terasa AI:** AI mengisi setiap slot dekoratif dengan label paling aman. Konsep lanyard boleh tetap dipakai kalau itu bagian dari struktur alfari yang diminta, tapi isinya generik (R-20: tukar namanya, kartunya tetap sama).
- **Perbaikan konkret:**
  - Tali: *"SKB 25 JAKARTA • KELAS X • SKB 25 JAKARTA • KELAS X"*.
  - Headline kartu: *"IKSAN"*.
  - Hapus "WEB DEV" dan "WEB DEVELOPER" vertikal.
  - Footer kartu: domain asli (lihat #7).

### 9. [COPY] Klise "satu tempat" dan klaim berlebihan "semuanya live dan dipakai"
- **Bukti:**
  - KelasX: "semuanya di satu tempat dan dipakai setiap hari."
  - LIFEOS: "Satu tempat, supaya tidak tercecer di banyak aplikasi."
  - Subjudul Karya: "Empat proyek, semuanya live dan dipakai." Padahal LIFEOS hanya dipakai Iksan sendiri, dan channel YouTube bukan "live".
- **Kenapa terasa AI:** "All in one place" adalah value proposition template, dan di halaman ini muncul dua kali. Klaim menyeluruh "semuanya" tanpa bukti melanggar R-16 dan C-5.
- **Perbaikan konkret:**
  - KelasX: *"Website kelas untuk 23 teman sekelas: jadwal, pengumuman, kas, dan AI chat untuk tanya tugas."*
  - LIFEOS: *"Aplikasi yang saya pakai sendiri untuk mencatat rutinitas, target belajar, catatan, dan progres kerja."*
  - Subjudul Karya: *"Dua website untuk kelas dan sekolah, satu aplikasi pribadi, dan satu channel YouTube."*

### 10. [STRUKTUR] Section Pengalaman meniru template LinkedIn
- **Bukti:** Ada judul jabatan "Web Developer" dan "Content Creator". Ketiga kartu (termasuk Pendidikan) bertanggal sama: "2025 sampai sekarang". Setiap kolom timeline hanya berisi 1-2 entri, dengan ikon garis dalam kotak.
- **Kenapa terasa AI:** Proyek sekolah diubah jadi "jabatan" supaya slot Experience terisi. Timeline dengan satu entri bukan timeline (C-3).
- **Perbaikan konkret:** Gabungkan Pendidikan dan Pengalaman jadi satu linimasa nyata dengan bulan:
  - *"[bulan] 2025: masuk Paket C di SKB 25."*
  - *"[bulan] 2025: KelasX online."*
  - *"[bulan] 2025: wali kelas minta dibuatkan website SKB 25."*
  - *"[bulan] 2025: Part 1 Pulau Kosong tayang."*

  Bulannya diisi Iksan.

### 11. [COPY + STRUKTUR] Tag proyek menyalin deskripsi, tab Teknologi jadi dinding logo
- **Bukti:**
  - Deskripsi KelasX "Jadwal, pengumuman, kas, sampai AI chat" langsung diikuti tag "Jadwal / Pengumuman / Kas / AI Chat". Kartu SKB 25 dan BayangkanAja juga begitu ("Pengumuman / Jadwal / Struktur / Prestasi", "YouTube / Shorts / Video Panjang").
  - Tab "Teknologi" berisi 12 logo yang digambar ulang (ikon Supabase berupa petir hijau `#10b981`, Vite ungu-kuning tiruan) tanpa kaitan ke proyek mana pun.
- **Kenapa terasa AI:** Tag yang mengulang kalimat di atasnya hanyalah pengisi ruang. Dinding logo adalah template portofolio AI yang tidak membuktikan apa-apa (R-14, R-04).
- **Perbaikan konkret:** Ganti tag dengan stack asli per proyek, misalnya `[isi: stack KelasX, mis. React + Supabase kalau benar]`. Setelah itu tab "Teknologi" dan judul "Karya & Teknologi" bisa dihapus; judul cukup *"Proyek"*.

### 12. [STRUKTUR] View-source membongkar semuanya: komentar mengutip aturan antislop dan debug tertinggal
- **Bukti:**
  - 12 komentar CSS mengutip nomor aturan, misalnya `/* Statistik: satu strip datar, bukan 4 kartu identik (R-14). */`, `/* Variasi ritme: header About rata kiri, sisanya rata tengah (R-05). */`, `/* Label LIVE datar, tanpa dot berdenyut dan tanpa pill (R-09, R-13). */`.
  - Komentar template berbahasa Inggris: "Floating Glass Pill Navbar", "Interactive Physics Lanyard Card", "Inject capped fling velocity on release", "Panel 1: 4 Projects ONLY".
  - Penanda "(v3.5)".
  - `window.__lanyardDebug` tertinggal di produksi.
- **Kenapa terasa AI:** Portofolio web developer pasti di-view-source oleh orang teknis. Komentar yang mengutip "R-14" adalah jejak agen AI yang sedang menjalankan rubrik, bukan catatan siswa. Ini juga membuktikan bahwa variasi seperti "header About rata kiri" ditambahkan demi lolos aturan, bukan karena kebutuhan desain.
- **Perbaikan konkret:** Hapus semua komentar `(R-xx)` dan `(v3.5)`, serta kedua baris `window.__lanyardDebug`. Kalau perlu komentar, tulis sendiri dalam bahasa Iksan, misalnya `/* kartu lanyard bisa ditarik */`.

### 13. [STRUKTUR + DESAIN] Ritme section seragam, dan jarak kosong 192px di mobile
- **Bukti:**
  - Karya, Musik, dan Hubungi Saya memakai pola yang sama: `.section-header` rata tengah, judul + satu kalimat subjudul + grid kartu.
  - `.section-block { padding: 96px 0 }` tanpa media query, jadi di mobile jarak antar-section 192px. Terlihat di screenshot mobile sebagai pita hitam kosong sebelum "Karya & Teknologi", "Musik", dan "Hubungi Saya".
  - Musik: "Lagu favorit saya." Subjudul tiga kata yang tidak menambah apa pun. Section ini juga tidak ada di navbar dan scrollspy, jadi saat membaca Musik, menu yang menyala justru "Proyek".
- **Kenapa terasa AI:** Uniform Section Rhythm dan Uniform Spacing (R-05). Section Musik sebenarnya hal paling personal di halaman, tapi dikemas sama persis dengan section lain.
- **Perbaikan konkret:**
  - Tambahkan `@media (max-width: 640px) { .section-block { padding: 56px 0; } }`.
  - Musik dibuat strip kecil rata kiri tanpa judul besar, dengan satu kalimat: *"Yang sering saya putar [isi: kapan, misal: waktu mengerjakan KelasX]: Lalu Biru (Eleanor Whisper) dan Panasea (rumahsakit)."*
  - Kontak dibuat rata kiri.

### 14. [STRUKTUR + COPY] Kontak versi template: trio kartu, form redundan, instruksi saling bertabrakan
- **Bukti:**
  - Kartu "Email / Lokasi: Jakarta, Indonesia / Status: Terbuka untuk proyek & magang" (status pakai ikon jam).
  - Subjudul: "Email saya di bawah, biasanya saya balas cepat."
  - Kalimat berikutnya: "Isi form di sebelah, nanti langsung kebuka aplikasi email…". Di mobile, form ada di bawah, bukan di sebelah.
  - Form-nya hanya membuka `mailto:`, sama persis dengan link email dan tombol "Salin" di atasnya.
  - Link GitHub/Instagram/YouTube muncul tiga kali (ikon hero, grid kontak, footer).
  - Placeholder "Misal: Kolaborasi Website".
- **Kenapa terasa AI:** Ini paket kontak bawaan template, di mana setiap bagian ada karena template punya slot itu (C-3). "Biasanya saya balas cepat" adalah klaim yang tidak bisa diperiksa (R-16).
- **Perbaikan konkret:**
  - Subjudul: *"Mau dibuatkan website untuk kelas, sekolah, atau usaha kecil? Kirim email ke iksanmaulana5411@gmail.com. Saya juga terbuka untuk magang."*
  - Hapus kalimat "Isi form di sebelah…", kartu Lokasi, kartu Status, dan grid sosial.
  - Pilih satu jalur kontak: kartu email + tombol Salin, **atau** form. Jangan dua-duanya.

### 15. [DESAIN] Semua ikon dari satu set Lucide, dan sebagian tidak relevan
- **Bukti:** Path ikon `m22 7-8.97 5.7a1.94…` (mail), map-pin, clock, graduation-cap, briefcase, code, video, monitor, dan layout-grid di tab semuanya ikon Lucide (garis tipis, ujung bulat). Ikon jam untuk "Status" tidak berhubungan dengan isinya.
- **Kenapa terasa AI:** R-04 menyebut "Lucide-style thin rounded strokes" sebagai tanda impor default.
- **Perbaikan konkret:** Hapus ikon dari judul "Pendidikan"/"Pengalaman", dari kartu kontak, dan dari tab. Label teksnya sudah cukup. Simpan ikon hanya di tempat yang benar-benar membantu, yaitu logo GitHub, Instagram, dan YouTube.

### 16. [DESAIN] Gerakan tanpa henti: foto berganti sendiri tiap 4 detik, typewriter, bintang berkedip
- **Bukti:**
  - `setInterval(toggleMorph, 4000)` pada foto Tentang.
  - Typewriter berulang terus.
  - Starfield berkedip lewat `requestAnimationFrame`.
  - Label "Foto Asli • klik untuk morph". Selama foto masih placeholder, label "Foto Asli" juga ikut tidak benar.
- **Kenapa terasa AI:** R-19 (animasi tanpa tujuan) dan R-39 (gerak lebih dari 5 detik wajib punya tombol jeda). `prefers-reduced-motion` sudah ditangani dan itu bagus, tapi tombol jeda tidak ada. Pergantian foto asli ke avatar kartun adalah gimmick tren, dan "morph" jargon Inggris di UI berbahasa Indonesia.
- **Perbaikan konkret:** Hapus `startMorphTimer()` supaya foto hanya berganti saat diklik. Ganti label menjadi *"Klik untuk lihat versi kartun"*. Bintang dibuat statis tanpa kedip, atau dihapus (lihat #4).

### 17. [DESAIN] 19 nilai border-radius tanpa sistem, plus logo "IksanDev."
- **Bukti:**
  - Radius 2, 3, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18, 22, 24, 28, 50%, dan 999px (8 kali, termasuk navbar, link navbar, toggle).
  - Brand navbar: monogram "IM" mono dalam kotak oranye transparan + "IksanDev." dengan titik.
- **Kenapa terasa AI:** R-11 (radius tanpa sistem). "NamaDev." dengan monogram mono adalah logo bawaan AI. Kalau Iksan tidak pernah meminta logo ini, melanggar R-23.
- **Perbaikan konkret:**
  - Tetapkan tiga radius: `8px` (tag, input, tombol), `16px` (kartu), `50%` (foto bulat).
  - Bentuk pill navbar boleh dipertahankan kalau memang meniru alfari.
  - Brand cukup teks *"Iksan Maulana"* tanpa kotak "IM", kecuali Iksan sendiri yang membuat logonya.

### 18. [COPY] Register tidak konsisten dengan keputusan "saya"
- **Bukti:**
  - LIFEOS: "mengatur **hariku** sendiri" (bentuk aku).
  - "dipakai orang **beneran**", "nanti langsung **kebuka** aplikasi email di HP atau **laptopmu**", "**buat** 187 siswa".
- **Kenapa terasa AI:** Ini temuan ringan. Campuran register justru sering tanda tulisan manusia, tapi "hariku" jelas bertabrakan dengan keputusan pemilik.
- **Perbaikan konkret:** Ganti "hariku" menjadi *"hari saya"*. Ungkapan santai yang hidup seperti "sama wali kelas" boleh tetap, karena itu suara Iksan.

### 19. [DESAIN] Detail mobile yang belum rapi
- **Bukti:**
  - Email pecah di tengah kata: "iksanmaulana5411@gmai / l.com" (screenshot mobile, `word-break: break-word`).
  - Slogan kartu ID berukuran 8px.
  - Di screenshot mobile, artwork Musik rusak: teks alt "Artwork album Lalu Biru - Single" tumpah, dan judul serta nama artis tidak terlihat. *Kemungkinan artefak screenshot (CDN `mzstatic.com` tidak terjangkau saat capture), perlu verifikasi di browser live.* Tetap saja, kartu tidak punya cadangan kalau CDN gagal.
- **Perbaikan konkret:**
  - Tulis `iksanmaulana5411@<wbr>gmail.com` supaya baris hanya patah setelah "@".
  - Hapus slogan 8px (lihat #7).
  - Simpan artwork di `assets/` milik sendiri, jangan hotlink ke Apple.

### Catatan (bukan temuan utama): area kosong raksasa di screenshot desktop
Kemungkinan besar artefak screenshot, perlu verifikasi di browser live. Buktinya dari kode:
- `.hero-section { min-height: 100svh }`. Kalau alat capture menyetel tinggi viewport 5400px, hero ikut setinggi 5400px dengan isi di tengah. Itu persis yang terlihat: seluruh screenshot desktop hanya berisi hero.
- Tidak ada animasi scroll sama sekali di HTML: tidak ada `IntersectionObserver`, tidak ada class reveal atau `opacity: 0` untuk section.
- Tali lanyard yang "melayang" juga berasal dari batas `topReach` 260px.

Artinya, section lain di desktop **tidak terlihat** di screenshot. Penilaian desktop di luar hero di atas berdasarkan CSS saja. Ambil ulang screenshot dengan viewport 1440×900 dan scroll-stitch.

---

## 5 Perbaikan Prioritas Utama

1. **Satu fakta, satu tempat.** Hapus strip statistik (210+ itu kemungkinan dihitung dobel), hapus subjudul Tentang, ganti bio dengan cerita yang tidak ada di tempat lain, dan simpan angka 23/187 hanya di kartu proyek. Ini satu-satunya perubahan yang paling menurunkan kesan "template AI yang diisi ulang".
2. **Lepas kostum terminal dan font default.** Buang typewriter `>` dan kursor berkedip, ganti Inter + Space Grotesk + JetBrains Mono dengan satu font yang alasannya ditulis, dan ubah label EMAIL/LIVE jadi huruf biasa.
3. **Pasang gambar asli di semua kartu proyek.** Screenshot LIFEOS, thumbnail Pulau Kosong untuk BayangkanAja, lalu hapus titik jendela palsu dan label "LIVE" (yang salah arti di kartu YouTube).
4. **Tulis ulang copy inti dengan kalimat di atas,** yaitu hero, subjudul Karya, KelasX, dan LIFEOS. Sekaligus buang sebutan AI dari typewriter, kartu ID, dan meta description supaya sesuai keputusan pemilik.
5. **Kupas lapisan efek dan bersihkan source.** Hapus starfield, glow oranye, dan glass di 5 dari 6 elemen. Netralkan warna navy. Kecilkan padding section mobile ke 56px. Hapus semua komentar `(R-xx)`, `(v3.5)`, dan `window.__lanyardDebug` sebelum ada yang membuka view-source.
