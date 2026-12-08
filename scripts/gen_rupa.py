#!/usr/bin/env python3
"""Generate 80 unique SENI RUPA questions for kelas 4 SD across 9 packages."""
import json
from collections import Counter

data = {
    "v2_Remidian": [],
    "v2_Pengayaan": [],
    "v3_Remidian": [],
    "v3_Pengayaan": [],
    "PR1": [], "PR2": [], "PR3": [], "PR4": [], "PR5": [],
}


def pg(q, ops, pem):
    return {"tipe": "pg", "q": q, "opsi": ops, "jawaban": 0, "pembahasan": pem}


def isi(q, kunci, pem):
    return {"tipe": "isian", "q": q, "jawaban": kunci, "pembahasan": pem}


# ============================================================
# v2_Remidian : 10 PG + 5 Isian = 15 soal (C1-C2)
# ============================================================
v2r = data["v2_Remidian"]

v2r.append(pg(
    "Saat membuat sketsa busana, unsur yang paling banyak digunakan untuk membentuk kerangka pakaian adalah ....",
    ["garis", "warna", "tekstur", "bentuk"],
    "Garis adalah unsur utama yang dipakai menyusun kerangka sketsa busana."))

v2r.append(pg(
    "Alat yang umum dipakai anak-anak untuk membuat garis awal sketsa busana adalah ....",
    ["pensil", "kuas", "palet", "kamera"],
    "Pensil digunakan untuk membuat garis awal sketsa karena mudah dihapus."))

v2r.append(pg(
    "Sebelum menggambar sketsa, kita memerlukan alas berupa ....",
    ["kertas", "kaca", "batu", "gips"],
    "Kertas menjadi alas utama menggambar sketsa karena permukaannya rata dan ringan."))

v2r.append(pg(
    "Jenis pakaian yang dipakai saat upacara bendera di sekolah termasuk pakaian ....",
    ["formal", "casual", "cosplay", "pakaian impian"],
    "Pakaian upacara bendera termasuk pakaian formal karena rapi dan resmi."))

v2r.append(pg(
    "Cat akrilik terbuat dari bahan dasar ....",
    ["resin dan air", "minyak tanah", "lilin lebah", "kapur sirih"],
    "Cat akrilik terbuat dari resin yang dicampur air sehingga cepat kering."))

v2r.append(pg(
    "Saat menggunakan cat air, kita perlu menambahkan ....",
    ["air sebagai pengencer", "minyak goreng", "pemanis", "gula pasir"],
    "Cat air memerlukan air sebagai pengencer agar warna lebih transparan."))

v2r.append(pg(
    "Krayon, pastel, dan pensil warna termasuk jenis pewarna ....",
    ["kering", "basah", "cair", "gas"],
    "Krayon, pastel, dan pensil warna adalah pewarna kering yang tidak butuh air."))

v2r.append(pg(
    "Bahan mineral padat yang tidak larut dalam air dan sering dipakai membuat patung adalah ....",
    ["gips", "sabun", "plastisin", "karet"],
    "Gips adalah mineral padat yang tidak larut air dan dipakai membuat patung."))

v2r.append(pg(
    "Lukisan yang digambar di atas kanvas dan hanya bisa dinikmati dari sisi depan termasuk karya seni rupa ....",
    ["dua dimensi", "tiga dimensi", "empat dimensi", "satu dimensi"],
    "Lukisan termasuk karya dua dimensi karena hanya memiliki panjang dan lebar."))

v2r.append(pg(
    "Warna merah, kuning, dan biru disebut warna ....",
    ["primer", "sekunder", "tersier", "netral"],
    "Merah, kuning, dan biru adalah warna primer karena tidak dapat dibuat dari warna lain."))

v2r.append(isi(
    "Unsur yang menjadi tulang punggung sebuah sketsa busana adalah ....",
    ["garis", "Garis"],
    "Garis adalah unsur utama yang paling dominan dalam sketsa busana."))

v2r.append(isi(
    "Alat tulis berbentuk batang yang dipakai membuat garis sketsa busana adalah ....",
    ["pensil", "Pensil"],
    "Pensil dipakai membuat garis awal sketsa karena mudah dihapus."))

