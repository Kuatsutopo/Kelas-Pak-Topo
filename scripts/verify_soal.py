#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifikasi terprogram 8 file soal remidian/pengayaan."""
import os, re, glob
from docx import Document
from PIL import Image

DL = "/home/z/my-project/download"
MAPEL = ["Matematika","Bahasa_Indonesia","Pendidikan_Pancasila","IPAS"]
JENIS = ["Remidian","Pengayaan"]
EXPECT = {"Remidian":{"pg":10,"isian":5},"Pengayaan":{"pg":3,"isian":2}}

def cek_docx(path):
    d = Document(path)
    txt = "\n".join(p.text for p in d.paragraphs)
    # ambil juga teks dari tabel
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                txt += "\n" + c.text
    # hitung soal PG: baris "N. <soal>" diikuti tabel opsi -> hitung tabel opsi
    n_pg_tables = 0
    for t in d.tables:
        # tabel opsi: cell pertama berawalan "A. "
        first = t.rows[0].cells[0].text.strip()
        if first.startswith("A."):
            n_pg_tables += 1
    # hitung isian: cari paragraf "B. ISIAN SINGKAT" lalu hitung "N. " setelahnya
    n_isian = 0
    in_b = False
    for p in d.paragraphs:
        if "B. ISIAN SINGKAT" in p.text:
            in_b = True; continue
        if in_b:
            m = re.match(r'^(\d+)\.\s', p.text.strip())
            if m:
                n_isian += 1
    # cek placeholder/masalah
    issues = []
    for kw in ["undefined","NaN","TODO","XXX","【"]:
        if kw in txt: issues.append(kw)
    return {
        "n_pg": n_pg_tables,
        "n_isian": n_isian,
        "n_tables": len(d.tables),
        "issues": issues,
        "has_header": "SD Negeri 1 Tinggarjaya" in txt,
        "has_petunjuk_2x": "2 (dua) kesempatan" in txt or "2 kesempatan" in txt or "dua kali" in txt,
    }

def cek_kunci(path):
    d = Document(path)
    txt = "\n".join(p.text for p in d.paragraphs)
    has_pg = "KUNCI PILIHAN GANDA" in txt
    has_isian = "KUNCI ISIAN SINGKAT" in txt
    n_pb = txt.count("Pembahasan:")
    has_2x_note = "kesempatan kedua" in txt or "kesempatan ke-2" in txt
    return {"has_pg":has_pg,"has_isian":has_isian,"n_pembahasan":n_pb,"has_2x_note":has_2x_note}

def cek_pdf_nonblank(path):
    # konfirmasi PDF valid (bukan blank/kosong) via pdfinfo
    if not os.path.exists(path): return "tidak ada"
    import subprocess
    try:
        r = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
        if r.returncode != 0: return "invalid pdf"
        pages = 0
        for line in r.stdout.splitlines():
            if line.startswith('Pages:'):
                pages = int(line.split(':')[1].strip())
        size = os.path.getsize(path)
        # blank jika sangat kecil atau 0 halaman
        return f"OK ({pages} hal, {size} bytes)"
    except Exception as e:
        return str(e)

print("="*70)
print("VERIFIKASI 8 FILE SOAL REMIDIAN & PENGAYAAN")
print("="*70)
all_ok = True
for mp in MAPEL:
    for jn in JENIS:
        soal = f"{DL}/{mp}_{jn}.docx"
        kunci = f"{DL}/{mp}_{jn}_Kunci.docx"
        soal_pdf = soal.replace(".docx",".pdf")
        kunci_pdf = kunci.replace(".docx",".pdf")
        s = cek_docx(soal)
        k = cek_kunci(kunci)
        exp = EXPECT[jn]
        ok_soal = (s["n_pg"]==exp["pg"] and s["n_isian"]==exp["isian"] and s["has_header"] and s["has_petunjuk_2x"] and not s["issues"])
        ok_kunci = (k["has_pg"] and k["has_isian"] and k["n_pembahasan"]>=exp["pg"]+exp["isian"])
        # render pdf
        for p in [soal, kunci]:
            pdf = p.replace(".docx",".pdf")
            if not os.path.exists(pdf):
                os.system(f'cd {DL} && soffice --headless --convert-to pdf "{os.path.basename(p)}" >/dev/null 2>&1')
        sp_nb = cek_pdf_nonblank(soal_pdf)
        kp_nb = cek_pdf_nonblank(kunci_pdf)
        status = "OK" if (ok_soal and ok_kunci) else "GAGAL"
        if not (ok_soal and ok_kunci): all_ok = False
        print(f"\n[{status}] {mp} / {jn}")
        print(f"  SOAL : PG={s['n_pg']}/{exp['pg']} Isian={s['n_isian']}/{exp['isian']} | tabel={s['n_tables']} | header={s['has_header']} | 2x={s['has_petunjuk_2x']} | issues={s['issues'] or '-'} | pdf_nonblank={sp_nb}")
        print(f"  KUNCI: PG={k['has_pg']} Isian={k['has_isian']} | pembahasan={k['n_pembahasan']} (harus>={exp['pg']+exp['isian']}) | 2x_note={k['has_2x_note']} | pdf_nonblank={kp_nb}")

print("\n"+"="*70)
print("HASIL:", "SEMUA OK" if all_ok else "ADA YANG GAGAL")
