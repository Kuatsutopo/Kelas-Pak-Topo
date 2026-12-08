#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator Kuis Remidian & Pengayaan v2 + v3 (HTML interaktif) + update backend Apps Script.
- Soal BARU, berbeda dari v1 (docx) dan berbeda antara v2 & v3.
- 4 mapel: Matematika, Bahasa Indonesia, IPAS, Pendidikan Pancasila.
- Remidian: 10 PG + 5 Isian. Pengayaan: 3 PG + 2 Isian.
- Siswa HANYA melihat nilai akhir (skor 0-100) + rincian PG/Isian.
  NO kunci, NO pembahasan, NO ulasan, NO ranking (sesuai permintaan).
- Nilai terkirim ke spreadsheet SAS 1 yang sama, di tab baru:
  Remidi_Hasil (log), Remidi_Rekap_v2, Remidi_Rekap_v3.
- Maks 2 kesempatan per (mapel, jenis, versi) per siswa.
"""
import os, json, base64, re

DL = "/home/z/my-project/download"
BE_DIR = os.path.join(DL, "apps_script_backend")

# ============================================================
# DATA SOAL — v2 (baru)
# ============================================================
# Format item:
#   PG:    {"tipe":"pg","q":"...","opsi":[4],"jawaban":idx,"pembahasan":"..."}
#   Isian: {"tipe":"isian","q":"...","jawaban":[jawaban-benar,...] atau "string","pembahasan":"..."}

V2 = {
 "Matematika": {
  "Remidian": [
   {"tipe":"pg","q":"Hasil dari 156 + 247 = ...","opsi":["403","393","413","303"],"jawaban":0,"pembahasan":"156+247: 6+7=13 (tulis 3 simpan 1), 5+4+1=10 (tulis 0 simpan 1), 1+2+1=4 → 403."},
   {"tipe":"pg","q":"Hasil dari 600 − 185 = ...","opsi":["415","425","405","515"],"jawaban":0,"pembahasan":"600−185 = 600−200+15 = 415."},
   {"tipe":"pg","q":"Hasil dari 34 × 11 = ...","opsi":["344","374","364","384"],"jawaban":1,"pembahasan":"34×11 = 34×10 + 34 = 340+34 = 374."},
   {"tipe":"pg","q":"Hasil dari 945 ÷ 9 = ...","opsi":["115","95","105","150"],"jawaban":2,"pembahasan":"945÷9 = 105 (9×100=900, sisa 45, 9×5=45)."},
   {"tipe":"pg","q":"Faktor dari 18 adalah ...","opsi":["1,2,3,6,9,18","1,2,3,6,18","1,2,3,9,18","1,2,6,9,18"],"jawaban":0,"pembahasan":"Faktor 18 = 1,2,3,6,9,18 (bilangan yang habis membagi 18)."},
   {"tipe":"pg","q":"KPK dari 6 dan 9 adalah ...","opsi":["12","18","27","6"],"jawaban":1,"pembahasan":"Kelipatan 6: 6,12,18; kelipatan 9: 9,18; KPK = 18."},
   {"tipe":"pg","q":"FPB dari 20 dan 30 adalah ...","opsi":["5","10","20","2"],"jawaban":1,"pembahasan":"Faktor 20: 1,2,4,5,10,20; faktor 30: 1,2,3,5,6,10,15,30; FPB = 10."},
   {"tipe":"pg","q":"Pecahan senilai dari 2/3 adalah ...","opsi":["3/5","4/6","2/4","3/6"],"jawaban":1,"pembahasan":"2/3 = 4/6 (kalikan pembilang & penyebut 2). Cek 2/3=0,67 dan 4/6=0,67."},
   {"tipe":"pg","q":"Hasil dari 1/3 + 1/3 = ...","opsi":["2/6","2/3","1/3","3/6"],"jawaban":1,"pembahasan":"Penyebut sama, jumlahkan pembilang: 1+1=2 → 2/3."},
   {"tipe":"pg","q":"Pola bilangan 3, 6, 9, 12, ... suku berikutnya adalah ...","opsi":["13","14","15","16"],"jawaban":2,"pembahasan":"Setiap suku bertambah 3. 12+3 = 15."},
   {"tipe":"isian","q":"Hasil dari 2.345 + 678 = ...","jawaban":["3.023","3023"],"pembahasan":"2.345+678 = 3.023."},
   {"tipe":"isian","q":"KPK dari 4 dan 10 adalah ...","jawaban":["20"],"pembahasan":"Kelipatan 4: 4,8,12,16,20; kelipatan 10: 10,20; KPK = 20."},
   {"tipe":"isian","q":"FPB dari 18 dan 27 adalah ...","jawaban":["9"],"pembahasan":"Faktor 18: 1,2,3,6,9,18; 27: 1,3,9,27; FPB = 9."},
   {"tipe":"isian","q":"Bentuk paling sederhana dari 2/5 + 1/5 = ...","jawaban":["3/5"],"pembahasan":"Penyebut sama, 2+1=3 → 3/5."},
   {"tipe":"isian","q":"Suku ke-4 dari pola 7, 14, 21, ... adalah ...","jawaban":["28"],"pembahasan":"Pola bertambah 7. Suku ke-4 = 21+7 = 28."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Hasil dari 86 × 15 = ...","opsi":["1.290","1.390","1.280","1.190"],"jawaban":0,"pembahasan":"86×15 = 86×10 + 86×5 = 860+430 = 1.290."},
   {"tipe":"pg","q":"KPK dari 4, 6, dan 8 adalah ...","opsi":["24","48","12","32"],"jawaban":0,"pembahasan":"KPK 4,6,8 = 24 (24 habis dibagi 4,6,8)."},
   {"tipe":"pg","q":"Pecahan 5/6 = ... /12","opsi":["8","10","9","11"],"jawaban":1,"pembahasan":"5/6 = (5×2)/(6×2) = 10/12."},
   {"tipe":"isian","q":"FPB dari 24 dan 36 adalah ...","jawaban":["12"],"pembahasan":"Faktor 24: 1,2,3,4,6,8,12,24; 36: 1,2,3,4,6,9,12,18,36; FPB = 12."},
   {"tipe":"isian","q":"Hasil dari 1 − 2/5 = ...","jawaban":["3/5"],"pembahasan":"1 = 5/5, jadi 5/5 − 2/5 = 3/5."},
  ],
 },
 "Bahasa Indonesia": {
  "Remidian": [
   {"tipe":"pg","q":"Gagasan utama dalam sebuah paragraf disebut ...","opsi":["gagasan utama","kalimat","paragraf","judul"],"jawaban":0,"pembahasan":"Ide pokok = gagasan utama yang menjadi inti paragraf."},
   {"tipe":"pg","q":"Sinonim dari kata \"pandai\" adalah ...","opsi":["malas","pintar","bodoh","lelah"],"jawaban":1,"pembahasan":"Pandai ≈ pintar (sama maknanya: cerdas)."},
   {"tipe":"pg","q":"Antonim dari kata \"pendek\" adalah ...","opsi":["tinggi","luas","panjang","kecil"],"jawaban":2,"pembahasan":"Lawan pendek = panjang."},
   {"tipe":"pg","q":"Kalimat perintah diakhiri dengan tanda ...","opsi":["titik (.)","tanya (?)","seru (!)","koma (,)"],"jawaban":2,"pembahasan":"Kalimat perintah/seru diakhiri tanda seru (!)."},
   {"tipe":"pg","q":"Kalimat yang menyuruh atau memerintah disebut kalimat ...","opsi":["tanya","berita","perintah","seru"],"jawaban":2,"pembahasan":"Kalimat perintah menyuruh/memerintah sesuatu."},
   {"tipe":"pg","q":"Kata ganti orang kedua adalah ...","opsi":["saya","kamu","dia","mereka"],"jawaban":1,"pembahasan":"Kata ganti orang kedua = lawan bicara: kamu, engkau."},
   {"tipe":"pg","q":"Cerita yang tidak benar-benar terjadi (khayalan) disebut ...","opsi":["fiksi","nonfiksi","biografi","artikel"],"jawaban":0,"pembahasan":"Fiksi = cerita rekaan/khayalan, mis. dongeng."},
   {"tipe":"pg","q":"Teks yang menjelaskan langkah-langkah membuat sesuatu disebut teks ...","opsi":["narasi","prosedur","deskripsi","persuasi"],"jawaban":1,"pembahasan":"Teks prosedur = langkah-langkah membuat/melakukan sesuatu."},
   {"tipe":"pg","q":"Tokoh utama dalam sebuah cerita disebut ...","opsi":["antagonis","tokoh utama","figuran","latar"],"jawaban":1,"pembahasan":"Tokoh utama (protagonis) = pelaku yang paling banyak diceritakan."},
   {"tipe":"pg","q":"Kalimat yang menyatakan perasaan kagum atau terkejut disebut kalimat ...","opsi":["berita","tanya","seru","perintah"],"jawaban":2,"pembahasan":"Kalimat seru menyatakan perasaan (kagum, terkejut), diakhiri (!)."},
   {"tipe":"isian","q":"Sinonim dari kata \"cepat\" adalah ...","jawaban":["lekas","pantas","patut"],"pembahasan":"Cepat ≈ lekas/pantas."},
   {"tipe":"isian","q":"Antonim dari kata \"mahal\" adalah ...","jawaban":["murah"],"pembahasan":"Lawan mahal = murah."},
   {"tipe":"isian","q":"Kalimat yang diakhiri tanda titik (.) disebut kalimat ...","jawaban":["berita","deklaratif"],"pembahasan":"Kalimat berita (deklaratif) diakhiri titik."},
   {"tipe":"isian","q":"Cerita yang benar-benar terjadi di dunia nyata disebut cerita ...","jawaban":["nonfiksi","nyata"],"pembahasan":"Nonfiksi = cerita nyata berdasarkan fakta."},
   {"tipe":"isian","q":"Bagian akhir cerita yang berisi penyelesaian masalah disebut ...","jawaban":["resolusi"],"pembahasan":"Resolusi = penyelesaian masalah di akhir cerita."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Karangan yang menggambarkan keadaan atau tempat disebut ...","opsi":["narasi","deskripsi","persuasi","prosedur"],"jawaban":1,"pembahasan":"Teks deskripsi menggambarkan keadaan/tempat secara rinci."},
   {"tipe":"pg","q":"Sudut pandang \"aku\" (pelaku bercerita sendiri) disebut sudut pandang ...","opsi":["orang pertama","orang ketiga","orang kedua","pengamat"],"jawaban":0,"pembahasan":"Orang pertama: pelaku bercerita dengan kata ganti \"aku\"."},
   {"tipe":"pg","q":"Kalimat pembuka paragraf yang berisi ide pokok disebut ...","opsi":["kalimat penjelas","kalimat utama","kalimat akhir","judul"],"jawaban":1,"pembahasan":"Kalimat utama berisi ide pokok paragraf."},
   {"tipe":"isian","q":"Karangan yang bertujuan membujuk pembaca disebut ...","jawaban":["persuasi"],"pembahasan":"Persuasi membujuk/merayu pembaca agar melakukan sesuatu."},
   {"tipe":"isian","q":"Urutan peristiwa dalam sebuah cerita disebut ...","jawaban":["alur","plot"],"pembahasan":"Alur/plot = urutan peristiwa dalam cerita."},
  ],
 },
 "IPAS": {
  "Remidian": [
   {"tipe":"pg","q":"Energi yang terdapat pada api adalah energi ...","opsi":["gerak","panas","cahaya","bunyi"],"jawaban":1,"pembahasan":"Api menghasilkan energi panas (kalor)."},
   {"tipe":"pg","q":"Saat setrika listrik dinyalakan, energi listrik berubah menjadi energi ...","opsi":["gerak","panas","cahaya","kimia"],"jawaban":1,"pembahasan":"Setrika: listrik → panas."},
   {"tipe":"pg","q":"Sumber energi pada lampu senter adalah ...","opsi":["matahari","baterai","angin","air"],"jawaban":1,"pembahasan":"Lampu senter pakai baterai (energi kimia → listrik → cahaya)."},
   {"tipe":"pg","q":"Cahaya matahari merambat secara ...","opsi":["lurus","lengkung","zig-zag","bengkok"],"jawaban":0,"pembahasan":"Cahaya merambat lurus."},
   {"tipe":"pg","q":"Saat es batu dibiarkan meleleh, wujud zat berubah dari ...","opsi":["cair ke padat","padat ke cair","cair ke gas","padat ke gas"],"jawaban":1,"pembahasan":"Es (padat) mencair menjadi air (cair)."},
   {"tipe":"pg","q":"Saat air mendidih, wujud air berubah dari ...","opsi":["padat ke cair","cair ke gas","gas ke cair","cair ke padat"],"jawaban":1,"pembahasan":"Air mendidih menguap: cair → gas (uap)."},
   {"tipe":"pg","q":"Tumbuhan hijau membuat makanannya melalui proses ...","opsi":["respirasi","fotosintesis","penguapan","pengembunan"],"jawaban":1,"pembahasan":"Fotosintesis: tumbuhan buat makanan pakai cahaya matahari."},
   {"tipe":"pg","q":"Daun pada tumbuhan berfungsi untuk ...","opsi":["menyerap air","fotosintesis","berkembang biak","pernapasan"],"jawaban":1,"pembahasan":"Daun = tempat fotosintesis (membuat makanan)."},
   {"tipe":"pg","q":"Akar pada tumbuhan berfungsi untuk ...","opsi":["bernapas","menyerap air dan zat hara","fotosintesis","berkembang biak"],"jawaban":1,"pembahasan":"Akar menyerap air dan zat hara dari tanah."},
   {"tipe":"pg","q":"Energi pada bunyi berasal dari ...","opsi":["cahaya","getaran","panas","listrik"],"jawaban":1,"pembahasan":"Bunyi berasal dari getaran benda."},
   {"tipe":"isian","q":"Energi yang dihasilkan kipas angin adalah energi ...","jawaban":["gerak","angin"],"pembahasan":"Kipas: listrik → gerak baling-baling → angin."},
   {"tipe":"isian","q":"Benda yang sedang bergerak memiliki energi ...","jawaban":["gerak","kinetik"],"pembahasan":"Benda bergerak punya energi gerak (kinetik)."},
   {"tipe":"isian","q":"Air yang dibiarkan di freezer lama-lama akan menjadi wujud ...","jawaban":["padat","es"],"pembahasan":"Air membeku jadi es (wujud padat)."},
   {"tipe":"isian","q":"Proses tumbuhan hijau membuat makanan disebut ...","jawaban":["fotosintesis"],"pembahasan":"Fotosintesis memakai cahaya matahari, air, dan CO₂."},
   {"tipe":"isian","q":"Bunyi dapat merambat melalui zat ...","jawaban":["padat","cair","gas","perantara"],"pembahasan":"Bunyi merambat lewat zat padat, cair, dan gas (perantara)."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Pengembunan terjadi karena uap air berubah wujud dari ...","opsi":["cair ke gas","gas ke cair","padat ke cair","cair ke padat"],"jawaban":1,"pembahasan":"Kondensasi: uap (gas) → titik air (cair)."},
   {"tipe":"pg","q":"Energi yang terdapat pada petir adalah energi ...","opsi":["panas","listrik","gerak","cahaya"],"jawaban":1,"pembahasan":"Petir = energi listrik alam."},
   {"tipe":"pg","q":"Tumbuhan membutuhkan cahaya matahari terutama untuk ...","opsi":["bernapas","fotosintesis","tumbuh tinggi","berkembang biak"],"jawaban":1,"pembahasan":"Cahaya dipakai tumbuhan untuk fotosintesis."},
   {"tipe":"isian","q":"Air laut menguap karena panas matahari lalu terkumpul menjadi ...","jawaban":["awan"],"pembahasan":"Penguapan air laut → uap → awan."},
   {"tipe":"isian","q":"Matahari merupakan sumber energi ... bagi kehidupan di Bumi.","jawaban":["panas dan cahaya","cahaya dan panas","panas","cahaya"],"pembahasan":"Matahari sumber energi panas & cahaya."},
  ],
 },
 "Pendidikan Pancasila": {
  "Remidian": [
   {"tipe":"pg","q":"Dasar negara Indonesia adalah ...","opsi":["UUD 1945","Pancasila","GBHN","BMP"],"jawaban":1,"pembahasan":"Pancasila adalah dasar negara Indonesia."},
   {"tipe":"pg","q":"Pancasila terdiri atas ... sila.","opsi":["4","5","6","3"],"jawaban":1,"pembahasan":"Pancasila ada 5 sila."},
   {"tipe":"pg","q":"Lambang sila ke-1 adalah ...","opsi":["bintang","rantai","pohon beringin","kepala banteng"],"jawaban":0,"pembahasan":"Sila ke-1 dilambangkan bintang."},
   {"tipe":"pg","q":"Lambang sila ke-2 adalah ...","opsi":["bintang","rantai","pohon beringin","kepala banteng"],"jawaban":1,"pembahasan":"Sila ke-2 (Kemanusiaan) dilambangkan rantai."},
   {"tipe":"pg","q":"Lambang sila ke-3 adalah ...","opsi":["bintang","rantai","pohon beringin","kepala banteng"],"jawaban":2,"pembahasan":"Sila ke-3 (Persatuan) dilambangkan pohon beringin."},
   {"tipe":"pg","q":"Lambang sila ke-4 adalah ...","opsi":["padi & kapas","rantai","pohon beringin","kepala banteng"],"jawaban":3,"pembahasan":"Sila ke-4 (Kerakyatan) dilambangkan kepala banteng."},
   {"tipe":"pg","q":"Lambang sila ke-5 adalah ...","opsi":["padi & kapas","bintang","rantai","pohon beringin"],"jawaban":0,"pembahasan":"Sila ke-5 (Keadilan) dilambangkan padi & kapas."},
   {"tipe":"pg","q":"Sila ke-1 berbunyi ...","opsi":["Kemanusiaan yang adil","Ketuhanan Yang Maha Esa","Persatuan Indonesia","Kerakyatan"],"jawaban":1,"pembahasan":"Sila ke-1: Ketuhanan Yang Maha Esa."},
   {"tipe":"pg","q":"Sila ke-4 berbunyi ...","opsi":["Keadilan sosial","Kemanusiaan","Persatuan","Kerakyatan"],"jawaban":3,"pembahasan":"Sila ke-4: Kerakyatan yang dipimpin oleh hikmat kebijaksanaan."},
   {"tipe":"pg","q":"Semboyan \"Bhinneka Tunggal Ika\" berarti ...","opsi":["satu bangsa","berbeda-beda tetapi tetap satu","persatuan","keadilan"],"jawaban":1,"pembahasan":"Bhinneka Tunggal Ika = berbeda-beda tetapi tetap satu jua."},
   {"tipe":"isian","q":"Dasar negara Indonesia adalah ...","jawaban":["Pancasila"],"pembahasan":"Pancasila, 5 sila."},
   {"tipe":"isian","q":"Lambang sila ke-3 adalah ...","jawaban":["pohon beringin","pohon beringin"],"pembahasan":"Pohon beringin melambangkan Persatuan Indonesia."},
   {"tipe":"isian","q":"Sila ke-2 berbunyi Kemanusiaan yang ...","jawaban":["adil dan beradab","adil & beradab"],"pembahasan":"Sila ke-2: Kemanusiaan yang adil dan beradab."},
   {"tipe":"isian","q":"Semboyan \"Bhinneka Tunggal Ika\" berarti ...","jawaban":["berbeda-beda tetapi tetap satu","berbeda beda tetapi tetap satu"],"pembahasan":"Berbeda-beda tetapi tetap satu."},
   {"tipe":"isian","q":"Salah satu hak anak di sekolah adalah mendapat ...","jawaban":["pendidikan","belajar","pengajaran"],"pembahasan":"Hak anak: mendapat pendidikan."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Lambang negara Indonesia adalah ...","opsi":["Garuda Pancasila","bintang","padi & kapas","burung"],"jawaban":0,"pembahasan":"Lambang negara: Garuda Pancasila."},
   {"tipe":"pg","q":"Bentuk negara Indonesia adalah ...","opsi":["kesatuan","federal","serikat","konfederasi"],"jawaban":0,"pembahasan":"NKRI = Negara Kesatuan Republik Indonesia."},
   {"tipe":"pg","q":"Tulisan pada perisai burung Garuda adalah ...","opsi":["Pancasila","Bhinneka Tunggal Ika","Merdeka","Satu Nusa"],"jawaban":1,"pembahasan":"Perisai Garuda bertuliskan Bhinneka Tunggal Ika."},
   {"tipe":"isian","q":"Lambang negara Indonesia adalah ...","jawaban":["Garuda Pancasila","Garuda"],"pembahasan":"Garuda Pancasila."},
   {"tipe":"isian","q":"NKRI adalah Negara ... Republik Indonesia.","jawaban":["Kesatuan"],"pembahasan":"Kesatuan."},
  ],
 },
}

# ============================================================
# DATA SOAL — v3 (baru, berbeda dari v1 & v2)
# ============================================================
V3 = {
 "Matematika": {
  "Remidian": [
   {"tipe":"pg","q":"Hasil dari 482 + 319 = ...","opsi":["801","791","811","701"],"jawaban":0,"pembahasan":"482+319: 2+9=11 (tulis 1 simpan 1), 8+1+1=10 (tulis 0 simpan 1), 4+3+1=8 → 801."},
   {"tipe":"pg","q":"Hasil dari 700 − 256 = ...","opsi":["434","454","444","544"],"jawaban":2,"pembahasan":"700−256 = 700−200−56 = 444."},
   {"tipe":"pg","q":"Hasil dari 56 × 13 = ...","opsi":["718","728","738","708"],"jawaban":1,"pembahasan":"56×13 = 56×10 + 56×3 = 560+168 = 728."},
   {"tipe":"pg","q":"Hasil dari 768 ÷ 8 = ...","opsi":["86","106","96","108"],"jawaban":2,"pembahasan":"768÷8 = 96 (8×90=720, sisa 48, 8×6=48)."},
   {"tipe":"pg","q":"Faktor dari 30 adalah ...","opsi":["1,2,3,5,6,10,15,30","1,2,3,5,6,15,30","1,2,3,6,10,30","1,3,5,10,30"],"jawaban":0,"pembahasan":"Faktor 30 = 1,2,3,5,6,10,15,30."},
   {"tipe":"pg","q":"KPK dari 8 dan 12 adalah ...","opsi":["24","48","12","4"],"jawaban":0,"pembahasan":"Kelipatan 8: 8,16,24; 12: 12,24; KPK = 24."},
   {"tipe":"pg","q":"FPB dari 24 dan 36 adalah ...","opsi":["4","6","12","8"],"jawaban":2,"pembahasan":"Faktor 24: 1,2,3,4,6,8,12,24; 36: 1,2,3,4,6,9,12,18,36; FPB = 12."},
   {"tipe":"pg","q":"Pecahan senilai dari 3/4 adalah ...","opsi":["4/6","6/8","3/5","6/9"],"jawaban":1,"pembahasan":"3/4 = 6/8 (×2). Cek 3/4=0,75 dan 6/8=0,75."},
   {"tipe":"pg","q":"Hasil dari 2/7 + 3/7 = ...","opsi":["5/14","5/7","6/7","2/7"],"jawaban":1,"pembahasan":"Penyebut sama, 2+3=5 → 5/7."},
   {"tipe":"pg","q":"Pola bilangan 4, 8, 12, 16, ... suku berikutnya adalah ...","opsi":["18","19","20","24"],"jawaban":2,"pembahasan":"Bertambah 4. 16+4 = 20."},
   {"tipe":"isian","q":"Hasil dari 3.124 + 856 = ...","jawaban":["3.980","3980"],"pembahasan":"3.124+856 = 3.980."},
   {"tipe":"isian","q":"KPK dari 6 dan 15 adalah ...","jawaban":["30"],"pembahasan":"Kelipatan 6: 6,12,18,24,30; 15: 15,30; KPK = 30."},
   {"tipe":"isian","q":"FPB dari 28 dan 42 adalah ...","jawaban":["14"],"pembahasan":"Faktor 28: 1,2,4,7,14,28; 42: 1,2,3,6,7,14,21,42; FPB = 14."},
   {"tipe":"isian","q":"Bentuk paling sederhana dari 3/8 + 1/8 = ...","jawaban":["4/8","1/2","4/8 = 1/2"],"pembahasan":"3/8+1/8 = 4/8 = 1/2."},
   {"tipe":"isian","q":"Suku ke-4 dari pola 9, 18, 27, ... adalah ...","jawaban":["36"],"pembahasan":"Bertambah 9. Suku ke-4 = 27+9 = 36."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Hasil dari 92 × 18 = ...","opsi":["1.656","1.756","1.556","1.566"],"jawaban":0,"pembahasan":"92×18 = 92×10 + 92×8 = 920+736 = 1.656."},
   {"tipe":"pg","q":"KPK dari 6, 9, dan 12 adalah ...","opsi":["36","72","18","108"],"jawaban":0,"pembahasan":"KPK 6,9,12 = 36 (36 habis dibagi 6,9,12)."},
   {"tipe":"pg","q":"Pecahan 4/5 = ... /15","opsi":["10","12","11","13"],"jawaban":1,"pembahasan":"4/5 = (4×3)/(5×3) = 12/15."},
   {"tipe":"isian","q":"FPB dari 36 dan 48 adalah ...","jawaban":["12"],"pembahasan":"Faktor 36: 1,2,3,4,6,9,12,18,36; 48: 1,2,3,4,6,8,12,16,24,48; FPB = 12."},
   {"tipe":"isian","q":"Hasil dari 1 − 4/9 = ...","jawaban":["5/9"],"pembahasan":"1 = 9/9, jadi 9/9 − 4/9 = 5/9."},
  ],
 },
 "Bahasa Indonesia": {
  "Remidian": [
   {"tipe":"pg","q":"Paragraf yang menempatkan ide pokok di awal disebut paragraf ...","opsi":["deduktif","induktif","campuran","naratif"],"jawaban":0,"pembahasan":"Deduktif: ide pokok di awal, kalimat penjelas di belakang."},
   {"tipe":"pg","q":"Sinonim dari kata \"rindu\" adalah ...","opsi":["benci","kangen","lupa","jauh"],"jawaban":1,"pembahasan":"Rindu ≈ kangen."},
   {"tipe":"pg","q":"Antonim dari kata \"lapar\" adalah ...","opsi":["haus","kenyang","lelah","lapar"],"jawaban":1,"pembahasan":"Lawan lapar = kenyang."},
   {"tipe":"pg","q":"Kalimat yang mengajak orang untuk melakukan sesuatu disebut kalimat ...","opsi":["perintah","berita","ajakan","tanya"],"jawaban":2,"pembahasan":"Kalimat ajakan/permohonan mengajak orang."},
   {"tipe":"pg","q":"Tanda titik dua (:) dipakai untuk ...","opsi":["akhir kalimat tanya","akhir pernyataan yang diikuti rincian","pemisah kalimat","akhir kalimat"],"jawaban":1,"pembahasan":"Titik dua dipakai setelah pernyataan yang diikuti rincian/jamak."},
   {"tipe":"pg","q":"Kata ganti orang ketiga adalah ...","opsi":["saya","kamu","dia","kami"],"jawaban":2,"pembahasan":"Kata ganti orang ketiga: dia, ia, beliau."},
   {"tipe":"pg","q":"Dongeng yang menceritakan asal-usul suatu tempat disebut ...","opsi":["fabel","legenda","mite","sage"],"jawaban":1,"pembahasan":"Legenda = dongeng asal-usul tempat/benda."},
   {"tipe":"pg","q":"Cerita tentang binatang yang berisi pesan moral disebut ...","opsi":["fabel","mite","legenda","sage"],"jawaban":0,"pembahasan":"Fabel = cerita binatang berisi moral."},
   {"tipe":"pg","q":"Tokoh yang menentang tokoh utama disebut ...","opsi":["protagonis","antagonis","figuran","latar"],"jawaban":1,"pembahasan":"Antagonis = tokoh penentang/penjahat."},
   {"tipe":"pg","q":"Kalimat yang mengandung pertanyaan yang tidak perlu dijawab disebut kalimat ...","opsi":["berita","tanya retoris","seru","perintah"],"jawaban":1,"pembahasan":"Tanya retoris = pertanyaan yang tidak perlu dijawab (menegaskan)."},
   {"tipe":"isian","q":"Sinonim dari kata \"pahit\" adalah ...","jawaban":["getir"],"pembahasan":"Pahit ≈ getir."},
   {"tipe":"isian","q":"Antonim dari kata \"menang\" adalah ...","jawaban":["kalah"],"pembahasan":"Lawan menang = kalah."},
   {"tipe":"isian","q":"Paragraf yang menempatkan ide pokok di akhir disebut paragraf ...","jawaban":["induktif"],"pembahasan":"Induktif: ide pokok di akhir."},
   {"tipe":"isian","q":"Dongeng yang berkaitan dengan dewata atau makhluk gaib disebut ...","jawaban":["mite","myth"],"pembahasan":"Mite = dongeng dewata/makhluk gaib."},
   {"tipe":"isian","q":"Kata penghubung yang menghubungkan antarkalimat disebut ...","jawaban":["konjungsi antarkalimat","transisi","konjungsi"],"pembahasan":"Konjungsi antarkalimat/transisi."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Paragraf yang ide pokoknya berada di awal dan di akhir disebut paragraf ...","opsi":["deduktif","induktif","campuran","naratif"],"jawaban":2,"pembahasan":"Campuran: ide pokok di awal dan akhir."},
   {"tipe":"pg","q":"Dongeng yang berkaitan dengan peristiwa sejarah setempat disebut ...","opsi":["fabel","mite","sage","legenda"],"jawaban":2,"pembahasan":"Sage = dongeng sejarah setempat."},
   {"tipe":"pg","q":"Tokoh yang hanya muncul sekali dalam cerita disebut ...","opsi":["protagonis","antagonis","figuran","tritagonis"],"jawaban":2,"pembahasan":"Figuran = tokoh tambahan yang muncul sekali."},
   {"tipe":"isian","q":"Bagian cerita yang menggambarkan watak tokoh disebut ...","jawaban":["deskripsi tokoh","karakterisasi","deskripsi"],"pembahasan":"Deskripsi/karakterisasi tokoh."},
   {"tipe":"isian","q":"Pesan yang ingin disampaikan pengarang melalui cerita disebut ...","jawaban":["amanat"],"pembahasan":"Amanat = pesan moral pengarang."},
  ],
 },
 "IPAS": {
  "Remidian": [
   {"tipe":"pg","q":"Energi yang menggerakkan kincir angin adalah energi ...","opsi":["listrik","gerak (angin)","panas","cahaya"],"jawaban":1,"pembahasan":"Kincir angin bergerak karena energi angin (gerak)."},
   {"tipe":"pg","q":"Pengeras suara mengubah energi listrik menjadi energi ...","opsi":["panas","gerak","bunyi","cahaya"],"jawaban":2,"pembahasan":"Pengeras suara: listrik → bunyi."},
   {"tipe":"pg","q":"Baterai menyimpan energi dalam bentuk ...","opsi":["kimia","panas","cahaya","gerak"],"jawaban":0,"pembahasan":"Baterai menyimpan energi kimia (diubah jadi listrik)."},
   {"tipe":"pg","q":"Benda yang dipanaskan umumnya akan ...","opsi":["memuai","menyusut","membeku","mengeras"],"jawaban":0,"pembahasan":"Benda dipanaskan memuai (membesar)."},
   {"tipe":"pg","q":"Gula yang dilarutkan dalam air berubah wujud dari ...","opsi":["cair ke padat","padat ke cair (larut)","padat ke gas","cair ke gas"],"jawaban":1,"pembahasan":"Gula (padat) larut jadi larutan (tersebar dalam cair)."},
   {"tipe":"pg","q":"Embun pagi terbentuk karena uap air berubah wujud dari ...","opsi":["cair ke gas","gas ke cair","padat ke cair","cair ke padat"],"jawaban":1,"pembahasan":"Embun = kondensasi: uap (gas) → titik air (cair)."},
   {"tipe":"pg","q":"Warna daun tumbuhan hijau disebabkan oleh zat ...","opsi":["merah","klorofil (hijau)","biru","kuning"],"jawaban":1,"pembahasan":"Klorofil membuat daun hijau (untuk fotosintesis)."},
   {"tipe":"pg","q":"Pohon bakau memiliki akar yang berfungsi untuk bernapas, yaitu ...","opsi":["akar serabut","akar napas","akar tunggang","akar gantung"],"jawaban":1,"pembahasan":"Pohon bakau punya akar napas (karena tanahnya berlumpur)."},
   {"tipe":"pg","q":"Energi matahari terutama dimanfaatkan tumbuhan untuk ...","opsi":["fotosintesis","bernapas","tumbuh","mengeras"],"jawaban":0,"pembahasan":"Tumbuhan pakai cahaya matahari untuk fotosintesis."},
   {"tipe":"pg","q":"Saat bersepeda, energi yang membuat sepeda melaju berasal dari ...","opsi":["listrik","otot kaki","panas","cahaya"],"jawaban":1,"pembahasan":"Sepeda melaju karena energi otot kaki pengendara."},
   {"tipe":"isian","q":"Pengeras suara menghasilkan energi ...","jawaban":["bunyi","suara"],"pembahasan":"Listrik → bunyi."},
   {"tipe":"isian","q":"Es batu dalam gelas yang dibiarkan lama-lama akan ... menjadi air.","jawaban":["mencair","cair"],"pembahasan":"Padat → cair (mencair)."},
   {"tipe":"isian","q":"Daun hijau mengandung zat hijau yang disebut ...","jawaban":["klorofil"],"pembahasan":"Klorofil = zat hijau daun."},
   {"tipe":"isian","q":"Bunyi tidak dapat merambat melalui ...","jawaban":["ruang hampa","hampa"],"pembahasan":"Bunyi butuh perantara; tidak lewat ruang hampa."},
   {"tipe":"isian","q":"Pengembunan adalah contoh perubahan wujud dari gas menjadi ...","jawaban":["cair","air"],"pembahasan":"Kondensasi: gas → cair."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Perubahan wujud dari padat langsung menjadi gas (tanpa melewati cair) disebut ...","opsi":["menguap","menybublim","membeku","mencair"],"jawaban":1,"pembahasan":"Menyublim = padat → gas langsung."},
   {"tipe":"pg","q":"Kapur barus yang lama-lama habis tanpa menjadi cair mengalami ...","opsi":["menguap","menybublim","membeku","mencair"],"jawaban":1,"pembahasan":"Kapur barus menyublim (padat → gas)."},
   {"tipe":"pg","q":"Energi pada air terjun yang menggerakkan kincir adalah energi ...","opsi":["panas","gerak (gravitasi)","cahaya","kimia"],"jawaban":1,"pembahasan":"Air terjun punya energi gerak (gravitasi)."},
   {"tipe":"isian","q":"Es kering (CO₂ padat) yang habis tanpa mencair mengalami ...","jawaban":["menybublim","menyublim","sublim"],"pembahasan":"Menyublim."},
   {"tipe":"isian","q":"Air terjun dapat menggerakkan ... untuk menghasilkan listrik.","jawaban":["kincir","turbine","turbin","kincir air"],"pembahasan":"Kincir/turbine."},
  ],
 },
 "Pendidikan Pancasila": {
  "Remidian": [
   {"tipe":"pg","q":"Lambang sila ke-1 adalah ...","opsi":["bintang","rantai","pohon beringin","kepala banteng"],"jawaban":0,"pembahasan":"Sila ke-1: bintang."},
   {"tipe":"pg","q":"Sila ke-3 berbunyi ...","opsi":["Ketuhanan Yang Maha Esa","Kemanusiaan yang adil","Persatuan Indonesia","Kerakyatan"],"jawaban":2,"pembahasan":"Sila ke-3: Persatuan Indonesia."},
   {"tipe":"pg","q":"Sila ke-5 berbunyi ...","opsi":["Keadilan sosial bagi seluruh rakyat Indonesia","Kemanusiaan","Persatuan","Kerakyatan"],"jawaban":0,"pembahasan":"Sila ke-5: Keadilan sosial bagi seluruh rakyat Indonesia."},
   {"tipe":"pg","q":"Padi & kapas melambangkan sila ke-...","opsi":["1","2","3","5"],"jawaban":3,"pembahasan":"Padi & kapas = sila ke-5 (Keadilan)."},
   {"tipe":"pg","q":"Rantai melambangkan sila ke-...","opsi":["1","2","3","5"],"jawaban":1,"pembahasan":"Rantai = sila ke-2 (Kemanusiaan)."},
   {"tipe":"pg","q":"Pohon beringin melambangkan sila ke-...","opsi":["1","2","3","5"],"jawaban":2,"pembahasan":"Pohon beringin = sila ke-3 (Persatuan)."},
   {"tipe":"pg","q":"Kepala banteng melambangkan sila ke-...","opsi":["1","4","3","5"],"jawaban":1,"pembahasan":"Kepala banteng = sila ke-4 (Kerakyatan)."},
   {"tipe":"pg","q":"Semangat gotong royong paling sesuai dengan sila ke-...","opsi":["1","2","3","4"],"jawaban":3,"pembahasan":"Gotong royong = musyawarah mufakat, sila ke-4."},
   {"tipe":"pg","q":"Sikap toleransi terhadap teman yang berbeda agama mencerminkan sila ke-...","opsi":["1","2","3","4"],"jawaban":0,"pembahasan":"Toleransi beragama = sila ke-1 (Ketuhanan)."},
   {"tipe":"pg","q":"Sikap adil dan tidak membeda-bedakan mencerminkan sila ke-...","opsi":["1","2","4","5"],"jawaban":3,"pembahasan":"Keadilan sosial = sila ke-5."},
   {"tipe":"isian","q":"Lambang sila ke-5 adalah ...","jawaban":["padi & kapas","padi kapas","padi dan kapas"],"pembahasan":"Padi & kapas."},
   {"tipe":"isian","q":"Sila ke-4 berbunyi Kerakyatan yang dipimpin oleh ...","jawaban":["hikmat kebijaksanaan","hikmat kebijaksanaan dalam permusyawaratan/perwakilan","hikmat kebijaksanaan"],"pembahasan":"Hikmat kebijaksanaan."},
   {"tipe":"isian","q":"Semangat gotong royong mencerminkan sila ke-...","jawaban":["4","ke-4"],"pembahasan":"Sila ke-4."},
   {"tipe":"isian","q":"Salah satu hak warga negara adalah mendapat ...","jawaban":["pendidikan","pekerjaan","perlindungan","pendidikan dan pekerjaan"],"pembahasan":"Hak warga negara (pendidikan/pekerjaan/perlindungan)."},
   {"tipe":"isian","q":"Salah satu kewajiban siswa di sekolah adalah ...","jawaban":["belajar tekun","belajar","belajar dengan tekun"],"pembahasan":"Belajar tekun."},
  ],
  "Pengayaan": [
   {"tipe":"pg","q":"Bendera negara Indonesia adalah ...","opsi":["Merah Putih","Putih Merah","Biru","Hijau"],"jawaban":0,"pembahasan":"Bendera: Merah Putih."},
   {"tipe":"pg","q":"Sistem ekonomi yang dianut Indonesia adalah sistem ...","opsi":["liberal","Pancasila (demokrasi ekonomi)","komando","bebas"],"jawaban":1,"pembahasan":"Ekonomi Pancasila/demokrasi ekonomi."},
   {"tipe":"pg","q":"Sila ke-2 berbunyi ...","opsi":["Kemanusiaan yang adil dan beradab","Ketuhanan Yang Maha Esa","Persatuan Indonesia","Keadilan sosial"],"jawaban":0,"pembahasan":"Sila ke-2: Kemanusiaan yang adil dan beradab."},
   {"tipe":"isian","q":"Lambang sila ke-1 adalah ...","jawaban":["bintang"],"pembahasan":"Bintang."},
   {"tipe":"isian","q":"\"Kemanusiaan yang adil dan beradab\" tercantum dalam sila ke-...","jawaban":["2","ke-2"],"pembahasan":"Sila ke-2."},
  ],
 },
}

# ============================================================
# SAVE data ke file JSON (untuk referensi guru) — optional, di scripts/
# ============================================================
os.makedirs("/home/z/my-project/scripts/data", exist_ok=True)
with open("/home/z/my-project/scripts/data/soal_v2.json","w",encoding="utf-8") as f:
    json.dump(V2, f, ensure_ascii=False, indent=1)
with open("/home/z/my-project/scripts/data/soal_v3.json","w",encoding="utf-8") as f:
    json.dump(V3, f, ensure_ascii=False, indent=1)
print("Data soal v2/v3 disimpan ke scripts/data/")

# ringkas jumlah soal
for tag, D in [("v2",V2),("v3",V3)]:
    for mp in D:
        rem = D[mp]["Remidian"]; peng = D[mp]["Pengayaan"]
        npg = sum(1 for s in rem if s["tipe"]=="pg")
        nis = sum(1 for s in rem if s["tipe"]=="isian")
        ppg = sum(1 for s in peng if s["tipe"]=="pg")
        pis = sum(1 for s in peng if s["tipe"]=="isian")
        print(f"  {tag} {mp}: Remidian {npg}PG+{nis}Isian, Pengayaan {ppg}PG+{pis}Isian")
