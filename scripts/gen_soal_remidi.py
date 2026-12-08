#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator Soal Remidian & Pengayaan — 4 Mapel Utama Kelas 4 SD
Mengikuti aturan docx skill scene/exam: A4, info baris, opsi tabel borderless,
penomoran manual, garis jawaban isian, kunci+pembahasan file terpisah.

Menghasilkan 8 file di /home/z/my-project/download/:
  Remidian_<Mapel>.docx          + Remidian_<Mapel>_Kunci.docx
  Pengayaan_<Mapel>.docx         + Pengayaan_<Mapel>_Kunci.docx
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

DL = "/home/z/my-project/download"
os.makedirs(DL, exist_ok=True)

SEKOLAH = "SD Negeri 1 Tinggarjaya"
TAHUN = "Tahun Pelajaran 2026/2027 · SAS 1"

# ============================================================
# KONTEN SOAL — disusun per mapel
# setiap mapel punya: remidian {pg:[10], isian:[5]}, pengayaan {pg:[3], isian:[2]}
# tiap PG: {q, o:[4], a:idx, pb:pembahasan}
# tiap Isian: {q, j:jawaban, pb:pembahasan}
# ============================================================
DATA = {
    "Matematika": {
        "remidian": {
            "pg": [
                {"q":"Hasil dari 327 + 456 = ...","o":["783","683","673","773"],"a":1,
                 "pb":"327 + 456: satuan 7+6=13 (tulis 3 simpan 1), puluhan 2+5+1=8, ratusan 3+4=7 → 783."},
                {"q":"Hasil dari 800 − 348 = ...","o":["452","442","552","462"],"a":0,
                 "pb":"800 − 348: 800 − 300 = 500, 500 − 48 = 452."},
                {"q":"Hasil dari 45 × 12 = ...","o":["450","540","630","440"],"a":1,
                 "pb":"45 × 12 = 45 × 10 + 45 × 2 = 450 + 90 = 540."},
                {"q":"Hasil dari 864 ÷ 6 = ...","o":["134","144","124","154"],"a":1,
                 "pb":"864 ÷ 6 = 144. Cek: 144 × 6 = 864 (benar)."},
                {"q":"Faktor dari 24 adalah ...","o":["1,2,3,4,6,8,12,24","1,2,4,6,12,24","1,2,3,6,8,24","1,3,6,8,24"],"a":0,
                 "pb":"Faktor 24 = bilangan yang habis membagi 24: 1,2,3,4,6,8,12,24."},
                {"q":"KPK dari 4 dan 6 adalah ...","o":["8","12","24","2"],"a":1,
                 "pb":"Kelipatan 4: 4,8,12,..; kelipatan 6: 6,12,..; KPK pertama yang sama = 12."},
                {"q":"FPB dari 12 dan 18 adalah ...","o":["2","3","6","9"],"a":2,
                 "pb":"Faktor 12: 1,2,3,4,6,12; faktor 18: 1,2,3,6,9,18; FPB = 6 (terbesar yang sama)."},
                {"q":"Pecahan senilai dari 1/2 adalah ...","o":["2/3","3/5","2/4","3/7"],"a":2,
                 "pb":"1/2 = 2/4 (kalikan pembilang & penyebut dengan 2). Cek 1/2 = 0,5 dan 2/4 = 0,5."},
                {"q":"Hasil dari 1/4 + 2/4 = ...","o":["3/4","2/8","3/8","1/4"],"a":0,
                 "pb":"Penyebut sama, jumlahkan pembilang: 1+2=3, penyebut tetap 4 → 3/4."},
                {"q":"Pola bilangan 2, 4, 6, 8, ... suku berikutnya adalah ...","o":["9","10","12","16"],"a":1,
                 "pb":"Setiap suku bertambah 2 (bilangan genap). 8 + 2 = 10."},
            ],
            "isian": [
                {"q":"Hasil dari 1.250 + 675 = ...","j":"1.925","pb":"1.250 + 675 = 1.925."},
                {"q":"KPK dari 3 dan 5 adalah ...","j":"15","pb":"Kelipatan 3: 3,6,9,12,15; kelipatan 5: 5,10,15; KPK = 15."},
                {"q":"FPB dari 16 dan 24 adalah ...","j":"8","pb":"Faktor 16: 1,2,4,8,16; faktor 24: 1,2,3,4,6,8,12,24; FPB = 8."},
                {"q":"Bentuk paling sederhana dari 2/5 + 1/5 = ...","j":"3/5","pb":"Penyebut sama, 2+1=3 → 3/5 (sudah sederhana)."},
                {"q":"Tiga suku berikutnya dari pola 5, 10, 15, ... adalah ..., ..., ...","j":"20, 25, 30","pb":"Pola bertambah 5: 15+5=20, 20+5=25, 25+5=30."},
            ],
        },
        "pengayaan": {
            "pg": [
                {"q":"Hasil dari 73 × 25 = ...","o":["1.625","1.825","1.725","1.575"],"a":1,
                 "pb":"73 × 25 = 73 × 20 + 73 × 5 = 1.460 + 365 = 1.825."},
                {"q":"KPK dari 6, 8, dan 12 adalah ...","o":["24","48","12","36"],"a":0,
                 "pb":"Kelipatan 6: 6,12,18,24; 8: 8,16,24; 12: 12,24; KPK = 24."},
                {"q":"Pecahan 3/4 = ... /12","o":["6","9","8","7"],"a":1,
                 "pb":"3/4 = (3×3)/(4×3) = 9/12. Cek 3/4 = 0,75 dan 9/12 = 0,75."},
            ],
            "isian": [
                {"q":"FPB dari 30 dan 45 adalah ...","j":"15","pb":"Faktor 30: 1,2,3,5,6,10,15,30; 45: 1,3,5,9,15,45; FPB = 15."},
                {"q":"Hasil dari 1 − 3/8 = ...","j":"5/8","pb":"1 = 8/8, jadi 8/8 − 3/8 = 5/8."},
            ],
        },
    },

    "Bahasa Indonesia": {
        "remidian": {
            "pg": [
                {"q":"Gagasan utama yang terdapat dalam sebuah paragraf disebut ...","o":["ide pokok","kalimat","paragraf","judul"],"a":0,
                 "pb":"Ide pokok adalah gagasan utama yang menjadi inti sebuah paragraf."},
                {"q":"Sinonim dari kata \"rajin\" adalah ...","o":["malas","tekun","lelah","letih"],"a":1,
                 "pb":"Sinonim = kata yang sama maknanya. Rajin ≈ tekun (rajin bekerja = tekun bekerja)."},
                {"q":"Antonim dari kata \"besar\" adalah ...","o":["luas","tinggi","kecil","panjang"],"a":2,
                 "pb":"Antonim = lawan kata. Lawan besar = kecil."},
                {"q":"Kalimat tanya diakhiri dengan tanda ...","o":["titik (.)","seru (!)","tanya (?)","koma (,)"],"a":2,
                 "pb":"Kalimat tanya (interrogatif) diakhiri tanda tanya (?)."},
                {"q":"Kalimat yang menyampaikan keterangan/informasi disebut kalimat ...","o":["tanya","berita","perintah","seru"],"a":1,
                 "pb":"Kalimat berita (deklaratif) menyampaikan informasi, diakhiri titik."},
                {"q":"Kata ganti orang pertama adalah ...","o":["kamu","dia","saya","mereka"],"a":2,
                 "pb":"Kata ganti orang pertama = yang bicara tentang dirinya: saya, aku."},
                {"q":"Teks yang menceritakan rangkaian peristiwa disebut teks ...","o":["narasi","deskripsi","persuasi","eksposisi"],"a":0,
                 "pb":"Teks narasi menceritakan peristiwa secara berurutan (cerita)."},
                {"q":"Judul sebuah cerita biasanya terletak di ...","o":["akhir cerita","tengah cerita","awal cerita","kaki cerita"],"a":2,
                 "pb":"Judul cerita terletak di awal, sebelum isi cerita dimulai."},
                {"q":"Bagian cerita yang berisi kapan dan di mana peristiwa terjadi disebut ...","o":["orientasi","komplikasi","resolusi","koda"],"a":0,
                 "pb":"Orientasi = pengenalan: waktu, tempat, dan pelaku pada awal cerita."},
                {"q":"Sebuah paragraf minimal terdiri atas ... kalimat.","o":["1","2","3","4"],"a":1,
                 "pb":"Satu paragraf idealnya minimal 2 kalimat (kalimat utama + kalimat penjelas)."},
            ],
            "isian": [
                {"q":"Sinonim dari kata \"indah\" adalah ...","j":"cantik / elok","pb":"Indah ≈ cantik/elok/permai (sama maknanya: menarik dipandang)."},
                {"q":"Antonim dari kata \"tinggi\" adalah ...","j":"rendah / pendek","pb":"Lawan kata tinggi = rendah (untuk tempat/posisi) atau pendek (untuk benda)."},
                {"q":"Kalimat yang menyatakan pertanyaan disebut kalimat ...","j":"tanya / interrogatif","pb":"Kalimat tanya menanyakan sesuatu, diakhiri tanda tanya (?)."},
                {"q":"Cerita yang tidak benar-benar terjadi (khayalan) disebut cerita ...","j":"fiksi","pb":"Fiksi = cerita rekaan/tidak nyata, misalnya dongeng dan legenda."},
                {"q":"Bagian awal yang memperkenalkan tokoh dan latar cerita disebut ...","j":"orientasi","pb":"Orientasi ada di awal cerita: tokoh, waktu, dan tempat diperkenalkan."},
            ],
        },
        "pengayaan": {
            "pg": [
                {"q":"Pesan moral yang terkandung dalam sebuah cerita disebut ...","o":["tema","amanat","alur","latar"],"a":1,
                 "pb":"Amanat = pesan moral yang ingin disampaikan pengarang lewat cerita."},
                {"q":"Yang menjadi pokok cerita/topik besar cerita disebut ...","o":["tema","amanat","judul","tokoh"],"a":0,
                 "pb":"Tema = pokok/topik besar yang menjadi dasar sebuah cerita."},
                {"q":"Percakapan antartokoh dalam cerita disebut ...","o":["monolog","dialog","narasi","deskripsi"],"a":1,
                 "pb":"Dialog = percakapan antartokoh, biasanya diapit tanda petik (\"...\")."},
            ],
            "isian": [
                {"q":"Pelajaran yang dapat dipetik dari sebuah cerita disebut ...","j":"amanat / pesan moral","pb":"Amanat = pesan/pelajaran yang dapat dipetik pembaca dari cerita."},
                {"q":"Bagian akhir cerita yang berisi penyelesaian masalah disebut ...","j":"resolusi","pb":"Resolusi = penyelesaian masalah di akhir cerita."},
            ],
        },
    },

    "IPAS": {
        "remidian": {
            "pg": [
                {"q":"Sumber energi cahaya terbesar di Bumi adalah ...","o":["lilin","matahari","lampu","bulan"],"a":1,
                 "pb":"Matahari adalah sumber energi cahaya terbesar bagi Bumi."},
                {"q":"Saat setrika listrik dinyalakan, energi listrik berubah menjadi energi ...","o":["gerak","cahaya","panas","bunyi"],"a":2,
                 "pb":"Setrika: energi listrik → energi panas (kalor) yang menghangatkan besi setrika."},
                {"q":"Kipas angin mengubah energi listrik menjadi energi ...","o":["panas","gerak (angin)","cahaya","kimia"],"a":1,
                 "pb":"Kipas: listrik → gerak baling-baling → menghasilkan angin (energi gerak)."},
                {"q":"Cahaya merambat secara ...","o":["lurus","lengkung","zig-zag","acak"],"a":0,
                 "pb":"Cahaya merambat lurus. Buktinya bayangan benda terbentuk tajam."},
                {"q":"Tumbuhan hijau membuat makanannya melalui proses ...","o":["respirasi","fotosintesis","penguapan","pembusukan"],"a":1,
                 "pb":"Fotosintesis: tumbuhan memakai cahaya matahari untuk membuat makanan dari air dan CO₂."},
                {"q":"Wujud zat di alam ada ... macam.","o":["2","3","4","5"],"a":1,
                 "pb":"Wujud zat ada 3: padat, cair, dan gas."},
                {"q":"Saat air mendidih, air berubah wujud dari cair menjadi ...","o":["padat","gas (uap)","cair","bening"],"a":1,
                 "pb":"Air mendidih → menguap → menjadi uap (wujud cair → gas)."},
                {"q":"Daur air dimulai dari penguapan, lalu terbentuk ..., kemudian turun sebagai hujan.","o":["awan","es","embun","salju"],"a":0,
                 "pb":"Penguapan → uap naik → terkumpul jadi awan → jatuh sebagai hujan."},
                {"q":"Akar pada tumbuhan berfungsi untuk ...","o":["bernapas","menyerap air dan zat hara","fotosintesis","berkembang biak"],"a":1,
                 "pb":"Akar menyerap air dan zat hara dari dalam tanah untuk tumbuhan."},
                {"q":"Tumbuhan membutuhkan cahaya matahari terutama untuk ...","o":["bernapas","berkembang biak","fotosintesis","tumbuh tinggi"],"a":2,
                 "pb":"Cahaya matahari dipakai tumbuhan untuk fotosintesis membuat makanan."},
            ],
            "isian": [
                {"q":"Energi yang membuat kita dapat melihat benda disebut energi ...","j":"cahaya","pb":"Energi cahaya membuat kita dapat melihat benda di sekitar."},
                {"q":"Pada saat lampu menyala, energi listrik berubah menjadi energi ... dan ...","j":"cahaya dan panas","pb":"Lampu: listrik → cahaya (untuk penerangan) + panas (lamu pijar terasa hangat)."},
                {"q":"Contoh benda berwujud padat adalah ...","j":"batu / meja / buku","pb":"Wujud padat = bentuk tetap, contohnya batu, meja, buku (salah satu)."},
                {"q":"Air yang dibiarkan di freezer lama-lama akan membeku menjadi ...","j":"es (padat)","pb":"Air (cair) + dingin → membeku jadi es (wujud padat)."},
                {"q":"Tumbuhan berdaun hijau membuat makanannya melalui proses ...","j":"fotosintesis","pb":"Fotosintesis = proses membuat makanan memakai cahaya matahari, air, dan CO₂."},
            ],
        },
        "pengayaan": {
            "pg": [
                {"q":"Saat lampu pijar menyala, sebagian energi listrik berubah menjadi ... selain cahaya.","o":["bunyi","panas","gerak","kimia"],"a":1,
                 "pb":"Lampu pijar menghasilkan cahaya + panas (karena itu pijar terasa hangat)."},
                {"q":"Energi gerak pada sepeda yang sedang melaju berasal dari ...","o":["baterai","otak kaki pengendara","angin","listrik"],"a":1,
                 "pb":"Sepeda bergerak karena energi otot/gerak kaki pengendara yang mengayuh."},
                {"q":"Bunyi dapat merambat melalui ...","o":["ruang hampa"," zat padat, cair, dan gas","cahaya saja","kertas saja"],"a":1,
                 "pb":"Bunyi merambat melalui zat padat, cair, dan gas (tidak lewat ruang hampa)."},
            ],
            "isian": [
                {"q":"Energi yang terdapat pada benda yang sedang bergerak disebut energi ...","j":"gerak","pb":"Benda bergerak memiliki energi gerak (kinetik), mis. bola menggelinding."},
                {"q":"Matahari merupakan sumber energi ... bagi kehidupan di Bumi.","j":"panas dan cahaya","pb":"Matahari sumber energi panas & cahaya utama bagi Bumi dan makhluk hidup."},
            ],
        },
    },

    "Pendidikan Pancasila": {
        "remidian": {
            "pg": [
                {"q":"Pancasila sebagai dasar negara terdiri atas ... sila.","o":["4","5","6","3"],"a":1,
                 "pb":"Pancasila terdiri atas 5 sila."},
                {"q":"Lambang sila ke-1 adalah ...","o":["bintang","rantai","pohon beringin","kepala banteng"],"a":0,
                 "pb":"Sila ke-1 (Ketuhanan) dilambangkan bintang."},
                {"q":"Lambang sila ke-4 adalah ...","o":["padi dan kapas","rantai","kepala banteng","pohon beringin"],"a":2,
                 "pb":"Sila ke-4 (Kerakyatan) dilambangkan kepala banteng."},
                {"q":"\"Keadilan sosial bagi seluruh rakyat Indonesia\" adalah bunyi sila ke-...","o":["3","4","5","2"],"a":2,
                 "pb":"Sila ke-5: Keadilan sosial bagi seluruh rakyat Indonesia."},
                {"q":"Norma yang mengatur hubungan manusia dengan Tuhan Yang Maha Esa adalah norma ...","o":["hukum","agama","kesopanan","kesusilaan"],"a":1,
                 "pb":"Norma agama mengatur hubungan manusia dengan Tuhan Yang Maha Esa."},
                {"q":"Berikut yang termasuk hak anak di sekolah adalah ...","o":["membayar SPP","mendapat pendidikan","menjaga kebersihan","mengikuti upacara"],"a":1,
                 "pb":"Mendapat pendidikan adalah hak anak. Membayar SPP/menjaga kebersihan = kewajiban."},
                {"q":"Berikut yang termasuk kewajiban siswa di sekolah adalah ...","o":["bermain","belajar dengan tekun","tidur siang","menonton TV"],"a":1,
                 "pb":"Belajar dengan tekun adalah kewajiban siswa di sekolah."},
                {"q":"Semangat gotong royong paling sesuai dengan sila ke-...","o":["1","3","4","5"],"a":2,
                 "pb":"Gotong royong = musyawarah mufakat, mencerminkan sila ke-4 (Kerakyatan)."},
                {"q":"Burung garuda sebagai lambang negara memegang perisai bertuliskan ...","o":["Bhinneka Tunggal Ika","Pancasila","Merdeka","Satu Nusa"],"a":0,
                 "pb":"Burung Garuda Pancasila mencengkeram perisai bertuliskan \"Bhinneka Tunggal Ika\"."},
                {"q":"Bentuk negara kita, Indonesia, adalah ...","o":["negara kesatuan","negara federal","negara serikat","negara konfederasi"],"a":0,
                 "pb":"NKRI = Negara Kesatuan Republik Indonesia."},
            ],
            "isian": [
                {"q":"Dasar negara Indonesia adalah ...","j":"Pancasila","pb":"Pancasila adalah dasar negara Indonesia, terdiri atas 5 sila."},
                {"q":"Lambang sila ke-2 (Kemanusiaan yang adil dan beradab) adalah ...","j":"rantai","pb":"Sila ke-2 dilambangkan rantai (simbol persatuan/persaudaraan manusia)."},
                {"q":"Sikap menghargai pendapat orang lain dalam musyawarah mencerminkan sila ke-...","j":"4","pb":"Menghargai pendapat & musyawarah mufakat = inti sila ke-4 (Kerakyatan)."},
                {"q":"Norma yang berlaku dan disepakati di lingkungan sekolah disebut norma ...","j":"peraturan / sekolah","pb":"Norma di sekolah = norma peraturan (aturan tertulis sekolah), yang harus ditaati siswa."},
                {"q":"Semboyan \"Bhinneka Tunggal Ika\" berarti ...","j":"berbeda-beda tetapi tetap satu jua","pb":"Bhinneka Tunggal Ika: berbeda-beda tetapi tetap satu (kesatuan) — sebutan bagi Indonesia."},
            ],
        },
        "pengayaan": {
            "pg": [
                {"q":"Lambang sila ke-3 (Persatuan Indonesia) adalah ...","o":["pohon beringin","bintang","padi kapas","kepala banteng"],"a":0,
                 "pb":"Sila ke-3 (Persatuan Indonesia) dilambangkan pohon beringin (akar menghubungkan)."},
                {"q":"Sikap toleransi terhadap teman yang berbeda agama mencerminkan sila ke-...","o":["1","2","3","4"],"a":0,
                 "pb":"Toleransi beragama = pengamalan sila ke-1 (Ketuhanan Yang Maha Esa)."},
                {"q":"Lambang sila ke-2 (Kemanusiaan yang adil dan beradab) berbentuk ...","o":["bintang","rantai","kepala banteng","pohon beringin"],"a":1,
                 "pb":"Sila ke-2 (Kemanusiaan) dilambangkan rantai (melambangkan persatuan/persaudaraan manusia)."},
            ],
            "isian": [
                {"q":"Lambang sila ke-3 adalah ...","j":"pohon beringin","pb":"Pohon beringin melambangkan Persatuan Indonesia (sila ke-3)."},
                {"q":"\"Persatuan Indonesia\" tercantum dalam sila ke-...","j":"3","pb":"Sila ke-3 berbunyi \"Persatuan Indonesia\"."},
            ],
        },
    },
}

