#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifikasi akhir: v2, v3, PR1-5 (8 mapel) + backend + duplikasi global."""
import os, re, json, base64

DL = "/home/z/my-project/download"
BE = os.path.join(DL, "apps_script_backend")
DATA = "/home/z/my-project/scripts/data"
MAPEL = ["Matematika","Bahasa Indonesia","IPAS","Pendidikan Pancasila","Bahasa Inggris","Bahasa Jawa","Seni Rupa","Budaya Banyumasan"]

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

print("="*70)
print("VERIFIKASI LENGKAP: v2, v3, PR1-5 (7 MAPEL) + BACKEND")
print("="*70)
allok = True

# File yang diverifikasi
files = [("kuis_remidi_pengayaan_v2.html","v2"),
         ("kuis_remidi_pengayaan_v3.html","v3"),
         ("pr1.html","PR1"),("pr2.html","PR2"),("pr3.html","PR3"),
         ("pr4.html","PR4"),("pr5.html","PR5")]

# === Cek duplikasi global dari file data JSON ===
seen = {}; dups = []; total = 0
for ver in ["v2","v3"]:
    d = json.load(open(os.path.join(DATA, f"soal_{ver}.json"), encoding="utf-8"))
    for mp in d:
        for jn in d[mp]:
            for s in d[mp][jn]:
                total += 1
                k = norm_q(s["q"])
                if k in seen: dups.append((ver+"/"+mp+"/"+jn, s["q"], seen[k]))
                else: seen[k] = (ver+"/"+mp+"/"+jn, s["q"])
for n in [1,2,3,4,5]:
    d = json.load(open(os.path.join(DATA, f"soal_pr{n}.json"), encoding="utf-8"))
    for mp in d:
        for s in d[mp]:
            total += 1
            k = norm_q(s["q"])
            if k in seen: dups.append(("PR"+str(n)+"/"+mp, s["q"], seen[k]))
            else: seen[k] = ("PR"+str(n)+"/"+mp, s["q"])
print(f"\n[{'OK' if not dups else 'GAGAL'}] Duplikasi global: {total} soal, {len(dups)} duplikat")
if dups:
    for src,q,prev in dups[:10]: print(f"    [{src}] \"{q}\" == [{prev[0]}]")
    allok = False
else:
    print(f"    ✅ Semua {total} soal unik")

# === Verifikasi tiap HTML ===
for fn, tag in files:
    path = os.path.join(DL, fn)
    html = open(path, encoding="utf-8").read()
    js = extract_js(html)
    soal, msg = decode_q(js)
    print(f"\n=== {fn} ({os.path.getsize(path):,} bytes) ===")
    if not soal:
        print(f"  GAGAL decode: {msg}"); allok=False; continue
    # Untuk v2/v3: struktur {mapel: {Remidian:[], Pengayaan:[]}}
    # Untuk PR: struktur {mapel: [...]}
    is_remidi = tag in ("v2","v3")
    mapel_ok = all(mp in soal for mp in MAPEL)
    print(f"  [{'OK' if mapel_ok else 'GAGAL'}] 8 mapel ada: {list(soal.keys())}")
    if not mapel_ok: allok=False; continue
    ok_strukt = True
    for mp in MAPEL:
        if is_remidi:
            for jn in ["Remidian","Pengayaan"]:
                items = soal[mp].get(jn, [])
                npg = sum(1 for s in items if s.get("tipe")=="pg")
                nis = sum(1 for s in items if s.get("tipe")=="isian")
                pg_ok = all(len(s.get("opsi",[]))==4 and 0<=int(s.get("jawaban",-1))<4 for s in items if s.get("tipe")=="pg")
                is_ok = all(s.get("jawaban") for s in items if s.get("tipe")=="isian")
                exp = (10,5) if jn=="Remidian" else (3,2)
                st = "OK" if (npg==exp[0] and nis==exp[1] and pg_ok and is_ok) else "GAGAL"
                if st=="GAGAL": ok_strukt=False
                print(f"  [{st}] {mp}/{jn}: {npg}PG+{nis}Isian (exp {exp[0]}+{exp[1]})")
        else:
            items = soal[mp]
            npg = sum(1 for s in items if s.get("tipe")=="pg")
            nis = sum(1 for s in items if s.get("tipe")=="isian")
            pg_ok = all(len(s.get("opsi",[]))==4 and 0<=int(s.get("jawaban",-1))<4 for s in items if s.get("tipe")=="pg")
            is_ok = all(s.get("jawaban") for s in items if s.get("tipe")=="isian")
            st = "OK" if (npg==5 and nis==3 and pg_ok and is_ok) else "GAGAL"
            if st=="GAGAL": ok_strukt=False
            print(f"  [{st}] {mp}: {npg}PG+{nis}Isian")
    if not ok_strukt: allok=False
    # Cek no kunci/pembahasan/ulasan
    bad = [t for t in ["Pembahasan","Kunci Jawaban","btn-ulasan","ulasan-list","jawaban_benar"] if t in html]
    print(f"  [{'OK' if not bad else 'GAGAL'}] no kunci/pembahasan: {bad or '—'}")
    if bad: allok=False
    # Responsive
    resp = 'name="viewport"' in html and "clamp(" in html and "@media" in html
    print(f"  [{'OK' if resp else 'GAGAL'}] responsive")
    if not resp: allok=False

# === Backend ===
print(f"\n=== BACKEND Code.gs ===")
code = open(os.path.join(BE,"Code.gs"), encoding="utf-8").read()
be = {
    "case submitPR": "case \"submitPR\"" in code,
    "case attemptsPR": "case \"attemptsPR\"" in code,
    "case submitRemidi": "case \"submitRemidi\"" in code,
    "case attemptsRemidi": "case \"attemptsRemidi\"" in code,
    "REMIDI_MAPEL 8 mapel": "Bahasa Inggris\",\"Bahasa Jawa\",\"Seni Rupa\",\"Budaya Banyumasan" in code.split("var REMIDI_MAPEL")[1].split("function")[0],
    "PR_MAPEL 8 mapel": "Bahasa Inggris\",\"Bahasa Jawa\",\"Seni Rupa\",\"Budaya Banyumasan" in code.split("var PR_MAPEL")[1].split("function")[0],
    "setupPR": "function setupPR" in code,
    "sheet PR_Hasil/PR_Rekap": "PR_Hasil" in code and "PR_Rekap" in code,
    "menu Setup Sheet PR": "Setup Sheet PR" in code,
}
for k,v in be.items():
    print(f"  [{'OK' if v else 'GAGAL'}] {k}")
    if not v: allok=False

print(f"\n{'='*70}\nHASIL AKHIR: {'SEMUA OK ✅' if allok else 'ADA YANG GAGAL ❌'}")
print("="*70)
