#!/usr/bin/env python3
"""Perbaikan portofolio v4.0 berdasarkan audit Opus. Fase A: semua kecuali preview LIFEOS."""
import re, sys

PATH = "/home/hatch/workspace/portfolio-website/dist/index.html"
with open(PATH, encoding="utf-8") as f:
    s = f.read()

fails = []
def rep(old, new, expect=1, label=""):
    global s
    n = s.count(old)
    if n != expect:
        fails.append(f"{label or old[:60]!r}: ditemukan {n}, harap {expect}")
        return
    s = s.replace(old, new)

# ---------- HEAD ----------
rep('<meta name="theme-color" content="#050510" />',
    '<meta name="theme-color" content="#0f0f0f" />', 1, "theme-color")
rep("fill='%23050510'", "fill='%230f0f0f'", 1, "favicon bg")
rep("fill='%23F0F0FF'", "fill='%23F5F5F5'", 1, "favicon text")
rep('content="Portofolio Iksan Maulana, Web Developer, siswa SKB 25 Jakarta yang membangun website dengan bantuan AI."',
    'content="Portofolio Iksan Maulana, siswa Kelas X SKB 25 Jakarta: KelasX, website SKB 25, LIFEOS, dan BayangkanAja."', 1, "meta desc")
rep('href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700;800&display=swap"',
    'href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap"', 1, "fonts link")

# ---------- :root ----------
rep("""    :root {
      --col-bg: #050510;
      --col-bg2: #07071a;
      --col-surface: rgba(12, 18, 36, 0.78);
      --col-surface-solid: #0b1122;
      /* Satu aksen: oranye brand Iksan (BayangkanAja). Biru/ungu generik dihapus (R-01, R-29). */
      --col-accent: #FF7A00;
      --col-accent-light: #FF9E45;
      --col-accent-pale: #FFB37A;
      --col-white: #F0F0FF;
      --col-muted: #C0C0DC;
      --col-dim: #8A8FA8;
      --col-border: rgba(255, 255, 255, 0.08);
      --col-border-strong: rgba(255, 255, 255, 0.16);
      --font-display: 'Space Grotesk', system-ui, -apple-system, sans-serif;
      --font-body: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
    }""",
"""    :root {
      --col-bg: #0f0f0f;
      --col-bg2: #141414;
      --col-surface: #181818;
      --col-surface-solid: #181818;
      /* Satu aksen: oranye brand Iksan (BayangkanAja). */
      --col-accent: #FF7A00;
      --col-accent-light: #FF9E45;
      --col-accent-pale: #FFB37A;
      --col-white: #F5F5F5;
      --col-muted: #A3A3A3;
      --col-dim: #737373;
      --col-border: rgba(255, 255, 255, 0.08);
      --col-border-strong: rgba(255, 255, 255, 0.16);
      --font-display: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      --font-body: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      --font-mono: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
    }""", 1, ":root")

rep("    ::-webkit-scrollbar-track {\n      background: #04040e;\n    }",
    "    ::-webkit-scrollbar-track {\n      background: #0f0f0f;\n    }", 1, "scrollbar")

# ---------- Hapus starfield + ambient CSS ----------
rep("""    /* Langit malam: satu starfield canvas saja. Orb dan meteor dihapus,
       tumpukan efek ambient tanpa tujuan adalah pola slop (R-01, R-13, R-19). */
    .ambient-backdrop {
      position: fixed;
      inset: 0;
      z-index: 0;
      pointer-events: none;
      overflow: hidden;
      background: var(--col-bg);
    }

    #starfield {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
      pointer-events: none;
    }

""", "", 1, "starfield css")

# ---------- Navbar ----------
rep("      background: rgba(11, 16, 32, 0.68);", "      background: rgba(15, 15, 15, 0.68);", 1, "navbar pill bg")
rep("      background: rgba(7, 11, 24, 0.84);", "      background: rgba(15, 15, 15, 0.84);", 1, "navbar scrolled bg")
rep("""    .navbar-brand-mark {
      position: relative;
      width: 28px;
      height: 28px;
      border-radius: 9px;
      display: grid;
      place-items: center;
      background: rgba(255, 122, 0, 0.16);
      border: 1px solid rgba(255, 158, 69, 0.45);
      color: var(--col-accent-pale);
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
    }

""", "", 1, "brand mark css")
rep("      color: rgba(240, 240, 255, 0.74);", "      color: rgba(245, 245, 245, 0.74);", 1, "navbar link color")
rep("""      background: rgba(9, 13, 28, 0.92);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);""",
    """      background: rgba(15, 15, 15, 0.95);""", 1, "drawer bg")

# ---------- Section block: padding mobile ----------
rep("""    .section-block {
      padding: 96px 0;
      position: relative;
    }
""",
"""    .section-block {
      padding: 96px 0;
      position: relative;
    }

    @media (max-width: 640px) {
      .section-block {
        padding: 56px 0;
      }
    }
""", 1, "section mobile padding")

