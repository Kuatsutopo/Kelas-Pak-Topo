# -*- coding: utf-8 -*-
"""Generator soal Budaya Banyumasan untuk 9 paket:
  v2_Remidian (10PG+5Isian), v2_Pengayaan (3PG+2Isian),
  v3_Remidian (10PG+5Isian), v3_Pengayaan (3PG+2Isian),
  PR1..PR5 (5PG+3Isian masing-masing).
Total 80 soal, semua teks unik. Tanpa kunci/pembahasan di kuis siswa
(pembahasan ada di field 'pembahasan' untuk rekap guru, tidak ditampilkan siswa).
Konten: tata krama (unggah-ungguh), makanan khas, permainan tradisional,
kesenian (begalan, ebeg, lengger), alat pertanian, bahasa Banyumasan, adat.
"""
import json, os

def pg(q, opsi, jawaban, pembahasan):
    return {"tipe":"pg","q":q,"opsi":opsi,"jawaban":jawaban,"pembahasan":pembahasan}

def isian(q, jawaban, pembahasan):
    # jawaban: list variasi jawaban benar
    return {"tipe":"isian","q":q,"jawaban":jawaban,"pembahasan":pembahasan}

DATA = {}

# ============================================================
# v2 — Remidian (10 PG + 5 Isian)
# ============================================================
DATA["v2_Remidian"] = [
    pg("Sikap yang baik saat bertemu guru di pagi hari adalah ....",
       ["Menunduk dan pura-pura tidak lihat","Mengucapkan salam dengan sopan","Berlari menyingkir","Diam tanpa menyapa"],
       1, "Pagi hari wajib mengucap salam kepada guru."),
    pg("Makanan khas Banyumas yang terbuat dari singkong parut berisi oncom lalu digoreng disebut ....",
       ["Gethuk","Combro","Soto","Rujak"],
       1, "Combro = singkong parut berisi oncom, digoreng."),
    pg("Mendoan adalah makanan khas Banyumas yang terbuat dari ....",
       ["Tempe yang digoreng setengah matang","Singkong rebus","Beras ketan","Jagung bakar"],
       0, "Mendoan = tempe tipis digoreng setengah matang, lembut."),
    pg("Permainan tradisional Banyumas yang dimainkan dua regu untuk memperebutkan daerah lawan adalah ....",
       ["Congklak","Bentengan","Gasing","Engklek"],
       1, "Bentengan = dua regu rebut benteng lawan."),
    pg("Kesenian Banyumas yang mengarak perkakas dapur sebagai simbol piwulang rumah tangga disebut ....",
       ["Ebeg","Begalan","Lengger","Sintren"],
       1, "Begalan = arak perkakas dapur, simbol ajaran rumah tangga."),
    pg("Alat pertanian tradisional untuk membajak tanah sawah yang ditarik kerbau adalah ....",
       ["Cangkul","Ani-ani","Luku (bajak)","Arit"],
       2, "Luku/bajak ditarik kerbau untuk membajak sawah."),
    pg("Dalam bahasa Banyumasan, kata 'ngapunten' digunakan untuk ....",
       ["Mengucap selamat","Meminta maaf/izin","Menyapa teman","Mengucap terima kasih"],
       1, "Ngapunten = mohon maaf/permisi (ungkapan sopan)."),
    pg("Soto khas Banyumas yang berasal dari Sokaraja biasanya disajikan dengan ketupat dan ....",
       ["Susu","Damut (kerupuk kulit)","Roti","Mi instan"],
       1, "Soto Sokaraja disajikan dengan ketupat & damut (kerupuk kulit)."),
    pg("Salah satu alat musik khas dalam kesenian ebeg (kuda lumping) Banyumas adalah ....",
       ["Gitar listrik","Siter","Calung bambu","Biola"],
       2, "Ebeg diiringi calung bambu/kendang."),
    pg("Alat kecil tradisional untuk memanen padi satu per satu disebut ....",
       ["Traktor","Ani-ani","Sabit besar","Sabuk"],
       1, "Ani-ani = alat kecil panen padi."),
    isian("Sebelum masuk kelas saat pelajaran sudah berjalan, kita wajib .... kepada guru.",
          ["izin","minta izin","ngajeng","ngapunten","nuwun sewu"], "Wajib minta izin (ngajeng) dulu."),
    isian("Makanan khas Banyumas berbahan singkong selain combro dan mendoan adalah ....",
          ["getuk","getuk singkong","geblek","timus","ketela"], "Contoh: getuk singkong, geblek, timus."),
    isian("Dalam permainan bentengan, tiap regu wajib menjaga .... masing-masing.",
          ["benteng","markas","tiang","pos"], "Tiap regu menjaga benteng/markas."),
    isian("Tokoh pemeran yang memimpin acara begalan biasa disebut ....",
          ["dukun begalan","dhalang","cebolang","ki dhalang"], "Pimpin acara: dukun begalan/dalang."),
    isian("Alat pertanian tradisional untuk memotong rumput di sawah disebut ....",
          ["arit","sabit","arit/sabit","clurit"], "Arit/sabit untuk memotong rumput."),
]

