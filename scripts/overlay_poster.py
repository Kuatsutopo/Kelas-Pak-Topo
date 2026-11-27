#!/usr/bin/env python3
"""Overlay teks Indonesia (judul + kartu bernomor) di atas background poster AI.
Strategi: render teks Indonesia via PIL agar terbaca jelas (AI gibberish dihindari).
Layout: header banner judul + 3-4 kartu bernomor dengan poin materi.
Output: /home/z/my-project/download/poster-<mapel>.png
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

BG = "/home/z/my-project/scripts/poster_bg"
OUT = "/home/z/my-project/download"
os.makedirs(OUT, exist_ok=True)

FONT_BOLD = "/usr/share/fonts/truetype/chinese/NotoSansSC-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/chinese/NotoSansSC-Regular.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/noto-serif-sc/NotoSerifSC-SemiBold.ttf"

TEMA = {
  "matematika":  {"nama":"Matematika","warna":(15,81,50),"soft":(236,253,245),"grad":(16,185,129),"icon":"📐"},
  "ipas":        {"nama":"IPAS","warna":(6,95,70),"soft":(236,253,245),"grad":(34,197,94),"icon":"🌱"},
  "b_indonesia": {"nama":"Bahasa Indonesia","warna":(29,78,216),"soft":(239,246,255),"grad":(59,130,246),"icon":"📚"},
  "pancasila":   {"nama":"Pendidikan Pancasila","warna":(180,83,9),"soft":(255,251,235),"grad":(245,158,11),"icon":"🦅"},
  "b_inggris":   {"nama":"Bahasa Inggris","warna":(124,45,18),"soft":(255,247,237),"grad":(249,115,22),"icon":"🔤"},
  "b_jawa":      {"nama":"Bahasa Jawa","warna":(126,34,206),"soft":(250,245,255),"grad":(168,85,247),"icon":"🎭"},
  "seni_rupa":   {"nama":"Seni Rupa","warna":(190,24,93),"soft":(253,242,248),"grad":(236,72,153),"icon":"🎨"},
  "b_banyumas":  {"nama":"Budaya Banyumasan","warna":(21,128,57),"soft":(240,253,244),"grad":(22,163,74),"icon":"🍛"},
}

# Kartu materi per mapel: (nomor, judul_kartu, poin_list)
KARTU = {
  "matematika": [
    ("1","Bilangan & Nilai Tempat",["Angka punya nilai sesuai posisi: satuan, puluhan, ratusan, ribuan.","Contoh: 53.482 = 50.000 + 3.000 + 400 + 80 + 2."]),
    ("2","Faktor & Kelipatan",["Faktor = pembagi habis. Kelipatan = hasil perkalian.","FPB 12 & 18 = 6. KPK 4 & 6 = 12."]),
    ("3","Pecahan & Persen",["1/2 = 0,5 = 50%.  3/4 = 0,75 = 75%.","Pecahan senilai: 1/2 = 2/4 = 3/6."]),
    ("4","Pola Bilangan",["Naik: 5, 10, 15, 20 (+5). Turun: 100, 90, 80 (-10).","Genap: 2,4,6,8. Ganjil: 1,3,5,7."]),
  ],
  "ipas": [
    ("1","Bentuk Energi",["Gerak, kimia, panas, cahaya, listrik, bunyi.","Contoh: matahari = panas + cahaya."]),
    ("2","Mengubah Energi",["Listrik → cahaya (lampu). Kimia → panas (kompor).","Energi tak bisa diciptakan, hanya berubah bentuk."]),
    ("3","Gaya & Gesek",["Gaya ubah bentuk/arah/kecepatan benda.","Gesek menghambat: sepeda melambat lalu berhenti."]),
    ("4","Fotosintesis",["Daun + air + CO2 + cahaya → glukosa + oksigen.","Tumbuhan membuat makanan sendiri."]),
  ],
  "b_indonesia": [
    ("1","Teks Cerita & Tokoh",["Tokoh utama, antagonis, protagonis.","Setting = tempat & waktu kejadian."]),
    ("2","Kalimat Transitif",["Transitif: S + P + O. 'Ibu memasak nasi.'","Intransitif: S + P. 'Adik tertawa.'"]),
    ("3","Ide Pokok",["Inti pikiran dalam paragraf.","Deduktif: di awal. Induktif: di akhir."]),
    ("4","Imbuhan me- & ber-",["me- = aksi: membaca, menulis.","ber- = memiliki: bersepatu, bertangan."]),
  ],
  "pancasila": [
    ("1","Keberagaman Bangsa",["Bhinneka Tunggal Ika: berbeda tetapi satu.","Suku, agama, ras, budaya beragam."]),
    ("2","Pemerintahan Desa",["Kepala desa, sekretaris, kepala dusun.","BPD = pengawas pemerintahan desa."]),
    ("3","Hak & Kewajiban",["Hak: pendidikan, kasih sayang.","Kewajiban: belajar, hormat orang tua."]),
    ("4","Lambang Pancasila",["1 Bintang, 2 Rantai, 3 Beringin, 4 Banteng, 5 Padi-Kapas.","Garuda: 17-8-1945."]),
  ],
  "b_inggris": [
    ("1","Telling Time",["'What time is it?' 'It's seven o'clock.'","a.m. = pagi. p.m. = sore/malam."]),
    ("2","Daily Activities",["Morning: wake up, take a bath, go to school.","He/She + s: She wakes up at five."]),
    ("3","Taste",["Sweet = manis. Sour = asam. Salty = asin.","Bitter = pahit. Spicy = pedas."]),
    ("4","Toys",["Ball, doll, car, robot, kite, teddy bear.","'I have a doll.' 'She has a robot.'"]),
  ],
  "b_jawa": [
    ("1","Geguritan",["Puisi bahasa Jawa, basa rinengga.","Ngungkapake rasa & piwulang."]),
    ("2","Tokoh Yudhistira",["Satriya Pinandhita, tansah jujur.","Watak: jujur, andhap asor, setya."]),
    ("3","Tradhisi Begalan",["Seni Banyumasan di upacara mantenan.","6 piranti: ilir, tampah, iwen, kukusan, tatak, lanayu."]),
    ("4","Sandhangan Swara",["Tarung = o. Suku = u. Peting = i.","Nambah swara ing aksara Jawa."]),
  ],
  "seni_rupa": [
    ("1","Sketsa & Unsur",["Garis, raut, bentuk, tekstur, nada.","Sketsa cepat pakai pensil/arang."]),
    ("2","Sketsa Kostum",["Rancangan pakaian sesuai tema tokoh.","Cantumkan warna, motif, aksesori."]),
    ("3","Bahan Keras",["Tanah liat: coiling, pinching, slab.","Gips: cetak, ukir, tempel."]),
    ("4","Seni 2D & 3D",["2D: lukisan, poster (datar).","3D: patung, gerabah, diorama (volume)."]),
  ],
  "b_banyumas": [
    ("1","Tata Krama Sekolah",["Salam: 'Sugeng enjing, Pak/Bu.'","Angkat tangan sebelum pitakon."]),
    ("2","Makanan Khas",["Combro = singkong + oncom digoreng.","Mendoan = tempe tepung setengah matang."]),
    ("3","Permainan Bentengan",["2 regu rebut benteng lawan.","Pemain kacabut = metu saka game."]),
    ("4","Kesenian Begalan",["Pethilan Bharatayuda di mantenan.","Pesen: ketenangan, kasabaran, pangayoman."]),
  ],
}

W, H = 768, 1344  # portrait poster

def load_font(path, size):
    return ImageFont.truetype(path, size)

def draw_text_center(draw, cx, y, text, font, fill, max_w=None):
    bbox = draw.textbbox((0,0), text, font=font)
    tw = bbox[2]-bbox[0]
    x = cx - tw//2
    if max_w and tw > max_w:
        # wrap
        words = text.split()
        line, lines = "", []
        for w in words:
            test = (line+" "+w).strip()
            if draw.textlength(test, font=font) > max_w:
                lines.append(line); line = w
            else: line = test
        if line: lines.append(line)
        for i, ln in enumerate(lines):
            b = draw.textbbox((0,0), ln, font=font)
            draw.text((cx-(b[2]-b[0])//2, y+i*int(size*1.3)), ln, font=font, fill=fill)
        return y + len(lines)*int(size*1.3)
    draw.text((x, y), text, font=font, fill=fill)
    return y + (bbox[3]-bbox[1]) + 6

def draw_wrap(draw, x, y, text, font, fill, max_w, lh):
    words = text.split()
    line, lines = "", []
    for w in words:
        test = (line+" "+w).strip()
        if draw.textlength(test, font=font) > max_w:
            if line: lines.append(line)
            line = w
        else: line = test
    if line: lines.append(line)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def rounded_rect(draw, xy, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

for key, t in TEMA.items():
    bg_path = f"{BG}/{key}.png"
    if not os.path.exists(bg_path):
        print(f"SKIP {key}: bg tidak ada")
        continue
    # load bg, resize ke poster size, redupkan sedikit agar teks menonjol
    bg = Image.open(bg_path).convert("RGBA").resize((W,H), Image.LANCZOS)
    # overlay cream translucent di area teks (header + kartu)
    canvas = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(canvas)
    
    # === HEADER BANNER (judul mapel) ===
    header_h = 130
    # background banner gradient-like: solid warna mapel
    rounded_rect(d, [30, 28, W-30, 28+header_h], 22, fill=t["warna"]+(240,))
    # judul
    f_title = load_font(FONT_SERIF, 48)
    draw_text_center(d, W//2, 52, t["nama"], f_title, (255,255,255,255))
    # subtitle
    f_sub = load_font(FONT_BOLD, 22)
    draw_text_center(d, W//2, 108, "Rangkuman Materi Kelas 4 SD", f_sub, (255,255,255,230))
    # emoji bulat di kiri banner
    d.ellipse([48, 48, 96, 96], fill=(255,255,255,255))
    f_emoji = load_font(FONT_BOLD, 40)
    draw_text_center(d, 72, 56, t["icon"], f_emoji, t["warna"]+(255,))
    # badge kanan
    f_badge = load_font(FONT_BOLD, 16)
    bw = draw_text_center.__wrapped__ if False else None
    badge_text = "Kurikulum Merdeka"
    bb = d.textbbox((0,0), badge_text, font=f_badge)
    bw_, bh_ = bb[2]-bb[0]+24, bb[3]-bb[1]+16
    rounded_rect(d, [W-30-bw_-8, 52, W-30-8, 52+bh_], bh_//2, fill=(255,255,255,40), outline=(255,255,255,180), width=2)
    draw_text_center(d, W-30-8-bw_//2, 56, badge_text, f_badge, (255,255,255,255))
    
    # === KARTU MATERI ===
    kartu = KARTU[key]
    y = 28 + header_h + 28  # mulai di bawah header
    card_w = W - 60
    card_x = 30
    f_num = load_font(FONT_SERIF, 30)
    f_kjudul = load_font(FONT_BOLD, 22)
    f_poin = load_font(FONT_REG, 17)
    
    for nomor, judul, poin in kartu:
        # hitung tinggi kartu berdasarkan isi
        lh = 24
        poin_text = "  •  ".join(poin)  # gabung poin
        # estimasi tinggi
        test_h = 16 + 28  # padding + judul line
        # wrap poin
        all_lines = []
        for p in poin:
            lines = []
            words = p.split()
            line = ""
            for w in words:
                test = (line+" "+w).strip()
                if d.textlength(test, font=f_poin) > card_w - 90:
                    if line: lines.append(line)
                    line = w
                else: line = test
            if line: lines.append(line)
            all_lines.append(lines)
        poin_h = sum(len(l)*lh + 8 for l in all_lines)  # 8px gap antar poin
        card_h = 16 + 28 + poin_h + 14
        
        # gambar kartu
        rounded_rect(d, [card_x, y, card_x+card_w, y+card_h], 18, fill=(255,255,255,245), outline=t["warna"]+(80,), width=2)
        # nomor bulat di kiri atas kartu
        d.ellipse([card_x+14, y+14, card_x+58, y+58], fill=t["warna"]+(255,))
        nb = d.textbbox((0,0), nomor, font=f_num)
        draw_text_center(d, card_x+36, y+18, nomor, f_num, (255,255,255,255))
        # judul kartu
        d.text((card_x+72, y+22), judul, font=f_kjudul, fill=t["warna"]+(255,))
        # poin
        py = y + 56
        for lines in all_lines:
            for ln in lines:
                # bullet
                d.ellipse([card_x+24, py+8, card_x+30, py+14], fill=t["grad"]+(255,))
                d.text((card_x+40, py), ln, font=f_poin, fill=(55,55,60,255))
                py += lh
            py += 6
        y += card_h + 14
    
    # === FOOTER ===
    f_foot = load_font(FONT_REG, 16)
    draw_text_center(d, W//2, H-44, "SD Negeri 1 Tinggarjaya · Ruang Belajar Pak Topo", f_foot, (80,80,90,230))
    
    # composite: bg + canvas
    final = Image.alpha_composite(bg, canvas).convert("RGB")
    out_path = f"{OUT}/poster-{key}.png"
    final.save(out_path, "PNG", optimize=True)
    print(f"OK: {out_path} ({os.path.getsize(out_path)} bytes)")

print("\nSelesai. 8 poster di", OUT)
