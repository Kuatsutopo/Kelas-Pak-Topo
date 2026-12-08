#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator data soal PR (Pekerjaan Rumah) — 5 paket.
- 4 mapel: Matematika, Bahasa Indonesia, IPAS, Pendidikan Pancasila.
- Tiap paket × mapel: 5 PG + 3 Isian = 8 soal.
- Soal BARU, tidak ada yang sama persis (teks soal) dengan v2/v3 maupun antar paket PR.
- Pembahasan disimpan untuk referensi guru (TIDAK ditampilkan ke siswa).
"""
import os, json, random

DATA_DIR = "/home/z/my-project/scripts/data"
os.makedirs(DATA_DIR, exist_ok=True)
MAPEL = ["Matematika", "Bahasa Indonesia", "IPAS", "Pendidikan Pancasila"]

def shuffle_opsi(opsi_benar_dulu, seed):
    rnd = random.Random(seed)
    opsi = list(opsi_benar_dulu)
    benar_text = opsi[0]
    rnd.shuffle(opsi)
    return opsi, opsi.index(benar_text)

def make_pg(q, opsi_benar_dulu, pembahasan, seed):
    opsi, idx = shuffle_opsi(opsi_benar_dulu, seed)
    return {"tipe": "pg", "q": q, "opsi": opsi, "jawaban": idx, "pembahasan": pembahasan}

def make_isian(q, jawaban, pembahasan):
    keys = jawaban if isinstance(jawaban, list) else [jawaban]
    return {"tipe": "isian", "q": q, "jawaban": keys, "pembahasan": pembahasan}

# ============================================================
# PAKET PR1 — redaksi sudah divariasikan vs v2/v3
# ============================================================
PR1 = {
 "Matematika": [
  make_pg("Hasil dari 275 + 348 = ...", ["623","613","633","523"],"275+348: 5+8=13, 7+4+1=12, 2+3+1=6 → 623.", 11),
  make_pg("Hasil dari 900 − 467 = ...", ["433","443","423","533"],"900−467 = 900−500+33 = 433.", 12),
  make_pg("Hasil dari 47 × 12 = ...", ["564","554","574","464"],"47×12 = 470+94 = 564.", 13),
  make_pg("Hasil dari 832 ÷ 8 = ...", ["104","114","96","108"],"832÷8 = 104.", 14),
  make_pg("Faktor dari 24 adalah ...", ["1,2,3,4,6,8,12,24","1,2,3,4,6,12,24","1,2,3,6,8,24","1,2,4,8,12,24"],"Faktor 24 = 1,2,3,4,6,8,12,24.", 15),
  make_isian("KPK dari 6 dan 14 adalah ...", ["42"],"KPK 6 & 14 = 42."),
  make_isian("FPB dari 16 dan 40 adalah ...", ["8"],"FPB 16 & 40 = 8."),
  make_isian("Pola bilangan 5, 10, 15, 20, ... suku berikutnya adalah ...", ["25"],"Bertambah 5. 20+5=25."),
 ],
 "Bahasa Indonesia": [
  make_pg("Sinonim dari kata \"gembira\" adalah ...", ["senang","sedih","marah","lelah"],"Gembira ≈ senang.", 21),
  make_pg("Antonim dari kata \"bersih\" adalah ...", ["kotor","gelap","basah","rusak"],"Lawan bersih = kotor.", 22),
  make_pg("Kalimat tanya diakhiri dengan tanda ...", ["tanya (?)","titik (.)","seru (!)","koma (,)"],"Kalimat tanya diakhiri (?).", 23),
  make_pg("Kata ganti orang pertama adalah ...", ["saya","kamu","dia","mereka"],"Orang pertama = saya, aku.", 24),
  make_pg("Dongeng tentang binatang yang berisi pesan moral disebut ...", ["fabel","mite","sage","legenda"],"Fabel = cerita binatang berisi moral.", 25),
  make_isian("Sinonim dari kata \"ramai\" adalah ...", ["riuh","rame","riuh rendah"],"Ramai ≈ riuh."),
  make_isian("Antonim dari kata \"naik\" adalah ...", ["turun"],"Lawan naik = turun."),
  make_isian("Kalimat yang menyatakan perasaan takjub atau kagum termasuk kalimat ...", ["seru","seru/perintah"],"Kalimat seru."),
 ],
 "IPAS": [
  make_pg("Energi yang dihasilkan lampu yang menyala adalah energi ...", ["cahaya","panas","gerak","bunyi"],"Lampu: listrik → cahaya.", 31),
  make_pg("Saat air dipanaskan terus-menerus, lama-lama berubah menjadi ...", ["uap","es","padat","keras"],"Air mendidih menguap.", 32),
  make_pg("Fungsi utama daun pada tumbuhan adalah ...", ["fotosintesis","menyerap air","berkembang biak","menyimpan makanan"],"Daun = fotosintesis.", 33),
  make_pg("Bunyi berasal dari ...", ["getaran","cahaya","panas","listrik"],"Bunyi dari getaran.", 34),
  make_pg("Saat es batu mencair, wujudnya berubah dari ...", ["padat ke cair","cair ke padat","cair ke gas","padat ke gas"],"Padat → cair.", 35),
  make_isian("Setiap benda yang sedang bergerak memiliki energi ...", ["gerak","kinetik","gerak/kinetik"],"Energi gerak."),
  make_isian("Pembuatan makanan pada tumbuhan hijau disebut proses ...", ["fotosintesis"],"Fotosintesis."),
  make_isian("Air yang dibiarkan di dalam freezer lama-lama akan menjadi ...", ["es","padat","es/padat"],"Air membeku jadi es."),
 ],
 "Pendidikan Pancasila": [
  make_pg("Lambang sila ke-4 Pancasila adalah ...", ["kepala banteng","bintang","rantai","pohon beringin"],"Sila ke-4: kepala banteng.", 41),
  make_pg("Rumusan sila pertama Pancasila adalah ...", ["Ketuhanan Yang Maha Esa","Kemanusiaan yang adil","Persatuan Indonesia","Keadilan sosial"],"Sila ke-1.", 42),
  make_pg("Jumlah sila dalam Pancasila ada ... buah.", ["5","4","6","3"],"Pancasila ada 5 sila.", 43),
  make_pg("Semboyan negara Indonesia adalah ...", ["Bhinneka Tunggal Ika","Merdeka atau Mati","Satu Nusa Satu Bangsa","Persatuan Indonesia"],"Bhinneka Tunggal Ika.", 44),
  make_pg("Negara Kesatuan Republik Indonesia berbentuk ...", ["kesatuan","federal","serikat","konfederasi"],"NKRI = kesatuan.", 45),
  make_isian("Lambang sila ke-3 Pancasila adalah ...", ["pohon beringin","beringin"],"Pohon beringin."),
  make_isian("Rumusan sila kelima Pancasila adalah ...", ["Keadilan sosial bagi seluruh rakyat Indonesia","keadilan sosial"],"Keadilan sosial."),
  make_isian("Kewajiban siswa ketika berada di sekolah antara lain ...", ["belajar tekun","belajar dengan tekun","belajar"],"Belajar tekun."),
 ],
}

# ============================================================
# PAKET PR2
# ============================================================
PR2 = {
 "Matematika": [
  make_pg("Hasil dari 419 + 276 = ...", ["695","685","705","595"],"419+276 → 695.", 111),
  make_pg("Hasil dari 800 − 319 = ...", ["481","471","491","581"],"800−319 = 481.", 112),
  make_pg("Hasil dari 63 × 14 = ...", ["882","872","892","782"],"63×14 = 882.", 113),
  make_pg("Hasil dari 918 ÷ 9 = ...", ["102","112","92","108"],"918÷9 = 102.", 114),
  make_pg("FPB dari 18 dan 24 adalah ...", ["6","3","9","2"],"FPB 18 & 24 = 6.", 115),
  make_isian("KPK dari 5 dan 12 adalah ...", ["60"],"KPK 5 & 12 = 60."),
  make_isian("Pecahan senilai dari 1/4 = ... /8 adalah ...", ["2"],"1/4 = 2/8."),
  make_isian("Pola bilangan 8, 16, 24, 32, ... suku berikutnya adalah ...", ["40"],"Bertambah 8. 32+8=40."),
 ],
 "Bahasa Indonesia": [
  make_pg("Sinonim dari kata \"cantik\" adalah ...", ["indah","jelek","kusut","kusut"],"Cantik ≈ indah.", 121),
  make_pg("Antonim dari kata \"kuat\" adalah ...", ["lemah","lembut","kecil","ringan"],"Lawan kuat = lemah.", 122),
  make_pg("Kalimat berita (pernyataan) diakhiri dengan tanda ...", ["titik (.)","tanya (?)","seru (!)","titik dua (:)"],"Kalimat berita diakhiri titik.", 123),
  make_pg("Kata ganti yang merujuk pada orang ketiga adalah ...", ["dia","saya","kamu","kami"],"Orang ketiga = dia, ia, beliau.", 124),
  make_pg("Tempat dan waktu terjadinya suatu cerita disebut ...", ["latar","tokoh","alur","tema"],"Latar (setting).", 125),
  make_isian("Sinonim dari kata \"takut\" adalah ...", ["gentar","ngeri","gentar/ngeri"],"Takut ≈ gentar."),
  make_isian("Antonim dari kata \"kaya\" adalah ...", ["miskin"],"Lawan kaya = miskin."),
  make_isian("Kalimat yang diakhiri tanda seru (!) dapat berupa kalimat seru atau kalimat ...", ["perintah","perintah/ajakan"],"Perintah juga diakhiri (!)."),
 ],
 "IPAS": [
  make_pg("Energi yang dihasilkan kompor gas saat memasak adalah energi ...", ["panas","cahaya","bunyi","gerak"],"Kompor → panas.", 131),
  make_pg("Saat mentega dipanaskan, wujudnya berubah dari ...", ["padat ke cair","cair ke padat","cair ke gas","padat ke gas"],"Mentega meleleh: padat → cair.", 132),
  make_pg("Fungsi akar pada tumbuhan adalah ...", ["menyerap air dan zat hara","fotosintesis","bernapas","berkembang biak"],"Akar menyerap air & zat hara.", 133),
  make_pg("Perambatan cahaya matahari bersifat ...", ["lurus","lengkung","zig-zag","melingkar"],"Cahaya merambat lurus.", 134),
  make_pg("Saat air membeku di freezer, wujudnya berubah dari ...", ["cair ke padat","padat ke cair","cair ke gas","gas ke cair"],"Cair → padat.", 135),
  make_isian("Baterai menyimpan energi dalam bentuk energi ...", ["kimia","kimia/listrik"],"Energi kimia."),
  make_isian("Uap air di udara berubah menjadi titik air (embun). Perubahan wujud ini disebut ...", ["kondensasi","mengembun","kondensasi/mengembun"],"Kondensasi."),
  make_isian("Bagian tumbuhan yang menjadi tempat fotosintesis adalah ...", ["daun","daun/hijau"],"Daun."),
 ],
 "Pendidikan Pancasila": [
  make_pg("Lambang sila ke-1 Pancasila adalah ...", ["bintang","rantai","pohon beringin","kepala banteng"],"Sila ke-1: bintang.", 141),
  make_pg("Rumusan sila kedua Pancasila adalah ...", ["Kemanusiaan yang adil dan beradab","Ketuhanan Yang Maha Esa","Persatuan Indonesia","Keadilan sosial"],"Sila ke-2.", 142),
  make_pg("Padi dan kapas melambangkan sila ke-...", ["5","1","2","3"],"Padi & kapas = sila ke-5.", 143),
  make_pg("Lambang resmi negara Indonesia bernama ...", ["Garuda Pancasila","bintang","pohon beringin","burung merpati"],"Garuda Pancasila.", 144),
  make_pg("Warna bendera negara Indonesia adalah ...", ["Merah Putih","Putih Merah","Biru Kuning","Hijau Putih"],"Merah Putih.", 145),
  make_isian("Lambang sila ke-2 Pancasila adalah ...", ["rantai"],"Rantai."),
  make_isian("Bunyi sila ketiga Pancasila adalah ...", ["Persatuan Indonesia","persatuan indonesia"],"Persatuan Indonesia."),
  make_isian("Hak anak ketika belajar di sekolah adalah memperoleh ...", ["pendidikan","pendidikan/pelajaran"],"Pendidikan."),
 ],
}

# ============================================================
# PAKET PR3
# ============================================================
PR3 = {
 "Matematika": [
  make_pg("Hasil dari 624 + 318 = ...", ["942","932","952","842"],"624+318 → 942.", 211),
  make_pg("Hasil dari 600 − 274 = ...", ["326","316","336","426"],"600−274 = 326.", 212),
  make_pg("Hasil dari 72 × 16 = ...", ["1152","1142","1162","1052"],"72×16 = 1152.", 213),
  make_pg("Hasil dari 588 ÷ 6 = ...", ["98","108","88","96"],"588÷6 = 98.", 214),
  make_pg("KPK dari 9 dan 12 adalah ...", ["36","24","18","108"],"KPK 9 & 12 = 36.", 215),
  make_isian("FPB dari 30 dan 45 adalah ...", ["15"],"FPB 30 & 45 = 15."),
  make_isian("Hasil dari 1/6 + 2/6 = ... (bentuk paling sederhana)", ["1/2","3/6","3/6 = 1/2"],"1/6+2/6 = 3/6 = 1/2."),
  make_isian("Pola bilangan 11, 22, 33, 44, ... suku berikutnya adalah ...", ["55"],"Bertambah 11. 44+11=55."),
 ],
 "Bahasa Indonesia": [
  make_pg("Sinonim dari kata \"pintar\" adalah ...", ["cerdas","bodoh","malas","lelah"],"Pintar ≈ cerdas.", 221),
  make_pg("Antonim dari kata \"murah\" adalah ...", ["mahal","gratis","lunas","laku"],"Lawan murah = mahal.", 222),
  make_pg("Tanda baca yang mengakhiri kalimat perintah adalah ...", ["seru (!)","titik (.)","tanya (?)","koma (,)"],"Kalimat perintah diakhiri (!).", 223),
  make_pg("Bagian awal cerita yang memperkenalkan tokoh dan latar disebut ...", ["orientasi","klimaks","resolusi","komplikasi"],"Orientasi.", 224),
  make_pg("Paragraf yang letak ide pokoknya di kalimat terakhir disebut paragraf ...", ["induktif","deduktif","campuran","naratif"],"Induktif: ide pokok di akhir.", 225),
  make_isian("Sinonim dari kata \"besar\" adalah ...", ["raksasa","luas","agung","raksasa/luas"],"Besar ≈ raksasa."),
  make_isian("Antonim dari kata \"panjang\" adalah ...", ["pendek"],"Lawan panjang = pendek."),
  make_isian("Kalimat yang menyuruh atau memerintah sesuatu disebut kalimat ...", ["perintah","perintah/imperatif"],"Kalimat perintah."),
 ],
 "IPAS": [
  make_pg("Energi yang membuat kincir angin berputar adalah energi ...", ["gerak (angin)","panas","cahaya","listrik"],"Angin menggerakkan kincir.", 231),
  make_pg("Perubahan wujud air saat mendidih adalah dari ...", ["cair ke gas","padat ke cair","gas ke cair","cair ke padat"],"Cair → gas.", 232),
  make_pg("Zat hijau pada daun yang berperan dalam fotosintesis disebut ...", ["klorofil","karbohidrat","protein","oksigen"],"Klorofil.", 233),
  make_pg("Energi listrik diubah menjadi energi bunyi oleh ...", ["pengeras suara","lampu","setrika","kipas"],"Pengeras suara: listrik → bunyi.", 234),
  make_pg("Suara tidak bisa merambat jika melalui ...", ["ruang hampa","udara","air","besi"],"Bunyi butuh perantara; tak lewat hampa.", 235),
  make_isian("Lampu senter memperoleh energi dari ...", ["baterai"],"Baterai."),
  make_isian("Kincir air di air terjun berputar karena energi ...", ["gerak","gerak/kinetik"],"Energi gerak."),
  make_isian("Pohon bakau memiliki akar ... karena tanahnya berlumpur.", ["napas","napas/pernafasan"],"Akar napas."),
 ],
 "Pendidikan Pancasila": [
  make_pg("Lambang sila ke-5 Pancasila adalah ...", ["padi dan kapas","bintang","rantai","pohon beringin"],"Sila ke-5: padi & kapas.", 241),
  make_pg("Rumusan sila ketiga Pancasila adalah ...", ["Persatuan Indonesia","Ketuhanan Yang Maha Esa","Kemanusiaan yang adil","Keadilan sosial"],"Sila ke-3.", 242),
  make_pg("Simbol rantai pada Pancasila mewakili sila ke-...", ["2","1","3","5"],"Rantai = sila ke-2.", 243),
  make_pg("Sikap toleransi terhadap teman berbeda agama mencerminkan sila ke-...", ["1","2","4","5"],"Toleransi = sila ke-1.", 244),
  make_pg("Semangat gotong royong dan musyawarah mencerminkan sila ke-...", ["4","1","2","5"],"Gotong royong = sila ke-4.", 245),
  make_isian("Sila keempat Pancasila dilambangkan dengan ...", ["kepala banteng","banteng"],"Kepala banteng."),
  make_isian("Sila pertama Pancasila berbunyi \"... Yang Maha Esa\".", ["Ketuhanan","ketuhanan yang maha esa"],"Ketuhanan Yang Maha Esa."),
  make_isian("Landasan negara Indonesia adalah ...", ["Pancasila"],"Pancasila."),
 ],
}

# ============================================================
# PAKET PR4
# ============================================================
PR4 = {
 "Matematika": [
  make_pg("Hasil dari 358 + 476 = ...", ["834","824","844","734"],"358+476 → 834.", 311),
  make_pg("Hasil dari 500 − 248 = ...", ["252","242","262","352"],"500−248 = 252.", 312),
  make_pg("Hasil dari 84 × 15 = ...", ["1260","1250","1270","1160"],"84×15 = 1260.", 313),
  make_pg("Hasil dari 945 ÷ 5 = ...", ["189","179","199","195"],"945÷5 = 189.", 314),
  make_pg("Faktor dari 28 adalah ...", ["1,2,4,7,14,28","1,2,4,7,28","1,2,7,14,28","1,4,7,14,28"],"Faktor 28 = 1,2,4,7,14,28.", 315),
  make_isian("KPK dari 7 dan 14 adalah ...", ["14"],"KPK 7 & 14 = 14."),
  make_isian("FPB dari 27 dan 36 adalah ...", ["9"],"FPB 27 & 36 = 9."),
  make_isian("Bentuk paling sederhana dari 3/9 = ...", ["1/3"],"3/9 = 1/3."),
 ],
 "Bahasa Indonesia": [
  make_pg("Sinonim dari kata \"lelah\" adalah ...", ["capai","segar","kuat","cepat"],"Lelah ≈ capai.", 321),
  make_pg("Antonim dari kata \"tinggi\" adalah ...", ["rendah","pendek","kecil","lebar"],"Lawan tinggi = rendah.", 322),
  make_pg("Kalimat yang mengandung pertanyaan dan menunggu jawaban disebut kalimat ...", ["tanya","berita","perintah","seru"],"Kalimat tanya.", 323),
  make_pg("Pelaku utama yang paling banyak diceritakan dalam cerita disebut ...", ["protagonis","antagonis","figuran","tritagonis"],"Protagonis.", 324),
  make_pg("Paragraf yang ide pokoknya berada di kalimat pertama disebut paragraf ...", ["deduktif","induktif","campuran","naratif"],"Deduktif: ide pokok di awal.", 325),
  make_isian("Sinonim dari kata \"mudah\" adalah ...", ["gampang","ringan","gampang/ringan"],"Mudah ≈ gampang."),
  make_isian("Antonim dari kata \"cepat\" adalah ...", ["lambat","lambat/pelan"],"Lawan cepat = lambat."),
  make_isian("Pesan moral yang terkandung dalam sebuah cerita disebut ...", ["amanat"],"Amanat."),
 ],
 "IPAS": [
  make_pg("Energi yang terdapat pada setrika listrik adalah energi ...", ["panas","cahaya","gerak","bunyi"],"Setrika: listrik → panas.", 331),
  make_pg("Kapur barus yang lama-lama habis tanpa mencair mengalami perubahan wujud ...", ["menyublim","menguap","membeku","mencair"],"Menyublim.", 332),
  make_pg("Bagian tumbuhan yang mengangkut air dan zat hara ke seluruh tubuh adalah ...", ["batang","daun","akar","bunga"],"Batang.", 333),
  make_pg("Saat mentega meleleh di panci panas, wujudnya berubah dari ...", ["padat ke cair","cair ke padat","cair ke gas","padat ke gas"],"Padat → cair.", 334),
  make_pg("Bagi kehidupan di Bumi, matahari adalah sumber energi ...", ["panas dan cahaya","listrik","gerak","bunyi"],"Matahari: panas & cahaya.", 335),
  make_isian("Bunyi berasal dari ... benda.", ["getaran","getar"],"Getaran."),
  make_isian("Cahaya matahari sangat dibutuhkan tumbuhan untuk ...", ["fotosintesis"],"Fotosintesis."),
  make_isian("Akibat penguapan air laut oleh matahari, uap air berkumpul menjadi ...", ["awan","awan/awan"],"Awan."),
 ],
 "Pendidikan Pancasila": [
  make_pg("Isi sila kelima Pancasila adalah ...", ["Keadilan sosial bagi seluruh rakyat Indonesia","Kemanusiaan yang adil","Persatuan Indonesia","Kerakyatan"],"Sila ke-5.", 341),
  make_pg("Sila keempat Pancasila berbunyi ...", ["Kerakyatan yang dipimpin oleh hikmat kebijaksanaan","Ketuhanan Yang Maha Esa","Persatuan Indonesia","Keadilan sosial"],"Sila ke-4.", 342),
  make_pg("Lambang pohon beringin pada Pancasila mewakili sila ke-...", ["3","1","2","5"],"Pohon beringin = sila ke-3.", 343),
  make_pg("Sikap adil dan tidak membeda-bedakan teman mencerminkan sila ke-...", ["5","1","2","4"],"Keadilan = sila ke-5.", 344),
  make_pg("Hikmat kebijaksanaan dalam permusyawaratan tercantum pada sila ke-...", ["4","1","3","5"],"Sila ke-4.", 345),
  make_isian("Sila pertama Pancasila dilambangkan dengan ...", ["bintang"],"Bintang."),
  make_isian("Sila kedua Pancasila berbunyi \"Kemanusiaan yang ... dan beradab\".", ["adil","adil dan beradab"],"Kemanusiaan yang adil dan beradab."),
  make_isian('Makna semboyan "Bhinneka Tunggal Ika" adalah ...', ["berbeda-beda tetapi tetap satu","berbeda beda tetapi tetap satu"],"Berbeda-beda tetapi tetap satu."),
 ],
}

# ============================================================
# PAKET PR5
# ============================================================
PR5 = {
 "Matematika": [
  make_pg("Hasil dari 736 + 195 = ...", ["931","921","941","831"],"736+195 → 931.", 411),
  make_pg("Hasil dari 700 − 385 = ...", ["315","305","325","415"],"700−385 = 315.", 412),
  make_pg("Hasil dari 56 × 19 = ...", ["1064","1054","1074","964"],"56×19 = 1120−56 = 1064.", 413),
  make_pg("Hasil dari 837 ÷ 9 = ...", ["93","103","83","97"],"837÷9 = 93.", 414),
  make_pg("FPB dari 32 dan 48 adalah ...", ["16","8","4","2"],"FPB 32 & 48 = 16.", 415),
  make_isian("KPK dari 4 dan 6 adalah ...", ["12"],"KPK 4 & 6 = 12."),
  make_isian("Hasil dari 2/9 + 5/9 = ...", ["7/9"],"2+5=7 → 7/9."),
  make_isian("Pola bilangan 6, 12, 18, 24, ... suku berikutnya adalah ...", ["30"],"Bertambah 6. 24+6=30."),
 ],
 "Bahasa Indonesia": [
  make_pg("Sinonim dari kata \"bangga\" adalah ...", ["berkebanggaan","malu","sedih","marah"],"Bangga ≈ berkebanggaan.", 421),
  make_pg("Antonim dari kata \"gelap\" adalah ...", ["terang","hitam","redup","kelam"],"Lawan gelap = terang.", 422),
  make_pg("Kalimat yang mengajak lawan bicara melakukan suatu hal disebut kalimat ...", ["ajakan","tanya","berita","seru"],"Kalimat ajakan.", 423),
  make_pg("Tokoh yang menentang atau menjahati tokoh utama disebut ...", ["antagonis","protagonis","figuran","tritagonis"],"Antagonis.", 424),
  make_pg("Karangan yang berisi kisah nyata berdasarkan fakta disebut ...", ["nonfiksi","fiksi","dongeng","mitos"],"Nonfiksi.", 425),
  make_isian("Sinonim dari kata \"rahmat\" adalah ...", ["nikmat","karunia","nikmat/karunia"],"Rahmat ≈ nikmat/karunia."),
  make_isian("Antonim dari kata \"muda\" adalah ...", ["tua","tua/tuwa"],"Lawan muda = tua."),
  make_isian("Susunan kejadian dalam sebuah cerita disebut ...", ["alur","alur/plot"],"Alur."),
 ],
 "IPAS": [
  make_pg("Kipas angin yang menyala menghasilkan energi ...", ["gerak","panas","cahaya","bunyi"],"Kipas: listrik → gerak.", 431),
  make_pg("Saat embun pagi terbentuk, uap air berubah wujud dari ...", ["gas ke cair","cair ke gas","padat ke cair","cair ke padat"],"Kondensasi: gas → cair.", 432),
  make_pg("Akar yang tumbuh ke atas dari tanah berlumpur pada pohon bakau disebut akar ...", ["napas","tunggang","serabut","gantung"],"Akar napas.", 433),
  make_pg("Energi pada petir adalah energi ...", ["listrik","panas","gerak","cahaya"],"Petir = energi listrik.", 434),
  make_pg("Proses pembuatan zat makanan pada tumbuhan hijau disebut ...", ["fotosintesis","respirasi","penguapan","pengembunan"],"Fotosintesis.", 435),
  make_isian("Benda yang dipanaskan umumnya akan ... (membesar).", ["memuai","memuai/membesar"],"Memuai."),
  make_isian("Daun berwarna hijau karena mengandung zat ...", ["klorofil"],"Klorofil."),
  make_isian("Saat air menguap, wujudnya berubah dari cair menjadi ...", ["gas","uap","gas/uap"],"Gas (uap)."),
 ],
 "Pendidikan Pancasila": [
  make_pg("Sila ketiga Pancasila dilambangkan dengan ...", ["pohon beringin","bintang","kepala banteng","padi & kapas"],"Sila ke-3: pohon beringin.", 441),
  make_pg("Lambang kepala banteng mewakili sila ke-...", ["4","1","2","5"],"Kepala banteng = sila ke-4.", 442),
  make_pg("Bintang melambangkan sila ke-...", ["1","2","3","5"],"Bintang = sila ke-1.", 443),
  make_pg("Bunyi sila kedua Pancasila adalah ...", ["Kemanusiaan yang adil dan beradab","Ketuhanan Yang Maha Esa","Persatuan Indonesia","Keadilan sosial"],"Sila ke-2.", 444),
  make_pg("Lambang padi dan kapas mewakili sila ke-...", ["5","2","3","4"],"Padi & kapas = sila ke-5.", 445),
  make_isian("Isi sila ketiga Pancasila adalah ...", ["Persatuan Indonesia","persatuan indonesia"],"Persatuan Indonesia."),
  make_isian("Negara Indonesia memiliki lambang berupa ...", ["Garuda Pancasila","Garuda","garuda pancasila"],"Garuda Pancasila."),
  make_isian("Hak setiap warga negara Indonesia antara lain memperoleh ...", ["pendidikan","pendidikan/pekerjaan"],"Pendidikan."),
 ],
}

PAKET_DATA = {"PR1":PR1, "PR2":PR2, "PR3":PR3, "PR4":PR4, "PR5":PR5}

# ============================================================
# Simpan + cek duplikasi teks soal vs v2/v3 dan antar paket PR
# ============================================================
def norm_q(q):
    return "".join(c.lower() for c in q if c.isalnum())

seen = {}
dups = []
for ver in ["v2","v3"]:
    d = json.load(open(os.path.join(DATA_DIR, f"soal_{ver}.json"), encoding="utf-8"))
    for mp in d:
        for jn in d[mp]:
            for s in d[mp][jn]:
                k = norm_q(s["q"])
                if k in seen: dups.append(("v2/v3 internal", s["q"], seen[k]))
                seen[k] = (ver+"/"+mp+"/"+jn, s["q"])
for pk in PAKET_DATA:
    for mp in PAKET_DATA[pk]:
        for s in PAKET_DATA[pk][mp]:
            k = norm_q(s["q"])
            if k in seen: dups.append((pk+"/"+mp, s["q"], seen[k]))
            else: seen[k] = (pk+"/"+mp, s["q"])

for pk, data in PAKET_DATA.items():
    out = os.path.join(DATA_DIR, f"soal_{pk.lower()}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

print("=== Data PR disimpan ===")
for pk in PAKET_DATA:
    for mp in PAKET_DATA[pk]:
        items = PAKET_DATA[pk][mp]
        npg = sum(1 for s in items if s["tipe"]=="pg")
        nis = sum(1 for s in items if s["tipe"]=="isian")
        print(f"  {pk} {mp}: {npg}PG + {nis}Isian")

# Filter: hanya tampilkan duplikat yang MELIBATKAN PR
pr_dups = [d for d in dups if d[0].startswith("PR")]
print(f"\n=== Cek duplikasi teks soal (PR vs v2/v3 / antar PR) ===")
if pr_dups:
    print(f"  MASIH ADA {len(pr_dups)} duplikat yang melibatkan PR:")
    for src, q, prev in pr_dups:
        print(f"    [{src}] \"{q}\" == [{prev[0]}] \"{prev[1]}\"")
else:
    print("  TIDAK ADA duplikat yang melibatkan PR. ✅ (duplikat internal v2/v3 diabaikan — soal lama)")

print(f"\nTotal soal PR: {sum(len(PAKET_DATA[pk][mp]) for pk in PAKET_DATA for mp in PAKET_DATA[pk])}")
