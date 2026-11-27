"""Konten rangkuman materi per mapel Kelas 4 SD.
Setiap kartu: judul, emoji, defn (definisi), poin (list), contoh (opsional).
Sumber: materi Kurikulum Merdeka Kelas 4 yang relevan.
"""

KONTEN = {
# ============================================================
# MATEMATIKA
# ============================================================
"matematika": [
  {
    "judul":"Bilangan Cacah & Nilai Tempat",
    "emoji":"🔢",
    "defn":"Bilangan cacah adalah bilangan bulat mulai dari 0, 1, 2, 3, ... yang dipakai untuk menghitung benda.",
    "poin":[
      "Setiap angka pada bilangan memiliki <b>nilai tempat</b> sesuai posisinya: satuan, puluhan, ratusan, ribuan, puluh ribu, ratus ribu.",
      "Contoh bilangan 53.482 → 5 ratus ribu, 3 puluh ribu, 4 ribu, 8 puluh, 2 satuan.",
      "<b>Dekomposisi</b> bilangan: 53.482 = 50.000 + 3.000 + 400 + 80 + 2.",
      "Bilangan cacah dapat dibandingkan dengan tanda > (lebih dari), < (kurang dari), atau = (sama dengan).",
    ],
    "contoh":"Nilai angka 7 pada 47.315 adalah 7.000 (ribuan). Nilai angka 3 pada 8.346 adalah 30 (puluhan).",
  },
  {
    "judul":"Operasi Hitung (Tambah, Kali, Bagi)",
    "emoji":"➕",
    "defn":"Operasi hitung adalah cara menghitung bilangan: penjumlahan (+), perkalian (×), dan pembagian (÷).",
    "poin":[
      "<b>Penjumlahan</b> bilangan besar dikerjakan bersusun dari satuan ke nilai tempat terbesar.",
      "<b>Perkalian</b> adalah penjumlahan berulang: 23 × 3 berarti 23 ditambah 3 kali (23+23+23 = 69).",
      "<b>Pembagian</b> adalah pembagian rata bilangan: 36 ÷ 6 = 6 artinya 36 dibagi rata ke 6 kelompok, tiap kelompok berisi 6.",
      "Perkalian dan pembagian saling berkaitan: 6 × 4 = 24, maka 24 ÷ 6 = 4 dan 24 ÷ 4 = 6.",
    ],
    "contoh":"234 × 3 = 702. 480 ÷ 6 = 80. 1.245 + 3.876 = 5.121.",
  },
  {
    "judul":"Faktor & Kelipatan",
    "emoji":"🔀",
    "defn":"Faktor adalah bilangan yang dapat membagi habis suatu bilangan. Kelipatan adalah hasil perkalian suatu bilangan dengan bilangan asli.",
    "poin":[
      "<b>Faktor</b> dari 12 = {1, 2, 3, 4, 6, 12} karena semua bilangan itu membagi habis 12.",
      "<b>Kelipatan</b> 5 yang pertama = 5, 10, 15, 20, 25 (hasil 5×1, 5×2, 5×3, ...).",
      "Bilangan <b>prima</b> hanya bisa dibagi 1 dan dirinya sendiri (2, 3, 5, 7, 11, 13, ...).",
      "<b>FPB</b> (Faktor Persekutuan Terbesar) = faktor terbesar yang sama dari dua bilangan.",
      "<b>KPK</b> (Kelipatan Persekutuan Terkecil) = kelipatan terkecil yang sama dari dua bilangan.",
    ],
    "contoh":"Faktor 12 = {1,2,3,4,6,12}. FPB 12 dan 18 = 6. KPK 4 dan 6 = 12.",
  },
  {
    "judul":"Pecahan, Desimal & Persen",
    "emoji":"🍕",
    "defn":"Pecahan menunjukkan bagian dari suatu keseluruhan, desimal adalah pecahan berbasis 10, dan persen adalah pecahan per seratus.",
    "poin":[
      "<b>Pecahan</b> a/b: pembilang (a) = jumlah bagian, penyebut (b) = jumlah seluruh bagian.",
      "<b>Pecahan senilai</b> memiliki nilai sama: 1/2 = 2/4 = 3/6 = 4/8.",
      "<b>Desimal</b> ditulis dengan koma: 0,25 = 25/100 = 1/4.",
      "<b>Persen</b> (%) berarti per seratus: 40% = 40/100 = 0,4 = 2/5.",
      "Hubungan: 1/4 = 0,25 = 25%. 1/2 = 0,5 = 50%. 3/4 = 0,75 = 75%.",
    ],
    "contoh":"0,5 = 50% = 1/2. 0,75 = 75% = 3/4. 1/5 = 0,2 = 20%.",
  },
  {
    "judul":"Pola Bilangan & Pola Gambar",
    "emoji":"📐",
    "defn":"Pola adalah susunan bilangan atau gambar yang berulang dengan aturan tertentu.",
    "poin":[
      "<b>Pola naik</b> bertambah dengan selisih tetap: 5, 10, 15, 20, 25, ... (selisih 5).",
      "<b>Pola turun</b> berkurang dengan selisih tetap: 100, 90, 80, 70, ... (selisih 10).",
      "<b>Pola ganjil</b>: 1, 3, 5, 7, 9, ... (selisih 2, bilangan ganjil).",
      "<b>Pola genap</b>: 2, 4, 6, 8, 10, ... (selisih 2, bilangan genap).",
      "<b>Pola gambar</b> berulang sesuai bentuk: ⬤▲●▲⬤▲... atau jumlah simbol bertambah tiap baris.",
    ],
    "contoh":"Lengkapi pola 3, 6, 9, 12, ___, ___ → jawab 15, 18 (kelipatan 3).",
  },
],

# ============================================================
# IPAS
# ============================================================
"ipas": [
  {
    "judul":"Bentuk Energi & Sumbernya",
    "emoji":"⚡",
    "defn":"Energi adalah kemampuan untuk melakukan kerja. Bumi menyediakan banyak bentuk energi yang dimanfaatkan manusia.",
    "poin":[
      "<b>Energi gerak</b> — dimiliki benda bergerak. Contoh: angin, kincir angin, air terjun.",
      "<b>Energi kimia</b> — tersimpan dalam makanan & bahan bakar. Contoh: makanan, baterai, kayu bakar.",
      "<b>Energi panas</b> — dimanfaatkan untuk memasak & menjemur. Contoh: kompor, api, matahari.",
      "<b>Energi cahaya</b> — menerangi tempat gelap. Contoh: matahari, senter, lampu.",
      "<b>Energi listrik</b> — menghidupkan alat elektronik. Contoh: TV, kulkas, kipas, ponsel.",
      "<b>Energi bunyi</b> — dihasilkan benda bergetar. Contoh: drum, gitar, suara manusia.",
    ],
    "contoh":"Matahari = energi panas + cahaya. Senter = listrik → cahaya. Kincir angin = gerak → listrik.",
  },
  {
    "judul":"Mengubah Bentuk Energi",
    "emoji":"🔄",
    "defn":"Manusia mengubah bentuk energi agar lebih mudah dipakai, efektif, dan sesuai kebutuhan sehari-hari.",
    "poin":[
      "Energi dapat <b>berubah bentuk</b> dari satu bentuk ke bentuk lain.",
      "<b>Contoh</b>: Lampu = energi listrik → cahaya + panas.",
      "<b>Contoh</b>: Kipas angin = energi listrik → gerak.",
      "<b>Contoh</b>: Kompor gas = energi kimia → panas.",
      "<b>Contoh</b>: Panel surya = cahaya matahari → listrik.",
      "<b>Hukum kekekalan energi</b>: energi tidak dapat diciptakan atau dimusnahkan, hanya berubah bentuk.",
    ],
    "contoh":"Saat menyalakan lampu: listrik → cahaya + panas. Saat menyetrika: listrik → panas.",
  },
  {
    "judul":"Gaya & Gaya Gesek",
    "emoji":"💪",
    "defn":"Gaya adalah tarikan atau dorongan yang dapat mengubah bentuk, arah, atau kecepatan gerak benda.",
    "poin":[
      "Gaya dapat: <b>mengubah bentuk</b> (melenturkan pita), <b>mengubah arah</b> (memantulkan bola), <b>mengubah kecepatan</b> (mendorong gerobak).",
      "<b>Gaya gesek</b> = gaya yang muncul saat dua permukaan saling bersentuhan, arah berlawanan dengan gerak.",
      "Gaya gesek <b>menghambat</b> gerak benda: sepeda melambat lalu berhenti saat tidak dikayuh.",
      "Gaya gesek <b>menguntungkan</b>: memungkinkan kita berjalan tanpa tergelincir, rem berfungsi.",
      "Gaya gesek <b>merugikan</b>: mengauskan sol sepatu, membuat mesin panas.",
    ],
    "contoh":"Mendorong meja = gaya. Menggosok tangan = gesek → panas. Rem sepeda = gesek → berhenti.",
  },
  {
    "judul":"Magnet",
    "emoji":"🧲",
    "defn":"Magnet adalah benda yang dapat menarik benda dari bahan tertentu seperti besi dan baja.",
    "poin":[
      "Magnet memiliki <b>dua kutub</b>: kutub utara (U) dan kutub selatan (S).",
      "<b>Kutub senama</b> saling menolak (U-U atau S-S). <b>Kutub tak senama</b> saling tarik (U-S).",
      "Magnet menarik <b>benda logam tertentu</b>: besi, baja, kobalt, nikel. Tidak menarik aluminium, tembaga, plastik, kayu.",
      "Magnet terbuat dari: <b>besi, baja, atau campuran</b> logam.",
      "Medan magnet = daerah di sekitar magnet yang masih dipengaruhi gaya magnet.",
    ],
    "contoh":"Pintu kulkas menempel = magnet. Kompas = jarum magnet. Maglev = kereta melayang pakai magnet.",
  },
  {
    "judul":"Fotosintesis pada Tumbuhan",
    "emoji":"🌿",
    "defn":"Fotosintesis adalah proses pembuatan makanan oleh tumbuhan hijau menggunakan cahaya matahari.",
    "poin":[
      "Fotosintesis terjadi di <b>daun</b> (khususnya zat hijau daun / klorofil).",
      "Bahan: <b>air</b> (dari akar) + <b>karbon dioksida</b> (dari udara) + <b>cahaya matahari</b>.",
      "Hasil: <b>glukosa</b> (makanan tumbuhan) + <b>oksigen</b> (dilepas ke udara).",
      "Tumbuhan disebut <b>autotrof</b> karena dapat membuat makanan sendiri.",
      "Fotosintesis penting: menghasilkan oksigen yang kita hirup & makanan untuk makhluk hidup.",
    ],
    "contoh":"Rumput, pohon mangga, padi → fotosintesis. Tumbuhan karnivora (kantong semar) tetap fotosintesis.",
  },
  {
    "judul":"Peta, Skala & Ketampakan",
    "emoji":"🗺️",
    "defn":"Peta adalah gambaran permukaan bumi pada bidang datar dengan skala tertentu. Ketampakan alam adalah bentang alam yang ada di permukaan bumi.",
    "poin":[
      "<b>Ketampakan alam</b>: dataran rendah, dataran tinggi, gunung, bukit, sungai, danau, laut.",
      "<b>Ketampakan buatan</b>: jalan, jembatan, rel kereta, bandara, pemukiman, sawah.",
      "<b>Skala</b> menunjukkan perbandingan jarak pada peta dengan jarak sebenarnya.",
      "Contoh skala 1:100.000 → 1 cm di peta = 100.000 cm (1 km) di lapangan.",
      "<b>Legenda</b> = keterangan simbol pada peta. <b>Arah mata angin</b> menunjukkan arah.",
    ],
    "contoh":"Dataran rendah = tanah datar dekat laut. Dataran tinggi = tanah tinggi 200-1000 m. Gunung = >1000 m.",
  },
  {
    "judul":"Organ Tubuh Manusia: Sistem Pencernaan",
    "emoji":"🫃",
    "defn":"Sistem pencernaan adalah kumpulan organ yang bekerja mengolah makanan menjadi sari makanan yang diserap tubuh.",
    "poin":[
      "<b>Mulut</b> — tempat makanan dikunyah & dicampur air liur (enzim).",
      "<b>Kerongkongan</b> — saluran makanan menuju lambung.",
      "<b>Lambung</b> — makanan dicampur asam lambung & enzim.",
      "<b>Usus halus</b> — sari makanan diserap ke darah, proses pencernaan selesai.",
      "<b>Usus besar</b> — menyerap air dari sisa makanan.",
      "<b>Rektum & anus</b> — tempat pembuangan sisa makanan (feses).",
    ],
    "contoh":"Urutan: mulut → kerongkongan → lambung → usus halus → usus besar → rektum → anus.",
  },
  {
    "judul":"Organ pada Tumbuhan",
    "emoji":"🌱",
    "defn":"Tumbuhan memiliki organ penting: akar, batang, daun, bunga, dan buah — masing-masing punya fungsi tertentu.",
    "poin":[
      "<b>Akar</b> — menyerap air & mineral dari tanah, menegakkan tumbuhan.",
      "<b>Batang</b> — tempat menempel daun, bunga, buah; jalur pengangkutan air & nutrisi.",
      "<b>Daun</b> — tempat fotosintesis (membuat makanan), penguapan air.",
      "<b>Bunga</b> — organ reproduksi yang menghasilkan biji (calon tumbuhan baru).",
      "<b>Buah</b> — melindungi biji, calon tumbuhan baru.",
    ],
    "contoh":"Wortel = akar yang dimakan. Tebu = batang. Bayam = daun. Mangga = buah.",
  },
],

# ============================================================
# BAHASA INDONESIA
# ============================================================
"b_indonesia": [
  {
    "judul":"Teks Cerita & Tokoh",
    "emoji":"📖",
    "defn":"Teks cerita (narasi) adalah karangan yang menceritakan peristiwa/kejadian secara berurutan. Tokoh adalah pelaku dalam cerita.",
    "poin":[
      "<b>Tokoh utama</b> — pelaku yang paling banyak diceritakan.",
      "<b>Tokoh antagonis</b> — pelaku jahat/pemberontak dalam cerita.",
      "<b>Tokoh protagonis</b> — pelaku baik yang disukai pembaca.",
      "<b>Watak tokoh</b>: baik, jahat, pemalas, rajin, sombong, dermawan, dll.",
      "<b>Setting (latar)</b> = tempat & waktu kejadian: rumah, sekolah, hutan, pagi, siang, malam.",
    ],
    "contoh":"'Hari ini, Rani pergi ke sekolah pagi-pagi' → setting: sekolah, waktu pagi. Tokoh: Rani.",
  },
  {
    "judul":"Kalimat Transitif & Intransitif",
    "emoji":"📝",
    "defn":"Kalimat transitif butuh objek (dilampiri), kalimat intransitif tidak butuh objek.",
    "poin":[
      "<b>Kalimat transitif</b> = S + P + O. Predikat transitif butuh objek untuk lengkap.",
      "Contoh: 'Ibu memasak nasi.' (S=Ibu, P=memasak, O=nasi).",
      "<b>Kalimat intransitif</b> = S + P (tanpa objek). Predikat intransitif sudah lengkap.",
      "Contoh: 'Adik tertawa.' (S=Adik, P=tertawa, tanpa objek).",
      "Predikat transitif biasanya kata kerja: memasak, membaca, menulis. Intransitif: tidur, duduk, pergi.",
    ],
    "contoh":"Transitif: 'Budi memukul bola.' Intransitif: 'Budi tidur nyenyak.'",
  },
  {
    "judul":"Ide Pokok Paragraf",
    "emoji":"💡",
    "defn":"Ide pokok adalah inti pikiran/ gagasan utama dalam sebuah paragraf. Letaknya bisa di awal, akhir, atau tengah paragraf.",
    "poin":[
      "Paragraf = kumpulan kalimat yang membicarakan <b>satu ide pokok</b>.",
      "Paragraf <b>deduktif</b> — ide pokok di awal (kalimat utama = kalimat pertama).",
      "Paragraf <b>induktif</b> — ide pokok di akhir (kalimat utama = kalimat terakhir).",
      "Paragraf <b>campuran</b> — ide pokok di awal & ditegaskan lagi di akhir.",
      "<b>Kalimat penjelas</b> = kalimat yang menjelaskan ide pokok.",
    ],
    "contoh":"'Bunga melati harum sekali. Aromanya menenangkan. Bunga ini sering dipakai.' Ide pokok: keharuman melati (deduktif).",
  },
  {
    "judul":"Imbuhan me- & ber-",
    "emoji":"🔤",
    "defn":"Imbuhan me- dan ber- adalah awalan yang ditempel pada kata dasar untuk membentuk kata baru.",
    "poin":[
      "<b>me-</b> membentuk kata kerja: makan → memakan, tulis → menulis, baca → membaca.",
      "Bentuk <b>me-</b>: me-, mem-, men-, meny-, meng-, menge-, mel- (sesuai huruf awal kata dasar).",
      "<b>ber-</b> artinya mempunyai / menggunakan: sepatu → bersepatu, tangan → bertangan.",
      "Bentuk <b>ber-</b>: ber-, bel-, be- (sesuai huruf awal kata dasar).",
      "me- menunjukkan <b>aksi</b>, ber- menunjukkan <b>keadaan/memiliki</b>.",
    ],
    "contoh":"me-: menyapu, mengambil, mengecat. ber-: bersepeda, belajar, beternak.",
  },
  {
    "judul":"Pendapat, Sanggahan & Wawancara",
    "emoji":"💬",
    "defn":"Pendapat adalah perkataan/pikiran seseorang. Sanggahan adalah bantahan terhadap pendapat orang lain. Wawancara adalah tanya-jawab untuk memperoleh informasi.",
    "poin":[
      "<b>Pendapat</b> diawali: 'Menurut saya...', 'Saya kira...', 'Pendapat saya...'.",
      "<b>Sanggahan</b> diawali: 'Saya kurang setuju...', 'Maaf, saya berbeda pendapat...', 'Tetapi menurut saya...'.",
      "Sanggahan harus <b>sopan</b> & disertai alasan.",
      "<b>Wawancara</b>: ada pewawancara (penanya) & narasumber (yang diwawancarai).",
      "Daftar pertanyaan wawancara harus jelas, singkat, dan sopan.",
    ],
    "contoh":"Pewawancara: 'Apa hobi Anda?' Narasumber: 'Hobi saya membaca buku.'",
  },
],

# ============================================================
# PENDIDIKAN PANCASILA
# ============================================================
"pancasila": [
  {
    "judul":"Keberagaman Bangsa",
    "emoji":"🇮🇩",
    "defn":"Keberagaman bangsa Indonesia meliputi suku, agama, ras, budaya, dan bahasa daerah. Hal ini menjadi kekayaan bangsa.",
    "poin":[
      "<b>Bhinneka Tunggal Ika</b> = berbeda-beda tetapi tetap satu jua (semboyan Pancasila).",
      "Suku di Indonesia: Jawa, Sunda, Batak, Dayak, Toraja, Papua, dll.",
      "Agama yang diakui: Islam, Kristen, Katolik, Hindu, Buddha, Konghucu.",
      "<b>Keberagaman</b> membuat Indonesia kaya budaya & warisan.",
      "Sikap terhadap keberagaman: <b>toleransi, saling menghargai, hormat</b>.",
    ],
    "contoh":"Toleransi: tidak mengganggu teman yang beribadah, menghargai tradisi teman beda suku.",
  },
  {
    "judul":"Pemerintahan Desa",
    "emoji":"🏛️",
    "defn":"Pemerintahan desa adalah struktur pengurus desa yang mengatur kehidupan masyarakat di tingkat desa.",
    "poin":[
      "<b>Kepala desa</b> — pemimpin desa, dipilih warga, masa jabatan 6 tahun.",
      "<b>Sekretaris desa</b> — membantu kepala desa urusan administrasi.",
      "<b>Kepala dusun (kadus)</b> — pemimpin tingkat dusun/RT.",
      "<b>BPD</b> (Badan Permusyawaratan Desa) — pengawas jalannya pemerintahan desa.",
      "Tugas pemerintah desa: mengurus pelayanan warga, pembangunan, keamanan, & kesejahteraan.",
    ],
    "contoh":"Urutan jabatan di desa: kepala desa → sekretaris → kepala dusun → ketua RT.",
  },
  {
    "judul":"Ketampakan Alam & Buatan",
    "emoji":"🏔️",
    "defn":"Ketampakan alam adalah bentang alam (gunung, sungai, laut). Ketampakan buatan adalah bangunan/sarana buatan manusia.",
    "poin":[
      "<b>Ketampakan alam</b>: gunung, bukit, dataran rendah/tinggi, sungai, danau, laut, teluk.",
      "<b>Ketampakan buatan</b>: jalan, jembatan, rel kereta, bandara, bendungan, kanal.",
      "Ketampakan alam <b>diciptakan Tuhan</b>, ketampakan buatan <b>dibuat manusia</b>.",
      "Manfaat ketampakan: sumber daya, transportasi, pertanian, tempat tinggal.",
      "Kita wajib <b>menjaga & melestarikan</b> ketampakan alam agar tidak rusak.",
    ],
    "contoh":"Gunung Slamet (alam), Jembatan Suramadu (buatan), Waduk Sempor (buatan).",
  },
  {
    "judul":"Aturan di Keluarga & Sekolah",
    "emoji":"📋",
    "defn":"Aturan adalah ketentuan yang harus dipatuhi untuk menciptakan ketertiban & keselarasan hidup bersama.",
    "poin":[
      "<b>Aturan di keluarga</b>: makan bersama, salam orang tua, berbagi tugas, tidur tepat waktu.",
      "<b>Aturan di sekolah</b>: datang tepat waktu, pakai seragam, hormat guru, jaga kebersihan.",
      "Aturan dibuat untuk: ketertiban, keamanan, kenyamanan bersama.",
      "Pelanggaran aturan ada <b>konsekuensi</b>: teguran, hukuman, peringatan.",
      "Patuh aturan = bentuk <b>kepedulian</b> terhadap sesama.",
    ],
    "contoh":"Aturan kelas: angkat tangan sebelum bertanya, jangan ribut saat guru menjelaskan.",
  },
  {
    "judul":"Hak & Kewajiban Anak",
    "emoji":"🧒",
    "defn":"Hak adalah sesuatu yang harus diterima anak. Kewajiban adalah sesuatu yang harus dilakukan anak.",
    "poin":[
      "<b>Hak anak</b>: mendapat pendidikan, kasih sayang, bermain, perlindungan, kesehatan.",
      "<b>Kewajiban anak</b>: belajar, hormat orang tua, beribadah, membantu orang tua, patuh aturan.",
      "Hak & kewajiban saling berhubungan: setelah dapat hak, harus jalankan kewajiban.",
      "Di sekolah: hak belajar nyaman, kewajiban rajin & sopan.",
      "Di rumah: hak dikasihi, kewajiban membantu pekerjaan rumah.",
    ],
    "contoh":"Hak: diantar sekolah. Kewajiban: belajar tekun & mengerjakan PR.",
  },
  {
    "judul":"Lambang Pancasila",
    "emoji":"🦅",
    "defn":"Pancasila adalah dasar negara Indonesia, terdiri dari 5 sila dengan lambang masing-masing.",
    "poin":[
      "<b>Sila 1</b> — Bintang (Ketuhanan Yang Maha Esa).",
      "<b>Sila 2</b> — Rantai (Kemanusiaan yang adil & beradab).",
      "<b>Sila 3</b> — Pohon beringin (Persatuan Indonesia).",
      "<b>Sila 4</b> — Kepala banteng (Kerakyatan/Permusyawaratan/Perwakilan).",
      "<b>Sila 5</b> — Padi & kapas (Keadilan Sosial bagi Seluruh Rakyat Indonesia).",
      "<b>Lambang utama</b>: Garuda Pancasila (burung garuda dengan 17 bulu sayap, 8 bulu ekor, 45 bulu leher = 17-8-1945).",
    ],
    "contoh":"Saat upacara, kita menyanyikan lagu Garuda Pancasila & menghormat bendera.",
  },
],

# ============================================================
# BAHASA INGGRIS
# ============================================================
"b_inggris": [
  {
    "judul":"Telling Time (Jam)",
    "emoji":"🕐",
    "defn":"Telling time adalah cara menyebutkan waktu dalam bahasa Inggris menggunakan jam & menit.",
    "poin":[
      "Pertanyaan waktu: <b>'What time is it?'</b>",
      "Jam tepat: <b>'It's seven o'clock'</b> (jam 7 tepat).",
      "Lewat: <b>'It's seven fifteen'</b> (jam 7 lewat 15) atau 'quarter past seven'.",
      "Kurang: <b>'It's seven forty-five'</b> atau 'quarter to eight' (jam 8 kurang 15).",
      "<b>a.m.</b> = pagi/siang (00:00-11:59). <b>p.m.</b> = sore/malam (12:00-23:59).",
    ],
    "contoh":"07:30 = It's seven thirty. 14:00 = It's two p.m. 06:15 = It's quarter past six.",
  },
  {
    "judul":"Daily Activities",
    "emoji":"📅",
    "defn":"Daily activities adalah kegiatan sehari-hari yang dilakukan secara rutin.",
    "poin":[
      "<b>Morning</b> (pagi): wake up (bangun), take a bath (mandi), have breakfast (sarapan), go to school (pergi sekolah).",
      "<b>Afternoon</b> (sore): go home (pulang), do homework (PR), play (bermain).",
      "<b>Evening</b> (malam): have dinner (makan malam), study (belajar), sleep (tidur).",
      "Kalimat rutin pakai <b>s</b> untuk subjek he/she/it: He wakes up at five.",
      "Untuk I/you/we/they tanpa s: I wake up at five.",
    ],
    "contoh":"I take a bath at 5 a.m. She goes to school at 6 a.m. They play football in the afternoon.",
  },
  {
    "judul":"Taste (Rasa)",
    "emoji":"👅",
    "defn":"Taste adalah kata sifat untuk rasa makanan & minuman.",
    "poin":[
      "<b>Sweet</b> = manis (gula, madu).",
      "<b>Sour</b> = asam (jeruk, lemon).",
      "<b>Salty</b> = asin (garam).",
      "<b>Bitter</b> = pahit (kopi).",
      "<b>Spicy</b> = pedas (cabe).",
      "Kalimat: 'The mango is sweet.' / 'Is the soup salty?'",
    ],
    "contoh":"This candy is sweet. The lemon is sour. The coffee is bitter.",
  },
  {
    "judul":"Size & Shape",
    "emoji":"📐",
    "defn":"Size adalah ukuran benda, shape adalah bentuk benda.",
    "poin":[
      "<b>Size</b>: big (besar), small (kecil), long (panjang), short (pendek), tall (tinggi).",
      "<b>Shape</b>: circle (lingkaran), square (persegi), triangle (segitiga), rectangle (persegi panjang).",
      "Kalimat: 'The table is big.' / 'It is a circle.'",
      "Tanya ukuran: 'How big is it?' Tanya bentuk: 'What shape is it?'",
      "Kombinasi: 'It is a small square box.'",
    ],
    "contoh":"Ball = small circle. Door = tall rectangle. Book = rectangular.",
  },
  {
    "judul":"Toys (Mainan)",
    "emoji":"🧸",
    "defn":"Toys adalah benda untuk bermain, sering digunakan anak-anak.",
    "poin":[
      "Contoh toys: <b>ball, doll, car, robot, kite, teddy bear, puzzle, blocks</b>.",
      "Kalimat: 'I have a doll.' / 'She has a robot.'",
      "Tanya: 'Do you have a kite?' / 'What toys do you like?'",
      "Jawab: 'Yes, I do.' / 'No, I don't.' / 'I like cars.'",
      "Hobi bermain: 'My hobby is playing puzzles.'",
    ],
    "contoh":"I have a teddy bear. He has a toy car. We play with kites.",
  },
],

# ============================================================
# BAHASA JAWA
# ============================================================
"b_jawa": [
  {
    "judul":"Geguritan",
    "emoji":"📝",
    "defn":"Geguritan adalah puisi/guritan dalam bahasa Jawa yang mengungkapkan perasaan dengan bahasa indah.",
    "poin":[
      "Geguritan = <b>guritan</b>, karya sastra Jawa berbentuk puisi.",
      "Isi geguritan: <b>rasa, alam, kahanan, piwulang (ajaran)</b>.",
      "Basa sing digunakake: <b>basa rinengga</b> (basan endah, ora mentah).",
      "Wujud geguritan: <b>bebas (ora kaiket guru gatra)</b> utawa kaiket (guru gatra, guru wilangan, guru lagu).",
      "Geguritan disampikake kanggo <b>ngèxpresekake rasa</b> lan <b>ndongkrak ajining rasa</b>.",
    ],
    "contoh":"'Bunga-bunga ing taman, mekar saestu ambuné arum' → geguritan ngenani keindahan alam.",
  },
  {
    "judul":"Tokoh Yudhistira",
    "emoji":"👑",
    "defn":"Yudhistiraiku siji saka lima Pandhawa, dikenal minangka tokoh sing tansah jujur lan andhap asor.",
    "poin":[
      "Yudhistira = <b>satriya Pinandhita</b> (satriya sing tansah ngandika bener).",
      "Watak: <b>jujur, andhap asor, setya, tur taat kahanan</b>.",
      "Jeneng liyané: <b>Darmawangsa, Ajuna, Bharata</b>.",
      "Satriya sing tansah <b>ngagem bener</b>, ora kepéngin ngrugekake wong liya.",
      "Pepindhane: Yudhistira dijupuk dadi <b>conta kesabaran lan kejujuran</b>.",
    ],
    "contoh":"Yoga Putra Pandhawa sing paling sepuh. Asma tuwin watek sing tansah dituladha.",
  },
  {
    "judul":"Tradhisi Begalan",
    "emoji":"🎭",
    "defn":"Begalaniku seni tradhisional Banyumasan sing ditemokake ana ing upacara perkawinan.",
    "poin":[
      "Begalan = seni sing digambaraken <b>pethilan saka Bharatayuda</b>.",
      "Sajrone begalan: ana <b>panjak</b> (satriya) lan <b>glamet/dalang</b>.",
      "Ana 6 piranti sing digunakake: <b>ilir, tampah, iwen, kukusan, tatak, lanayu</b>.",
      "Tegesing 6 piranti: <b>ketenangan, kasabaran, kekuwatan, kesabaran, pangayoman, kacokroan</b>.",
      "Begalan ngandharaken <b>tata krama & piwulang</b> marang pengantén anyar.",
    ],
    "contoh":"Panganten kakung lan panganten putri di-arak, panjak nabuh piranti ing Begalan.",
  },
  {
    "judul":"Sandhangan Swara",
    "emoji":"🪯",
    "defn":"Sandhangan swara iki tandha sing ditambahake ing aksara Jawa kanggo ngowahi Swara.",
    "poin":[
      "<b>Tarung (ᦂ)</b> = swara a sing dawa, contoh: na + tarung = no.",
      "<b>Suku (ᦴ)</b> = swara u, contoh: na + suku = nu.",
      "<b>Peting (ᦵ)</b> = swara i, contoh: na + peting = ni.",
      "<b>Tarung & pepet</b> = swara é/è, contoh: na + pepet = né.",
      "Aksara swara iki <b>diwajibnaake</b> supaya aksara Jawa bisa diwaca kanthi bener.",
    ],
    "contoh":"ꦤ (na) + suku ꦸ = ꦤꦸ (nu). ꦤ + tarung ꦺ = ꦤꦺ (no).",
  },
],

# ============================================================
# SENI RUPA
# ============================================================
"seni_rupa": [
  {
    "judul":"Sketsa & Unsur Sketsa",
    "emoji":"✏️",
    "defn":"Sketsa adalah gambar cepat yang menangkap inti objek. Unsur sketsa adalah komponen yang membentuk sketsa.",
    "poin":[
      "<b>Garis</b> — unsur dasar sketsa, bisa lurus, lengkung, patah-patah.",
      "<b>Raut</b> — permukaan benda (halus, kasar, berkerut).",
      "<b>Bentuk</b> — wujud benda (bulat, kotak, lonjong).",
      "<b>Tekstur</b> — kesan permukaan benda (lembut, kasar).",
      "<b>Nada</b> — gelap-terang (tinggi-rendah) warna/tinta.",
      "Sketsa biasanya dibuat dengan <b>pensil</b> atau <b>arang</b>, cepat & spontan.",
    ],
    "contoh":"Sketsa wajah: garis untuk kontur, raut untuk kerutan, nada untuk bayangan.",
  },
  {
    "judul":"Pakaian & Sketsa Kostum",
    "emoji":"👔",
    "defn":"Sketsa kostum adalah gambar rancangan pakaian untuk pertunjukan, tari, atau acara tertentu.",
    "poin":[
      "Kostum dirancang <b>sesuai tema & karakter</b> tokoh.",
      "<b>Pakaian tradisional</b>: kebaya, batik, baju adat Nusantara.",
      "<b>Pakaian modern</b>: kemeja, rok, jas, gaun.",
      "Sketsa kostum mencantumkan: <b>warna, motif, aksesori</b>.",
      "Sketsa membantu perancang memvisualkan pakaian sebelum dibuat.",
    ],
    "contoh":"Kostum penari: kain batik + selendang + aksesori kepala.",
  },
  {
    "judul":"Bahan Keras (Tanah Liat, Gips)",
    "emoji":"🏺",
    "defn":"Bahan keras adalah benda padat yang dapat dibentuk menjadi karya seni 3D. Contoh: tanah liat, gips, kayu, batu.",
    "poin":[
      "<b>Tanah liat</b> — bahan gerabah, lembut saat basah, mengeras saat kering/dibakar.",
      "Teknik membentuk tanah liat: <b>coiling (pilin), pinching (cubitan), slab (lempengan)</b>.",
      "<b>Gips</b> — bahan putih dari mineral kalsium, dipakai untuk cetakan & patung.",
      "Teknik gips: <b>cetak, ukir, tempel</b>.",
      "Setelah kering, bahan keras dapat <b>dicat</b> atau <b>dipernis</b>.",
    ],
    "contoh":"Vas bunga = tanah liat (coiling). Patung = gips (cetak).",
  },
  {
    "judul":"Seni 2 & 3 Dimensi",
    "emoji":"🎭",
    "defn":"Seni 2D = karya rupa datar (panjang & lebar). Seni 3D = karya rupa ber volume (panjang, lebar, & tinggi).",
    "poin":[
      "<b>Seni 2 dimensi</b>: lukisan, gambar, poster, foto, batik.",
      "<b>Seni 3 dimensi</b>: patung, gerabah, diorama, topeng, miniatur.",
      "Karya 2D dinikmati dari <b>satu sisi</b> (depan).",
      "Karya 3D dinikmati dari <b>berbagai sisi</b> (360°).",
      "Seni 3D memiliki <b>volume & bentuk nyata</b>.",
    ],
    "contoh":"Lukisan pemandangan (2D) vs patung manusia (3D). Poster (2D) vs diorama (3D).",
  },
  {
    "judul":"Diorama & Seni Lingkungan",
    "emoji":"🏞️",
    "defn":"Diorama adalah miniatur pemandangan 3D yang menggambarkan keadaan tempat. Seni lingkungan adalah karya seni yang memanfaatkan/berinteraksi dengan lingkungan.",
    "poin":[
      "Diorama menggambarkan: <b>pemandangan alam, kejadian, atau budaya</b>.",
      "Bahan diorama: <b>kardus, kertas, tanah liat, kertas koran, cat</b>.",
      "Diorama memuat elemen: <b>figur, latar, properti</b>.",
      "<b>Seni lingkungan</b> memanfaatkan alam: seni taman, instalasi, land art.",
      "Tujuan seni lingkungan: <b>memperindah, menyampaikan pesan pelestarian alam</b>.",
    ],
    "contoh":"Diorama rumah adat: kardus + tanah liat. Seni lingkungan: taman sekolah.",
  },
],

# ============================================================
# BUDAYA BANYUMASAN
# ============================================================
"b_banyumas": [
  {
    "judul":"Tata Krama di Sekolah",
    "emoji":"🙏",
    "defn":"Tata krama di sekolah adalah aturan sopan santun yang harus dijaga siswa saat berinteraksi di sekolah.",
    "poin":[
      "<b>Salam</b> guru: ngendika 'Sugeng enjing, Pak/Bu' nalika ketemu guru.",
      "<b>Sungkem</b> marang guru nalika arep mulih utawa wiwitane pasinaon.",
      "<b>Tata krama ngomong</b>: ora ngomong keras, ora nyolong, ora ngusik kanca.",
      "<b>Pakaiyan</b> resik lan rapi, nerangake seragam sekolah.",
      "Aturan ing kelas: <b>angkat tangan</b> yen arep pitakon, <b>ngrungokake</b> guru nerangake.",
    ],
    "contoh":"Ketemu guru: 'Sugeng enjing, Bu'. Mlebu kelas: nunjuk & ngucap 'nuwun sewu, ngidzinken mlebu'.",
  },
  {
    "judul":"Makanan Khas Banyumas",
    "emoji":"🍛",
    "defn":"Makanan khas Banyumas adalah makanan tradisional yang berasal dari daerah Banyumas, biasanya dari bahan singkong & oncom.",
    "poin":[
      "<b>Combro</b> — singkong parut diisi oncom, digoreng. Asalé saka 'oncom di jero'.",
      "<b>Mendoan</b> — tempe dibalut tepung digoreng setengah matang, lembek.",
      "<b>Sroto</b> — sup ayam/sapi dengan kuah santan & taburan tumis bawang.",
      "<b>Gorengan Banyumas</b>: timus, getuk, fried banana & jenenge.",
      "Makanan khas Banyumas: <b>gurih, pedes, murah</b>, dari bahan lokal singkong.",
    ],
    "contoh":"Combro = singkong + oncom. Mendoan = tempe + tepung. Sroto = sup + sambal.",
  },
  {
    "judul":"Permainan Bentengan",
    "emoji":"🏯",
    "defn":"Bentengan adalah permainan tradisional yang dimainkan 2 regu, tiap regu punya benteng (markas) & berusaha rebut benteng lawan.",
    "poin":[
      "Pemain <b>dibagi 2 regu</b>, tiap regu 4-6 anak.",
      "Tiap regu njaga <b>benteng</b> (pohon/tiang), kanggo pangmarkasan.",
      "Aturan: <b>cegah</b> regu musuh ngrebut benteng, & njebol benteng lawan.",
      "Pemain sing 'kacabut' (katahan musuh) kudu metu saka permainan.",
      "Regu menang yen <b>ngrebut benteng lawan</b> utawa kabeh anggota lolos.",
    ],
    "contoh":"Regu A jaga pohon jambu. Regu B nyerang & ngrerebut benteng. Regu B menang.",
  },
  {
    "judul":"Kesenian Begalan",
    "emoji":"🎭",
    "defn":"Begalan adalah kesenian khas Banyumas yang dipentaskan saat upacara perkawinan, berisi dialog sindir-sindir lucu.",
    "poin":[
      "Begalan digambarake <b>pethilan saka Bharatayuda</b>.",
      "Penokohan: <b>Pak Glamet</b> (panjak lucu) & <b>Pak Bangsok</b> (glamet tembung).",
      "Piranti digawa: <b>ilir, tampah, iwen, kukusan, tatak, lanayu</b> (6 jinis).",
      "Pesen moral: <b>ketenangan, kasabaran, kekuwatan, pangayoman, kacokroan</b>.",
      "Piranti kasebut <b>kanggo pasrenaning penganten</b> supaya rumah tangga sakinah.",
    ],
    "contoh":"Nalika penganten teka, panjak begalan nari lan nggendham piranti kasebut.",
  },
  {
    "judul":"Alat Pertanian Tradisional",
    "emoji":"🌾",
    "defn":"Alat pertanian tradisional Banyumas adalah peralatan tradisional yang dipakai petani untuk mengolah lahan & panen.",
    "poin":[
      "<b>Luku</b> — alat bajak sawah ditarik kerbau, kanggo ngembikake tanah.",
      "<b>Garu</b> — alat ngarit & ngalusake tanah sawah.",
      "<b>Ani-ani</b> — alat motong padi, ukuran cilik dipakai tangan.",
      "<b>Arit</b> — sabit kanggo motong padi/rumput.",
      "<b>Cangkul</b> — alat gali tanah, kanggo ngerumpuk & nggarap sawah.",
      "<b>Angkong</b> — wadah/karung kanggo njupuk & mindahake pari.",
    ],
    "contoh":"Urutan nggarap sawah: luku (bajak) → garu (ngaluske) → tandur → ani-ani (panen).",
  },
],
}
