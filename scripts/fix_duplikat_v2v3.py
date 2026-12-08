#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Perbaiki duplikat teks soal yang tersisa di v2/v3 (semua di mapel lama).
Ganti redaksi isian/PG yang bentrok agar seluruh sistem unik."""
import os, json, random

DATA = "/home/z/my-project/scripts/data"

def norm_q(q):
    return "".join(c.lower() for c in q if c.isalnum())

def fix(path, edits):
    """edits: list of (mapel, jenis, index, new_q, [new_jawaban_opt])"""
    d = json.load(open(path, encoding="utf-8"))
    for mp, jn, idx, new_q, *rest in edits:
        d[mp][jn][idx]["q"] = new_q
        if rest and rest[0] is not None:
            d[mp][jn][idx]["jawaban"] = rest[0]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)

# ===== v2 perbaikan =====
# Pancasila Remidian: isian #10, #11, #13 duplikat dengan PG #0, #4, #9 di paket yang sama
# Pancasila Pengayaan: isian #3 duplikat PG #0 di paket yang sama
v2_edits = [
    # Pancasila Remidian isian #10 "Dasar negara Indonesia adalah ..." → ubah jadi soal beda
    ("Pendidikan Pancasila","Remidian",10,
     "Negara Indonesia berdasarkan ... dalam UUD 1945.",
     ["Pancasila"]),
    # Pancasila Remidian isian #11 "Lambang sila ke-3 adalah ..." → ubah
    ("Pendidikan Pancasila","Remidian",11,
     "Silancana (pohon beringin) melambangkan sila ke-...",
     ["3"]),
    # Pancasila Remidian isian #13 'Semboyan "Bhinneka Tunggal Ika" berarti ...' → ubah
    ("Pendidikan Pancasila","Remidian",13,
     'Pada perisai Garuda, tulisan semboyan yang berarti "berbeda-beda tetapi tetap satu" berbunyi ...',
     ["Bhinneka Tunggal Ika"]),
    # Pancasila Pengayaan isian #3 "Lambang negara Indonesia adalah ..." → ubah
    ("Pendidikan Pancasila","Pengayaan",3,
     "Burung yang menjadi lambang negara RI dan menggambarkan sila Pancasila adalah ...",
     ["Garuda","Garuda Pancasila"]),
]
fix(os.path.join(DATA,"soal_v2.json"), v2_edits)
print("v2 diperbaiki")

# ===== v3 perbaikan =====
# Pancasila Remidian: PG #0 "Lambang sila ke-1 adalah ..." duplikat v2; isian #10 "Lambang sila ke-5 adalah ..." duplikat v2
# Matematika Remidian: PG #6 "FPB dari 24 dan 36 adalah ..." duplikat v2 Matematika Pengayaan isian #3
v3_edits = [
    # Pancasila Remidian PG #0 → ubah redaksi
    ("Pendidikan Pancasila","Remidian",0,
     "Bintang merupakan lambang dari sila ke-...",
     None),  # jawaban tetap, q saja diubah
    # Pancasila Remidian isian #10 "Lambang sila ke-5 adalah ..." → ubah
    ("Pendidikan Pancasila","Remidian",10,
     "Padi dan kapas menjadi lambang sila ke-...",
     ["5"]),
    # Matematika Remidian PG #6 "FPB dari 24 dan 36 adalah ..." → ubah angka agar beda
    ("Matematika","Remidian",6,
     "FPB dari 36 dan 48 adalah ...",
     None),  # q diubah tapi jawaban lama mungkin masih valid? cek
]
# Catatan: PG FPB 36 dan 48 = 12. Jawaban lama FPB 24 dan 36 = 12 juga kebetulan sama!
# Tapi opsi distraktornya beda. Cek dulu, kalau jawaban benarnya beda, update opsi.
d3 = json.load(open(os.path.join(DATA,"soal_v3.json"),encoding="utf-8"))
s = d3["Matematika"]["Remidian"][6]
print(f"  v3 Mat Remidian #6 sebelum: q={s['q']} opsi={s['opsi']} jawaban_idx={s['jawaban']}")
# FPB 24&36: opsi [12,6,9,4] idx 0 → setelah shuffle idx = s['jawaban']
# FPB 36&48 = 12. Kita buat opsi baru [12,6,24,4] lalu shuffle deterministik
benar_baru = "12"
distractor = ["6","24","4"]
opsi_baru = [benar_baru] + distractor
rnd = random.Random(7707)
rnd.shuffle(opsi_baru)
s["opsi"] = opsi_baru
s["jawaban"] = opsi_baru.index(benar_baru)
s["q"] = "FPB dari 36 dan 48 adalah ..."
s["pembahasan"] = "Faktor 36: 1,2,3,4,6,9,12,18,36; 48: 1,2,3,4,6,8,12,16,24,48; FPB = 12."
print(f"  v3 Mat Remidian #6 sesudah: q={s['q']} opsi={s['opsi']} jawaban_idx={s['jawaban']}")
with open(os.path.join(DATA,"soal_v3.json"),"w",encoding="utf-8") as f:
    json.dump(d3, f, ensure_ascii=False, indent=1)
print("v3 diperbaiki")

# ===== Cek ulang duplikasi global =====
print("\n=== Cek ulang duplikasi GLOBAL ===")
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
print(f"Total: {total} soal")
if dups:
    print(f"  SISA {len(dups)} duplikat:")
    for src, q, prev in dups:
        print(f"    [{src}] \"{q}\" == [{prev[0]}] \"{prev[1]}\"")
else:
    print("  ✅ TIDAK ADA duplikat. Semua unik!")
