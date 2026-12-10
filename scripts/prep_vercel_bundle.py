#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Siapkan bundle deploy Vercel untuk kuis HTML static.
Output: /home/z/my-project/vercel_kuis/ berisi:
  - index.html (landing page dengan link ke semua kuis)
  - kuis_sas1_kelas4_sd1_tinggarjaya.html (kuis utama SAS 1)
  - kuis_remidi_pengayaan_v2.html
  - kuis_remidi_pengayaan_v3.html
  - pr1.html ... pr5.html
  - logo-sd-512.png, logo-sd-256.png
  - vercel.json (static config)
"""
import os, shutil

DL = "/home/z/my-project/download"
OUT = "/home/z/my-project/vercel_kuis"

# Reset
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT, exist_ok=True)

# Salin semua HTML kuis/pr
html_files = [
    "kuis_sas1_kelas4_sd1_tinggarjaya.html",
    "kuis_remidi_pengayaan_v2.html",
    "kuis_remidi_pengayaan_v3.html",
    "pr1.html", "pr2.html", "pr3.html", "pr4.html", "pr5.html",
]
for f in html_files:
    src = os.path.join(DL, f)
    shutil.copy2(src, os.path.join(OUT, f))
    print(f"  + {f} ({os.path.getsize(src):,} bytes)")

# Salin logo
for f in ["logo-sd-512.png", "logo-sd-256.png"]:
    src = os.path.join(DL, f)
    if not os.path.exists(src):
        src = os.path.join("/home/z/my-project/public", f)  # fallback dari public/
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(OUT, f))
        print(f"  + {f}")

# Salin landing index.html + vercel.json (file statis tambahan)
EXTRA = "/home/z/my-project/scripts/vercel_static"
for f in ["index.html", "vercel.json"]:
    src = os.path.join(EXTRA, f)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(OUT, f))
        print(f"  + {f} (dari vercel_static/)")

print(f"\nTotal file di {OUT}: {len(os.listdir(OUT))}")