# ============================================================
# FUNGSI PEMBANTU (python-docx)
# ============================================================
FONT = "Times New Roman"
BODY_SZ = 11  # pt

def set_run_font(run, font=FONT, sz=BODY_SZ, bold=False, italic=False, color=None):
    run.font.name = font
    run.font.size = Pt(sz)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    # CJK font fallback
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    rfonts.set(qn('w:eastAsia'), font)

def set_cell_no_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    for edge in ('top','left','bottom','right'):
        b = OxmlElement(f'w:{edge}')
        b.set(qn('w:val'),'nil')
        borders.append(b)
    tcPr.append(borders)

def add_para(doc, text, bold=False, size=BODY_SZ, align=WD_ALIGN_PARAGRAPH.LEFT,
             before=0, after=60, line=312, italic=False, color=None, indent_first=0):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before); pf.space_after = Pt(after)
    pf.line_spacing = 1.5
    if indent_first:
        pf.first_line_indent = Pt(indent_first)
    r = p.add_run(text)
    set_run_font(r, sz=size, bold=bold, italic=italic, color=color)
    return p

def add_centered(doc, text, bold=False, size=BODY_SZ, after=40, color=None):
    return add_para(doc, text, bold=bold, size=size, align=WD_ALIGN_PARAGRAPH.CENTER,
                    after=after, color=color)

