#!/usr/bin/env python3
"""Konversi logo JPG -> PNG HD (upscale 1024x1024, Lanczos, presisi tinggi).
Juga buat versi 512x512 (untuk navbar kecil) dan favicon.
Output ke /home/z/my-project/github_repo/public/
"""
from PIL import Image
from pathlib import Path

SRC = Path("/home/z/my-project/upload/LOGO SD.jpg")
OUT_DIR = Path("/home/z/my-project/github_repo/public")

im = Image.open(SRC).convert("RGBA")
print(f"Sumber: {im.size} {im.mode}")

# Upscale ke 1024x1024 dengan Lanczos (HD, presisi tinggi)
im_hd = im.resize((1024, 1024), Image.LANCZOS)
im_hd.save(OUT_DIR / "logo-sd.png", "PNG", optimize=True)
print(f"Simpan: logo-sd.png 1024x1024 ({(OUT_DIR/'logo-sd.png').stat().st_size} bytes)")

# Versi 512 (untuk navbar, cepat dimuat)
im_512 = im.resize((512, 512), Image.LANCZOS)
im_512.save(OUT_DIR / "logo-sd-512.png", "PNG", optimize=True)
print(f"Simpan: logo-sd-512.png 512x512 ({(OUT_DIR/'logo-sd-512.png').stat().st_size} bytes)")

# Versi 256 untuk favicon-sized display
im_256 = im.resize((256, 256), Image.LANCZOS)
im_256.save(OUT_DIR / "logo-sd-256.png", "PNG", optimize=True)
print(f"Simpan: logo-sd-256.png 256x256")

# Favicon ICO (32x32)
try:
    im_32 = im.resize((32, 32), Image.LANCZOS)
    im_32.save(OUT_DIR / "favicon.ico", "ICO")
    print("Simpan: favicon.ico 32x32")
except Exception as e:
    print("Skip favicon.ico:", e)

# Salin juga ke download untuk diberikan ke user
import shutil
DL = Path("/home/z/my-project/download")
DL.mkdir(exist_ok=True)
shutil.copy(OUT_DIR/"logo-sd.png", DL/"logo-sd-HD.png")
shutil.copy(OUT_DIR/"logo-sd-512.png", DL/"logo-sd-512.png")
print(f"\nSalin HD ke download/logo-sd-HD.png")

# Verifikasi
from PIL import Image as I
v = I.open(OUT_DIR/"logo-sd.png")
print(f"\nVerifikasi logo-sd.png: {v.size} {v.mode} format={v.format}")