# ---------- Typewriter CSS -> .hero-role ----------
rep("""    .hero-typewriter-row {
      display: inline-flex;
      align-items: center;
      min-height: 36px;
      margin-bottom: 18px;
      font-family: var(--font-mono);
      font-size: clamp(1rem, 2vw, 1.25rem);
      font-weight: 600;
      color: var(--col-accent-light);
    }

    .hero-typewriter-prefix {
      color: var(--col-accent);
      margin-right: 8px;
    }

    .hero-typewriter-cursor {
      display: inline-block;
      width: 2.5px;
      height: 1.15em;
      margin-left: 4px;
      background: var(--col-accent);
      border-radius: 2px;
      animation: cursor-blink 0.9s step-end infinite;
    }

    @keyframes cursor-blink {
      0%, 50% { opacity: 1; }
      51%, 100% { opacity: 0; }
    }
""",
"""    .hero-role {
      margin: 0 0 18px;
      font-size: clamp(1rem, 2vw, 1.25rem);
      font-weight: 600;
      color: var(--col-white);
    }
""", 1, "typewriter css")

# ---------- Tombol ----------
rep("""    .btn-primary {
      /* Satu aksen oranye, solid tanpa gradient; teks gelap demi kontras (R-25). */
      background: var(--col-accent);
      color: #1a0e00;
      box-shadow: 0 8px 24px rgba(255, 122, 0, 0.28);
    }

    .btn-primary:hover {
      transform: translateY(-2px);
      background: var(--col-accent-light);
      box-shadow: 0 12px 30px rgba(255, 122, 0, 0.38);
    }""",
"""    .btn-primary {
      background: var(--col-accent);
      color: #1a0e00;
    }

    .btn-primary:hover {
      transform: translateY(-2px);
      background: var(--col-accent-light);
    }""", 1, "btn-primary glow")
rep("""    .btn-secondary {
      background: rgba(255, 255, 255, 0.04);
      border-color: rgba(255, 255, 255, 0.14);
      color: #dbeafe;
      backdrop-filter: blur(8px);
    }""",
"""    .btn-secondary {
      background: rgba(255, 255, 255, 0.04);
      border-color: rgba(255, 255, 255, 0.14);
      color: var(--col-white);
    }""", 1, "btn-secondary")

# ---------- Lanyard ----------
rep("""      background: linear-gradient(155deg, #171b27 0%, #0b0d14 60%, #151926 100%);
      border: 1px solid rgba(255, 255, 255, 0.16);
      box-shadow:
        0 26px 60px rgba(0, 0, 0, 0.68),
        0 0 38px rgba(255, 122, 0, 0.14),
        inset 0 1px 0 rgba(255, 255, 255, 0.22);""",
"""      background: #181818;
      border: 1px solid rgba(255, 255, 255, 0.16);
      box-shadow:
        0 26px 60px rgba(0, 0, 0, 0.68),
        inset 0 1px 0 rgba(255, 255, 255, 0.22);""", 1, "lanyard card bg")
rep("""      box-shadow:
        0 34px 72px rgba(0, 0, 0, 0.78),
        0 0 46px rgba(255, 122, 0, 0.22),
        inset 0 1px 0 rgba(255, 255, 255, 0.28);""",
"""      box-shadow:
        0 34px 72px rgba(0, 0, 0, 0.78),
        inset 0 1px 0 rgba(255, 255, 255, 0.28);""", 1, "lanyard dragging glow")
rep("      background: #050510;\n      border: 1px solid rgba(255, 255, 255, 0.18);",
    "      background: #0f0f0f;\n      border: 1px solid rgba(255, 255, 255, 0.18);", 1, "slot hole")
rep("""    .poster-tag {
      display: inline-block;
      padding: 2px 7px;
      background: #141824;
      color: #f4efe4;
      font-family: var(--font-mono);
      font-size: 0.6rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      border-radius: 3px;
    }

""", "", 1, "poster-tag css")
rep("""    .poster-vertical-role {
      writing-mode: vertical-rl;
      transform: rotate(180deg);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: var(--font-display);
      font-size: 0.88rem;
      font-weight: 800;
      letter-spacing: 0.06em;
      color: #141824;
      text-transform: uppercase;
      border-left: 1.5px solid rgba(20, 24, 36, 0.2);
      padding-left: 3px;
    }

""", "", 1, "poster-vertical-role css")
rep("      grid-template-columns: 1fr 26px;", "      grid-template-columns: 1fr;", 1, "poster grid")
rep("""    .poster-footer-slogan {
      font-family: var(--font-mono);
      font-size: 0.5rem;
      color: #a8b4cc;
      text-align: right;
      line-height: 1.25;
      max-width: 112px;
    }""",
"""    .poster-footer-slogan {
      font-family: var(--font-display);
      font-size: 0.62rem;
      color: #a8b4cc;
      text-align: right;
      line-height: 1.25;
      max-width: 150px;
    }""", 1, "poster slogan css")

# ---------- About ----------
rep("""    .about-morph-caption {
      position: relative;
      z-index: 3;
      margin-top: 14px;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 13px;
      border-radius: 999px;
      background: rgba(12, 18, 36, 0.82);""",
"""    .about-morph-caption {
      position: relative;
      z-index: 3;
      margin-top: 14px;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 13px;
      border-radius: 999px;
      background: rgba(24, 24, 24, 0.9);""", 1, "morph caption bg")
