"""Konten 5 mini-game per mapel (40 game total).
Tiap mapel punya 5 mekanik:
  - kuis: pilih 4 opsi (data: list soal{q,opts[4],jawab index})
  - cocok: match kiri-kanan (data: list pasangan{kiri,kanan})
  - ketik: ketik jawaban singkat (data: list soal{q,jawab})
  - urutan: susun langkah benar (data: list soal{q,langkah[benar-urutan]})
  - bs: benar/salah (data: list pernyataan{q, jawab: true/false})
Semua bahasa Indonesia, sesuai materi kelas 4 SD.
"""

GAME = {
# ============================================================
# MATEMATIKA
# ============================================================
"matematika": {
  "judul":"Petualangan Bilangan",
  "emoji":"📐",
  "warna":"#0f5132","soft":"#ecfdf5","grad":"#10b981",
  "games":[
    {"nama":"Penjelajah Nilai Tempat","mek":"kuis","desc":"Tebak nilai tempat angka pada bilangan","soal":[
      {"q":"Pada bilangan 53.482, angka 3 berada di nilai tempat?","opts":["Puluhan ribu","Ribu","Puluh","Satuan"],"jawab":0},
      {"q":"Nilai angka 7 pada 47.315 adalah?","opts":["70","700","7.000","70.000"],"jawab":2},
      {"q":"Pada 8.346, angka 8 menempati nilai tempat?","opts":["Satuan","Puluhan","Ratusan","Ribuan"],"jawab":3},
      {"q":"Dekomposisi 5.420 = ?","opts":["5+4+2+0","500+400+20","5.000+400+20","5.000+400+2"],"jawab":2},
      {"q":"Bilangan 9.025 dibaca?","opts":["Sembilan ribu dua lima","Sembilan ribu dua puluh lima","Sembilan nol dua lima","Sembilan ribu dua ratus lima"],"jawab":1},
    ]},
    {"nama":"Bingo Perkalian","mek":"ketik","desc":"Ketik hasil perkalian dengan cepat","soal":[
      {"q":"7 × 8 = ?","jawab":"56"},
      {"q":"12 × 5 = ?","jawab":"60"},
      {"q":"9 × 9 = ?","jawab":"81"},
      {"q":"6 × 7 = ?","jawab":"42"},
      {"q":"15 × 4 = ?","jawab":"60"},
      {"q":"8 × 8 = ?","jawab":"64"},
      {"q":"11 × 6 = ?","jawab":"66"},
    ]},
    {"nama":"Puzzle KPK & FPB","mek":"kuis","desc":"Tebak KPK atau FPB dari dua bilangan","soal":[
      {"q":"FPB dari 12 dan 18 adalah?","opts":["3","6","9","12"],"jawab":1},
      {"q":"KPK dari 4 dan 6 adalah?","opts":["8","12","16","24"],"jawab":1},
      {"q":"FPB dari 15 dan 20 adalah?","opts":["3","5","10","15"],"jawab":1},
      {"q":"KPK dari 3 dan 8 adalah?","opts":["16","24","12","8"],"jawab":1},
      {"q":"FPB dari 8 dan 12 adalah?","opts":["2","4","6","8"],"jawab":1},
    ]},
    {"nama":"Cocokkan Pecahan Senilai","mek":"cocok","desc":"Pasangkan pecahan yang senilai","pasangan":[
      {"kiri":"1/2","kanan":"2/4"},
      {"kiri":"1/4","kanan":"2/8"},
      {"kiri":"3/4","kanan":"6/8"},
      {"kiri":"2/3","kanan":"4/6"},
      {"kiri":"1/3","kanan":"2/6"},
    ]},
    {"nama":"Lari Keliling Garis Bilangan","mek":"urutan","desc":"Susun bilangan dari yang terkecil","soal":[
      {"q":"Susun dari terkecil ke terbesar:","langkah":["3.450","3.540","3.640","3.740"]},
      {"q":"Susun dari terkecil ke terbesar:","langkah":["1.234","2.134","3.124","4.123"]},
      {"q":"Susun dari terbesar ke terkecil:","langkah":["9.876","8.976","7.986","6.876"]},
    ]},
  ],
},

# ============================================================
# IPAS
# ============================================================
"ipas": {
  "judul":"Petualangan Sains","emoji":"🌱",
  "warna":"#065f46","soft":"#ecfdf5","grad":"#22c55e",
  "games":[
    {"nama":"Tebak Bentuk Energi","mek":"kuis","desc":"Identifikasi bentuk energi dari contoh","soal":[
      {"q":"Kompor menghasilkan energi?","opts":["Gerak","Panas","Cahaya","Bunyi"],"jawab":1},
      {"q":"Matahari adalah sumber energi?","opts":["Listrik & Bunyi","Panas & Cahaya","Gerak & Kimia","Bunyi & Panas"],"jawab":1},
      {"q":"Drum menghasilkan energi?","opts":["Gerak","Cahaya","Bunyi","Listrik"],"jawab":2},
      {"q":"Kincir angin menghasilkan energi?","opts":["Gerak","Panas","Bunyi","Kimia"],"jawab":0},
      {"q":"Makanan mengandung energi?","opts":["Gerak","Kimia","Listrik","Cahaya"],"jawab":1},
    ]},
    {"nama":"Mengubah Energi","mek":"cocok","desc":"Pasangkan perubahan bentuk energi","pasangan":[
      {"kiri":"Lampu menyala","kanan":"Listrik → Cahaya"},
      {"kiri":"Kipas berputar","kanan":"Listrik → Gerak"},
      {"kiri":"Kompor gas","kanan":"Kimia → Panas"},
      {"kiri":"Panel surya","kanan":"Cahaya → Listrik"},
      {"kiri":"Speaker","kanan":"Listrik → Bunyi"},
    ]},
    {"nama":"Fotosintesis Mystery","mek":"urutan","desc":"Susun urutan proses fotosintesis","soal":[
      {"q":"Urutan fotosintesis (bahan → hasil):","langkah":["Akar menyerap air","Daun menerima CO₂ & cahaya","Klorofil memproses","Dihasilkan glukosa","Oksigen dilepas ke udara"]},
      {"q":"Bagian tumbuhan (dari bawah ke atas):","langkah":["Akar","Batang","Daun","Bunga","Buah"]},
    ]},
    {"nama":"Kutub Magnet","mek":"bs","desc":"Pernyataan benar atau salah tentang magnet","soal":[
      {"q":"Kutub senama (U-U) saling tarik-menarik.","jawab":False},
      {"q":"Magnet menarik benda dari besi dan baja.","jawab":True},
      {"q":"Magnet tidak menarik aluminium dan tembaga.","jawab":True},
      {"q":"Kompas bekerja karena jarumnya berupa magnet.","jawab":True},
      {"q":"Kutub utara dan selatan magnet saling menolak.","jawab":False},
    ]},
    {"nama":"Ketik Gaya & Gesek","mek":"ketik","desc":"Lengkapi kalimat tentang gaya","soal":[
      {"q":"Gaya yang muncul saat dua permukaan bersentuhan disebut gaya ...","jawab":"gesek"},
      {"q":"Gaya dapat mengubah bentuk, arah, dan ... benda.","jawab":"kecepatan"},
      {"q":"Zat hijau daun tempat fotosintesis disebut ...","jawab":"klorofil"},
    ]},
  ],
},

# ============================================================
# BAHASA INDONESIA
# ============================================================
"b_indonesia": {
  "judul":"Petualangan Bahasa","emoji":"📚",
  "warna":"#1d4ed8","soft":"#eff6ff","grad":"#3b82f6",
  "games":[
    {"nama":"Tebak Jenis Kalimat","mek":"kuis","desc":"Identifikasi kalimat transitif/intransitif","soal":[
      {"q":"'Ibu memasak nasi.' Termasuk kalimat?","opts":["Transitif","Intransitif","Aktif","Pasif"],"jawab":0},
      {"q":"'Adik tertawa gembira.' Termasuk kalimat?","opts":["Transitif","Intransitif","Negatif","Tanya"],"jawab":1},
      {"q":"'Budi membaca buku.' Kalimat ini?","opts":["Transitif","Intransitif","Seru","Pasif"],"jawab":0},
      {"q":"'Pohon tumbang malam itu.' Kalimat ini?","opts":["Transitif","Intransitif","Perintah","Tanya"],"jawab":1},
      {"q":"Predikat transitif butuh...","opts":["Subjek","Objek","Keterangan","Pelengkap"],"jawab":1},
    ]},
    {"nama":"Pasangkan Imbuhan","mek":"cocok","desc":"Cocokkan kata dasar dgn bentukan berimbuhan","pasangan":[
      {"kiri":"makan","kanan":"memakan"},
      {"kiri":"tulis","kanan":"menulis"},
      {"kiri":"sepatu","kanan":"bersepatu"},
      {"kiri":"ternak","kanan":"beternak"},
      {"kiri":"baca","kanan":"membaca"},
    ]},
    {"nama":"Ide Pokok Hunter","mek":"kuis","desc":"Tentukan jenis paragraf dari letak ide pokok","soal":[
      {"q":"Ide pokok di awal paragraf disebut?","opts":["Deduktif","Induktif","Campuran","Deskriptif"],"jawab":0},
      {"q":"Ide pokok di akhir paragraf disebut?","opts":["Deduktif","Induktif","Campuran","Naratif"],"jawab":1},
      {"q":"Ide pokok di awal & ditegaskan akhir disebut?","opts":["Deduktif","Induktif","Campuran","Eksposisi"],"jawab":2},
      {"q":"Kalimat yang menjelaskan ide pokok disebut?","opts":["Kalimat utama","Kalimat penjelas","Kalimat transitif","Kalimat pasif"],"jawab":1},
    ]},
    {"nama":"Sanggahan Sopan","mek":"bs","desc":"Pernyataan tentang pendapat & sanggahan","soal":[
      {"q":"'Saya kira' adalah awalan untuk menyampaikan pendapat.","jawab":True},
      {"q":"Sanggahan boleh dilakukan dengan kata kasar.","jawab":False},
      {"q":"'Saya kurang setuju' adalah awalan sanggahan yang sopan.","jawab":True},
      {"q":"Sanggahan harus disertai alasan.","jawab":True},
      {"q":"Dalam wawancara, narasumber adalah penanya.","jawab":False},
    ]},
    {"nama":"Ketik Tokoh & Watak","mek":"ketik","desc":"Lengkapi kalimat tentang teks cerita","soal":[
      {"q":"Pelaku yang paling banyak diceritakan disebut tokoh ...","jawab":"utama"},
      {"q":"Pelaku jahat dalam cerita disebut tokoh ...","jawab":"antagonis"},
      {"q":"Tempat dan waktu kejadian dalam cerita disebut ...","jawab":"setting"},
    ]},
  ],
},

# ============================================================
# PANCASILA
# ============================================================
"pancasila": {
  "judul":"Petualangan Garuda","emoji":"🦅",
  "warna":"#b45309","soft":"#fffbeb","grad":"#f59e0b",
  "games":[
    {"nama":"Lambang Pancasila","mek":"cocok","desc":"Pasangkan sila dgn lambangnya","pasangan":[
      {"kiri":"Sila 1","kanan":"Bintang"},
      {"kiri":"Sila 2","kanan":"Rantai"},
      {"kiri":"Sila 3","kanan":"Pohon beringin"},
      {"kiri":"Sila 4","kanan":"Kepala banteng"},
      {"kiri":"Sila 5","kanan":"Padi & kapas"},
    ]},
    {"nama":"Tebak Sila","mek":"kuis","desc":"Tebak sila dari maknanya","soal":[
      {"q":"'Ketuhanan Yang Maha Esa' adalah sila ke?","opts":["1","2","3","4"],"jawab":0},
      {"q":"'Kemanusiaan yang adil dan beradab' adalah sila ke?","opts":["1","2","3","4"],"jawab":1},
      {"q":"'Persatuan Indonesia' adalah sila ke?","opts":["2","3","4","5"],"jawab":1},
      {"q":"'Kerakyatan/Permusyawaratan/Perwakilan' adalah sila ke?","opts":["3","4","5","1"],"jawab":1},
      {"q":"'Keadilan sosial bagi seluruh rakyat' adalah sila ke?","opts":["4","5","3","2"],"jawab":1},
    ]},
    {"nama":"Hak & Kewajiban Sortir","mek":"bs","desc":"Pernyataan hak atau kewajiban anak","soal":[
      {"q":"Mendapat pendidikan adalah hak anak.","jawab":True},
      {"q":"Belajar tekun adalah kewajiban anak.","jawab":True},
      {"q":"Tidak mengerjakan PR adalah hak anak.","jawab":False},
      {"q":"Hormat orang tua adalah kewajiban anak.","jawab":True},
      {"q":"Bermain adalah kewajiban anak.","jawab":False},
    ]},
    {"nama":"Pemerintahan Desa","mek":"urutan","desc":"Susun jabatan desa dari tertinggi","soal":[
      {"q":"Urutan jabatan desa (tertinggi ke terendah):","langkah":["Kepala desa","Sekretaris desa","Kepala dusun","Ketua RT","Warga"]},
    ]},
    {"nama":"Ketik Bhinneka","mek":"ketik","desc":"Lengkapi semboyan & konsep Pancasila","soal":[
      {"q":"Semboyan Pancasila: 'Bhinneka Tunggal ...'","jawab":"Ika"},
      {"q":"Dasar negara Indonesia adalah ...","jawab":"Pancasila"},
      {"q":"Sikap menghargai keberagaman disebut ...","jawab":"toleransi"},
    ]},
  ],
},

# ============================================================
# BAHASA INGGRIS
# ============================================================
"b_inggris": {
  "judul":"English Adventure","emoji":"🔤",
  "warna":"#7c2d12","soft":"#fff7ed","grad":"#f97316",
  "games":[
    {"nama":"Telling Time Quiz","mek":"kuis","desc":"Tebak waktu dalam bahasa Inggris","soal":[
      {"q":"07:00 in English?","opts":["seven o'clock","eight o'clock","six o'clock","nine o'clock"],"jawab":0},
      {"q":"What time is 14:00?","opts":["two a.m.","two p.m.","four p.m.","four a.m."],"jawab":1},
      {"q":"'quarter past six' = ?","opts":["06:15","06:45","06:30","07:15"],"jawab":0},
      {"q":"'quarter to eight' = ?","opts":["07:45","08:15","07:15","08:45"],"jawab":0},
      {"q":"Morning time uses?","opts":["a.m.","p.m.","pm","noon"],"jawab":0},
    ]},
    {"nama":"Match Daily Activities","mek":"cocok","desc":"Pasangkan waktu dgn aktivitas","pasangan":[
      {"kiri":"Morning","kanan":"wake up"},
      {"kiri":"Noon","kanan":"have lunch"},
      {"kiri":"Afternoon","kanan":"play football"},
      {"kiri":"Evening","kanan":"do homework"},
      {"kiri":"Night","kanan":"go to sleep"},
    ]},
    {"nama":"Taste Master","mek":"kuis","desc":"Tebak kata rasa dalam Inggris","soal":[
      {"q":"Gula = ... in English","opts":["sour","sweet","salty","bitter"],"jawab":1},
      {"q":"Lemon = ... in English","opts":["sweet","sour","spicy","salty"],"jawab":1},
      {"q":"Cabe = ... in English","opts":["sweet","spicy","bitter","sour"],"jawab":1},
      {"q":"Kopi = ... in English","opts":["sweet","sour","bitter","salty"],"jawab":2},
      {"q":"Garam = ... in English","opts":["salty","sweet","spicy","sour"],"jawab":0},
    ]},
    {"nama":"Toys True-False","mek":"bs","desc":"Pernyataan benar/salah tentang mainan","soal":[
      {"q":"'I have a doll' means 'Saya punya boneka'.","jawab":True},
      {"q":"'She has a kite' means 'Dia perempuan punya layangan'.","jawab":True},
      {"q":"'car' is a fruit.","jawab":False},
      {"q":"'teddy bear' is a toy.","jawab":True},
      {"q":"'puzzle' means 'sepatu'.","jawab":False},
    ]},
    {"nama":"Ketik Bentuk","mek":"ketik","desc":"Ketik nama bentuk dalam Inggris","soal":[
      {"q":"Lingkaran in English?","jawab":"circle"},
      {"q":"Persegi in English?","jawab":"square"},
      {"q":"Segitiga in English?","jawab":"triangle"},
    ]},
  ],
},

# ============================================================
# BAHASA JAWA
# ============================================================
"b_jawa": {
  "judul":"Sinau Basa Jawa","emoji":"🎭",
  "warna":"#7e22ce","soft":"#faf5ff","grad":"#a855f7",
  "games":[
    {"nama":"Sandhangan Swara","mek":"kuis","desc":"Tebak sandhangan swara aksara Jawa","soal":[
      {"q":"Suku nggawe swara?","opts":["a","i","u","é"],"jawab":2},
      {"q":"Taru nggawe swara?","opts":["o","i","u","a"],"jawab":0},
      {"q":"Peting nggawe swara?","opts":["a","i","u","o"],"jawab":1},
      {"q":"Pepet nggawe swara?","opts":["é","a","u","i"],"jawab":0},
      {"q":"Tanpa sandhangan, aksara wosené swara?","opts":["a","i","u","o"],"jawab":0},
    ]},
    {"nama":"Pasangake Unggah-Ungguh","mek":"cocok","desc":"Pasangake basa ngoko & krama","pasangan":[
      {"kiri":"Aku (ngoko)","kanan":"Kula (krama)"},
      {"kiri":"Kowe (ngoko)","kanan":"Panjenengan (krama)"},
      {"kiri":"Mangan (ngoko)","kanan":"Nedha (krama)"},
      {"kiri":"Turun (ngoko)","kanan":"Tilem (krama)"},
      {"kiri":"Omah (ngoko)","kanan":"Dalem (krama)"},
    ]},
    {"nama":"Watak Yudhistira","mek":"bs","desc":"Pernyataan benar/salah bab Yudhistira","soal":[
      {"q":"Yudhistira iku satriya sing tansah jujur.","jawab":True},
      {"q":"Yudhistira iku satriya Pinandhita.","jawab":True},
      {"q":"Yudhistira seneng ngapusi.","jawab":False},
      {"q":"Yudhistira iku siji saka lima Pandhawa.","jawab":True},
      {"q":"Watak Yudhistira iku sombong.","jawab":False},
    ]},
    {"nama":"Begalan Piranti","mek":"cocok","desc":"Pasangake piranti begalan karo tegese","pasangan":[
      {"kiri":"Ilir","kanan":"Ketenangan"},
      {"kiri":"Tampah","kanan":"Kasabaran"},
      {"kiri":"Iwen","kanan":"Kekuwatan"},
      {"kiri":"Kukusan","kanan":"Pangayoman"},
      {"kiri":"Lanayu","kanan":"Kacokroan"},
    ]},
    {"nama":"Ketik Geguritan","mek":"ketik","desc":"Lengkapi tentang geguritan","soal":[
      {"q":"Geguritan iku guritan/puisi ing basa ...","jawab":"Jawa"},
      {"q":"Basa sing indah ing geguritan diarani basa ...","jawab":"rinengga"},
      {"q":"Geguritan ngungkapake ... lan piwulang.","jawab":"rasa"},
    ]},
  ],
},

# ============================================================
# SENI RUPA
# ============================================================
"seni_rupa": {
  "judul":"Petualangan Seni","emoji":"🎨",
  "warna":"#be185d","soft":"#fdf2f8","grad":"#ec4899",
  "games":[
    {"nama":"Unsur Sketsa","mek":"kuis","desc":"Tebak unsur sketsa","soal":[
      {"q":"Unsur dasar sketsa yang membentuk kontur adalah?","opts":["Garis","Warna","Cahaya","Bayangan"],"jawab":0},
      {"q":"Kesan permukaan benda (halus/kasar) disebut?","opts":["Raut","Tekstur","Bentuk","Nada"],"jawab":1},
      {"q":"Gelap-terang pada sketsa disebut?","opts":["Tekstur","Nada","Bentuk","Garis"],"jawab":1},
      {"q":"Alat utama membuat sketsa adalah?","opts":["Kuas","Pensil","Palet","Gunting"],"jawab":1},
      {"q":"Wujud benda (bulat, kotak) disebut?","opts":["Bentuk","Raut","Nada","Tekstur"],"jawab":0},
    ]},
    {"nama":"Cocok Teknik Tanah Liat","mek":"cocok","desc":"Pasangkan teknik dgn cara","pasangan":[
      {"kiri":"Coiling","kanan":"Teknik pilin"},
      {"kiri":"Pinching","kanan":"Teknik cubit"},
      {"kiri":"Slab","kanan":"Teknik lempengan"},
      {"kiri":"Throwing","kanan":"Teknik putar"},
      {"kiri":"Molding","kanan":"Teknik cetak"},
    ]},
    {"nama":"2D atau 3D","mek":"bs","desc":"Tentukan karya 2D atau 3D","soal":[
      {"q":"Lukisan adalah karya 2 dimensi.","jawab":True},
      {"q":"Patung adalah karya 2 dimensi.","jawab":False},
      {"q":"Poster adalah karya 2 dimensi.","jawab":True},
      {"q":"Diorama adalah karya 3 dimensi.","jawab":True},
      {"q":"Gerabah adalah karya 2 dimensi.","jawab":False},
    ]},
    {"nama":"Urutan Membuat Diorama","mek":"urutan","desc":"Susun langkah membuat diorama","soal":[
      {"q":"Langkah membuat diorama rumah adat:","langkah":["Siapkan kardus/kotak","Buat miniatur rumah","Pasang di latar kardus","Tambahkan properti (pohon, jalan)","Hias & warnai"]},
    ]},
    {"nama":"Ketik Bahan Keras","mek":"ketik","desc":"Lengkapi kalimat bahan seni 3D","soal":[
      {"q":"Bahan gerabah dari tanah ...","jawab":"liat"},
      {"q":"Bahan putih untuk cetak patung adalah ...","jawab":"gips"},
      {"q":"Kayu dan batu termasuk bahan ... (keras/lembut)","jawab":"keras"},
    ]},
  ],
},

# ============================================================
# BUDAYA BANYUMASAN
# ============================================================
"b_banyumas": {
  "judul":"Petualangan Banyumas","emoji":"🍛",
  "warna":"#15803d","soft":"#f0fdf4","grad":"#16a34a",
  "games":[
    {"nama":"Makanan Khas Banyumas","mek":"kuis","desc":"Tebak makanan khas Banyumas","soal":[
      {"q":"Singkong parut diisi oncom digoreng, namanya?","opts":["Mendoan","Combro","Sroto","Getuk"],"jawab":1},
      {"q":"Tempe dibalut tepung setengah matang, namanya?","opts":["Combro","Mendoan","Bakwan","Tempe mendoan"],"jawab":1},
      {"q":"Sup ayam dgn kuah santan & sambal khas Banyumas?","opts":["Soto","Sroto","Rawon","Lontong"],"jawab":1},
      {"q":"Combro asalé dari singkatan?","opts":["Combro di jero","Oncom di jero","Comel di jero","Cemplung jero"],"jawab":1},
      {"q":"Makanan khas Banyumas terbuat dari bahan utama?","opts":["Beras","Singkong","Jagung","Tepung"],"jawab":1},
    ]},
    {"nama":"Piranti Begalan","mek":"urutan","desc":"Susun 6 piranti begalan","soal":[
      {"q":"Enam piranti begalan (urut):","langkah":["Ilir","Tampah","Iwen","Kukusan","Tatak","Lanayu"]},
    ]},
    {"nama":"Tata Krama Banyumasan","mek":"bs","desc":"Pernyataan tata krama","soal":[
      {"q":"'Sugeng enjing, Pak/Bu' adalah salam pagi dlm basa Jawa.","jawab":True},
      {"q":"Angkat tangan sebelum pitakon iku tata krama sing bener.","jawab":True},
      {"q":"Ngusik kanca ing kelas iku tata krama sing becik.","jawab":False},
      {"q":"Ngrungokake guru nerangake iku tata krama sing becik.","jawab":True},
      {"q":"Ngomong keras ing kelas iku tata krama sing becik.","jawab":False},
    ]},
    {"nama":"Cocok Alat Pertanian","mek":"cocok","desc":"Pasangkan alat dgn fungsi","pasangan":[
      {"kiri":"Luku","kanan":"Bajak sawah"},
      {"kiri":"Garu","kanan":"Ngalusake tanah"},
      {"kiri":"Ani-ani","kanan":"Motong padi"},
      {"kiri":"Arit","kanan":"Ngarit rumput"},
      {"kiri":"Cangkul","kanan":"Gali tanah"},
    ]},
    {"nama":"Ketik Bentengan","mek":"ketik","desc":"Lengkapi aturan permainan bentengan","soal":[
      {"q":"Bentengan dimaenake wong sing dibagi ... regu.","jawab":"2"},
      {"q":"Regu menang yen bisa ... benteng mungsuh.","jawab":"ngrebut"},
      {"q":"Pemain sing kacabut kudu ... saka permainan.","jawab":"metu"},
    ]},
  ],
},
}
