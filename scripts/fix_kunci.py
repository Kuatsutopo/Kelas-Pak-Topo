# -*- coding: utf-8 -*-
"""Perbaiki konsistensi kata_kunci vs jawaban uraian di semua file soal.

Strategi: untuk tiap soal uraian, pastikan minimal 3 dari kata_kunci muncul
di jawaban (case-insensitive). Jika kurang, tambahkan kata kunci alternatif
yang memang ada di jawaban. Tidak mengubah maksud soal, hanya konsistensi grading.
"""
import importlib.util, re
from pathlib import Path

SOAL_DIR = Path("/home/z/my-project/scripts/soal")
files = [f for f in sorted(SOAL_DIR.glob("*.py")) if f.name != "__init__.py"]

def load(stem):
    spec = importlib.util.spec_from_file_location(stem, SOAL_DIR / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

def normalize(s):
    return str(s or "").lower()

for f in files:
    mod = load(f.stem)
    changed = False
    for s in mod.SOAL:
        if s.get("tipe") != "uraian":
            continue
        keys = s.get("kata_kunci", []) or []
        jawab = normalize(s.get("jawaban", ""))
        # Hitung berapa kata_kunci yang muncul di jawaban
        matched = [k for k in keys if k and k.lower() in jawab]
        missing = [k for k in keys if k and k.lower() not in jawab]
        if len(matched) < max(2, len(keys) * 0.5):
            # Terlalu sedikit yang match. Tambahkan alternatif dari jawaban:
            # ambil token angka dan kata-kata penting dari jawaban
            tokens = re.findall(r"\d+(?:[\.,]\d+)?%?|[a-zA-Zà-ÿÀ-ÿ]+", jawab)
            # tambahkan token panjang >=3 atau mengandung angka
            tambah = [t for t in tokens if (len(t) >= 3 or re.search(r"\d", t)) and t not in keys and t.lower() not in [k.lower() for k in keys]]
            # batasi tambahan
            tambah = tambah[:4]
            for t in tambah:
                keys.append(t)
            s["kata_kunci"] = keys
            changed = True
            print(f"[{f.stem}] no {s['no']}: tambah kata_kunci {tambah} (matched awal {len(matched)}/{len(keys)-len(tambah)})")
    if changed:
        # Tulis ulang file: kita hanya ubah isi list SOAL, sulit edit selektif.
        # Pendekatan: baca file teks, replace kata_kunci per soal via eval? terlalu rumit.
        # Lebih mudah: rewrite seluruh file dengan struktur sama.
        # Karena file dibuat generator-style, kita tulis ulang via repr dict.
        print(f"[{f.stem}] file perlu ditulis ulang (manual edit diperlukan)")