rep("""    .about-bio-card {
      background: linear-gradient(145deg, rgba(16, 24, 46, 0.72), rgba(7, 11, 26, 0.85));
      border: 1px solid var(--col-border);
      border-radius: 24px;
      padding: clamp(22px, 3vw, 34px);
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05);
    }""",
"""    .about-bio-card {
      background: #181818;
      border: 1px solid var(--col-border);
      border-radius: 24px;
      padding: clamp(22px, 3vw, 34px);
    }""", 1, "bio card")
rep("""      background: linear-gradient(135deg, rgba(18, 27, 44, 0.85), rgba(10, 16, 30, 0.88));
      border: 1px solid var(--col-border);
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05);""",
"""      background: #181818;
      border: 1px solid var(--col-border);""", 1, "timeline card")

# ---------- Hapus CSS stats-strip ----------
rep("""    /* Statistik: satu strip datar, bukan 4 kartu identik (R-14).
       Angka 210+ yang oranye karena itu bukti pemakaian nyata. */
    .stats-strip {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      border: 1px solid var(--col-border);
      border-radius: 18px;
      background: var(--col-surface-solid);
      overflow: hidden;
    }

    .stat-cell {
      padding: 22px 20px 20px;
    }

    .stat-cell + .stat-cell {
      border-left: 1px solid var(--col-border);
    }

    .stat-number {
      display: block;
      font-family: var(--font-display);
      font-size: clamp(1.9rem, 3vw, 2.5rem);
      font-weight: 800;
      letter-spacing: -0.04em;
      line-height: 1;
      color: var(--col-white);
    }

    .stat-number--accent {
      color: var(--col-accent);
    }

    .stat-label {
      display: block;
      margin: 10px 0 4px;
      font-family: var(--font-display);
      font-size: 0.86rem;
      font-weight: 700;
      color: #e2e8f0;
    }

    .stat-desc {
      margin: 0;
      font-size: 0.84rem;
      color: var(--col-dim);
      line-height: 1.45;
    }

""", "", 1, "stats css")
rep("""      .stats-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
      .stat-cell:nth-child(3) {
        border-left: none;
      }
      .stat-cell:nth-child(3),
      .stat-cell:nth-child(4) {
        border-top: 1px solid var(--col-border);
      }
""", "", 1, "stats css 960")
rep("""    @media (max-width: 480px) {
      .stats-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 0;
      }
      .stat-cell {
        padding: 16px;
      }
    }

""", "", 1, "stats css 480")

# ---------- Portfolio ----------
rep("""      background: rgba(12, 18, 36, 0.78);
      border: 1px solid var(--col-border);
      backdrop-filter: blur(12px);""",
"""      background: #181818;
      border: 1px solid var(--col-border);""", 1, "tablist")
rep("""    .portfolio-tab[aria-selected="true"] {
      background: var(--col-accent);
      color: #1a0e00;
      box-shadow: 0 6px 20px rgba(255, 122, 0, 0.3);
    }""",
"""    .portfolio-tab[aria-selected="true"] {
      background: var(--col-accent);
      color: #1a0e00;
    }""", 1, "tab selected glow")
rep("      background: linear-gradient(145deg, rgba(15, 22, 42, 0.9), rgba(7, 11, 26, 0.94));",
    "      background: #181818;", 1, "project card bg")
rep("""    .project-preview--kelasx,
    .project-preview--skb25,
    .project-preview--lifeos,
    .project-preview--bayangkanaja {
      background: #0a0f22;
    }""",
"""    .project-preview--kelasx,
    .project-preview--skb25,
    .project-preview--lifeos,
    .project-preview--bayangkanaja {
      background: #181818;
    }""", 1, "preview bg")
rep("""    .project-window-dots {
      display: inline-flex;
      gap: 6px;
    }

    .project-window-dots span {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.32);
    }

""", "", 1, "window dots css")
rep("""    /* Label LIVE datar, tanpa dot berdenyut dan tanpa pill (R-09, R-13).
       Situsnya memang live, jadi tidak butuh penanda berkedip. */
    .live-badge {
      color: var(--col-muted);
      font-family: var(--font-mono);
      font-size: 0.68rem;
      font-weight: 700;
      letter-spacing: 0.08em;
    }

""", "", 1, "live badge css")
rep("""    .project-preview-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      position: relative;
      z-index: 2;
    }

""", "", 1, "preview top css")
rep("""    .project-preview-top--overlay {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      z-index: 2;
      padding: 12px 16px 22px;
      background: linear-gradient(rgba(5, 8, 20, 0.6), rgba(5, 8, 20, 0));
    }

    .project-preview-top--overlay .live-badge {
      background: rgba(5, 8, 20, 0.72);
      padding: 4px 9px;
      border-radius: 7px;
      color: #f0f0ff;
    }

    .project-preview-top--overlay .project-window-dots span {
      background: rgba(255, 255, 255, 0.9);
      box-shadow: 0 0 0 1px rgba(5, 8, 20, 0.3);
    }

""", "", 1, "preview overlay css")