v2r.append(isi(
    "Bahan pewarna kering yang dibuat dari campuran lilin dan kapur adalah ....",
    ["krayon", "Krayon"],
    "Krayon adalah pewarna kering dari campuran lilin dan kapur."))

v2r.append(isi(
    "Patung, guci, dan gerabah termasuk karya seni rupa berdimensi ....",
    ["tiga", "Tiga", "3"],
    "Patung dan guci adalah karya tiga dimensi karena memiliki panjang, lebar, dan tinggi."))

v2r.append(isi(
    "Bahan alam berwarna cokelat yang sering dipakai membuat patung tradisional adalah ....",
    ["kayu", "Kayu"],
    "Kayu adalah bahan alam keras yang sering dipakai membuat patung tradisional."))


# ============================================================
# v2_Pengayaan : 3 PG + 2 Isian = 5 soal (C2-C3)
# ============================================================
v2p = data["v2_Pengayaan"]

v2p.append(pg(
    "Pakaian impian dapat diwujudkan dalam bentuk gambar melalui kegiatan ....",
    ["sketsa busana", "patung tanah liat", "lukisan cat minyak", "anyaman bambu"],
    "Sketsa busana adalah cara mengwujudkan pakaian impian dalam bentuk gambar."))

v2p.append(pg(
    "Pakaian cosplay biasanya dipakai pada acara ....",
    ["festival karakter", "upacara sekolah", "rapat dinas", "lomba tenis meja"],
    "Cosplay adalah pakaian yang meniru karakter dan dipakai pada festival karakter."))

v2p.append(pg(
    "Garis dapat berfungsi sebagai pembatas, dekorasi, sekaligus sebagai ....",
    ["penentu bentuk", "pewarna", "pengencer", "perekat"],
    "Garis berfungsi membentuk objek, membatas bidang, dan menjadi dekorasi."))

v2p.append(isi(
    "Karya seni rupa yang berfungsi mempercantik lingkungan dan menggunakan alam sebagai media disebut seni ....",
    ["lingkungan", "Lingkungan", "environmental", "Environmental"],
    "Seni lingkungan (environmental art) memanfaatkan alam sebagai bagian dari karya."))

v2p.append(isi(
    "Tahapan awal membuat karya tanah liat sebelum dibentuk adalah ....",
    ["penggilingan", "Penggilingan", "kneading", "Kneading"],
    "Penggilingan (kneading) adalah tahap awal agar tanah liat lembut dan tidak berbusa."))


# ============================================================
# v3_Remidian : 10 PG + 5 Isian = 15 soal (C1-C2)
# ============================================================
v3r = data["v3_Remidian"]

v3r.append(pg(
    "Garis menjadi unsur paling pokok dalam kegiatan membuat ....",
    ["sketsa desain busana", "patung gips", "keramik", "anyaman bambu"],
    "Sketsa desain busana sangat bergantung pada garis sebagai unsur pokok."))

v3r.append(pg(
    "Selain pensil, alat yang dapat dipakai membuat garis tegas pada sketsa busana adalah ....",
    ["spidol", "kuas cat", "palet", "kuas"],
    "Spidol membuat garis tegas yang tidak mudah luntur pada sketsa busana."))

v3r.append(pg(
    "Pakaian yang dipakai bermain ke taman bersama teman sebaiknya bergaya ....",
    ["casual", "formal", "cosplay", "pakaian impian"],
    "Pakaian casual dipakai untuk kegiatan santai seperti bermain ke taman."))

v3r.append(pg(
    "Bahan dasar gips berasal dari ....",
    ["mineral padat yang tidak larut air", "tanaman pohon", "tumbuhan laut", "serangga kecil"],
    "Gips berasal dari mineral padat yang tidak larut dalam air."))

v3r.append(pg(
    "Karya seni rupa tiga dimensi berikut adalah ....",
    ["patung, guci, dan gerabah", "lukisan, poster, dan poster", "foto, gambar, dan sketsa", "kalender, kartu, dan peta"],
    "Patung, guci, dan gerabah memiliki volume dan termasuk karya tiga dimensi."))