# ============================================================
# v2 — Pengayaan (3 PG + 2 Isian)
# ============================================================
DATA["v2_Pengayaan"] = [
    pg("Saat menerima sesuatu dari guru, sikap kita yang baik adalah ....",
       ["Mengambil dengan tangan kiri","Mengambil dengan tangan kanan sambil menunduk","Membiarkan saja","Menendang"],
       1, "Terima dengan tangan kanan, sopan & menunduk."),
    pg("Geblek adalah makanan khas Banyumas yang terbuat dari ....",
       ["Singkong yang dipukul-pukul lalu digoreng","Beras ketan","Wijen","Tepung terigu putih"],
       0, "Geblek = singkong dipukul hingga liat, digoreng bentuk gelang."),
    pg("Nilai luhur permainan bentengan bagi anak-anak adalah melatih ....",
       ["Kerja sama dan kekompakan regu","Kesombongan","Keegoisan","Persaingan tidak sehat"],
       0, "Bentengan melatih kerja sama & kekompakan."),
    isian("Ungkapan sopan Banyumasan untuk meminta izin lewat orang lain adalah ....",
          ["ngajeng","nuwun sewu","ngapunten","ngijeng"], "Ngajeng / nuwun sewu = permisi lewat."),
    isian("Lesung dan alu tradisional digunakan untuk ....",
          ["menumbuk padi","membajak","memotong","menggoreng"], "Lesung & alu untuk menumbuk padi."),
]

# ============================================================
# v3 — Remidian (10 PG + 5 Isian) — soal BERBEDA dari v2
# ============================================================
DATA["v3_Remidian"] = [
    pg("Tata krama yang baik saat pulang sekolah adalah ....",
       ["Langsung pulang tanpa pamit","Pamit dan mengucap salam kepada guru, lalu pulang tertib","Bermain dulu","Tidur di kelas"],
       1, "Pulang: pamit & salam, lalu tertib."),
    pg("Getuk goreng, makanan khas Banyumas, terbuat dari bahan utama ....",
       ["Singkong","Wijen","Tepung terigu","Jagung"],
       0, "Getuk goreng bahan dasar singkong."),
    pg("Permainan engklek (asal Banyumas) dimainkan dengan melompat di atas ....",
       ["Papan bernomor yang digambar di tanah","Kolam air","Meja","Tali"],
       0, "Engklek: lompat di papan/nomor di tanah."),
    pg("Kesenian lengger adalah tarian khas Banyumas yang biasanya dibawakan oleh ....",
       ["Laki-laki dewasa","Penari perempuan dengan iringan calung","Anak kecil saja","Banyak pria tua"],
       1, "Lengger: penari perempuan diiringi calung."),
    pg("Sintren adalah kesenian tari khas Banyumas yang berkaitan dengan ....",
       ["Kuda lumping","Tarian perempuan yang 'kerauhan' (kesurupan) dengan iringan gamelan","Tinju","Balap sepeda"],
       1, "Sintren: penari perempuan 'kerauhan', iringan gamelan."),
    pg("Nasi yang dibungkus daun pisang khas Banyumas untuk bekal/dijual disebut ....",
       ["Nasi kuning","Nasi berbahut (berbungkus)","Nasi goreng","Nasi uduk Jakarta"],
       1, "Nasi berbahut = nasi berbungkus daun pisang."),
    pg("Bahasa Banyumasan termasuk dalam rumpun bahasa ....",
       ["Jawa ngoko Banyumasan (basa ngapak)","Sunda","Melayu","Bugis"],
       0, "Basa Ngapak = dialek Jawa Banyumasan."),
    pg("Sedekah bumi adalah tradisi warga Banyumas untuk ....",
       ["Mengarak hasil bumi sebagai ungkapan syukur kepada Tuhan","Berperang","Merusak tanaman","Berjudi"],
       0, "Sedekah bumi = syukur hasil bumi."),
    pg("Wadah tradisional dari bambu untuk menyimpan/membawa padi disebut ....",
       ["Keranjang plastik","Krendang/anyaman bambu","Kardus","Ember"],
       1, "Krendang/anyaman bambu untuk padi/hasil bumi."),
    pg("Tradisi nyadran (nyekar) di Banyumas dilakukan dengan ....",
       ["Ziarah & doa di makam leluhur sebelum Ramadhan","Berburu hewan","Membakar hutan","Pesta dansa"],
       0, "Nyadran = ziarah makam & doa sebelum Ramadhan."),
    isian("Sikap sopan Banyumasan saat menerima tamu adalah dengan .... dan menyambut ramah.",
          ["salam","ngaturaken salam","sugeng rawuh","mantuk"], "Sambut tamu: salam & 'sugeng rawuh' (selamat datang)."),
    isian("Kue khas Banyumas dari singkong yang dipukul-pukul lalu digoreng bentuk gelang disebut ....",
          ["geblek","gebleg","jawawut","getuk"], "Geblek = singkong pukul, goreng bentuk gelang."),
    isian("Kepala regu dalam permainan bentengan bertugas .... markas/benteng sendiri.",
          ["menjaga","njaga","jaga","mbela"], "Kepala regu menjaga benteng sendiri."),
    isian("Calung adalah alat musik tradisional Banyumas yang terbuat dari ....",
          ["bambu","kayu jati","besi","tembaga"], "Calung terbuat dari bambu."),
    isian("Alat tradisional untuk menggemburkan tanah di kebun/sawah adalah ....",
          ["cangkul","pacul","cangkul/pacul","ajak"], "Cangkul/pacul untuk menggemburkan tanah."),
]