# Hapus CSS mockup (dipakai kartu LIFEOS/BayangkanAja lama) + tambah .project-domain
rep("""    .project-preview-mockup {
      position: relative;
      z-index: 2;
      display: flex;
      align-items: center;
      gap: 14px;
      margin-top: auto;
      padding: 12px 14px;
      border-radius: 14px;
      background: rgba(5, 8, 20, 0.62);
      border: 1px solid rgba(255, 255, 255, 0.12);
      backdrop-filter: blur(8px);
    }

    .project-preview-icon {
      width: 44px;
      height: 44px;
      border-radius: 12px;
      display: grid;
      place-items: center;
      flex-shrink: 0;
      background: rgba(255, 255, 255, 0.08);
      color: #fff;
    }

    .project-preview-meta {
      min-width: 0;
    }

    .project-preview-domain {
      display: block;
      font-family: var(--font-mono);
      font-size: 0.74rem;
      color: var(--col-white);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .project-preview-tagline {
      display: block;
      font-size: 0.82rem;
      color: var(--col-muted);
    }

""", "", 1, "mockup css")
rep("""    .project-title {
      margin: 0 0 8px;
      font-family: var(--font-display);
      font-size: 1.38rem;
      font-weight: 800;
      color: var(--col-white);
      letter-spacing: -0.02em;
    }
""",
"""    .project-title {
      margin: 0 0 4px;
      font-family: var(--font-display);
      font-size: 1.38rem;
      font-weight: 800;
      color: var(--col-white);
      letter-spacing: -0.02em;
    }

    .project-domain {
      margin: 0 0 10px;
      font-size: 0.88rem;
      font-weight: 600;
      color: var(--col-muted);
    }

    /* Kartu LIFEOS tanpa screenshot: wordmark sederhana, bukan jendela palsu. */
    .project-preview-wordmark {
      position: absolute;
      inset: 0;
      display: grid;
      place-items: center;
      background: #181818;
    }

    .project-preview-wordmark span {
      font-family: var(--font-display);
      font-size: 1.9rem;
      font-weight: 800;
      letter-spacing: 0.14em;
      color: var(--col-white);
    }
""", 1, "project-domain css")
rep("      color: #cbd5e1;", "      color: var(--col-muted);", 1, "project-tag color")
rep("""    .project-preview-img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: top center;
      display: block;
    }
""",
"""    .project-preview-img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: top center;
      display: block;
    }

    .project-preview-img--video {
      object-position: center;
    }
""", 1, "preview img video")

# ---------- Kontak ----------
rep("""      background: rgba(11, 17, 34, 0.8);
      border: 1px solid var(--col-border);
      backdrop-filter: blur(12px);""",
"""      background: #181818;
      border: 1px solid var(--col-border);""", 1, "contact card")
rep("""    .contact-card-label {
      display: block;
      font-family: var(--font-mono);
      font-size: 0.7rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--col-dim);
      margin-bottom: 2px;
    }""",
"""    .contact-card-label {
      display: block;
      font-size: 0.7rem;
      color: var(--col-dim);
      margin-bottom: 2px;
    }""", 1, "contact label")
rep("""      background: linear-gradient(145deg, rgba(15, 22, 42, 0.86), rgba(8, 12, 28, 0.92));
      border: 1px solid var(--col-border);
      box-shadow: 0 20px 48px rgba(0, 0, 0, 0.42);""",
"""      background: #181818;
      border: 1px solid var(--col-border);""", 1, "contact form card")
rep("      background: rgba(5, 5, 16, 0.72);", "      background: #0f0f0f;", 1, "form input bg")
rep("""      box-shadow: 0 10px 28px rgba(255, 122, 0, 0.28);
      transition: transform 0.22s ease, box-shadow 0.22s ease, background 0.22s ease;""",
"""      transition: transform 0.22s ease, background 0.22s ease;""", 1, "submit btn glow")
rep("""    .form-submit-btn:hover {
      transform: translateY(-2px);
      background: var(--col-accent-light);
      box-shadow: 0 14px 34px rgba(255, 122, 0, 0.38);
    }""",
"""    .form-submit-btn:hover {
      transform: translateY(-2px);
      background: var(--col-accent-light);
    }""", 1, "submit btn hover glow")

# ---------- Footer ----------
rep("      background: rgba(5, 5, 16, 0.85);", "      background: #0f0f0f;", 1, "footer bg")

# ---------- Reduced motion: hapus baris typewriter ----------
rep("""    @media (prefers-reduced-motion: reduce) {
      html { scroll-behavior: auto; }
      .hero-typewriter-cursor { animation: none; opacity: 1; }
    }""",
"""    @media (prefers-reduced-motion: reduce) {
      html { scroll-behavior: auto; }
    }""", 1, "reduced motion")

# ---------- Komentar CSS Inggris -> Indonesia / hapus ----------
rep("    /* Floating Pill Navbar */", "", 1, "komen navbar")
rep("    /* Interactive Physics Lanyard Card */", "", 1, "komen lanyard")
rep("    /* Main Page Layer */", "", 1, "komen page layer")
rep("    /* Common Section Chrome */", "", 1, "komen section chrome")
rep("    /* Punch hole & metallic clasp tab at top of card */", "", 1, "komen slot hole")
rep("    /* Subtle vintage paper grain lines */", "", 1, "komen grain")
rep("    /* Hero Section */", "    /* Bagian hero */", 1, "komen hero css")
rep("    /* About Section */", "    /* Bagian Tentang */", 1, "komen about css")
rep("    /* Portfolio Section */", "    /* Bagian Proyek */", 1, "komen portfolio css")
rep("    /* Contact Section */", "    /* Bagian Kontak */", 1, "komen contact css")
rep("    /* Tech Stack Grid */", "    /* Grid teknologi */", 1, "komen tech grid")
rep("    /* Education & Experience */", "    /* Pendidikan & Pengalaman */", 1, "komen edu css")
rep("    /* Hint statis, tanpa pill dan tanpa animasi naik-turun tanpa henti (R-19). */",
    "    /* Petunjuk tarik kartu, statis. */", 1, "komen hint")