v3r.append(pg(
    "Seni rupa murni memiliki tujuan utama untuk ....",
    ["ekspresi seniman", "memenuhi kebutuhan", "menjual produk", "menyelesaikan tugas"],
    "Seni rupa murni dibuat untuk ekspresi seniman, bukan untuk keperluan fungsional."))

v3r.append(pg(
    "Pisau, cutter, dan gunting digunakan untuk ....",
    ["memotong bahan karya", "mewarnai karya", "mengeringkan cat", "mengukur tinggi"],
    "Pisau, cutter, dan gunting adalah alat potong untuk memotong bahan karya."))

v3r.append(pg(
    "Bahan keras alam yang berasal dari pohon adalah ....",
    ["kayu", "gips", "kaca", "plastisin"],
    "Kayu adalah bahan keras alam yang berasal dari batang pohon."))

v3r.append(pg(
    "Warna primer terdiri atas merah, kuning, dan ....",
    ["biru", "hijau", "ungu", "jingga"],
    "Biru melengkapi merah dan kuning sebagai warna primer."))

v3r.append(pg(
    "Guci dan keramik termasuk karya seni rupa terapan karena ....",
    ["dapat dipakai sehari-hari", "hanya untuk pajangan", "tidak punya fungsi", "selalu dijual mahal"],
    "Karya terapan seperti guci dapat dipakai sehari-hari, sehingga punya fungsi praktis."))

v3r.append(isi(
    "Bahan berwarna putih yang sangat lembut dan plastis sehingga mudah dibentuk menjadi gerabah adalah ....",
    ["tanah liat", "Tanah liat"],
    "Tanah liat lembut dan plastis sehingga mudah dibentuk menjadi karya seperti gerabah."))

v3r.append(isi(
    "Alat tulis bercahaya tinta yang dipakai memberi tanda pada kertas sketsa busana adalah ....",
    ["spidol", "Spidol"],
    "Spidol dipakai memberi garis tegas dan tanda pada kertas sketsa busana."))

v3r.append(isi(
    "Seni rupa yang dibuat untuk memenuhi kebutuhan praktis sehari-hari disebut seni rupa ....",
    ["terapan", "Terapan"],
    "Seni rupa terapan dibuat untuk memenuhi kebutuhan praktis seperti piring dan gelas."))

v3r.append(isi(
    "Benda transparan yang dipakai untuk jendela dan karya seni rupa adalah ....",
    ["kaca", "Kaca"],
    "Kaca transparan sehingga cahaya bisa tembus dan dipakai untuk karya seni rupa."))

v3r.append(isi(
    "Karya seni rupa yang memanfaatkan lingkungan sebagai bagian dari hasil karyanya disebut seni ....",
    ["lingkungan", "Lingkungan", "environmental", "Environmental"],
    "Seni lingkungan memanfaatkan kondisi alam sebagai bagian dari karya."))


# ============================================================
# v3_Pengayaan : 3 PG + 2 Isian = 5 soal (C2-C3)
# ============================================================
v3p = data["v3_Pengayaan"]

v3p.append(pg(
    "Pewarna kering yang banyak dipakai untuk mewarnai sketsa busana anak adalah ....",
    ["pensil warna", "cat akrilik", "cat air", "kuas"],
    "Pensil warna adalah pewarna kering yang mudah dipakai anak untuk mewarnai sketsa busana."))

v3p.append(pg(
    "Karya diorama termasuk jenis seni rupa berdimensi ....",
    ["tiga dimensi", "dua dimensi", "satu dimensi", "nol dimensi"],
    "Diorama menampilkan objek dengan volume sehingga termasuk karya tiga dimensi."))

v3p.append(pg(
    "Perbedaan utama seni rupa murni dan terapan terletak pada ....",
    ["fungsinya", "warnanya", "harganya", "ukurannya"],
    "Seni rupa murni untuk ekspresi sedangkan terapan untuk memenuhi kebutuhan praktis."))

