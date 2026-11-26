#!/usr/bin/env python3
"""Generate 8 ikon 3D bersih per mapel via z-ai image CLI (sequential, stabil).
Tiap ikon = 1 objek tunggal yang mewakili mapel, latar putih, gaya 3D konsisten.
Output: github_repo/public/icons/<mapel>.png (1024x1024)
"""
import subprocess, os, time

OUT = "/home/z/my-project/github_repo/public/icons/tmp"
os.makedirs(OUT, exist_ok=True)

# Prompt per mapel — gaya 3D konsisten, 1 objek, latar putih, no text
PROMPTS = {
    "matematika":    "Single 3D render of a green chalkboard math icon with numbers and a small calculator, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
    "b_indonesia":   "Single 3D render of a blue open book icon with a red bookmark, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
    "b_inggris":     "Single 3D render of an orange wooden ABC letter block icon, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
    "ipas":          "Single 3D render of a green leaf sprout with planet earth, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
    "pancasila":     "Single 3D render of a golden Garuda bird icon, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
    "b_jawa":        "Single 3D render of a purple traditional Javanese batik wayang puppet icon, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
    "seni_rupa":     "Single 3D render of a pink paint palette with brush and colorful paints, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
    "b_banyumas":    "Single 3D render of a golden fried combro snack on a green leaf, glossy 3D style, soft studio lighting, pure white background, centered, minimal, clean, no text, high quality, octane render",
}

hasil = []
for key, prompt in PROMPTS.items():
    out_path = f"{OUT}/{key}.png"
    if os.path.exists(out_path) and os.path.getsize(out_path) > 5000:
        print(f"SKIP {key} (sudah ada: {os.path.getsize(out_path)} bytes)")
        hasil.append((key, True, out_path))
        continue
    print(f"Generating {key}...", flush=True)
    try:
        r = subprocess.run(
            ["z-ai", "image", "-p", prompt, "-o", out_path, "-s", "1024x1024"],
            capture_output=True, text=True, timeout=120
        )
        ok = os.path.exists(out_path) and os.path.getsize(out_path) > 5000
        if ok:
            print(f"  OK: {os.path.getsize(out_path)} bytes")
            hasil.append((key, True, out_path))
        else:
            print(f"  FAIL: {r.stderr[-200:] if r.stderr else 'no file'}")
            hasil.append((key, False, r.stderr[-200:] if r.stderr else 'no file'))
    except subprocess.TimeoutExpired:
        print(f"  TIMEOUT")
        hasil.append((key, False, "timeout"))
    time.sleep(2)

print("\n=== Ringkasan ===")
ok = sum(1 for _, s, _ in hasil if s)
print(f"Berhasil: {ok}/8")
for k, s, _ in hasil:
    print(f"  {k}: {'OK' if s else 'FAIL'}")