rep("    /* Dot menandai state nyata (foto asli vs kartun): tanpa glow (R-13). */",
    "    /* Titik penanda foto asli vs kartun. */", 1, "komen dot")
rep("    /* KelasX jadi unggulan: paling lebar karena paling sering dipakai (R-14). */",
    "    /* KelasX jadi unggulan: paling lebar. */", 1, "komen featured")
rep("    /* Preview disatukan: satu permukaan gelap netral, bukan 4 gradient warna (R-29).\n       Bedanya antar proyek ada di isi dan susunan, bukan warna. */",
    "    /* Preview disatukan: satu permukaan gelap netral. */", 1, "komen preview")
rep("    /* Screenshot asli situs live, bukan mockup (v3.5). */",
    "    /* Screenshot asli situs live, bukan mockup. */", 1, "komen screenshot")
rep("    /* Tautan video kecil di kartu BayangkanAja (v3.5). */",
    "    /* Tautan video kecil di kartu BayangkanAja. */", 1, "komen video links")
rep("    /* Musik Section (v3.5). */", "    /* Bagian Musik. */", 1, "komen musik css")
rep("    /* Tech stack dibuat daftar datar, bukan 12 kartu identik (R-14).\n       Logo tiap teknologi tetap karena itu memang identitasnya. */",
    "    /* Tech stack dibuat daftar datar. */", 1, "komen tech stack")
rep("    /* Catatan jujur di bawah nama, bukan pill badge (R-09). */",
    "    /* Catatan jujur di bawah nama. */", 1, "komen learning note")

# ---------- HTML: canvas + navbar ----------
rep('  <canvas id="starfield" aria-hidden="true"></canvas>\n\n', "", 1, "canvas html")
rep("  <!-- Floating Glass Pill Navbar -->\n", "", 1, "komen navbar html")
rep("""      <a href="#home" class="navbar-brand">
        <span class="navbar-brand-mark">
          IM
        </span>
        <span>IksanDev.</span>
      </a>""",
"""      <a href="#home" class="navbar-brand">Iksan Maulana</a>""", 1, "brand")

# ---------- HTML: hero ----------
rep("    <!-- Hero Section -->", "    <!-- Bagian hero -->", 1, "komen hero html")
rep("          <!-- Left / Below on mobile: Text Content -->\n", "", 1, "komen left")
rep("          <!-- Right / Top on mobile: Interactive Lanyard Card -->\n", "", 1, "komen right")
rep("""            <div class="hero-typewriter-row" aria-live="polite">
              <span class="hero-typewriter-prefix">&gt;</span>
              <span id="typewriterText">Web Developer</span>
              <span class="hero-typewriter-cursor" aria-hidden="true"></span>
            </div>""",
"""            <p class="hero-role">Web developer dan pembuat channel BayangkanAja</p>""", 1, "typewriter html")
rep("              Kelas X di SKB 25, Jakarta. KelasX dipakai 23 teman sekelas setiap hari. Website sekolah saya dipakai 187 siswa. Saya tes semuanya di HP sampai rapi.",
    "              Saya siswa Kelas X di SKB 25 Jakarta. Saya membuat website kelas saya, KelasX, dan website sekolah yang diminta wali kelas.", 1, "hero lead")
rep("                <!-- Outer strap border + main dark strap -->\n", "", 1, "komen strap")
rep("                <!-- Metallic clamp & ring -->\n", "", 1, "komen clasp")
rep('                <text fill="#e2e8f0" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" letter-spacing="1.6" dominant-baseline="central">',
    '                <text fill="#f5f5f5" font-family="Plus Jakarta Sans, sans-serif" font-size="9.5" font-weight="700" letter-spacing="1.6" dominant-baseline="central">', 1, "strap text font")
rep("                    IKSAN MAULANA  •  IKSAN MAULANA  •  IKSAN MAULANA  •  IKSAN MAULANA  •  IKSAN MAULANA",
    "                    SKB 25 JAKARTA • KELAS X • SKB 25 JAKARTA • KELAS X", 1, "strap text")
rep("""                    <div class="poster-top-meta">
                      <span class="poster-tag">WEB DEV</span>
                      <span class="poster-school">SKB 25 • JAKARTA</span>
                    </div>

                    <div class="poster-headline">DEVELOPER</div>""",
"""                    <div class="poster-top-meta">
                      <span class="poster-school">SKB 25 • JAKARTA</span>
                    </div>

                    <div class="poster-headline">IKSAN</div>""", 1, "poster top")
rep("""                      <div class="poster-vertical-role">WEB DEVELOPER</div>
""", "", 1, "poster vertical role")
rep('<span class="poster-footer-slogan">Dibangun dengan bantuan AI.</span>',
    '<span class="poster-footer-slogan">kelasx.my.id · skb25.my.id</span>', 1, "poster slogan")

