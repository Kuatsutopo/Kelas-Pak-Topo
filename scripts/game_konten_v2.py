"""Konten 4 mini-game BARU per mapel (32 game baru) untuk variasi.
Mekanik:
  - tambang: tarik tambang vs robot, 3 level (data: list level[{nama, soal[{q,opts,jawab}]}])
  - racing: balapan cepat jawab, lawan AI (data: list soal[{q,opts,jawab}])
  - memory: kartu pasangan, cari match (data: list pasangan{kiri,kanan})
  - ranking: urutkan item peringkat (data: list soal{q, item[benar-urutan]})
Semua bahasa Indonesia, sesuai materi kelas 4 SD.
"""

GAME_V2 = {
# ============================================================
# MATEMATIKA
# ============================================================
"matematika": {
  "games":[
    {"nama":"Tarik Tambang vs Robot","mek":"tambang","desc":"Lawan robot di tarik tambang, 3 level!","levels":[
      {"nama":"Level 1 — Mudah","soal":[
        {"q":"25 + 17 = ?","opts":["42","43","41","44"],"jawab":0},
        {"q":"8 × 9 = ?","opts":["71","73","72","74"],"jawab":2},
        {"q":"100 - 38 = ?","opts":["62","63","61","64"],"jawab":0},
        {"q":"9 × 6 = ?","opts":["54","53","55","56"],"jawab":0},
        {"q":"48 ÷ 6 = ?","opts":["7","8","6","9"],"jawab":1},
      ]},
      {"nama":"Level 2 — Sedang","soal":[
        {"q":"234 × 3 = ?","opts":["702","712","692","722"],"jawab":0},
        {"q":"567 + 234 = ?","opts":["801","811","791","821"],"jawab":0},
        {"q":"1/2 + 1/4 = ?","opts":["3/4","2/4","1/4","1/2"],"jawab":0},
        {"q":"15% dari 200 = ?","opts":["30","25","35","20"],"jawab":0},
        {"q":"FPB 24 dan 36 = ?","opts":["12","6","8","4"],"jawab":0},
      ]},
      {"nama":"Level 3 — Sulit","soal":[
        {"q":"3/4 × 8 = ?","opts":["6","7","8","5"],"jawab":0},
        {"q":"KPK 8 dan 12 = ?","opts":["24","48","16","36"],"jawab":0},
        {"q":"2,5 + 0,75 = ?","opts":["3,25","3,5","3,0","3,75"],"jawab":0},
        {"q":"Pola: 2, 6, 18, 54, ?","opts":["162","160","150","172"],"jawab":0},
        {"q":"0,4 × 0,5 = ?","opts":["0,20","0,25","0,45","0,15"],"jawab":0},
      ]},
    ]},
    {"nama":"Balapan Bilangan","mek":"racing","desc":"Balapan cepat lawan AI, jawab benar supaya ngebut!","soal":[
      {"q":"7 × 8 = ?","opts":["54","56","58","52"],"jawab":1},
      {"q":"9 × 9 = ?","opts":["80","82","81","83"],"jawab":2},
      {"q":"12 × 5 = ?","opts":["60","65","55","70"],"jawab":0},
      {"q":"144 ÷ 12 = ?","opts":["11","12","13","10"],"jawab":1},
      {"q":"6 × 7 = ?","opts":["42","44","46","48"],"jawab":0},
      {"q":"15 × 4 = ?","opts":["60","65","55","70"],"jawab":0},
    ]},
    {"nama":"Memory Pecahan","mek":"memory","desc":"Cari pasangan pecahan senilai","pasangan":[
      {"kiri":"1/2","kanan":"2/4"},
      {"kiri":"1/4","kanan":"2/8"},
      {"kiri":"3/4","kanan":"6/8"},
      {"kiri":"2/3","kanan":"4/6"},
      {"kiri":"1/3","kanan":"2/6"},
      {"kiri":"3/5","kanan":"6/10"},
    ]},
    {"nama":"Ranking Bilangan","mek":"ranking","desc":"Urutkan bilangan dari terbesar ke terkecil","soal":[
      {"q":"Urutkan dari terbesar:","item":["9.876","8.765","7.654","6.543"]},
      {"q":"Urutkan dari terbesar:","item":["5.420","4.250","3.520","2.150"]},
    ]},
  ],
},

# ============================================================
# IPAS
# ============================================================
"ipas": {
  "games":[
    {"nama":"Tarik Tambang Energi vs Robot","mek":"tambang","desc":"Lawan robot soal energi, 3 level!","levels":[
      {"nama":"Level 1 — Energi Dasar","soal":[
        {"q":"Kompor menghasilkan energi?","opts":["Panas","Cahaya","Gerak","Bunyi"],"jawab":0},
        {"q":"Matahari sumber energi?","opts":["Panas & Cahaya","Listrik","Bunyi","Gerak"],"jawab":0},
        {"q":"Drum menghasilkan energi?","opts":["Bunyi","Cahaya","Listrik","Panas"],"jawab":0},
        {"q":"Kincir angin energi?","opts":["Gerak","Panas","Bunyi","Kimia"],"jawab":0},
        {"q":"Makanan mengandung energi?","opts":["Kimia","Listrik","Cahaya","Bunyi"],"jawab":0},
      ]},
      {"nama":"Level 2 — Perubahan","soal":[
        {"q":"Lampu = listrik → ?","opts":["Cahaya","Gerak","Bunyi","Kimia"],"jawab":0},
        {"q":"Kipas = listrik → ?","opts":["Gerak","Cahaya","Panas","Bunyi"],"jawab":0},
        {"q":"Kompor gas = kimia → ?","opts":["Panas","Cahaya","Listrik","Gerak"],"jawab":0},
        {"q":"Panel surya = cahaya → ?","opts":["Listrik","Panas","Gerak","Bunyi"],"jawab":0},
        {"q":"Speaker = listrik → ?","opts":["Bunyi","Cahaya","Panas","Kimia"],"jawab":0},
      ]},
      {"nama":"Level 3 — Konsep","soal":[
        {"q":"Energi tidak dapat diciptakan atau?","opts":["Dimusnahkan","Dilihat","Disimpan","Diukur"],"jawab":0},
        {"q":"Fotosintesis menghasilkan?","opts":["Glukosa & O₂","Air & CO₂","Cahaya & Panas","Gula & CO₂"],"jawab":0},
        {"q":"Klorofil terdapat di?","opts":["Daun","Akar","Batang","Bunga"],"jawab":0},
        {"q":"Gaya gesek menghasilkan?","opts":["Panas","Cahaya","Listrik","Bunyi"],"jawab":0},
        {"q":"Kutub senama magnet saling?","opts":["Menolak","Menarik","Diam","Putar"],"jawab":0},
      ]},
    ]},
    {"nama":"Balapan Sains","mek":"racing","desc":"Balapan cepat lawan AI soal sains","soal":[
      {"q":"Alat pencernaan pertama?","opts":["Mulut","Lambung","Usus","Kerongkongan"],"jawab":0},
      {"q":"Daun membuat makanan via?","opts":["Fotosintesis","Respirasi","Transpirasi","Pencernaan"],"jawab":0},
      {"q":"Akar menyerap?","opts":["Air & mineral","Cahaya","Udara","Gula"],"jawab":0},
      {"q":"Magnet punya kutub?","opts":["2","3","4","1"],"jawab":0},
      {"q":"Bumi berputar pada?","opts":["Sumbu","Orbit","Matahari","Bulan"],"jawab":0},
      {"q":"Gunung tertinggi di Indonesia?","opts":["Puncak Jaya","Semeru","Slamet","Kerinci"],"jawab":0},
    ]},
    {"nama":"Memory Bentuk Energi","mek":"memory","desc":"Pasangkan sumber dgn energi","pasangan":[
      {"kiri":"Matahari","kanan":"Panas & Cahaya"},
      {"kiri":"Kompor","kanan":"Panas"},
      {"kiri":"Drum","kanan":"Bunyi"},
      {"kiri":"Kincir","kanan":"Gerak"},
      {"kiri":"Makanan","kanan":"Kimia"},
      {"kiri":"Lampu","kanan":"Cahaya"},
    ]},
    {"nama":"Ranking Organ Tumbuhan","mek":"ranking","desc":"Urutkan bagian tumbuhan dari bawah ke atas","soal":[
      {"q":"Urutkan dari bawah ke atas:","item":["Akar","Batang","Daun","Bunga","Buah"]},
      {"q":"Urutkan proses fotosintesis:","item":["Akar serap air","Daun terima cahaya","Klorofil proses","Hasil glukosa","Oksigen keluar"]},
    ]},
  ],
},

# ============================================================
# BAHASA INDONESIA
# ============================================================
"b_indonesia": {
  "games":[
    {"nama":"Tarik Tambang Bahasa vs Robot","mek":"tambang","desc":"Lawan robot soal bahasa, 3 level!","levels":[
      {"nama":"Level 1 — Dasar","soal":[
        {"q":"'Ibu memasak nasi' kalimat?","opts":["Transitif","Intransitif","Seru","Tanya"],"jawab":0},
        {"q":"'Adik tertawa' kalimat?","opts":["Intransitif","Transitif","Pasif","Negatif"],"jawab":0},
        {"q":"me- + baca = ?","opts":["membaca","bebaca","membahkan","terbaca"],"jawab":0},
        {"q":"ber- + sepatu = ?","opts":["bersepatu","memsepatu","sepatu-sepatu","mensepatu"],"jawab":0},
        {"q":"Tokoh jahat dalam cerita disebut?","opts":["Antagonis","Protagonis","Tritagonis","Figuran"],"jawab":0},
      ]},
      {"nama":"Level 2 — Menengah","soal":[
        {"q":"Ide pokok di awal paragraf = ?","opts":["Deduktif","Induktif","Campuran","Naratif"],"jawab":0},
        {"q":"Ide pokok di akhir paragraf = ?","opts":["Induktif","Deduktif","Campuran","Eksposisi"],"jawab":0},
        {"q":"Kalimat penjelas berfungsi?","opts":["Menjelaskan ide pokok","Menyatakan tokoh","Tempat kejadian","Waktu cerita"],"jawab":0},
        {"q":"'Saya kira...' adalah awalan?","opts":["Pendapat","Sanggahan","Tanya","Perintah"],"jawab":0},
        {"q":"Narasumber dalam wawancara adalah?","opts":["Yang diwawancarai","Penanya","Pembaca","Penulis"],"jawab":0},
      ]},
      {"nama":"Level 3 — Lanjut","soal":[
        {"q":"me- + tulis bentuk benar?","opts":["menulis","menuliskan","menulisnya","menulisi"],"jawab":0},
        {"q":"bel- + ajar = ?","opts":["belajar","berajar","mengajar","berbelajar"],"jawab":0},
        {"q":"Watak 'rajin, dermawan' termasuk?","opts":["Positif","Negatif","Netral","Antagonis"],"jawab":0},
        {"q":"'Maaf, saya berbeda pendapat' adalah?","opts":["Sanggahan","Pendapat","Tanya","Perintah"],"jawab":0},
        {"q":"Latar tempat & waktu cerita disebut?","opts":["Setting","Tokoh","Alur","Tema"],"jawab":0},
      ]},
    ]},
    {"nama":"Balapan Imbuhan","mek":"racing","desc":"Balapan cepat lawan AI soal imbuhan","soal":[
      {"q":"me- + makan = ?","opts":["memakan","bemakan","termakan","dimakan"],"jawab":0},
      {"q":"ber- + main = ?","opts":["bermain","memain","main-main","termain"],"jawab":0},
      {"q":"me- + tulis = ?","opts":["menulis","betulis","tetulis","ditulis"],"jawab":0},
      {"q":"ber- + ternak = ?","opts":["beternak","berternak","meternak","terternak"],"jawab":0},
      {"q":"me- + baca = ?","opts":["membaca","bebaca","terbaca","dibaca"],"jawab":0},
      {"q":"ber- + diri = ?","opts":["berdiri","bediri","diri-diri","mediri"],"jawab":0},
    ]},
    {"nama":"Memory Imbuhan","mek":"memory","desc":"Pasangkan kata dasar dgn bentukan berimbuhan","pasangan":[
      {"kiri":"makan","kanan":"memakan"},
      {"kiri":"tulis","kanan":"menulis"},
      {"kiri":"sepatu","kanan":"bersepatu"},
      {"kiri":"ternak","kanan":"beternak"},
      {"kiri":"baca","kanan":"membaca"},
      {"kiri":"ajar","kanan":"belajar"},
    ]},
    {"nama":"Ranking Paragraf","mek":"ranking","desc":"Urutkan struktur paragraf","soal":[
      {"q":"Urutkan jenis paragraf (ide pokok di awal → akhir):","item":["Deduktif","Campuran","Induktif"]},
      {"q":"Urutkan langkah wawancara:","item":["Susun daftar pertanyaan","Temui narasumber","Tanya jawab","Catat jawaban","Tulis laporan"]},
    ]},
  ],
},

# ============================================================
# PANCASILA
# ============================================================
"pancasila": {
  "games":[
    {"nama":"Tarik Tambang Pancasila vs Robot","mek":"tambang","desc":"Lawan robot soal Pancasila, 3 level!","levels":[
      {"nama":"Level 1 — Lambang","soal":[
        {"q":"Sila 1 dilambangkan?","opts":["Bintang","Rantai","Beringin","Banteng"],"jawab":0},
        {"q":"Sila 2 dilambangkan?","opts":["Rantai","Bintang","Beringin","Padi"],"jawab":0},
        {"q":"Sila 3 dilambangkan?","opts":["Pohon beringin","Bintang","Rantai","Banteng"],"jawab":0},
        {"q":"Sila 4 dilambangkan?","opts":["Kepala banteng","Bintang","Padi","Rantai"],"jawab":0},
        {"q":"Sila 5 dilambangkan?","opts":["Padi & kapas","Banteng","Bintang","Rantai"],"jawab":0},
      ]},
      {"nama":"Level 2 — Sila","soal":[
        {"q":"'Ketuhanan YME' sila ke?","opts":["1","2","3","4"],"jawab":0},
        {"q":"'Kemanusiaan adil beradab' sila ke?","opts":["2","1","3","5"],"jawab":0},
        {"q":"'Persatuan Indonesia' sila ke?","opts":["3","2","4","1"],"jawab":0},
        {"q":"'Kerakyatan/Permusyawaratan' sila ke?","opts":["4","3","5","2"],"jawab":0},
        {"q":"'Keadilan sosial' sila ke?","opts":["5","4","3","2"],"jawab":0},
      ]},
      {"nama":"Level 3 — Konsep","soal":[
        {"q":"Semboyan Pancasila?","opts":["Bhinneka Tunggal Ika","Merdeka","Persatuan","Keadilan"],"jawab":0},
        {"q":"Sikap menghargai keberagaman disebut?","opts":["Toleransi","Sombong","Acuh","Egois"],"jawab":0},
        {"q":"Kepala desa dipilih oleh?","opts":["Warga desa","Bupati","Gubernur","Presiden"],"jawab":0},
        {"q":"BPD singkatan dari?","opts":["Badan Permusyawaratan Desa","Badan Pemerintah Desa","Badan Pembangunan Desa","Badan Pengawas Desa"],"jawab":0},
        {"q":"Hak anak di sekolah adalah?","opts":["Belajar nyaman","Memerintah","Tidak masuk","Bermain terus"],"jawab":0},
      ]},
    ]},
    {"nama":"Balapan Garuda","mek":"racing","desc":"Balapan cepat lawan AI soal Pancasila","soal":[
      {"q":"Dasar negara Indonesia?","opts":["Pancasila","UUD","Bhinneka","GBHN"],"jawab":0},
      {"q":"Jumlah sila Pancasila?","opts":["5","4","6","3"],"jawab":0},
      {"q":"Burung lambang negara?","opts":["Garuda","Elang","Merpati","Bangau"],"jawab":0},
      {"q":"Pemimpin desa disebut?","opts":["Kepala desa","Bupati","RT","Ketua"],"jawab":0},
      {"q":"Sikap terhadap teman beda agama?","opts":["Toleransi","Benci","Acuh","Cemooh"],"jawab":0},
      {"q":"Kewajiban anak di rumah?","opts":["Membantu orang tua","Bermain","Tidur","Menonton"],"jawab":0},
    ]},
    {"nama":"Memory Lambang Pancasila","mek":"memory","desc":"Pasangkan sila dgn lambang","pasangan":[
      {"kiri":"Sila 1","kanan":"Bintang"},
      {"kiri":"Sila 2","kanan":"Rantai"},
      {"kiri":"Sila 3","kanan":"Pohon beringin"},
      {"kiri":"Sila 4","kanan":"Kepala banteng"},
      {"kiri":"Sila 5","kanan":"Padi & kapas"},
      {"kiri":"Garuda","kanan":"17-8-1945"},
    ]},
    {"nama":"Ranking Jabatan Desa","mek":"ranking","desc":"Urutkan jabatan desa dari tertinggi","soal":[
      {"q":"Urutkan dari tertinggi:","item":["Kepala desa","Sekretaris desa","Kepala dusun","Ketua RT","Warga"]},
      {"q":"Urutkan pemerintahan dari atas:","item":["Presiden","Gubernur","Bupati","Kepala desa","Warga"]},
    ]},
  ],
},

# ============================================================
# BAHASA INGGRIS
# ============================================================
"b_inggris": {
  "games":[
    {"nama":"Tug of War: Time vs Robot","mek":"tambang","desc":"Beat the robot at telling time, 3 levels!","levels":[
      {"nama":"Level 1 — Easy Time","soal":[
        {"q":"07:00 in English?","opts":["seven o'clock","eight o'clock","six o'clock","nine o'clock"],"jawab":0},
        {"q":"'Good morning' = ?","opts":["Selamat pagi","Selamat malam","Selamat siang","Selamat sore"],"jawab":0},
        {"q":"12:00 in English?","opts":["twelve o'clock","two o'clock","ten o'clock","one o'clock"],"jawab":0},
        {"q":"a.m. means?","opts":["morning","night","afternoon","evening"],"jawab":0},
        {"q":"p.m. means?","opts":["afternoon/evening","morning","noon","dawn"],"jawab":0},
      ]},
      {"nama":"Level 2 — Quarter","soal":[
        {"q":"'quarter past six' = ?","opts":["06:15","06:45","06:30","07:15"],"jawab":0},
        {"q":"'quarter to eight' = ?","opts":["07:45","08:15","07:15","08:45"],"jawab":0},
        {"q":"14:00 in English?","opts":["two p.m.","two a.m.","four p.m.","four a.m."],"jawab":0},
        {"q":"'half past three' = ?","opts":["03:30","03:15","03:45","04:30"],"jawab":0},
        {"q":"09:30 in English?","opts":["half past nine","quarter past nine","nine o'clock","quarter to nine"],"jawab":0},
      ]},
      {"nama":"Level 3 — Challenge","soal":[
        {"q":"'What time is it?' — 19:45","opts":["quarter to eight p.m.","quarter past eight","seven p.m.","quarter to seven"],"jawab":0},
        {"q":"'noon' = ?","opts":["12:00 p.m.","12:00 a.m.","06:00 a.m.","06:00 p.m."],"jawab":0},
        {"q":"'midnight' = ?","opts":["12:00 a.m.","12:00 p.m.","06:00 p.m.","03:00 a.m."],"jawab":0},
        {"q":"Daily activity in morning?","opts":["wake up","go to sleep","have dinner","do homework"],"jawab":0},
        {"q":"Daily activity in evening?","opts":["go to sleep","wake up","have breakfast","go to school"],"jawab":0},
      ]},
    ]},
    {"nama":"Vocabulary Race","mek":"racing","desc":"Race the AI, answer fast!","soal":[
      {"q":"'sweet' = ?","opts":["manis","asam","asin","pahit"],"jawab":0},
      {"q":"'sour' = ?","opts":["asam","manis","pedas","asin"],"jawab":0},
      {"q":"'big' = ?","opts":["besar","kecil","panjang","pendek"],"jawab":0},
      {"q":"'circle' = ?","opts":["lingkaran","persegi","segitiga","kotak"],"jawab":0},
      {"q":"'doll' = ?","opts":["boneka","bola","mobil","robot"],"jawab":0},
      {"q":"'salty' = ?","opts":["asin","manis","asam","pahit"],"jawab":0},
    ]},
    {"nama":"Memory Toys","mek":"memory","desc":"Match toys with pictures","pasangan":[
      {"kiri":"ball","kanan":"⚽ bola"},
      {"kiri":"doll","kanan":"🪆 boneka"},
      {"kiri":"car","kanan":"🚗 mobil"},
      {"kiri":"kite","kanan":"🪁 layangan"},
      {"kiri":"robot","kanan":"🤖 robot"},
      {"kiri":"teddy","kanan":"🧻 beruang"},
    ]},
    {"nama":"Ranking Daily Activities","mek":"ranking","desc":"Urutkan aktivitas harian dari pagi ke malam","soal":[
      {"q":"Order from morning to night:","item":["wake up","go to school","have lunch","play","go to sleep"]},
      {"q":"Order weekdays:","item":["Monday","Tuesday","Wednesday","Thursday","Friday"]},
    ]},
  ],
},

# ============================================================
# BAHASA JAWA
# ============================================================
"b_jawa": {
  "games":[
    {"nama":"Tarik Tambang Basa Jawa vs Robot","mek":"tambang","desc":"Lawan robot babagan basa Jawa, 3 level!","levels":[
      {"nama":"Level 1 — Aksara","soal":[
        {"q":"Suku nggawe swara?","opts":["u","a","i","é"],"jawab":0},
        {"q":"Taru nggawe swara?","opts":["o","a","i","u"],"jawab":0},
        {"q":"Peting nggawe swara?","opts":["i","a","u","o"],"jawab":0},
        {"q":"Pepet nggawe swara?","opts":["é","a","i","u"],"jawab":0},
        {"q":"Tanpa sandhangan swara?","opts":["a","i","u","o"],"jawab":0},
      ]},
      {"nama":"Level 2 — Unggah-ungguh","soal":[
        {"q":"Krama saka 'aku'?","opts":["kula","panjenengan","dèkè","kowe"],"jawab":0},
        {"q":"Krama saka 'kowe'?","opts":["panjenengan","kula","dhèwèké","aku"],"jawab":0},
        {"q":"Krama saka 'mangan'?","opts":["nedha","tilem","tindak","saré"],"jawab":0},
        {"q":"Krama saka 'turun'?","opts":["tilem","nedha","lunga","tindak"],"jawab":0},
        {"q":"Krama saka 'omah'?","opts":["dalem","griya","bale","pendapa"],"jawab":0},
      ]},
      {"nama":"Level 3 — Sastera","soal":[
        {"q":"Geguritan iku guritan ing basa?","opts":["Jawa","Indonesia","Sunda","Inggris"],"jawab":0},
        {"q":"Yudhistira satriya sing?","opts":["Pinandhita","Prayitna","Wira","Satriya"],"jawab":0},
        {"q":"Basa indah ing geguritan diarani?","opts":["rinengga","mentah","kasar","alus"],"jawab":0},
        {"q":"Begalan asal saka pethilan?","opts":["Bharatayuda","Ramayana","Mahabarata","Smaradahana"],"jawab":0},
        {"q":"Piranti begalan jumlah?","opts":["6","5","4","7"],"jawab":0},
      ]},
    ]},
    {"nama":"Balapan Aksara Jawa","mek":"racing","desc":"Balapan cepat lawan AI babagan aksara Jawa","soal":[
      {"q":"Swara 'u' sandhangané?","opts":["suku","taru","peting","pepet"],"jawab":0},
      {"q":"Swara 'o' sandhangané?","opts":["taru","suku","peting","pepet"],"jawab":0},
      {"q":"Swara 'i' sandhangané?","opts":["peting","suku","taru","pepet"],"jawab":0},
      {"q":"Krama 'aku'?","opts":["kula","panjenengan","dalem","nedha"],"jawab":0},
      {"q":"Krama 'mangan'?","opts":["nedha","tilem","tindak","saré"],"jawab":0},
      {"q":"Krama 'omah'?","opts":["dalem","griya","bale","pendapa"],"jawab":0},
    ]},
    {"nama":"Memory Unggah-Ungguh","mek":"memory","desc":"Pasangake ngoko & krama","pasangan":[
      {"kiri":"Aku","kanan":"Kula"},
      {"kiri":"Kowe","kanan":"Panjenengan"},
      {"kiri":"Mangan","kanan":"Nedha"},
      {"kiri":"Turun","kanan":"Tilem"},
      {"kiri":"Omah","kanan":"Dalem"},
      {"kiri":"Lunga","kanan":"Tindak"},
    ]},
    {"nama":"Ranking Piranti Begalan","mek":"ranking","desc":"Urutake piranti begalan","soal":[
      {"q":"Urutake 6 piranti begalan:","item":["Ilir","Tampah","Iwen","Kukusan","Tatak","Lanayu"]},
    ]},
  ],
},

# ============================================================
# SENI RUPA
# ============================================================
"seni_rupa": {
  "games":[
    {"nama":"Tarik Tambang Seni vs Robot","mek":"tambang","desc":"Lawan robot soal seni rupa, 3 level!","levels":[
      {"nama":"Level 1 — Unsur","soal":[
        {"q":"Unsur dasar sketsa?","opts":["Garis","Warna","Cahaya","Bayangan"],"jawab":0},
        {"q":"Kesan permukaan benda?","opts":["Tekstur","Raut","Bentuk","Nada"],"jawab":0},
        {"q":"Gelap-terang sketsa?","opts":["Nada","Tekstur","Bentuk","Garis"],"jawab":0},
        {"q":"Alat utama sketsa?","opts":["Pensil","Kuas","Palet","Gunting"],"jawab":0},
        {"q":"Wujud benda disebut?","opts":["Bentuk","Raut","Nada","Tekstur"],"jawab":0},
      ]},
      {"nama":"Level 2 — Teknik","soal":[
        {"q":"Tanah liat teknik pilin disebut?","opts":["Coiling","Pinching","Slab","Molding"],"jawab":0},
        {"q":"Tanah liat teknik cubit?","opts":["Pinching","Coiling","Slab","Throwing"],"jawab":0},
        {"q":"Tanah liat teknik lempengan?","opts":["Slab","Coiling","Pinching","Molding"],"jawab":0},
        {"q":"Gips dipakai untuk?","opts":["Cetak patung","Lukis","Sketsa","Mewarnai"],"jawab":0},
        {"q":"Lukisan termasuk seni?","opts":["2 dimensi","3 dimensi","4 dimensi","1 dimensi"],"jawab":0},
      ]},
      {"nama":"Level 3 — Karya","soal":[
        {"q":"Patung termasuk seni?","opts":["3 dimensi","2 dimensi","1 dimensi","4 dimensi"],"jawab":0},
        {"q":"Diorama menggambarkan?","opts":["Pemandangan 3D","Lukisan 2D","Sketsa","Foto"],"jawab":0},
        {"q":"Seni lingkungan memanfaatkan?","opts":["Alam sekitar","Kanvas","Kertas","Kaca"],"jawab":0},
        {"q":"Miniatur rumah adat termasuk?","opts":["Diorama","Lukisan","Sketsa","Batik"],"jawab":0},
        {"q":"Sketsa kostum mencantumkan?","opts":["Warna, motif, aksesori","Harga","Ukuran badan","Bahan kimia"],"jawab":0},
      ]},
    ]},
    {"nama":"Balapan Seni","mek":"racing","desc":"Balapan cepat lawan AI soal seni","soal":[
      {"q":"Alat sketsa utama?","opts":["Pensil","Kuas","Palet","Cat"],"jawab":0},
      {"q":"Bahan gerabah?","opts":["Tanah liat","Gips","Kayu","Batu"],"jawab":0},
      {"q":"Lukisan = seni?","opts":["2D","3D","4D","1D"],"jawab":0},
      {"q":"Patung = seni?","opts":["3D","2D","1D","4D"],"jawab":0},
      {"q":"Teknik pilin tanah liat?","opts":["Coiling","Slab","Pinching","Molding"],"jawab":0},
      {"q":"Seni taman termasuk?","opts":["Seni lingkungan","Seni 2D","Seni patung","Seni sketsa"],"jawab":0},
    ]},
    {"nama":"Memory Teknik Tanah Liat","mek":"memory","desc":"Pasangkan teknik dgn cara","pasangan":[
      {"kiri":"Coiling","kanan":"Pilin"},
      {"kiri":"Pinching","kanan":"Cubit"},
      {"kiri":"Slab","kanan":"Lempengan"},
      {"kiri":"Throwing","kanan":"Putar"},
      {"kiri":"Molding","kanan":"Cetak"},
      {"kiri":"Sculpting","kanan":"Ukir"},
    ]},
    {"nama":"Ranking Membuat Diorama","mek":"ranking","desc":"Urutkan langkah membuat diorama","soal":[
      {"q":"Urutkan langkah diorama:","item":["Siapkan kardus","Buat miniatur","Pasang latar","Tambah properti","Hias & warnai"]},
      {"q":"Urutkan langkah sketsa:","item":["Amati objek","Sketsa garis kasar","Tambah detail","Beri nada gelap-terang","Finishing"]},
    ]},
  ],
},

# ============================================================
# BUDAYA BANYUMASAN
# ============================================================
"b_banyumas": {
  "games":[
    {"nama":"Tarik Tambang Banyumas vs Robot","mek":"tambang","desc":"Lawan robot babagan Banyumas, 3 level!","levels":[
      {"nama":"Level 1 — Makanan","soal":[
        {"q":"Singkong + oncom digoreng = ?","opts":["Combro","Mendoan","Sroto","Getuk"],"jawab":0},
        {"q":"Tempe tepung setengah matang = ?","opts":["Mendoan","Combro","Bakwan","Tempe goreng"],"jawab":0},
        {"q":"Sup ayam + sambal khas Banyumas?","opts":["Sroto","Soto","Rawon","Lontong"],"jawab":0},
        {"q":"Combro singkatan dari?","opts":["Oncom di jero","Comel jero","Combro jero","Cemplung jero"],"jawab":0},
        {"q":"Bahan utama makanan Banyumas?","opts":["Singkong","Beras","Jagung","Tepung"],"jawab":0},
      ]},
      {"nama":"Level 2 — Tradisi","soal":[
        {"q":"Permainan 2 regu rebut benteng?","opts":["Bentengan","Gobak sodor","Engklek","Galasin"],"jawab":0},
        {"q":"Begalan dipentaskan saat?","opts":["Upacara mantenan","Panen","Khitanan","Kematian"],"jawab":0},
        {"q":"Begalan ambil pethilan dari?","opts":["Bharatayuda","Ramayana","Mahabarata","Smaradahana"],"jawab":0},
        {"q":"Jumlah piranti begalan?","opts":["6","5","4","7"],"jawab":0},
        {"q":"Salam pagi bahasa Jawa?","opts":["Sugeng enjing","Sugeng sonten","Sugeng dalu","Sugeng siang"],"jawab":0},
      ]},
      {"nama":"Level 3 — Budaya","soal":[
        {"q":"Ilir tegese?","opts":["Ketenangan","Kasabaran","Kekuwatan","Pangayoman"],"jawab":0},
        {"q":"Tampah tegese?","opts":["Kasabaran","Ketenangan","Kekuwatan","Kacokroan"],"jawab":0},
        {"q":"Alat bajak sawah?","opts":["Luku","Garu","Ani-ani","Cangkul"],"jawab":0},
        {"q":"Alat motong padi tradisional?","opts":["Ani-ani","Arit","Garu","Luku"],"jawab":0},
        {"q":"Sikap terhadap guru?","opts":["Tata krama","Acuh","Benci","Sombong"],"jawab":0},
      ]},
    ]},
    {"nama":"Balapan Banyumasan","mek":"racing","desc":"Balapan cepat lawan AI babagan Banyumas","soal":[
      {"q":"Makanan khas Banyumas dari singkong?","opts":["Combro","Soto","Rawon","Gudeg"],"jawab":0},
      {"q":"Makanan tempe tepung?","opts":["Mendoan","Bakwan","Tempe goreng","Combro"],"jawab":0},
      {"q":"Sup khas Banyumas?","opts":["Sroto","Soto","Rawon","Lontong"],"jawab":0},
      {"q":"Permainan rebut benteng?","opts":["Bentengan","Galasin","Engklek","Gobak"],"jawab":0},
      {"q":"Alat bajak sawah?","opts":["Luku","Cangkul","Arit","Garu"],"jawab":0},
      {"q":"Salam pagi basa Jawa?","opts":["Sugeng enjing","Metu","Sugeng dalu","Salam"],"jawab":0},
    ]},
    {"nama":"Memory Alat Pertanian","mek":"memory","desc":"Pasangkan alat dgn fungsi","pasangan":[
      {"kiri":"Luku","kanan":"Bajak sawah"},
      {"kiri":"Garu","kanan":"Ngalusake tanah"},
      {"kiri":"Ani-ani","kanan":"Motong padi"},
      {"kiri":"Arit","kanan":"Ngarit rumput"},
      {"kiri":"Cangkul","kanan":"Gali tanah"},
      {"kiri":"Angkong","kanan":"Wadah pari"},
    ]},
    {"nama":"Ranking Piranti Begalan","mek":"ranking","desc":"Urutkan 6 piranti begalan","soal":[
      {"q":"Urutkan 6 piranti begalan:","item":["Ilir","Tampah","Iwen","Kukusan","Tatak","Lanayu"]},
      {"q":"Urutkan tata krama (paling utama):","item":["Sugeng enjing","Angkat tangan","Pitakon","Ngrungokake","Matur nuwun"]},
    ]},
  ],
},
}