# ============================================================
# v3 — Pengayaan (3 PG + 2 Isian) — beda dari v2 pengayaan
# ============================================================
DATA["v3_Pengayaan"] = [
    pg("Saat bertemu orang tua teman di jalan, sikap kita yang baik adalah ....",
       ["Pura-pura tidak kenal","Mengucap salam dan menegur dengan sopan","Berlalu cepat","Melotot"],
       1, "Salam & tegur sopan kepada orang tua teman."),
    pg("Timus adalah makanan khas Banyumas yang terbuat dari ....",
       ["Singkong/ketela yang diolah manis dan dikukus","Daging","Ikan","Roti tawar"],
       0, "Timus = singkong diolah manis, dikukus."),
    pg("Kerja sama dalam permainan bentengan terlihat saat pemain ....",
       ["Saling membantu menjaga & menyerang benteng lawan","Saling menjatuhkan","Bermain sendiri","Mengalahkan teman sendiri"],
       0, "Bentengan: saling bantu jaga & serang benteng lawan."),
    isian("Ungkapan terima kasih dalam bahasa Banyumasan adalah ....",
          ["matur nuwun","nuwun","matur thanks","suwun"], "Matur nuwun / suwun = terima kasih."),
    isian("Alat tradisional dari kayu untuk menumbuk padi disebut .... dan alu.",
          ["lesung","lumpang","lusu","lessung"], "Lesung (lumpang) & alu menumbuk padi."),
]

# ============================================================
# PR1 (5 PG + 3 Isian)
# ============================================================
DATA["PR1"] = [
    pg("Sikap yang baik saat guru menjelaskan di kelas adalah ....",
       ["Bermain HP","Mendengarkan dengan tenang dan menyiapkan buku","Tidur","Berbicara dengan teman"],
       1, "Dengarkan guru, siapkan buku, tenang."),
    pg("Makanan khas Banyumas yang berbahan dasar singkong berisi oncom adalah ....",
       ["Combro","Sate","Rendang","Gado-gado"],
       0, "Combro = singkong + oncom."),
    pg("Permainan tradisional yang dimainkan dua regu untuk merebut benteng lawan disebut ....",
       ["Bentengan","Catur","Gasing","Ludo"],
       0, "Bentengan: dua regu rebut benteng."),
    pg("Begalan adalah kesenian Banyumas yang berkaitan dengan ....",
       ["Arak perkakas dapur sebagai ajaran rumah tangga","Tinju","Balap motor","Tembang pop"],
       0, "Begalan = arak perkakas dapur."),
    pg("Alat untuk membajak sawah yang ditarik kerbau adalah ....",
       ["Luku","Traktor","Cangkul","Sabit"],
       0, "Luku/bajak ditarik kerbau."),
    isian("Sebelum masuk kelas saat terlambat, kita harus .... kepada guru.",
          ["izin","minta izin","ngajeng","ngapunten"], "Minta izin (ngajeng) dulu."),
    isian("Mendoan terbuat dari .... yang digoreng setengah matang.",
          ["tempe","tempe tipis","tahu","kacang"], "Mendoan = tempe tipis goreng setengah matang."),
    isian("Kata 'ngapunten' dalam bahasa Banyumasan berarti ....",
          ["maaf","mohon maaf","maaf/permisi","halo"], "Ngapunten = mohon maaf/permisi."),
]