# ---------- HTML: About ----------
rep("    <!-- About Section -->", "    <!-- Bagian Tentang -->", 1, "komen about html")
rep("""          <h2 class="section-title">Iksan Maulana</h2>
          <p class="section-subtitle">
            Kelas X di SKB 25 Jakarta. Website-nya dipakai orang beneran: teman sekelas, satu sekolah, sampai penonton YouTube.
          </p>""",
"""          <h2 class="section-title">Tentang</h2>""", 1, "about h2")
rep("          <!-- Auto-Morphing Portrait -->\n", "", 1, "komen morph")
rep('aria-label="Foto Iksan Maulana yang berganti otomatis antara foto asli dan avatar kartun. Klik untuk ganti."',
    'aria-label="Foto Iksan Maulana. Klik untuk lihat versi kartun."', 1, "morph aria")
rep('<span id="aboutMorphLabel">Foto Asli • klik untuk morph</span>',
    '<span id="aboutMorphLabel">Klik untuk lihat versi kartun</span>', 1, "morph label html")
rep("""            <p class="about-bio-copy">
              Saya Iksan, siswa Paket C (Kelas X) di SKB 25, Jakarta. Saya membuat website, lalu saya tes sendiri di HP sampai rapi.
            </p>
            <p class="about-bio-copy">
              Yang sudah saya buat: KelasX, dipakai 23 teman sekelas setiap hari untuk jadwal dan tugas. Website SKB 25, dipakai 187 siswa satu sekolah. LIFEOS, saya pakai sendiri untuk mengatur kegiatan. BayangkanAja, channel YouTube saya.
            </p>""",
"""            <p class="about-bio-copy">
              Saya Iksan, siswa Paket C (Kelas X) di SKB 25, Jakarta. Saya membuat website, lalu saya tes sendiri di HP sampai rapi. Website sekolah saya dibuat karena diminta langsung sama wali kelas.
            </p>""", 1, "bio")
rep("        <!-- Education & Experience -->", "        <!-- Pendidikan & Pengalaman -->", 1, "komen edu html")

# ---------- HTML: hapus stats-strip ----------
m = re.search(r"        <!-- Statistik:.*?(\n        </div>)(\n      </div>\n    </section>)", s, re.DOTALL)
if not m:
    fails.append("stats html: blok tidak ketemu")
else:
    s = s[:m.start()] + m.group(2).lstrip("\n") if False else s[:m.start()] + "      </div>\n    </section>" + s[m.end():]
    # m.group(2) sudah "      </div>\n    </section>"; bentuk di atas sudah benar

# ---------- HTML: Portfolio ----------
rep("    <!-- Portfolio Section -->", "    <!-- Bagian Proyek -->", 1, "komen portfolio html")
rep("""          <p class="section-subtitle">
            Empat proyek, semuanya live dan dipakai. KelasX paling ramai, dipakai 23 teman sekelas setiap hari.
          </p>""",
"""          <p class="section-subtitle">
            Dua website untuk kelas dan sekolah, satu aplikasi pribadi, dan satu channel YouTube.
          </p>""", 1, "subjudul karya")
rep("        <!-- Panel 1: 4 Projects ONLY -->\n", "", 1, "komen panel1")
rep("        <!-- Panel 2: Tech Stack (12 items) -->\n", "", 1, "komen panel2")

# KelasX: hapus overlay + domain + deskripsi baru
rep("""                <img class="project-preview-img" src="assets/screenshot-kelasx.jpg" alt="Tampilan Beranda website KelasX" loading="lazy">
                <div class="project-preview-top project-preview-top--overlay">
                  <span class="project-window-dots" aria-hidden="true">
                    <span></span><span></span><span></span>
                  </span>
                  <span class="live-badge">
                    LIVE
                  </span>
                </div>""",
"""                <img class="project-preview-img" src="assets/screenshot-kelasx.jpg" alt="Tampilan Beranda website KelasX" loading="lazy">""", 1, "kelasx overlay")
rep("""                <h3 class="project-title">KelasX</h3>
                <p class="project-desc">
                  Website kelas untuk 23 teman sekelas. Jadwal, pengumuman, kas, sampai AI chat untuk tanya tugas, semuanya di satu tempat dan dipakai setiap hari.
                </p>""",
"""                <h3 class="project-title">KelasX</h3>
                <p class="project-domain">kelasx.my.id</p>
                <p class="project-desc">
                  Website kelas untuk 23 teman sekelas: jadwal, pengumuman, kas, dan AI chat untuk tanya tugas.
                </p>""", 1, "kelasx desc")

# SKB25: hapus overlay + domain
rep("""                <img class="project-preview-img" src="assets/screenshot-skb25.jpg" alt="Tampilan Beranda website SKB 25" loading="lazy">
                <div class="project-preview-top project-preview-top--overlay">
                  <span class="project-window-dots" aria-hidden="true">
                    <span></span><span></span><span></span>
                  </span>
                  <span class="live-badge">
                    LIVE
                  </span>
                </div>""",
"""                <img class="project-preview-img" src="assets/screenshot-skb25.jpg" alt="Tampilan Beranda website SKB 25" loading="lazy">""", 1, "skb25 overlay")
rep("""                <h3 class="project-title">SKB 25</h3>
                <p class="project-desc">""",
"""                <h3 class="project-title">SKB 25</h3>
                <p class="project-domain">skb25.my.id</p>
                <p class="project-desc">""", 1, "skb25 domain")