def info_row(doc):
    """Baris info siswa: tabel borderless 3 kolom (Nama / Kelas / Tanggal)."""
    t = doc.add_table(rows=1, cols=3)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    labels = ["Nama : ____________________", "Kelas : __________", "Tanggal : ____________"]
    aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT]
    for i, c in enumerate(t.rows[0].cells):
        set_cell_no_borders(c)
        p = c.paragraphs[0]
        p.alignment = aligns[i]
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(labels[i])
        set_run_font(r, sz=11)
    add_para(doc, "", after=40)

def add_pg(doc, num, item):
    """Pilihan ganda: nomor+soal, lalu opsi dalam tabel borderless (auto 1/2/4 kolom)."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(120); p.paragraph_format.space_after = Pt(40)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.keep_with_next = True
    r = p.add_run(f"{num}. {item['q']}")
    set_run_font(r, sz=11)
    # deteksi panjang opsi
    opts = item['o']
    maxlen = max(len(o) for o in opts)
    if maxlen <= 8:
        cols = 4; rows = 1
    elif maxlen <= 20:
        cols = 2; rows = 2
    else:
        cols = 1; rows = 4
    t = doc.add_table(rows=rows, cols=cols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    letters = ['A','B','C','D']
    idx = 0
    for r_ in range(rows):
        for c_ in range(cols):
            cell = t.rows[r_].cells[c_]
            set_cell_no_borders(cell)
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.5
            cp.paragraph_format.space_before = Pt(20)
            cp.paragraph_format.space_after = Pt(20)
            if idx < len(opts):
                run = cp.add_run(f"{letters[idx]}. {opts[idx]}")
                set_run_font(run, sz=11)
                idx += 1
    add_para(doc, "", after=40)

def add_isian(doc, num, item):
    """Isian singkat: nomor+soal, garis jawaban isian di bawah."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(120); p.paragraph_format.space_after = Pt(40)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.keep_with_next = True
    r = p.add_run(f"{num}. {item['q']}")
    set_run_font(r, sz=11)
    # garis jawaban isian (1 baris)
    line = doc.add_paragraph()
    line.paragraph_format.space_before = Pt(40); line.paragraph_format.space_after = Pt(60)
    line.paragraph_format.line_spacing = 1.5
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'6')
    bottom.set(qn('w:space'),'1'); bottom.set(qn('w:color'),'CCCCCC')
    pBdr.append(bottom)
    line._p.get_or_add_pPr().append(pBdr)
    line.add_run(" ")

