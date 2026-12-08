#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifikasi akhir 2 file HTML kuis Remidi/Pengayaan v2 & v3 + backend."""
import os, re, json, base64

DL = "/home/z/my-project/download"
BE = os.path.join(DL, "apps_script_backend")
EXPECT = {"Remidian":{"pg":10,"isian":5},"Pengayaan":{"pg":3,"isian":2}}
MAPEL = ["Matematika","Bahasa Indonesia","IPAS","Pendidikan Pancasila"]

def extract_js(html):
    m = re.search(r'<script>(.*?)</script>', html, re.S)
    return m.group(1) if m else ""

def decode_q(js):
    m = re.search(r'const _Q\s*=\s*"([^"]+)"', js)
    if not m: return None, "const _Q tidak ditemukan"
    try:
        return json.loads(base64.b64decode(m.group(1)).decode("utf-8")), "ok"
    except Exception as e:
        return None, f"decode gagal: {e}"

print("="*68)
print("VERIFIKASI KUIS REMIDI/PENGAYAAN v2 & v3")
print("="*68)
allok = True
for ver in ["v2","v3"]:
    fn = os.path.join(DL, f"kuis_remidi_pengayaan_{ver}.html")
    html = open(fn, encoding="utf-8").read()
    js = extract_js(html)
    soal, msg = decode_q(js)
    print(f"\n=== {ver} ({os.path.basename(fn)}, {os.path.getsize(fn):,} bytes) ===")
    if not soal:
        print(f"  GAGAL decode soal: {msg}"); allok=False; continue
    # cek struktur
    ok_struct = True
    for mp in MAPEL:
        for jn in ["Remidian","Pengayaan"]:
            exp = EXPECT[jn]
            try:
                items = soal[mp][jn]
            except Exception as e:
                print(f"  GAGAL: {mp}/{jn} tidak ada ({e})"); ok_struct=False; allok=False; continue
            npg = sum(1 for s in items if s.get("tipe")=="pg")
            nis = sum(1 for s in items if s.get("tipe")=="isian")
            # cek tiap PG punya opsi 4 & jawaban int <4
            pg_ok = all(len(s.get("opsi",[]))==4 and 0<=int(s.get("jawaban",-1))<4 for s in items if s.get("tipe")=="pg")
            # cek tiap isian punya jawaban (string/list non-empty)
            is_ok = all(s.get("jawaban") for s in items if s.get("tipe")=="isian")
            st = "OK" if (npg==exp["pg"] and nis==exp["isian"] and pg_ok and is_ok) else "GAGAL"
            if st=="GAGAL": ok_struct=False; allok=False
            print(f"  [{st}] {mp}/{jn}: {npg}PG + {nis}Isian (ekspek {exp['pg']}+{exp['isian']}) | opsi4={pg_ok} | isian_kunci={is_ok}")
    # cek TIDAK ada kunci/pembahasan/ulasan di HTML hasil
    bad_terms = ["Pembahasan","Kunci Jawaban","btn-ulasan","ulasan-list","jawaban_benar","r-review"]
    found = [t for t in bad_terms if t in html]
    print(f"  [{'OK' if not found else 'GAGAL'}] tidak ada kunci/pembahasan/ulasan: {found or '—'}")
    if found: allok=False
    # cek ada nilai-only result
    must = ["r-skor","skor-besar","Nilai Akhir","submitRemidi","attemptsRemidi","BACKEND_URL"]
    missing = [t for t in must if t not in html]
    print(f"  [{'OK' if not missing else 'GAGAL'}] elemen nilai-only & backend ada: {missing or 'semua ada'}")
    if missing: allok=False
    # cek responsive (viewport)
    resp = 'name="viewport"' in html and "clamp(" in html and "@media" in html
    print(f"  [{'OK' if resp else 'GAGAL'}] responsive (viewport+clamp+media)")
    if not resp: allok=False

# === backend konsistensi ===
print(f"\n=== BACKEND ({os.path.join(BE,'Code.gs')}) ===")
code = open(os.path.join(BE,"Code.gs"), encoding="utf-8").read()
be_checks = {
    "case submitRemidi": "case \"submitRemidi\"" in code,
    "case attemptsRemidi": "case \"attemptsRemidi\"" in code,
    "fungsi handleSubmitRemidi": "function handleSubmitRemidi" in code,
    "fungsi handleGetAttemptsRemidi": "function handleGetAttemptsRemidi" in code,
    "fungsi setupRemidi": "function setupRemidi" in code,
    "sheet Remidi_Hasil": "Remidi_Hasil" in code,
    "sheet Remidi_Rekap_v2": "Remidi_Rekap_v2" in code,
    "sheet Remidi_Rekap_v3": "Remidi_Rekap_v3" in code,
    "setup() panggil setupRemidi": "setupRemidi()" in code,
    "menu setupRemidi di onOpen": "Setup Sheet Remidi/Pengayaan" in code,
    "resetAll mencakup Remidi": "Remidi_Rekap_v3" in code.split("function resetAll")[1].split("function")[0] if "function resetAll" in code else False,
}
for k,v in be_checks.items():
    print(f"  [{'OK' if v else 'GAGAL'}] {k}")
    if not v: allok=False

print(f"\n{'='*68}\nHASIL: {'SEMUA OK ✅' if allok else 'ADA YANG GAGAL ❌'}")
print("="*68)