# LIFEOS: hapus preview mockup + dots/LIVE, deskripsi baru + domain
rep("""              <div class="project-preview project-preview--lifeos">
                <div class="project-preview-top">
                  <span class="project-window-dots" aria-hidden="true">
                    <span></span><span></span><span></span>
                  </span>
                  <span class="live-badge">
                    LIVE
                  </span>
                </div>
                <div class="project-preview-mockup">
                  <div class="project-preview-icon" aria-hidden="true">
                    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F0F0FF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect>
                      <line x1="8" y1="21" x2="16" y2="21"></line>
                      <line x1="12" y1="17" x2="12" y2="21"></line>
                    </svg>
                  </div>
                  <div class="project-preview-meta">
                    <span class="project-preview-domain">lifeos-two-theta.vercel.app</span>
                    <span class="project-preview-tagline">Personal Operating System</span>
                  </div>
                </div>
              </div>""",
"""              <div class="project-preview project-preview--lifeos">
                <div class="project-preview-wordmark"><span>LIFEOS</span></div>
              </div>""", 1, "lifeos preview fallback")
rep("""                <h3 class="project-title">LIFEOS</h3>
                <p class="project-desc">
                  Aplikasi untuk mengatur hariku sendiri: rutinitas, target belajar, catatan, dan progres kerja. Satu tempat, supaya tidak tercecer di banyak aplikasi.
                </p>""",
"""                <h3 class="project-title">LIFEOS</h3>
                <p class="project-domain">lifeos-two-theta.vercel.app</p>
                <p class="project-desc">
                  Aplikasi yang saya pakai sendiri untuk mencatat rutinitas, target belajar, catatan, dan progres kerja.
                </p>""", 1, "lifeos desc")

# BayangkanAja: ganti mockup dengan thumbnail asli
rep("""              <div class="project-preview project-preview--bayangkanaja">
                <div class="project-preview-top">
                  <span class="project-window-dots" aria-hidden="true">
                    <span></span><span></span><span></span>
                  </span>
                  <span class="live-badge">
                    LIVE
                  </span>
                </div>
                <div class="project-preview-mockup">
                  <div class="project-preview-icon" aria-hidden="true">
                    <svg width="24" height="24" viewBox="0 0 24 24" fill="#F0F0FF">
                      <path d="M23.5 6.2a3.01 3.01 0 0 0-2.12-2.13C19.5 3.56 12 3.56 12 3.56s-7.5 0-9.38.51A3.01 3.01 0 0 0 .5 6.2 31.4 31.4 0 0 0 0 12a31.4 31.4 0 0 0 .5 5.8 3.01 3.01 0 0 0 2.12 2.13c1.88.51 9.38.51 9.38.51s7.5 0 9.38-.51a3.01 3.01 0 0 0 2.12-2.13A31.4 31.4 0 0 0 24 12a31.4 31.4 0 0 0-.5-5.8ZM9.6 15.6V8.4l6.27 3.6-6.27 3.6Z"/>
                    </svg>
                  </div>
                  <div class="project-preview-meta">
                    <span class="project-preview-domain">youtube.com/@BayangkanAjaID</span>
                    <span class="project-preview-tagline">Channel YouTube</span>
                  </div>
                </div>
              </div>""",
"""              <div class="project-preview project-preview--bayangkanaja">
                <img class="project-preview-img project-preview-img--video" src="assets/thumbnail-pulau-kosong.jpg" alt="Thumbnail video Part 3 Pulau Kosong" loading="lazy">
              </div>""", 1, "bayangkanaja preview")
rep("""                <h3 class="project-title">BayangkanAja</h3>
                <p class="project-desc">""",
"""                <h3 class="project-title">BayangkanAja</h3>
                <p class="project-domain">YouTube · @BayangkanAjaID</p>
                <p class="project-desc">""", 1, "bayangkanaja domain")

# Tech icons: font JetBrains/Space Grotesk -> Plus Jakarta Sans
rep('font-family="Space Grotesk, sans-serif"', "font-family=\"'Plus Jakarta Sans', sans-serif\"", 2, "tech font SG")
rep('font-family="JetBrains Mono, monospace"', "font-family=\"'Plus Jakarta Sans', sans-serif\"", 2, "tech font JB")

# ---------- HTML: Musik ----------
rep("    <!-- Music Section -->", "    <!-- Bagian Musik -->", 1, "komen musik html")
rep("""        <div class="section-header">
          <h2 class="section-title">Musik</h2>
          <p class="section-subtitle">
            Lagu favorit saya.
          </p>
        </div>""",
"""        <div class="section-header section-header--left">
          <h2 class="section-title">Musik</h2>
          <p class="section-subtitle">
            Yang sering saya putar: Lalu Biru (Eleanor Whisper) dan Panasea (rumahsakit).
          </p>
        </div>""", 1, "musik header")
rep('src="https://is1-ssl.mzstatic.com/image/thumb/Music123/v4/33/68/20/33682093-8cf9-de01-1239-00f492ca5f00/cover.jpg/600x600bb.jpg"',
    'src="assets/artwork-lalu-biru.jpg"', 1, "artwork lalu biru")
