#!/usr/bin/env python3
"""Uji end-to-end buat_dokumen.py: bikin materi.json + 2 gambar dummy, jalankan generator."""
import json, os, subprocess, sys
from PIL import Image

WORK = '/home/z/my-project/scripts/test_bahan_ajar'
os.makedirs(WORK, exist_ok=True)

# 2 gambar dummy (16:9 + 3:4)
img1 = WORK + '/gambar_1_utama.png'
img2 = WORK + '/gambar_2_infografis.png'
Image.new('RGB', (1280, 720), (100, 150, 200)).save(img1)
Image.new('RGB', (900, 1200), (220, 180, 90)).save(img2)

materi = {
    "judul": "Bahan Ajar: Bentuk Energi dan Perubahannya",
    "mapel": "IPAS",
    "kelas": "Kelas 4 SD",
    "tujuan": "Peserta didik mampu mengidentifikasi bentuk energi dan menjelaskan perubahannya dalam kehidupan sehari-hari.",
    "apersepsi": "Pernahkah kamu melihat setrika menyala? Dari mana asal panasnya? Mari kita selidiki bersama.",
    "isi_materi": [
        {"subjudul": "A. Energi Panas (Kalor)",
         "teks": "Energi panas atau kalor membuat benda bertambah suhunya. Contoh: api memanaskan air hingga mendidih. Energi panas berpindah dari benda bersuhu tinggi ke benda bersuhu rendah.",
         "gambar": img1,
         "caption": "Gambar 1. Perpindahan energi panas dari api ke air."},
        {"subjudul": "B. Energi Cahaya",
         "teks": "Energi cahaya membuat kita bisa melihat. Sumbernya matahari, lampu, dan lilin. Cahaya merambat lurus dan dapat dipantulkan oleh cermin.",
         "gambar": img2,
         "caption": "Gambar 2. Infografis sumber energi cahaya."}
    ],
    "latihan_soal": [
        "1. Sebutkan 3 sumber energi cahaya di sekitarmu!",
        "2. Setrika listrik mengubah energi listrik menjadi energi apa?",
        "3. Mengapa cahaya dikatakan merambat lurus? Jelaskan dengan contoh!"
    ],
    "kunci_jawaban": [
        "1. Matahari, lampu, dan lilin.",
        "2. Energi panas (kalor).",
        "3. Cahaya merambat lurus karena bayangan benda terbentuk tajam di balik benda tidak tembus cahaya, contoh bayangan tubuh saat tertembus sinar matahari."
    ]
}
with open(WORK + '/materi.json', 'w', encoding='utf-8') as f:
    json.dump(materi, f, ensure_ascii=False, indent=2)

out_docx = WORK + '/Bahan_Ajar.docx'
script = '/home/z/my-project/skills/bahan-ajar-pro/scripts/buat_dokumen.py'
r = subprocess.run([sys.executable, '-I', script, WORK + '/materi.json', out_docx],
                   capture_output=True, text=True)
print("=== STDOUT ===")
print(r.stdout)
print("=== STDERR ===")
print(r.stderr[-400:] if r.stderr else '(none)')
print("=== FILES ===")
for fn in os.listdir(WORK):
    p = WORK + '/' + fn
    print(f"{fn}: {os.path.getsize(p)} bytes")
