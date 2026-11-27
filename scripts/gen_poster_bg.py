#!/usr/bin/env python3
"""Generate 8 background ilustrasi poster edukasi (portrait, NO text) per mapel.
Strategi: AI gambar background ilustrasi saja (tanpa teks),
teks Indonesia di-overlay via PIL agar terbaca jelas (hindari gibberish AI).
Output: /home/z/my-project/scripts/poster_bg/<mapel>.png (768x1344)
"""
import subprocess, os, time

OUT = "/home/z/my-project/scripts/poster_bg"
os.makedirs(OUT, exist_ok=True)

# Prompt background per mapel - gaya infografis kartun ceria, NO TEXT
# Saya minta AI gambar ilustrasi karakter + elemen visual relevan, tanpa teks
BG_PROMPTS = {
  "matematika": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian elementary school children smiling, holding abacus, ruler, pencil, numbers floating as decorative elements, math symbols plus minus multiply divide, colorful geometric shapes around. Bright cheerful colors, lots of empty space in middle for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
  "ipas": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian elementary children exploring nature, magnifying glass, plant sprout, sun, water drop, magnet, small lab beaker, leaves and clouds decorative. Bright cheerful colors, empty space for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
  "b_indonesia": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian children reading open book, floating letters, pencil, paper, speech bubbles empty, alphabet blocks decorative. Bright cheerful colors, empty space for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
  "pancasila": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian children in school uniform standing together, small Garuda bird silhouette, Indonesian flag merah putih, stars, simple chain links decorative. Bright cheerful patriotic colors, empty space for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
  "b_inggris": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian children with speech bubbles, ABC letter blocks, clock showing time, small globe, book, happy faces. Bright cheerful colors, empty space for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
  "b_jawa": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian children in traditional Javanese dress, wayang puppet silhouette, batik pattern border decoration, gamelan instruments, aksara Jawa symbols decorative. Bright cheerful warm colors, empty space for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
  "seni_rupa": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian children painting at easel, paint palette with brushes, colorful paint splashes, scissors, paper, clay pot, art supplies decorative. Bright vibrant colors, empty space for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
  "b_banyumas": "Cute flat vector children's book illustration, vertical poster background, soft pastel cream background. Cute cartoon Indonesian children, traditional food combro and mendoan illustration, traditional house, ebeg horse puppet silhouette, rice field, palm trees decorative. Bright cheerful warm colors, empty space for text overlay, no text, no words, no letters, clean illustration only, high quality, vertical 3:4 layout.",
}

hasil = []
for key, prompt in BG_PROMPTS.items():
    out_path = f"{OUT}/{key}.png"
    if os.path.exists(out_path) and os.path.getsize(out_path) > 10000:
        print(f"SKIP {key} (sudah ada)")
        hasil.append((key, True, out_path))
        continue
    print(f"Generating bg {key}...", flush=True)
    try:
        r = subprocess.run(
            ["z-ai", "image", "-p", prompt, "-o", out_path, "-s", "768x1344"],
            capture_output=True, text=True, timeout=120
        )
        ok = os.path.exists(out_path) and os.path.getsize(out_path) > 10000
        if ok:
            print(f"  OK: {os.path.getsize(out_path)} bytes")
            hasil.append((key, True, out_path))
        else:
            print(f"  FAIL: {r.stderr[-200:] if r.stderr else 'no file'}")
            hasil.append((key, False, r.stderr[-200:] if r.stderr else 'no file'))
    except subprocess.TimeoutExpired:
        print(f"  TIMEOUT")
        hasil.append((key, False, "timeout"))
    time.sleep(3)

print("\n=== Ringkasan ===")
ok = sum(1 for _, s, _ in hasil if s)
print(f"Berhasil: {ok}/8")
for k, s, _ in hasil:
    print(f"  {k}: {'OK' if s else 'FAIL'}")
