# -*- coding: utf-8 -*-
"""Merge Budaya Banyumasan (mapel ke-8) ke soal_v2/v3/pr1-5.json yang sudah
berisi 7 mapel. HANYA menambah mapel 'Budaya Banyumasan', tidak menyentuh
7 mapel lain. Cek duplikat global setelah merge.
"""
import os, json, random

DATA = "/home/z/my-project/scripts/data"
MP = "Budaya Banyumasan"
bn = json.load(open(os.path.join(DATA, "baru_banyumas.json"), encoding="utf-8"))

def shuffle_pg(soal, seed):
    if soal.get("tipe") != "pg": return soal
    rnd = random.Random(seed)
    opsi = list(soal["opsi"]); benar = opsi[0]
    rnd.shuffle(opsi)
    soal = dict(soal); soal["opsi"] = opsi; soal["jawaban"] = opsi.index(benar)
    return soal

# ===== Merge ke v2 & v3 =====
for ver in ["v2", "v3"]:
    target = os.path.join(DATA, f"soal_{ver}.json")
    d = json.load(open(target, encoding="utf-8"))
    seed_base = 4000 if ver == "v2" else 5000
    if MP not in d: d[MP] = {}
    if "Remidian" not in d[MP]: d[MP]["Remidian"] = []
    if "Pengayaan" not in d[MP]: d[MP]["Pengayaan"] = []
    for i, s in enumerate(bn.get(f"{ver}_Remidian", [])):
        d[MP]["Remidian"].append(shuffle_pg(s, seed_base + hash(MP + f"{ver}_Remidian" + str(i)) % 99999))
    for i, s in enumerate(bn.get(f"{ver}_Pengayaan", [])):
        d[MP]["Pengayaan"].append(shuffle_pg(s, seed_base + hash(MP + f"{ver}_Pengayaan" + str(i)) % 99999))
    with open(target, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(f"  → {ver}: mapel = {list(d.keys())}")
    print(f"      {MP}/Remidian: {len(d[MP]['Remidian'])}, Pengayaan: {len(d[MP]['Pengayaan'])}")

# ===== Merge ke PR1-5 =====
for n in [1,2,3,4,5]:
    pk = f"PR{n}"
    target = os.path.join(DATA, f"soal_pr{n}.json")
    d = json.load(open(target, encoding="utf-8"))
    seed_base = 6000 + n*100
    if MP not in d: d[MP] = []
    for i, s in enumerate(bn.get(pk, [])):
        d[MP].append(shuffle_pg(s, seed_base + hash(MP + pk + str(i)) % 99999))
    with open(target, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(f"  → pr{n}: {len(d)} mapel, total soal {sum(len(d[m]) for m in d)} | {MP}: {len(d[MP])}")

# ===== Cek duplikat global =====
import re
def norm(q): return re.sub(r'[^a-z0-9]', '', q.strip().lower())
print("\n=== Cek duplikasi teks soal GLOBAL (v2,v3,PR1-5 × 8 mapel) ===")
seen = {}; dups = []; total = 0
for ver in ["v2","v3"]:
    d = json.load(open(os.path.join(DATA, f"soal_{ver}.json"), encoding="utf-8"))
    for mp in d:
        for jn in d[mp]:
            for s in d[mp][jn]:
                total += 1
                k = norm(s["q"])
                if k in seen: dups.append((f"{ver}/{mp}/{jn}", s["q"], seen[k]))
                else: seen[k] = (f"{ver}/{mp}/{jn}", s["q"])
for n in [1,2,3,4,5]:
    d = json.load(open(os.path.join(DATA, f"soal_pr{n}.json"), encoding="utf-8"))
    for mp in d:
        for s in d[mp]:
            total += 1
            k = norm(s["q"])
            if k in seen: dups.append((f"PR{n}/{mp}", s["q"], seen[k]))
            else: seen[k] = (f"PR{n}/{mp}", s["q"])
print(f"Total soal: {total}")
if dups:
    print(f"  DITEMUKAN {len(dups)} duplikat:")
    for src, q, prev in dups[:20]:
        print(f"    [{src}] {q[:60]}  ==  [{prev[0]}]")
else:
    print("  ✅ TIDAK ADA duplikat. Semua unik.")

# ===== Ringkasan struktur final =====
print("\n=== Ringkasan struktur final (8 mapel) ===")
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
