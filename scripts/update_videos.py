#!/usr/bin/env python3
"""Update data-portal.js: ganti array video tiap mapel jadi 6 video (lama+baru).
Pilih video terbaik per mapel, format judul & sumber rapi.
"""
import re, json

PATH = "/home/z/my-project/github_repo/public/data-portal.js"
src = open(PATH, encoding='utf-8').read()

# Video final per mapel (id, judul, sumber). Gabungan lama + baru, pilih 6 terbaik.
VIDEO_FINAL = {
  "matematika": [
    ("R5R51RHmbrI", "Nilai Tempat Bilangan — Matematika Kelas 4 SD", "Pojok Kelas"),
    ("6kM-GPczs-k", "Menentukan & Menggunakan Nilai Tempat Bilangan Cacah", "Buyung Andis"),
    ("V298M_22YNA", "FPB dan KPK — Matematika Kelas 4 SD", "Nita Cahyo"),
    ("qxYSQDnLhK8", "Cara Mencari FPB dan KPK dengan Sederhana", "Tintus Edu"),
    ("z4DvDVi6Ong", "Pecahan Senilai — Matematika Kelas 4 SD", "Kurikulum Merdeka"),
    ("lP_eabdWFo8", "Bab 2: Pecahan Senilai (Penjelasan Lengkap)", "Matematika Kelas 4 Semester 1"),
  ],
  "ipas": [
    ("nlXwuNHF8JM", "Proses Fotosintesis pada Tumbuhan — IPAS Kelas 4", "Ratih Setyaningrum"),
    ("7JTCfih_T3A", "Fotosintesis pada Tumbuhan (Penjelasan)", "Fendra Nugroho"),
    ("zjThHqsqpIQ", "Pengelompokan Hewan — IPAS Kelas 4 SD", "PMPD 2025"),
    ("UwAFvY_eoX4", "Hewan Berdasarkan Makanannya (Karnivora/Herbivora/Omnivora)", "Ida Matul Izah"),
    ("lmjtybyvuJk", "Rahasia Gaya Magnet — IPAS Kelas 4 SD", "Kurikulum Merdeka"),
    ("INw1dt9s4oE", "Jenis Hewan Berdasarkan Makanannya", "Aisah Nur Fitri"),
  ],
  "b_indonesia": [
    ("lfRMxnr0h2M", "Teks Narasi — Bahasa Indonesia Kelas 4", "Betty Marlina"),
    ("IFg9NaZtqZ4", "Teks Cerita — Bahasa Indonesia Kelas 4", "SD Birrul Sragen"),
    ("CfhmEyvUKTo", "Teks Narasi (Penjelasan & Contoh)", "Kejarcita"),
    ("BO056iHJ6co", "Kalimat Transitif & Intransitif — Kelas 4 SD", "Kurikulum Merdeka"),
    ("fFxujW9T5ec", "Kalimat Transitif dan Intransitif (Bab 2)", "Bahasa Indonesia Kelas 4"),
    ("iVb9A07WlwU", "Pembelajaran Bahasa Indonesia Kelas 4 SD", "Buk Yat Channel"),
  ],
  "pancasila": [
    ("9w9mODrBWnE", "Animasi Simbol Sila Pancasila", "Hikmah Triyani"),
    ("qD339HjXGBk", "Makna 5 Lambang Sila Pancasila", "Majalah Bobo"),
    ("_0PvJh-RE9M", "Lagu Simbol Sila Pancasila (Lagu Anak)", "DenDis"),
    ("faQcT9WSuco", "Hak dan Kewajiban — PPKN Kelas 4 Bab 2", "Bimbel Online"),
    ("C8UEQlge4yQ", "Hak dan Kewajiban Anak — Pendidikan Pancasila", "Guru Belajar86"),
    ("OTyVK-sUBIw", "Garuda Pancasila — Lagu Wajib Nasional", "Lagu Nasional"),
  ],
  "b_inggris": [
    ("d3ulKq-pQ8Q", "Telling Time — Bahasa Inggris Kelas 4 SD", "Kurikulum Merdeka"),
    ("ThwiGd5EaZI", "Daily Activities & Daily Routines", "Bahasa Inggris Kelas 4"),
    ("LBTW92gwepQ", "Pet Animals — Binatang Peliharaan", "Kejarcita"),
    ("Y5vN0FRg050", "My Pets — Binatang Peliharaanku", "Miss Esti"),
    ("RU_e4MUFNfQ", "Fruits and Vegetables — Bahasa Inggris Kelas 4", "Primagama Jepara"),
    ("W5MunpE_nMk", "Favourite Food & Drink — Kelas 4", "Video Pendidikan Indonesia"),
  ],
  "b_jawa": [
    ("Enb-jclXiy8", "Mengenal Sandhangan Aksara Jawa", "Bahasa Jawa Kelas 4"),
    ("N_SS8SCc90I", "Sandhangan Aksara Jawa — Semester 2", "Kurikulum Merdeka"),
    ("fnFE0ur6BJE", "Basa Ngoko lan Krama — Unggah-ungguh Basa", "Iimsani"),
    ("Y5r0nYpKGAg", "Sinau Unggah-ungguh Basa Kelas 4", "Evi Wulandari"),
    ("1AbQ64pr5CA", "Sinau Tatakrama ing Pacelathon", "SAE SMART"),
    ("dHIFlnKlW2I", "Belajar Menulis Aksara Jawa (Ha Na Ca Ra Ka)", "Belajar Aksara Jawa"),
  ],
  "seni_rupa": [
    ("y__iORZ-n8M", "Praktik Teknik Pilin (Coiling) Tanah Liat — Membuat Gerabah", "Dea Permata"),
    ("6o00tCNxsmo", "Teknik Pinching dan Coiling Keramik", "Martkas Seni"),
    ("8ZAncVL9OwI", "Praktik Membuat Diorama Sederhana — Kelas 4", "Mustikaa"),
    ("b0oU54cFHvA", "Miniatur Rumah Adat — Praktik Kelas 4", "SD Muhtadin TV"),
    ("FFcqlMfl5h0", "Praktik Membuat Poster 'Hemat Energi'", "Janu Art"),
    ("LEHcmgi5uc8", "Membuat Gerabah dari Tanah Liat (Tutorial)", "Kurikulum Merdeka"),
  ],
  "b_banyumas": [
    ("Jekvp3p0yAo", "Membuat Combro — Budaya Banyumasan Kelas 4", "Materi Mulok Kelas 4 SD"),
    ("BfvFoV0aLv8", "Resep Gorengan Mudah (Combro/Mendoan)", "Dapur Atik"),
    ("s071gXhTz0M", "Kesenian Ebeg Banyumasan — Gelar Seni Rakyat", "Badan Penghubung Jateng"),
    ("Pzywo6IAE9U", "Kesenian Rakyat Kuda Kepang 'Ebeg Banyumasan'", "Indonesia Culture"),
    ("fnkLThZIvBo", "Lebih Dekat dgn Kesenian Ebeg Asli Banyumas", "Cahunsoedcom"),
    ("8Rhqj6yd1tI", "Begalan Banyumasan — Tradisi Seni", "Kesenian Banyumasan"),
  ],
}

def build_video_array(vids):
    lines = ["    video: ["]
    for vid, judul, sumber in vids:
        lines.append(f'      {{id:"{vid}", judul:"{judul}", sumber:"{sumber}"}},')
    lines.append("    ],")
    return "\n".join(lines)

for mapel, vids in VIDEO_FINAL.items():
    # pola: cari blok video:[...] untuk mapel ini, ganti
    # pattern: "mapel": {... video: [ ... ]\n
    pattern = re.compile(
        r'("' + re.escape(mapel) + r'": \{.*?)(video: \[.*?\n    \]),',
        re.DOTALL
    )
    m = pattern.search(src)
    if not m:
        print(f"SKIP {mapel} (pattern tidak ketemu)")
        continue
    new_array = build_video_array(vids).rstrip(',')
    src = src[:m.start(1)+len(m.group(1))] + new_array + src[m.end(2):]
    print(f"OK {mapel}: {len(vids)} video")

open(PATH, 'w', encoding='utf-8').write(src)
print("\nCek syntax...")
import subprocess
r = subprocess.run(['node','--check',PATH], capture_output=True, text=True)
print("SYNTAX OK" if r.returncode==0 else "ERR: "+r.stderr[:200])