rep('src="https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/f8/fc/2f/f8fc2fa8-1035-63c5-d8d3-6678452711d8/575.jpg/600x600bb.jpg"',
    'src="assets/artwork-panasea.jpg"', 1, "artwork panasea")

# ---------- HTML: Kontak ----------
rep("    <!-- Contact Section -->", "    <!-- Bagian Kontak -->", 1, "komen kontak html")
rep("""        <div class="section-header">
          <h2 class="section-title">Hubungi Saya</h2>""",
"""        <div class="section-header section-header--left">
          <h2 class="section-title">Hubungi Saya</h2>""", 1, "kontak header")
rep('<a href="mailto:iksanmaulana5411@gmail.com" class="contact-card-value">iksanmaulana5411@gmail.com</a>',
    '<a href="mailto:iksanmaulana5411@gmail.com" class="contact-card-value">iksanmaulana5411@<wbr>gmail.com</a>', 1, "email wbr")

# ---------- JS: hapus starfield ----------
m = re.search(r"      /\* 1\. Starfield Canvas \*/.*?window\.addEventListener\('resize', initStars\);\n\n", s, re.DOTALL)
if not m:
    fails.append("js starfield: blok tidak ketemu")
else:
    s = s[:m.start()] + s[m.end():]

# ---------- JS: hapus typewriter ----------
m = re.search(r"      /\* 3\. Typewriter Effect \*/.*?setTimeout\(tickTypewriter, 1600\);\n      \}\n\n", s, re.DOTALL)
if not m:
    fails.append("js typewriter: blok tidak ketemu")
else:
    s = s[:m.start()] + s[m.end():]

# ---------- JS: hapus __lanyardDebug ----------
rep("      window.__lanyardDebug = { ...physics };\n\n", "", 1, "debug 1")
m = re.search(r"        window\.__lanyardDebug = \{.*?\n        \};\n\n", s, re.DOTALL)
if not m:
    fails.append("js debug 2: blok tidak ketemu")
else:
    s = s[:m.start()] + s[m.end():]

# ---------- JS: morph timer ----------
rep("      let showingCartoon = false;\n      let morphTimer = null;\n",
    "      let showingCartoon = false;\n", 1, "morphTimer var")
rep("""      function startMorphTimer() {
        if (morphTimer) clearInterval(morphTimer);
        if (!prefersReducedMotion) {
          morphTimer = setInterval(toggleMorph, 4000);
        }
      }

""", "", 1, "startMorphTimer fn")
rep("""        const handleManualMorph = () => {
          toggleMorph();
          startMorphTimer();
        };""",
"""        const handleManualMorph = () => {
          toggleMorph();
        };""", 1, "handleManualMorph")
rep("""        morphBtn.addEventListener('click', handleManualMorph);
        startMorphTimer();
      }""",
"""        morphBtn.addEventListener('click', handleManualMorph);
      }""", 1, "startMorphTimer call")
rep("""        morphLabel.textContent = showingCartoon
          ? 'Avatar Kartun • klik untuk morph'
          : 'Foto Asli • klik untuk morph';""",
"""        morphLabel.textContent = showingCartoon
          ? 'Klik untuk lihat foto asli'
          : 'Klik untuk lihat versi kartun';""", 1, "morph label js")

# ---------- JS: komentar -> Indonesia ----------
rep("      /* 2. Floating Navbar & Active Section Highlight */",
    "      /* Navbar dan penanda section aktif */", 1, "komen js 2")
rep("      /* 4. Interactive Lanyard Pendulum Physics */",
    "      /* Fisika ayunan kartu lanyard */", 1, "komen js 4")
rep("      /* 5. About Photo Auto-Morph (foto.jpg <-> avatar-kartun.jpg every 4s) */",
    "      /* Foto Tentang berganti saat diklik */", 1, "komen js 5")
rep("      /* 6. Portfolio Tabs (Projects / Tech Stack) */",
    "      /* Tab Proyek / Teknologi */", 1, "komen js 6")
rep("      /* 7. Copy Email & Mailto Contact Form */",
    "      /* Salin email dan form kontak mailto */", 1, "komen js 7")
rep("          // Inject capped fling velocity on release",
    "          // Kecepatan lempar dibatasi saat dilepas", 1, "komen fling")
rep("          // Natural hang angle toward anchor while dragged",
    "          // Sudut gantung mengikuti tarikan", 1, "komen hang")
rep("          // Damped spring back to rest (0, 0)",
    "          // Pegas kembali ke posisi diam", 1, "komen spring")
rep("          // Coupled damped pendulum equation for rotation",
    "          // Ayunan bandul untuk putaran", 1, "komen pendulum")
rep("        // Apply transform to card wrapper",
    "        // Terapkan posisi ke kartu", 1, "komen transform")
rep("        // Update SVG strap & clasp geometry dynamically",
    "        // Perbarui tali dan pengait SVG", 1, "komen strap js")
rep("          // Trigger mailto in a non-destructive anchor click",
    "          // Buka mailto lewat tautan sementara", 1, "komen mailto")

with open(PATH, "w", encoding="utf-8") as f:
    f.write(s)

print("FAILS:" if fails else "SEMUA REPLACEMENT OK")
for x in fails:
    print(" -", x)
print("baris akhir:", s.count("\n") + 1)
