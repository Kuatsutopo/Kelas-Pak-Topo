#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifikasi akhir 5 file HTML PR + backend + cek duplikasi."""
import os, re, json, base64

DL = "/home/z/my-project/download"
BE = os.path.join(DL, "apps_script_backend")
DATA = "/home/z/my-project/scripts/data"
MAPEL = ["Matematika","Bahasa Indonesia","IPAS","Pendidikan Pancasila"]

def extract_js(html):
    m = re.search(r'<script>(.*?)</script>', html, re.S)
    return m.group(1) if m else ""

def decode_q(js):
    m = re.search(r'const _Q\s*=\s*"([^"]+)"', js)
    if not m: return None, "_Q tidak ditemukan"
    try: return json.loads(base64.b64decode(m.group(1)).decode("utf-8")), "ok"
    except Exception as e: return None, f"decode gagal: {e}"

def norm_q(q):
    return "".join(c.lower() for c in q if c.isalnum())

print("="*68)
print("VERIFIKASI PR (5 PAKET) + BACKEND")
print("="*68)
allok = True

# kumpulkan semua teks soal (v2,v3,PR1-5) untuk cek duplikasi
seen = {}
pr_dups = []

# v2/v3 sebagai referensi
for ver in ["v2","v3"]:
    d = json.load(open(os.path.join(DATA, f"soal_{ver}.json"), encoding="utf-8"))
    for mp in d:
        for jn in d[mp]:
            for s in d[mp][jn]:
                k = norm_q(s["q"])
                seen[k] = (ver+"/"+mp+"/"+jn, s["q"])

# PR
for n in [1,2,3,4,5]:
    pk = f"PR{n}"
    d = json.load(open(os.path.join(DATA, f"soal_pr{n}.json"), encoding="utf-8"))
    for mp in d:
        for s in d[mp]:
            k = norm_q(s["q"])
            if k in seen:
                pr_dups.append((pk+"/"+mp, s["q"], seen[k]))
            else:
                seen[k] = (pk+"/"+mp, s["q"])

for n in [1,2,3,4,5]:
    fn = os.path.join(DL, f"pr{n}.html")
    html = open(fn, encoding="utf-8").read()
    js = extract_js(html)
    soal, msg = decode_q(js)
    print(f"\n=== pr{n}.html ({os.path.getsize(fn):,} bytes) ===")
    if not soal:
        print(f"  GAGAL decode: {msg}"); allok=False; continue
    ok = True
    for mp in MAPEL:
        items = soal.get(mp, [])
        npg = sum(1 for s in items if s.get("tipe")=="pg")
        nis = sum(1 for s in items if s.get("tipe")=="isian")
        pg_ok = all(len(s.get("opsi",[]))==4 and 0<=int(s.get("jawaban",-1))<4 for s in items if s.get("tipe")=="pg")
        is_ok = all(s.get("jawaban") for s in items if s.get("tipe")=="isian")
        st = "OK" if (npg==5 and nis==3 and pg_ok and is_ok) else "GAGAL"
        if st=="GAGAL": ok=False; allok=False
        print(f"  [{st}] {mp}: {npg}PG + {nis}Isian | opsi4={pg_ok} | isian_kunci={is_ok}")
    bad = [t for t in ["Pembahasan","Kunci Jawaban","btn-ulasan","ulasan-list","jawaban_benar"] if t in html]
    print(f"  [{'OK' if not bad else 'GAGAL'}] tidak ada kunci/pembahasan/ulasan: {bad or '—'}")
    if bad: allok=False; ok=False
    must = ["r-skor","skor-besar","Nilai Akhir","submitPR","attemptsPR","BACKEND_URL","MAX_ATTEMPTS"]
    miss = [t for t in must if t not in html]
    print(f"  [{'OK' if not miss else 'GAGAL'}] elemen nilai-only & backend: {miss or 'semua ada'}")
    if miss: allok=False; ok=False
    resp = 'name="viewport"' in html and "clamp(" in html and "@media" in html
    print(f"  [{'OK' if resp else 'GAGAL'}] responsive")
    if not resp: allok=False; ok=False

print(f"\n=== Cek duplikasi PR vs v2/v3 / antar PR ===")
if pr_dups:
    print(f"  GAGAL: {len(pr_dups)} duplikat:")
    for src, q, prev in pr_dups:
        print(f"    [{src}] \"{q}\" == [{prev[0]}] \"{prev[1]}\"")
    allok=False
else:
    print("  OK: TIDAK ADA duplikat. ✅")

print(f"\n=== BACKEND Code.gs ===")
code = open(os.path.join(BE,"Code.gs"), encoding="utf-8").read()
be = {
    "case submitPR": "case \"submitPR\"" in code,
    "case attemptsPR": "case \"attemptsPR\"" in code,
    "fungsi handleSubmitPR": "function handleSubmitPR" in code,
    "fungsi handleGetAttemptsPR": "function handleGetAttemptsPR" in code,
    "fungsi setupPR": "function setupPR" in code,
    "sheet PR_Hasil": "PR_Hasil" in code,
    "sheet PR_Rekap": "PR_Rekap" in code,
    "setup() panggil setupPR": "setupPR()" in code,
    "menu Setup Sheet PR": "Setup Sheet PR" in code,
}
for k,v in be.items():
    print(f"  [{'OK' if v else 'GAGAL'}] {k}")
    if not v: allok=False
# resetAll mencakup PR
ra = code.split("function resetAll")[1].split("function ")[0]
print(f"  [{'OK' if 'PR_Hasil' in ra and 'PR_Rekap' in ra else 'GAGAL'}] resetAll mencakup PR")
if 'PR_Hasil' not in ra: allok=False

print(f"\n{'='*68}\nHASIL: {'SEMUA OK ✅' if allok else 'ADA YANG GAGAL ❌'}")
print("="*68)