# ============================================================
# PR2 (5 PG + 3 Isian) — beda dari PR1
# ============================================================
DATA["PR2"] = [
    pg("Saat menerima bingkisan dari tetangga, sikap baik kita adalah ....",
       ["Menerima dengan tangan kanan dan mengucap terima kasih","Mengambil sambil berlari","Menolak","Diam saja"],
       0, "Terima tangan kanan + terima kasih."),
    pg("Getuk singkong adalah makanan khas Banyumas yang terbuat dari ....",
       ["Singkong yang dikukus & diolah manis","Daging giling","Ikan","Tepung roti"],
       0, "Getuk singkong: dikukus, manis."),
    pg("Engklek adalah permainan tradisional Banyumas yang menggunakan ....",
       ["Papan/angka yang digambar di tanah dan dilempari pecahan genting","Kartu","Komputer","Sepeda"],
       0, "Engklek: papan/angka di tanah, lempar pecahan genting."),
    pg("Ebeg (kuda lumping) Banyumas diiringi alat musik ....",
       ["Calung bambu dan kendang","Gitar listrik","Biola modern","Piano"],
       0, "Ebeg diiringi calung bambu + kendang."),
    pg("Ani-ani adalah alat tradisional untuk ....",
       ["Memanen padi satu per satu","Membajak sawah","Menanam padi","Menggoreng"],
       0, "Ani-ani = panen padi satu per satu."),
    isian("Saat pulang sekolah kita wajib .... kepada guru.",
          ["pamit","matur nuwun pamit","salam","mengucap salam"], "Pamit & salam."),
    isian("Soto khas Banyumas dari Sokaraja disajikan dengan ketupat dan ....",
          ["damut","kerupuk kulit","damut/kerupuk kulit","krupuk"], "Damut = kerupuk kulit."),
    isian("Bahasa Banyumasan sering disebut basa ....",
          ["ngapak","ngoko banyumasan","ngapak-ngapak","jawa ngapak"], "Basa Ngapak."),
]

# ============================================================
# PR3 (5 PG + 3 Isian) — beda dari PR1-PR2
# ============================================================
DATA["PR3"] = [
    pg("Sikap sopan saat melewati orang yang sedang duduk berkumpul adalah ....",
       ["Meminta izin dengan sopan (ngajeng)","Berlari cepat sambil teriak","Melompati mereka","Pura-pura tidak lihat"],
       0, "Ngajeng (permisi) dengan sopan."),
    pg("Geblek terbuat dari singkong yang ....",
       ["Dipukul hingga liat lalu digoreng","Direbus biasa","Dipanggang utuh","Dijemur saja"],
       0, "Geblek: singkong dipukul, goreng bentuk gelang."),
    pg("Congklak adalah permainan tradisional yang dimainkan dengan ....",
       ["Mengambil & memindahkan biji pada papan berlubang","Kartu","Bola besar","Tali"],
       0, "Congklak: pindah biji di papan berlubang."),
    pg("Lengger adalah kesenian tari Banyumas yang dibawakan oleh ....",
       ["Penari perempuan dengan iringan calung","Laki-laki tua","Anak kecil","Pria berjanggut"],
       0, "Lengger: penari perempuan + calung."),
    pg("Arit/sabit digunakan oleh petani untuk ....",
       ["Memotong rumput atau padi","Membajak tanah","Mengairi sawah","Menanam bibit"],
       0, "Arit/sabit memotong rumput/padi."),
    isian("Ungkapan sopan untuk menyambut tamu dalam bahasa Banyumasan adalah ....",
          ["sugeng rawuh","sugeng rawuh","rawuh","mangga masuk"], "Sugeng rawuh = selamat datang."),
    isian("Kesenian begalan mengarak perkakas .... sebagai lambang ajaran rumah tangga.",
          ["dapur","perkakas dapur","alat dapur","piranti dapur"], "Perkakas dapur."),
    isian("Calung terbuat dari .... yang disusun berurutan nada.",
          ["bambu","kayu","batu","besi"], "Calung dari bambu."),
]

