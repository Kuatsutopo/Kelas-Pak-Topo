# -*- coding: utf-8 -*-
"""Validasi semua file soal: jumlah, tipe, kunci jawaban, opsi PG."""
import importlib.util
import sys
from pathlib import Path

SOAL_DIR = Path("/home/z/my-project/scripts/soal")
files = sorted(SOAL_DIR.glob("*.py"))
files = [f for f in files if f.name != "__init__.py"]

all_ok = True
total_soal = 0
for f in files:
    spec = importlib.util.spec_from_file_location(f.stem, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    nama_mapel = getattr(mod, "MATA_PELAJARAN", f.stem)
    soal = getattr(mod, "SOAL", [])
    pg = [s for s in soal if s.get("tipe") == "pg"]
    isian = [s for s in soal if s.get("tipe") == "isian"]
    uraian = [s for s in soal if s.get("tipe") == "uraian"]
    errs = []
    # cek jumlah
    if len(pg) != 15: errs.append(f"PG={len(pg)} (harus 15)")
    if len(isian) != 10: errs.append(f"Isian={len(isian)} (harus 10)")
    if len(uraian) != 5: errs.append(f"Uraian={len(uraian)} (harus 5)")
    if len(soal) != 30: errs.append(f"Total={len(soal)} (harus 30)")
    # cek nomor unik
    nomor = [s["no"] for s in soal]
    if sorted(nomor) != list(range(1, 31)):
        errs.append(f"Nomor tidak 1-30: {sorted(nomor)}")
    # cek PG: opsi 4, jawaban int 0-3
    for s in pg:
        if len(s.get("opsi", [])) != 4:
            errs.append(f"PG no {s['no']} opsi={len(s.get('opsi',[]))}")
        if not isinstance(s.get("jawaban"), int) or s["jawaban"] not in (0,1,2,3):
            errs.append(f"PG no {s['no']} jawaban={s.get('jawaban')}")
        if len(set(s.get("opsi", []))) != 4:
            errs.append(f"PG no {s['no']} ada opsi duplikat: {s['opsi']}")
    # cek isian: jawaban non-empty
    for s in isian:
        if not s.get("jawaban"):
            errs.append(f"Isian no {s['no']} jawaban kosong")
    # cek uraian: ada kata_kunci atau jawaban
    for s in uraian:
        if not s.get("kata_kunci") and not s.get("jawaban"):
            errs.append(f"Uraian no {s['no']} tanpa kata_kunci & jawaban")
    status = "OK" if not errs else "ERROR"
    if errs: all_ok = False
    total_soal += len(soal)
    print(f"[{status}] {nama_mapel:25s} PG={len(pg):2d} Isian={len(isian):2d} Uraian={len(uraian):2d} Total={len(soal):2d}")
    for e in errs:
        print(f"        - {e}")

print(f"\nTotal soal seluruh mapel: {total_soal}")
print("SEMUA VALID" if all_ok else "ADA ERROR — perbaiki dulu")
sys.exit(0 if all_ok else 1)