v3p.append(isi(
    "Cat yang terbuat dari resin dan air serta cepat kering setelah dipakai adalah cat ....",
    ["akrilik", "Akrilik"],
    "Cat akrilik terbuat dari resin dan air sehingga cepat kering."))

v3p.append(isi(
    "Tahapan terakhir membuat karya tanah liat setelah dibentuk dan dihaluskan adalah ....",
    ["pembakaran", "Pembakaran", "pemanasan", "Pemanasan"],
    "Pembakaran adalah tahap terakhir agar karya tanah liat menjadi keras dan tahan lama."))


# ============================================================
# PR1 : 5 PG + 3 Isian = 8 soal (mixed)
# Materi: Sketsa busana + bahan karya
# ============================================================
pr1 = data["PR1"]

pr1.append(pg(
    "Unsur yang digunakan untuk membuat kerangka pakaian saat sketsa adalah ....",
    ["garis", "warna", "tekstur", "ruang"],
    "Garis dipakai membentuk kerangka pakaian pada sketsa busana."))

pr1.append(pg(
    "Alas yang paling umum dipakai saat menggambar sketsa desain busana adalah ....",
    ["kertas", "kaca", "batu", "tanah"],
    "Kertas menjadi alas utama menggambar sketsa karena ringan dan rata."))

pr1.append(pg(
    "Pakaian yang dirancang sesuai dengan keinginan dan imajinasi disebut ....",
    ["pakaian impian", "pakaian seragam", "pakaian kerja", "pakaian olahraga"],
    "Pakaian impian adalah pakaian yang dirancang sesuai imajinasi anak."))

pr1.append(pg(
    "Cat yang bahan dasarnya resin dan air adalah ....",
    ["cat akrilik", "cat minyak", "cat tembok", "cat semprot"],
    "Cat akrilik terbuat dari resin dan air."))

pr1.append(pg(
    "Bahan yang bersifat transparan dan sering dipakai untuk hiasan adalah ....",
    ["kaca", "gips", "kayu", "batu"],
    "Kaca bersifat transparan sehingga sering dipakai untuk hiasan dan jendela."))

pr1.append(isi(
    "Bahan pewarna kering yang berbentuk batang lilin lembut adalah ....",
    ["krayon", "Krayon"],
    "Krayon berbentuk batang lilin lembut dan termasuk pewarna kering."))

pr1.append(isi(
    "Jenis pakaian yang dipakai untuk acara resmi seperti upacara adalah pakaian ....",
    ["formal", "Formal"],
    "Pakaian formal dipakai untuk acara resmi seperti upacara."))

pr1.append(isi(
    "Garis yang dipakai untuk membuat garis awal yang masih bisa dihapus berasal dari alat tulis bernama ....",
    ["pensil", "Pensil"],
    "Pensil dipakai membuat garis awal sketsa karena mudah dihapus."))


# ============================================================
# PR2 : 5 PG + 3 Isian = 8 soal
# Materi: Bahan & alat karya (gips, kaca, kayu, gunting)
# ============================================================
pr2 = data["PR2"]

pr2.append(pg(
    "Bahan mineral padat yang tidak larut dalam air adalah ....",
    ["gips", "sabun", "plastisin", "lilin"],
    "Gips mineral padat yang tidak larut dalam air."))

pr2.append(pg(
    "Alat potong yang dipakai memotong kertas saat membuat sketsa busana adalah ....",
    ["gunting", "kuas", "palet", "penghapus"],
    "Gunting dipakai memotong kertas dengan tepi rapi."))

pr2.append(pg(
    "Bahan keras alam yang tumbuh di hutan dan dipakai membuat ukiran adalah ....",
    ["kayu", "kaca", "plastik", "karet"],
    "Kayu adalah bahan keras alam dari hutan yang dipakai membuat ukiran."))

pr2.append(pg(
    "Tanah liat memiliki sifat lembut dan ....",
    ["plastis", "keras", "rapuh", "transparan"],
    "Tanah liat bersifat lembut dan plastis sehingga mudah dibentuk."))

pr2.append(pg(
    "Pisau yang tajam dipakai untuk memotong kertas tebal atau karton adalah ....",
    ["cutter", "gunting kuku", "pisau mentega", "kuas"],
    "Cutter adalah pisau tajam untuk memotong kertas tebal atau karton."))