# ============================================================
# PR4 (5 PG + 3 Isian) — beda dari PR1-3
# ============================================================
DATA["PR4"] = [
    pg("Tata krama yang baik saat menerima nasihat dari guru adalah ....",
       ["Mendengarkan dengan hormat","Berdebat","Berbalik memalingkan wajah","Keluar kelas"],
       0, "Dengarkan nasihat dengan hormat."),
    pg("Timus, makanan khas Banyumas, diolah dari ....",
       ["Singkong/ketela yang dikukus dengan gula merah","Wijen","Tepung roti","Jagung rebus"],
       0, "Timus: singkong + gula merah, dikukus."),
    pg("Permainan gobak sodor (bentengan versi lain) melatih ....",
       ["Kerja sama tim dan ketangkasan","Kesombongan","Keegoisan","Kemalasan"],
       0, "Gobak sodor: kerja sama + lincah."),
    pg("Sintren adalah kesenian Banyumas yang menampilkan ....",
       ["Penari perempuan yang 'kerauhan' dengan iringan gamelan","Pertinju","Sirkus motor","Tari piring"],
       0, "Sintren: penari 'kerauhan', gamelan."),
    pg("Lesung dan alu digunakan untuk ....",
       ["Menumbuk padi menjadi beras","Membajak","Menggoreng","Menanam"],
       0, "Lesung & alu menumbuk padi."),
    isian("Saat bertemu guru di pagi hari kita mengucapkan ....",
          ["salam","selamat pagi","assalamualaikum","sugeng enjing"], "Ucapkan salam/selamat pagi."),
    isian("Nasi berbahut adalah nasi yang dibungkus dengan ....",
          ["daun pisang","daun pisang (berbahut)","daun jati","kertas"], "Daun pisang (berbahut = berbungkus)."),
    isian("Sedekah bumi adalah ungkapan .... atas hasil bumi.",
          ["syukur","rasa syukur","berterima kasih","bunga"], "Syukur atas hasil bumi."),
]

# ============================================================
# PR5 (5 PG + 3 Isian) — beda dari PR1-4
# ============================================================
DATA["PR5"] = [
    pg("Sikap baik saat bertemu tetangga di jalan adalah ....",
       ["Menegur dan mengucap salam","Mengabaikan","Melotot","Berteriak"],
       0, "Tegur & salam pada tetangga."),
    pg("Soto Sokaraja disajikan dengan ketupat dan kerupuk khas yang disebut ....",
       ["Damut","Rempeyek","Kerupuk udang","Emping"],
       0, "Damut = kerupuk kulit khas Sokaraja."),
    pg("Bentengan dimainkan oleh .... yang dibagi menjadi dua regu.",
       ["Banyak pemain","Satu orang","Dua orang saja","Hanya tiga orang"],
       0, "Bentengan: banyak pemain, 2 regu."),
    pg("Kesenian ebeg Banyumas menampilkan ....",
       ["Kuda lumping dari anyaman bambu","Tari piring","Tarian topeng Bali","Suling bambu"],
       0, "Ebeg: kuda lumping anyaman bambu."),
    pg("Cangkul/pacul digunakan untuk ....",
       ["Menggemburkan tanah di kebun/sawah","Membajak pakai kerbau","Memotong padi","Menumbuk padi"],
       0, "Cangkul menggemburkan tanah."),
    isian("Ketika minta diruani (izin lewat) kita bilang ....",
          ["ngajeng","nuwun sewu","ngapunten","ngijeng"], "Ngajeng / nuwun sewu."),
    isian("Getuk singkong berasal dari singkong yang dikukus lalu dibumbui ....",
          ["gula merah","kelapa parut","gula","gula & kelapa"], "Gula/kelapa parut."),
    isian("Nyadran adalah tradisi .... ke makam leluhur sebelum Ramadhan.",
          ["ziarah","nyekar","ziarah & doa","doa"], "Ziarah & doa (nyekar)."),
]

# ============================================================
# Simpan
# ============================================================
out = "/home/z/my-project/scripts/data/baru_banyumas.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(DATA, f, ensure_ascii=False, indent=1)

# Ringkasan & cek struktur
print("=== Ringkasan baru_banyumas.json ===")
total = 0
for k, v in DATA.items():
    npg = sum(1 for s in v if s["tipe"] == "pg")
    nis = sum(1 for s in v if s["tipe"] == "isian")
    total += len(v)
    print(f"  {k:14s}: {len(v)} soal ({npg}PG + {nis}Isian)")
print(f"Total: {total} soal")

# Cek unik teks soal dalam file ini
seen = {}
dups = []
for k, v in DATA.items():
    for s in v:
        q = s["q"].strip().lower()
        if q in seen:
            dups.append((k, s["q"], seen[q]))
        else:
            seen[q] = k
print(f"\nCek duplikat dalam file: {'TIDAK ADA' if not dups else f'{len(dups)} duplikat'}")
for src, q, prev in dups[:10]:
    print(f"  DUP [{src}] {q[:50]} == [{prev}]")
print(f"\nSaved → {out}")