# ============================================================
# BANGUN DOKUMEN
# ============================================================
def build_soal(mapel, jenis):
    """jenis: 'Remidian' atau 'Pengayaan'."""
    doc = Document()
    # page setup A4
    sec = doc.sections[0]
    sec.page_width = Twips(11906); sec.page_height = Twips(16838)
    sec.top_margin = Twips(850); sec.bottom_margin = Twips(850)
    sec.left_margin = Twips(1200); sec.right_margin = Twips(1200)
    # style default
    doc.styles['Normal'].font.name = FONT
    doc.styles['Normal'].font.size = Pt(11)
    # ---- HEADER ----
    add_centered(doc, SEKOLAH, bold=True, size=14, after=20, color="000000")
    add_centered(doc, f"LEMBAR {jenis.upper()} {mapel}", bold=True, size=13, after=20)
    add_centered(doc, f"{TAHUN}", bold=False, size=11, after=80)
    # garis pemisah
    sep = doc.add_paragraph()
    sep.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sep.paragraph_format.space_after = Pt(80)
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'12')
    bottom.set(qn('w:space'),'1'); bottom.set(qn('w:color'),'000000')
    pBdr.append(bottom); sep._p.get_or_add_pPr().append(pBdr)
    sep.add_run(" ")
    # info baris
    info_row(doc)
    # petunjuk
    petunjuk = (
        f"Petunjuk: {jenis} ini dapat dikerjakan sebanyak 2 (dua) kesempatan. "
        "Pada kesempatan pertama, kerjakan seluruh soal sebisamu. Kunci jawaban beserta "
        "pembahasan baru akan dibagikan pada kesempatan kedua, setelah seluruh siswa "
        "selesai mengerjakan. Tulis jawaban pada tempat yang disediakan."
    )
    add_para(doc, petunjuk, italic=True, size=10, after=120, color="333333")
    # ---- BAGIAN A: PILIHAN GANDA ----
    sec_a = DATA[mapel][jenis.lower().replace('remidian','remidian').replace('pengayaan','pengayaan')]
    add_para(doc, f"A. PILIHAN GANDA", bold=True, size=12, before=120, after=80)
    add_para(doc, f"Lingkari huruf (A, B, C, atau D) pada jawaban yang paling benar.",
             italic=True, size=10, after=120, color="333333")
    pg_list = sec_a["pg"]
    for i, item in enumerate(pg_list, 1):
        add_pg(doc, i, item)
    # ---- BAGIAN B: ISIAN SINGKAT ----
    add_para(doc, f"B. ISIAN SINGKAT", bold=True, size=12, before=160, after=80)
    add_para(doc, f"Lengkapi titik-titik dengan jawaban singkat dan tepat.",
             italic=True, size=10, after=120, color="333333")
    isian_list = sec_a["isian"]
    for i, item in enumerate(isian_list, 1):
        add_isian(doc, i, item)
    # footer dengan nomor
    footer = doc.sections[0].footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run
    return doc

