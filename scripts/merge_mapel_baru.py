#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Merge 3 mapel baru (Bahasa Inggris, Bahasa Jawa, Seni Rupa) ke v2/v3/pr1-5.json.
- Untuk PG: shuffle opsi deterministik (jawaban benar ada di index 0 → diacak), simpan index benar.
- Untuk isian: biarkan apa adanya.
- Cek duplikasi teks soal GLOBAL lintas semua mapel di v2, v3, PR1-5.
"""
import os, json, random

DATA = "/home/z/my-project/scripts/data"

BARU_FILES = {
    "Bahasa Inggris": "baru_inggris.json",
    "Bahasa Jawa": "baru_jawa.json",
    "Seni Rupa": "baru_rupa.json",
    "Budaya Banyumasan": "baru_banyumas.json",
}

# Mapping: paket_key_di_baru → (target_file, struktur target)
# v2/v3: {"Remidian":[...], "Pengayaan":[...]}
# PR1-5: {mapel: [...]} (flat)
PAKET_KEYS = ["v2_Remidian","v2_Pengayaan","v3_Remidian","v3_Pengayaan","PR1","PR2","PR3","PR4","PR5"]

def shuffle_pg(soal, seed):
    """PG: opsi awal [benar, d1, d2, d3] di index 0 → shuffle, simpan index benar."""
    if soal.get("tipe") != "pg": return soal
    rnd = random.Random(seed)
    opsi = list(soal["opsi"])
    benar = opsi[0]
    rnd.shuffle(opsi)
    soal = dict(soal)
    soal["opsi"] = opsi
    soal["jawaban"] = opsi.index(benar)
    return soal

def norm_q(q):
    return "".join(c.lower() for c in q if c.isalnum())

# Load 3 file baru
baru_data = {}
for mp, fn in BARU_FILES.items():
    p = os.path.join(DATA, fn)
    if not os.path.exists(p):
        print(f"  ⚠ FILE TIDAK ADA: {p}")
        continue
    baru_data[mp] = json.load(open(p, encoding="utf-8"))
    print(f"  loaded {mp}: {len(baru_data[mp])} paket")

# ===== Merge ke v2/v3 =====
for ver in ["v2","v3"]:
    target = os.path.join(DATA, f"soal_{ver}.json")
    d = json.load(open(target, encoding="utf-8"))
    seed_base = 1000 if ver=="v2" else 2000
    for mp, bd in baru_data.items():
        rem_key = f"{ver}_Remidian"
        peng_key = f"{ver}_Pengayaan"
        if mp not in d: d[mp] = {}
        if "Remidian" not in d[mp]: d[mp]["Remidian"] = []
        if "Pengayaan" not in d[mp]: d[mp]["Pengayaan"] = []
        # Remidian
        for i, s in enumerate(bd.get(rem_key, [])):
            d[mp]["Remidian"].append(shuffle_pg(s, seed_base + hash(mp+rem_key+str(i)) % 99999))
        # Pengayaan
        for i, s in enumerate(bd.get(peng_key, [])):
            d[mp]["Pengayaan"].append(shuffle_pg(s, seed_base + hash(mp+peng_key+str(i)) % 99999))
    with open(target, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(f"  → {ver}: {list(d.keys())}")

# ===== Merge ke PR1-5 =====
for n in [1,2,3,4,5]:
    pk = f"PR{n}"
    target = os.path.join(DATA, f"soal_pr{n}.json")
    d = json.load(open(target, encoding="utf-8"))
    seed_base = 3000 + n*100
    for mp, bd in baru_data.items():
        if mp not in d: d[mp] = []
        for i, s in enumerate(bd.get(pk, [])):
            d[mp].append(shuffle_pg(s, seed_base + hash(mp+pk+str(i)) % 99999))
    with open(target, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(f"  → pr{n}: {len(d)} mapel, total soal {sum(len(d[m]) for m in d)}")

# ===== Cek duplikasi GLOBAL =====
print("\n=== Cek duplikasi teks soal GLOBAL (v2,v3,PR1-5 × 8 mapel) ===")
seen = {}
dups = []
total = 0
for ver in ["v2","v3"]:
    d = json.load(open(os.path.join(DATA, f"soal_{ver}.json"), encoding="utf-8"))
    for mp in d:
        for jn in d[mp]:
            for s in d[mp][jn]:
                total += 1
                k = norm_q(s["q"])
                if k in seen:
                    dups.append((ver+"/"+mp+"/"+jn, s["q"], seen[k]))
                else:
                    seen[k] = (ver+"/"+mp+"/"+jn, s["q"])
for n in [1,2,3,4,5]:
    d = json.load(open(os.path.join(DATA, f"soal_pr{n}.json"), encoding="utf-8"))
    for mp in d:
        for s in d[mp]:
            total += 1
            k = norm_q(s["q"])
            if k in seen:
                dups.append(("PR"+str(n)+"/"+mp, s["q"], seen[k]))
            else:
                seen[k] = ("PR"+str(n)+"/"+mp, s["q"])

print(f"Total soal: {total}")
if dups:
    print(f"  DITEMUKAN {len(dups)} duplikat:")
    for src, q, prev in dups[:30]:
        print(f"    [{src}] \"{q}\" == [{prev[0]}] \"{prev[1]}\"")
    if len(dups)>30: print(f"    ... dan {len(dups)-30} lainnya")
else:
    print("  ✅ TIDAK ADA duplikat teks soal. Semua unik.")

# ===== Ringkasan struktur =====
print("\n=== Ringkasan struktur final ===")
for ver in ["v2","v3"]:
    d = json.load(open(os.path.join(DATA, f"soal_{ver}.json"), encoding="utf-8"))
    for mp in d:
        for jn in d[mp]:
            npg = sum(1 for s in d[mp][jn] if s["tipe"]=="pg")
            nis = sum(1 for s in d[mp][jn] if s["tipe"]=="isian")
            print(f"  {ver} {mp}/{jn}: {npg}PG + {nis}Isian")
for n in [1,2,3,4,5]:
    d = json.load(open(os.path.join(DATA, f"soal_pr{n}.json"), encoding="utf-8"))
    for mp in d:
        npg = sum(1 for s in d[mp] if s["tipe"]=="pg")
        nis = sum(1 for s in d[mp] if s["tipe"]=="isian")
        print(f"  PR{n} {mp}: {npg}PG + {nis}Isian")