pr2.append(isi(
    "Bahan transparan yang dipakai untuk jendela adalah ....",
    ["kaca", "Kaca"],
    "Kaca transparan dan dipakai untuk jendela."))

pr2.append(isi(
    "Alat potong berbentuk pisau kecil yang dapat diganti mata pisaunya adalah ....",
    ["cutter", "Cutter"],
    "Cutter adalah alat potong dengan mata pisau yang dapat diganti."))

pr2.append(isi(
    "Bahan keras alam berwarna hijau yang dipakai membuat anyaman dan tiang adalah ....",
    ["bambu", "Bambu"],
    "Bambu adalah bahan alam yang dipakai membuat anyaman dan tiang."))


# ============================================================
# PR3 : 5 PG + 3 Isian = 8 soal
# Materi: Konsep & jenis karya (2D, 3D, murni vs terapan)
# ============================================================
pr3 = data["PR3"]

pr3.append(pg(
    "Lukisan dan gambar termasuk karya seni rupa ....",
    ["dua dimensi", "tiga dimensi", "empat dimensi", "satu dimensi"],
    "Lukisan dan gambar hanya memiliki panjang dan lebar sehingga dua dimensi."))

pr3.append(pg(
    "Patung dan keramik termasuk karya seni rupa ....",
    ["tiga dimensi", "dua dimensi", "satu dimensi", "nol dimensi"],
    "Patung dan keramik memiliki volume sehingga termasuk tiga dimensi."))

pr3.append(pg(
    "Karya seni rupa yang dibuat untuk memenuhi kebutuhan harian disebut ....",
    ["seni rupa terapan", "seni rupa murni", "seni rupa anak", "seni rupa rakyat"],
    "Seni rupa terapan dibuat untuk memenuhi kebutuhan harian."))

pr3.append(pg(
    "Karya seni rupa yang dibuat untuk mengekspresikan perasaan seniman adalah ....",
    ["seni rupa murni", "seni rupa terapan", "seni rupa komersial", "seni rupa modern"],
    "Seni rupa murni dibuat untuk mengekspresikan perasaan seniman."))

pr3.append(pg(
    "Seni rupa yang memanfaatkan lingkungan sebagai media karya disebut ....",
    ["seni lingkungan", "seni patung", "seni keramik", "seni grafis"],
    "Seni lingkungan memanfaatkan alam dan lingkungan sebagai media karya."))

pr3.append(isi(
    "Karya seni rupa yang menampilkan objek dengan volume seperti patung dan guci disebut karya ....",
    ["tiga dimensi", "Tiga dimensi", "3D", "3 dimensi"],
    "Karya tiga dimensi memiliki panjang, lebar, dan tinggi."))

pr3.append(isi(
    "Lukisan yang hanya dinikmati dari sisi depan termasuk karya berdimensi ....",
    ["dua", "Dua", "2", "2D"],
    "Lukisan termasuk karya dua dimensi."))

pr3.append(isi(
    "Diorama yang dibuat untuk pameran sejarah termasuk jenis karya berdimensi ....",
    ["tiga", "Tiga", "3", "3D"],
    "Diorama termasuk karya tiga dimensi karena menampilkan objek dengan volume."))


# ============================================================
# PR4 : 5 PG + 3 Isian = 8 soal
# Materi: Warna primer + fungsi garis
# ============================================================
pr4 = data["PR4"]

pr4.append(pg(
    "Warna primer yang dimiliki anak-anak saat menggambar adalah merah, kuning, dan ....",
    ["biru", "hijau", "ungu", "jingga"],
    "Biru melengkapi merah dan kuning sebagai warna primer."))

pr4.append(pg(
    "Garis yang dipakai membatasi bidang pada gambar berfungsi sebagai ....",
    ["pembatas bidang", "pewarna", "perekat", "pembasah"],
    "Garis berfungsi membatasi bidang pada gambar."))

