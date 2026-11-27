#!/usr/bin/env python3
"""Generate 8 halaman Rangkuman Materi visual per mapel.
Gaya: kartu berwarna bernomor (mirip lampiran user), definisi + poin kunci + contoh.
Output: github_repo/public/rangkuman-<mapel>.html
"""
from pathlib import Path
import json

OUT = Path("/home/z/my-project/github_repo/public")

# Tema warna per mapel (sama dengan game)
TEMA = {
    "matematika":  {"nama":"Matematika","warna":"#0f5132","soft":"#ecfdf5","icon":"📐","grad":"#10b981"},
    "ipas":        {"nama":"IPAS","warna":"#065f46","soft":"#ecfdf5","icon":"🌱","grad":"#22c55e"},
    "b_indonesia": {"nama":"Bahasa Indonesia","warna":"#1d4ed8","soft":"#eff6ff","icon":"📚","grad":"#3b82f6"},
    "pancasila":   {"nama":"Pendidikan Pancasila","warna":"#b45309","soft":"#fffbeb","icon":"🦅","grad":"#f59e0b"},
    "b_inggris":   {"nama":"Bahasa Inggris","warna":"#7c2d12","soft":"#fff7ed","icon":"🔤","grad":"#f97316"},
    "b_jawa":      {"nama":"Bahasa Jawa","warna":"#7e22ce","soft":"#faf5ff","icon":"🎭","grad":"#a855f7"},
    "seni_rupa":   {"nama":"Seni Rupa","warna":"#be185d","soft":"#fdf2f8","icon":"🎨","grad":"#ec4899"},
    "b_banyumas":  {"nama":"Budaya Banyumasan","warna":"#15803d","soft":"#f0fdf4","icon":"🍛","grad":"#16a34a"},
}

# Konten rangkuman per mapel. Tiap kartu: nomor, judul, emoji, isi (HTML poin).
# Diimpor dari file konten terpisah agar mudah kelola.
from rangkuman_konten import KONTEN  # modul di scripts/

TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rangkuman {nama} — Kelas 4 SD Negeri 1 Tinggarjaya</title>
<link rel="icon" type="image/png" href="/logo-sd-256.png">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--w:{warna};--soft:{soft};--grad:{grad}}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Plus Jakarta Sans',-apple-system,sans-serif;background:linear-gradient(135deg,#faf9f6,#f3f1ec);color:#18181b;min-height:100vh;padding:16px;-webkit-font-smoothing:antialiased}}
.top{{display:flex;align-items:center;gap:12px;max-width:900px;margin:0 auto 18px;text-decoration:none;color:#18181b}}
.top img{{width:42px;height:42px;border-radius:10px;object-fit:contain;background:#fff;border:1px solid #e4e4e7}}
.top strong{{display:block;font-size:.95rem;font-weight:700}}
.top span{{font-size:.78rem;color:#71717a}}
.hero{{max-width:900px;margin:0 auto 22px;background:linear-gradient(135deg,var(--w),var(--grad));color:#fff;border-radius:24px;padding:28px 24px;text-align:center;box-shadow:0 20px 50px -20px rgba(0,0,0,.18)}}
.hero .icon{{font-size:3rem;display:block;margin-bottom:8px}}
.hero h1{{font-family:'Fraunces',serif;font-size:clamp(1.4rem,5vw,2.1rem);font-weight:700;letter-spacing:-.01em}}
.hero p{{font-size:.92rem;opacity:.94;margin-top:6px}}
.hero .badge{{display:inline-block;background:rgba(255,255,255,.2);padding:5px 14px;border-radius:99px;font-size:.78rem;font-weight:600;margin-top:14px}}
.nav{{max-width:900px;margin:0 auto 16px;display:flex;gap:10px;flex-wrap:wrap;justify-content:center}}
.nav a{{display:inline-flex;align-items:center;gap:6px;text-decoration:none;font-size:.84rem;font-weight:600;padding:9px 16px;border-radius:99px;background:#fff;border:1px solid #e4e4e7;color:#18181b;transition:all .15s}}
.nav a:hover{{border-color:var(--w);color:var(--w)}}
.nav a.primary{{background:var(--w);color:#fff;border-color:var(--w)}}
.cards{{max-width:900px;margin:0 auto;display:grid;gap:18px}}
.card{{background:#fff;border-radius:20px;overflow:hidden;border:1px solid #e4e4e7;box-shadow:0 12px 30px -16px rgba(0,0,0,.08)}}
.card-head{{background:linear-gradient(135deg,var(--soft),#fff);padding:18px 20px;border-bottom:1px solid #e4e4e7;display:flex;align-items:center;gap:14px}}
.card-num{{flex-shrink:0;width:48px;height:48px;border-radius:14px;background:linear-gradient(135deg,var(--w),var(--grad));color:#fff;display:grid;place-items:center;font-family:'Fraunces',serif;font-size:1.5rem;font-weight:700;box-shadow:0 6px 14px -4px var(--w)}}
.card-head h2{{font-family:'Fraunces',serif;font-size:1.15rem;font-weight:700;letter-spacing:-.01em;color:#18181b}}
.card-head .emj{{font-size:1.5rem;margin-left:auto}}
.card-body{{padding:18px 20px 22px;font-size:.92rem;line-height:1.7;color:#3f3f46}}
.card-body .defn{{background:var(--soft);border-left:4px solid var(--w);padding:12px 16px;border-radius:0 10px 10px 0;margin-bottom:14px;font-weight:600;color:var(--w)}}
.card-body ul{{list-style:none;padding:0;margin:0}}
.card-body li{{position:relative;padding:8px 0 8px 30px;border-bottom:1px dashed #f4f4f5}}
.card-body li:last-child{{border-bottom:none}}
.card-body li::before{{content:counter(li);counter-increment:li;position:absolute;left:0;top:8px;width:22px;height:22px;border-radius:50%;background:var(--soft);color:var(--w);font-size:.78rem;font-weight:700;display:grid;place-items:center;font-family:'Fraunces',serif}}
.card-body ul{{counter-reset:li}}
.card-body li b{{color:var(--w)}}
.card-body .contoh{{margin-top:12px;background:#fafafa;border-radius:10px;padding:12px 16px;font-size:.86rem}}
.card-body .contoh strong{{color:var(--w);display:block;margin-bottom:4px;font-size:.78rem;text-transform:uppercase;letter-spacing:.05em}}
.foot{{max-width:900px;margin:24px auto 0;text-align:center;font-size:.8rem;color:#71717a;padding:18px}}
.poster-section{{max-width:900px;margin:0 auto 28px;text-align:center}}
.poster-title{{font-family:'Fraunces',serif;font-size:1.15rem;font-weight:700;color:var(--w);margin-bottom:4px}}
.poster-sub{{font-size:.82rem;color:#71717a;margin-bottom:14px}}
.poster-wrap{{display:inline-block;position:relative;max-width:520px;width:100%}}
.poster-img{{width:100%;height:auto;border-radius:18px;box-shadow:0 18px 40px -16px rgba(0,0,0,.18);border:1px solid #e4e4e7;max-height:900px;object-fit:contain}}
.poster-dl{{display:inline-block;margin-top:12px;padding:9px 18px;border-radius:99px;background:var(--w);color:#fff;text-decoration:none;font-size:.84rem;font-weight:600;transition:opacity .15s}}
.poster-dl:hover{{opacity:.85}}
@media(max-width:640px){{.hero{{padding:22px 18px}}.card-head{{padding:14px 16px}}.card-body{{padding:14px 16px 18px}}.card-num{{width:40px;height:40px;font-size:1.2rem}}.poster-img{{max-height:none}}}}
</style>
</head>
<body>
<a href="/portal.html" class="top">
  <img src="/logo-sd-512.png" alt="Logo SD">
  <div><strong>Ruang Belajar Pak Topo</strong><span>SD Negeri 1 Tinggarjaya · Kelas 4</span></div>
</a>

<section class="hero">
  <span class="icon">{icon}</span>
  <h1>Rangkuman Materi {nama}</h1>
  <p>Pelajari intisari materi {nama} Kelas 4 SD secara visual &amp; ringkas</p>
  <span class="badge">Kelas 4 · Tahun Pelajaran 2026/2027</span>
</section>

<nav class="nav">
  <a href="/materi.html?mapel={key}" class="primary">📖 Materi Lengkap</a>
  <a href="/game-{key}.html">🎮 Game Interaktif</a>
  <a href="/portal.html">🗂️ Mapel Lain</a>
  <a href="/kuis-sas1-kelas4.html">📝 Kuis SAS 1</a>
</nav>

<div class="poster-section">
  <h3 class="poster-title">🖼️ Poster Materi {nama}</h3>
  <p class="poster-sub">Rangkuman visual gaya infografis kartun ceria</p>
  <div class="poster-wrap">
    <img src="/poster/poster-{key}.png" alt="Poster Materi {nama} Kelas 4 SD" class="poster-img" loading="lazy">
    <a href="/poster/poster-{key}.png" download class="poster-dl">⬇️ Download Poster</a>
  </div>
</div>

<div class="cards">
{cards_html}
</div>

<div class="foot">Rangkuman Materi {nama} · SD Negeri 1 Tinggarjaya · Kelas 4 · Kurikulum Merdeka</div>
</body>
</html>"""

def build_card(idx, judul, emoji, defn, poin, contoh=None):
    poin_html = "".join(f"<li>{p}</li>" for p in poin)
    contoh_html = ""
    if contoh:
        contoh_html = f'<div class="contoh"><strong>Contoh</strong>{contoh}</div>'
    return f"""
<div class="card">
  <div class="card-head">
    <div class="card-num">{idx}</div>
    <h2>{judul}</h2>
    <span class="emj">{emoji}</span>
  </div>
  <div class="card-body">
    <div class="defn">{defn}</div>
    <ul>{poin_html}</ul>
    {contoh_html}
  </div>
</div>"""

for key, t in TEMA.items():
    konten = KONTEN[key]
    cards_html = "\n".join(
        build_card(i+1, k["judul"], k["emoji"], k["defn"], k["poin"], k.get("contoh"))
        for i, k in enumerate(konten)
    )
    html = TEMPLATE.format(
        nama=t["nama"], warna=t["warna"], soft=t["soft"], grad=t["grad"],
        icon=t["icon"], key=key, cards_html=cards_html,
    )
    out = OUT / f"rangkuman-{key}.html"
    out.write_text(html, encoding="utf-8")
    print(f"OK: {out.name} ({len(konten)} kartu, {out.stat().st_size} bytes)")