def build_kunci(mapel, jenis):
    """Dokumen kunci+pembahasan terpisah."""
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Twips(11906); sec.page_height = Twips(16838)
    sec.top_margin = Twips(850); sec.bottom_margin = Twips(850)
    sec.left_margin = Twips(1200); sec.right_margin = Twips(1200)
    doc.styles['Normal'].font.name = FONT
    doc.styles['Normal'].font.size = Pt(11)
    add_centered(doc, SEKOLAH, bold=True, size=14, after=20, color="000000")
    add_centered(doc, f"KUNCI JAWABAN & PEMBAHASAN", bold=True, size=13, after=20)
    add_centered(doc, f"{jenis} {mapel} · {TAHUN}", bold=False, size=11, after=120)
    catatan = (
        "Catatan: Kunci jawaban & pembahasan ini dibagikan pada kesempatan kedua, "
        "setelah seluruh siswa selesai mengerjakan. Pembahasan singkat membantu siswa "
        "memahami letak kesalahan sebelum mencoba kembali."
    )
    add_para(doc, catatan, italic=True, size=10, after=120, color="333333")
    sec_a = DATA[mapel][jenis.lower()]
    # Kunci PG
    add_para(doc, "A. KUNCI PILIHAN GANDA + PEMBAHASAN", bold=True, size=12, before=80, after=80)
    letters = ['A','B','C','D']
    for i, item in enumerate(sec_a["pg"], 1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(80); p.paragraph_format.space_after = Pt(40)
        p.paragraph_format.line_spacing = 1.5
        r1 = p.add_run(f"{i}. {letters[item['a']]}. {item['o'][item['a']]}")
        set_run_font(r1, sz=11, bold=True)
        p2 = doc.add_paragraph()
        p2.paragraph_format.left_indent = Pt(18)
        p2.paragraph_format.space_after = Pt(60)
        p2.paragraph_format.line_spacing = 1.5
        r2 = p2.add_run(f"Pembahasan: {item['pb']}")
        set_run_font(r2, sz=10, italic=True, color="333333")
    # Kunci Isian
    add_para(doc, "B. KUNCI ISIAN SINGKAT + PEMBAHASAN", bold=True, size=12, before=160, after=80)
    for i, item in enumerate(sec_a["isian"], 1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(80); p.paragraph_format.space_after = Pt(40)
        p.paragraph_format.line_spacing = 1.5
        r1 = p.add_run(f"{i}. {item['j']}")
        set_run_font(r1, sz=11, bold=True)
        p2 = doc.add_paragraph()
        p2.paragraph_format.left_indent = Pt(18)
        p2.paragraph_format.space_after = Pt(60)
        p2.paragraph_format.line_spacing = 1.5
        r2 = p2.add_run(f"Pembahasan: {item['pb']}")
        set_run_font(r2, sz=10, italic=True, color="333333")
    return doc

# ============================================================
# MAIN — generate 8 file
# ============================================================
import re
def slug(s):
    return re.sub(r'\s+','_', s)

for mapel in DATA:
    for jenis in ("Remidian", "Pengayaan"):
        # soal
        doc_s = build_soal(mapel, jenis)
        fsoal = os.path.join(DL, f"{slug(mapel)}_{jenis}.docx")
        doc_s.save(fsoal)
        print("SOAL  :", fsoal, os.path.getsize(fsoal), "bytes")
        # kunci
        doc_k = build_kunci(mapel, jenis)
        fkunci = os.path.join(DL, f"{slug(mapel)}_{jenis}_Kunci.docx")
        doc_k.save(fkunci)
        print("KUNCI :", fkunci, os.path.getsize(fkunci), "bytes")

print("DONE — 8 file dibuat di", DL)