pr4.append(pg(
    "Garis dapat dipakai untuk menghias karya sehingga berfungsi sebagai ....",
    ["dekorasi", "pengencer", "pembakar", "perekat"],
    "Garis dapat dipakai sebagai dekorasi untuk menghias karya."))

pr4.append(pg(
    "Hijau termasuk warna ....",
    ["sekunder", "primer", "tersier", "netral"],
    "Hijau dihasilkan dari campuran biru dan kuning sehingga termasuk warna sekunder."))

pr4.append(pg(
    "Garis yang dipakai membentuk objek gambar berfungsi sebagai ....",
    ["penentu bentuk", "pewarna", "perekat", "pengering"],
    "Garis berfungsi menentukan bentuk objek pada gambar."))

pr4.append(isi(
    "Tiga warna dasar yang tidak dapat dibuat dari warna lain disebut warna ....",
    ["primer", "Primer"],
    "Warna primer terdiri atas merah, kuning, dan biru."))

pr4.append(isi(
    "Warna hasil campuran dua warna primer disebut warna ....",
    ["sekunder", "Sekunder"],
    "Warna sekunder adalah hasil campuran dua warna primer."))

pr4.append(isi(
    "Garis dipakai untuk membatasi, menghias, dan menentukan ....",
    ["bentuk", "Bentuk"],
    "Garis berfungsi membatas, menghias, dan menentukan bentuk objek."))


# ============================================================
# PR5 : 5 PG + 3 Isian = 8 soal
# Materi: Tahapan tanah liat + jenis pakaian
# ============================================================
pr5 = data["PR5"]

pr5.append(pg(
    "Tahap pertama membuat karya dari tanah liat adalah ....",
    ["penggilingan", "pewarnaan", "pembakaran", "pemasangan"],
    "Penggilingan adalah tahap awal agar tanah liat lembut dan mudah dibentuk."))

pr5.append(pg(
    "Setelah dibentuk, karya tanah liat akan melalui tahap ....",
    ["pengeringan dan pembakaran", "pewarnaan dan pemanasan", "pernis dan pendinginan", "penggilingan ulang"],
    "Setelah dibentuk, karya tanah liat dikeringkan lalu dibakar agar keras."))

pr5.append(pg(
    "Pakaian yang dipakai saat bermain bersama teman di luar rumah adalah ....",
    ["casual", "formal", "cosplay", "pakaian impian"],
    "Pakaian casual dipakai untuk kegiatan santai di luar rumah."))

pr5.append(pg(
    "Pakaian yang meniru tokoh kartun atau film disebut ....",
    ["cosplay", "formal", "casual", "seragam"],
    "Cosplay adalah pakaian yang meniru tokoh kartun atau film."))

pr5.append(pg(
    "Pakaian yang dipakai untuk menghadiri pesta pernikahan adalah ....",
    ["formal", "casual", "cosplay", "pakaian tidur"],
    "Pakaian formal dipakai untuk acara resmi seperti pesta pernikahan."))

pr5.append(isi(
    "Tahap akhir pembuatan karya tanah liat agar keras dan tahan lama adalah ....",
    ["pembakaran", "Pembakaran", "pemanasan", "Pemanasan"],
    "Pembakaran membuat karya tanah liat menjadi keras dan tahan lama."))

pr5.append(isi(
    "Pakaian resmi yang dipakai saat upacara termasuk jenis pakaian ....",
    ["formal", "Formal"],
    "Pakaian formal dipakai untuk acara resmi seperti upacara."))

pr5.append(isi(
    "Tanah yang lembut dan plastis yang dipakai membuat gerabah adalah ....",
    ["tanah liat", "Tanah liat"],
    "Tanah liat lembut dan plastis sehingga mudah dibentuk menjadi gerabah."))


# ============================================================
# SAVE
# ============================================================
OUT = "/home/z/my-project/scripts/data/baru_rupa.json"
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Print summary
total = 0
for pk, soal in data.items():
    pg = sum(1 for s in soal if s["tipe"] == "pg")
    isian = sum(1 for s in soal if s["tipe"] == "isian")
    total += len(soal)
    print(f"{pk}: {pg}PG + {isian}Isian = {len(soal)} soal")
print(f"TOTAL: {total} soal")
