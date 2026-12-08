#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 9 paket soal Bahasa Jawa Kelas 4 SD (80 soal) ke baru_jawa.json."""
import json

data = {}

# ===================================================================
# v2_Remidian : 10 PG + 5 Isian = 15 soal  (C1-C2)
# ===================================================================
data["v2_Remidian"] = [
    # 10 PG
    {"tipe":"pg","q":"Geguritan iku jinise gandra kang mentes krama nduweni endahing ...","opsi":["pangrasa","crita rakyat","dhawuh ratu","dagang koyol"],"jawaban":0,"pembahasan":"Geguritan yaiku tembung kang mentes lan krama kanthi endahing pangrasa."},
    {"tipe":"pg","q":"Sajrone nulis geguritan, guru gatra tegese ...","opsi":["gunggunge baris","panggonan baris","wilangan saben baris","lagu baris"],"jawaban":0,"pembahasan":"Guru gatra yaiku gunggung baris sajrone geguritan."},
    {"tipe":"pg","q":"Guru wilangan ing geguritan nduweni teges ...","opsi":["gunggung wanda siji baris","gunggung baris","rima baris","tema baris"],"jawaban":0,"pembahasan":"Guru wilangan yaiku gunggung wanda (suku kata) siji baris geguritan."},
    {"tipe":"pg","q":"Guru lagu ing geguritan nduweni teges ...","opsi":["pungkasan pumbarab (vokal) baris","paraboting paraga","titik tembung","panggonan baris"],"jawaban":0,"pembahasan":"Guru lagu yaiku pungkasan pumbarab (vokal) baris Geguritan."},
    {"tipe":"pg","q":"Sifat Yudhistira kang paling dhuwur yaiku ...","opsi":["ngajaba (jujur)","dhengkleng","drengki","kangaguh"],"jawaban":0,"pembahasan":"Yudhistira diciri ngajaba (jujur) lan tansah ngagem kasetyan."},
    {"tipe":"pg","q":"Sanadyan keselek Yudhistira tansah ...","opsi":["sabar","ngambek","ngambra","dendam"],"jawaban":0,"pembahasan":"Yudhistira diciri sabar sanadyan nandhang sangsara."},
    {"tipe":"pg","q":"Crita wayang Yudhistira lan Pandhawa lumrahe ngajak bocah supaya ...","opsi":["mbangun budi luhur","mbedhal wong liya","dagang koyol","abot ndhukan"],"jawaban":0,"pembahasan":"Crita wayang Yudhistira/Pandhawa wenehi piwulang budi luhur."},
    {"tipe":"pg","q":"Tradhisi Begalan ing Banyumas kalebu ...","opsi":["upacara manten","panjang yuswa","pesta kuburan","njaluk udan"],"jawaban":0,"pembahasan":"Begalan iku upacara manten khas Banyumas kang nggawa perkakas dapur."},
    {"tipe":"pg","q":"Kuwali iku perkakas dapur kanggo ...","opsi":["masak beras","nyiur beras","ngiris jangan","nrapi beras"],"jawaban":0,"pembahasan":"Kuwali yaiku perkakas kanggo masak beras ing dhasar rafging."}
    # +1 PG under
    ,{"tipe":"pg","q":"Sandhangan wulu kang dienggo aksara Jawa ngasilake swara ...","opsi":["i","u","a","e"],"jawaban":0,"pembahasan":"Sandhangan wulu (tanda garis ing dhuwur) ngasilake swara 'i'."},
    # 5 Isian
    {"tipe":"isian","q":"Sandhangan suku ing aksara Jawa ngasilake swara ....","jawaban":["u"],"pembahasan":"Sandhangan suku yaiku tanda sikil kang ngasilake swara 'u'."},
    {"tipe":"isian","q":"Sandhangan pepet ngasilake swara ....","jawaban":["e"],"pembahasan":"Sandhangan pepet (tanda pethet ing dhuwur) ngasilake swara 'e'."},
    {"tipe":"isian","q":"Panganan khas Banyumas kang digawe saka kulit singkong isi sambel jenenge ....","jawaban":["combo","combro"],"pembahasan":"Combro digawe saka adonan kulit singkong kang diisi sambel."},
    {"tipe":"isian","q":"Sifat Yudhistira yaiku jujur utawa diarani ....","jawaban":["ngajaba"],"pembahasan":"Ngajaba tegese jujur, sifat kang kudu ditiru saka Yudhistira."},
    {"tipe":"isian","q":"Alat tani kanggo ngratakake lemah nganggo kebo jenenge ....","jawaban":["luku"],"pembahasan":"Luku yaiku alat tani tradhisional kanggo ngglempungan lemah nganggo kebo."}
]

# ===================================================================
# v2_Pengayaan : 3 PG + 2 Isian = 5 soal  (C2-C3)
# ===================================================================
data["v2_Pengayaan"] = [
    {"tipe":"pg","q":"Ing geguritan, wirama tegese ...","opsi":["ritme/wirame tembung kanggo ditalokake","wanda dawa","tema crita","warna baris"],"jawaban":0,"pembahasan":"Wirama yaiku ritme/irama wacan Geguritan kang endah."},
    {"tipe":"pg","q":"Sandhangan kanggo nulis tembung 'klambi' (swara 'i' ing pungkasan) jenenge ...","opsi":["wulu","suku","taling","pepet"],"jawaban":0,"pembahasan":"Swara 'i' ing pungkasan 'klambi' ditulis sandhangan wulu."},
    {"tipe":"pg","q":"Alat tani kanggo nggaru lemah sawise dibajak jenenge ...","opsi":["garu","luku","ani-ani","pacul"],"jawaban":0,"pembahasan":"Garu yaiku alat kang dienggo nggaru (nratake) lemah sawise dibajak."},
    {"tipe":"isian","q":"Perkakas dapur kanggo njupuk banyu ing dandang jenenge ....","jawaban":["siwur"],"pembahasan":"Siwur yaiku tempurung (clapa) kanggo njupuk banyu."},
    {"tipe":"isian","q":"Panganan khas Banyumas digawe saka tempe kang dipacem jenenge ....","jawaban":["mendoan","mendo"],"pembahasan":"Mendoan digawe saka tempe kang dipacem (dipoco)."}
]

# ===================================================================
# v3_Remidian : 10 PG + 5 Isian = 15 soal  (C1-C2)
# ===================================================================
data["v3_Remidian"] = [
    {"tipe":"pg","q":"Geguritan beda karo gancaran amarga ditulis nganggo ...","opsi":["baris-baris kanthi guru gatra","krita-crita","dhawuh","paragraf"],"jawaban":0,"pembahasan":"Geguritan ditulis baris-baris kanthi guru gatra, guru wilangan lan guru lagu."},
    {"tipe":"pg","q":"Sanadyan sijine, dhadhakan sijine baris geguritan kudu nampa ...","opsi":["guru wilangan","tema sijine","warna kertas","jeneng panggung"],"jawaban":0,"pembahasan":"Sabar baris geguritan kudu nampa guru wilangan (wanda)."},
    {"tipe":"pg","q":"Bima kuwi adhi Pandhawa kang diciri ...","opsi":["watu nyali, gagah ndhugdwed","tembung alus","nyan tanpa dhuwit","pindhah"],"jawaban":0,"pembahasan":"Bima diciri gagah, ndhugdwed, lan wani nindakake gegayuhan."},
    {"tipe":"pg","q":"Arjuna ing crita wayang diciri ...","opsi":["alus banget, prigel ing prang","sraket keke","dhuwit akèh","kandha goroh"],"jawaban":0,"pembahasan":"Arjuna diciri alus lan prigel ing donya prang sarta jumeneng panembah."},
    {"tipe":"pg","q":"Pangrupak ing tradhisi Begalan Banyumas yaiku wong kang ...","opsi":["ngaturake barang ing tamu manten","masak jajan","nembang tembang","ngiket kembang"],"jawaban":0,"pembahasan":"Pangrupak yaiku wong kang ngaturake (ngaruh) barang ing tamu manten."},
    {"tipe":"pg","q":"Cething iku perkakas dapur kang dienggo ...","opsi":["nampan beras","masak beras","ngiris jangan","ngresiki rafging"],"jawaban":0,"pembahasan":"Cething yaiku tempat utawa papan kanggo nampan beras kang wis dimasak (segan)."},
    {"tipe":"pg","q":"Tembung 'sapi' yen ditulis aksara Jawa mbutuhake sandhangan ...","opsi":["taling","wulu","suku","pepet"],"jawaban":0,"pembahasan":"Swara 'a' (kanthi taling) diasilake sandhangan taling."},
    {"tipe":"pg","q":"Tembung 'tuku' yen ditulis aksara Jawa mbutuhake sandhangan ...","opsi":["suku","taling","wulu","pepet"],"jawaban":0,"pembahasan":"Swara 'u' diasilake sandhangan suku."},
    {"tipe":"pg","q":"Tata krama sekolah sing becik iku bocah kudu ...","opsi":["mikur marang guru","mlaku gumregut","nyolong jajan","ngagem sandhangan alus"],"jawaban":0,"pembahasan":"Tata krama sekolah ngajak bocah mikur lan nganggo krama ing sekolahan."},
    {"tipe":"pg","q":"Getuk kuwi panganan khas Banyumas kang digawe saka ...","opsi":["singkong kang dilembi utawa diketok","brambang","jagung pipil","tahu"],"jawaban":0,"pembahasan":"Getuk digawe saka singkong kang dilembi (diketok) banjur diwenehi gula."},
    # 5 Isian
    {"tipe":"isian","q":"Sandhangan kang ngasilake swara 'i' jenenge sandhangan ....","jawaban":["wulu"],"pembahasan":"Sandhangan wulu (tanda garis ing dhuwur) ngasilake swara 'i'."},
    {"tipe":"isian","q":"Mendoan iku panganan khas Banyumas digawe saka ... lan dipacem.","jawaban":["tempe"],"pembahasan":"Mendoan digawe saka tempe kang dipacem (dipoco)."},
    {"tipe":"isian","q":"Perkakas dapur kanggo masak beras jenenge ....","jawaban":["kuwali"],"pembahasan":"Kuwali yaiku wadhah kanggo masak beras."},
    {"tipe":"isian","q":"Yudhistira diciri sabar, jujur lan ....","jawaban":["bijaksana"],"pembahasan":"Saliyane sabar lan jujur, Yudhistira uga bijaksana."},
    {"tipe":"isian","q":"Permainan rakyat kanggo rebutan pemain siji-sijine dikenal jeneng ....","jawaban":["benteng","bentengan"],"pembahasan":"Bentengan yaiku permainan rakyat kanggo rebutan pemain siji-sijine."}
]

# ===================================================================
# v3_Pengayaan : 3 PG + 2 Isian = 5 soal  (C2-C3)
# ===================================================================
data["v3_Pengayaan"] = [
    {"tipe":"pg","q":"Pamulihing budi luhur ing tradhisi Begalan yaiku ...","opsi":["weneh wewarah budi becik","dhuwit","penjahit","banter"],"jawaban":0,"pembahasan":"Begalan wenehi piwulang budi luhur lumantar pangrupak kang ngandika endah."},
    {"tipe":"pg","q":"Alat kanggo ngeruk lemah supaya rata jenenge ...","opsi":["garu","luku","ani-ani","singkal"],"jawaban":0,"pembahasan":"Garu yaiku alat kang dienggo kebo kanggo ngeruk lan nratake lemah."},
    {"tipe":"pg","q":"Tembung 'tas' yen ditulis aksara Jawa mbutuhake sandhangan ...","opsi":["taling","wulu","suku","pepet"],"jawaban":0,"pembahasan":"Swara 'a' ing pungkasan 'tas' diasilake sandhangan taling."},
    {"tipe":"isian","q":"Perkakas dapur kanggo ngudhak jajan/bubur jenenge ....","jawaban":["irus"],"pembahasan":"Irus yaiku prabot kanggo ngudhak panganan kaya sambel lan bubur."},
    {"tipe":"isian","q":"Sifat Pandhawa kang kudu ditiru saka Yudhistira yaiku jujur utawa ....","jawaban":["ngajaba"],"pembahasan":"Ngajaba tegese jujur, sifat utama Yudhistira."}
]

# ===================================================================
# PR1 : 5 PG + 3 Isian = 8 soal (mixed)
# ===================================================================
data["PR1"] = [
    {"tipe":"pg","q":"Geguritan digawe baris-baris kanthi endahing pangrasa, iku kalebu jinise ...","opsi":["gandra","crita rakyat","paribasan","tembang rakyat"],"jawaban":0,"pembahasan":"Geguritan iku jinise gandra kang mentes krama lan endahing pangrasa."},
    {"tipe":"pg","q":"Guru gatra tegese ...","opsi":["gunggung baris","gunggung wanda","pungkasan vokal","panggonan baris"],"jawaban":0,"pembahasan":"Guru gatra yaiku gunggung baris ing geguritan."},
    {"tipe":"pg","q":"Sandhangan kanggo ngasilake swara 'a' jenenge ...","opsi":["taling","wulu","suku","pepet"],"jawaban":0,"pembahasan":"Sandhangan taling ngasilake swara 'a'."},
    {"tipe":"pg","q":"Yudhistira diciri jujur, sabar lan ...","opsi":["bijaksana","sangu","denjing","hina"],"jawaban":0,"pembahasan":"Saliyane jujur lan sabar, Yudhistira uga bijaksana."},
    {"tipe":"pg","q":"Combro digawe saka bahan dhasar ...","opsi":["kulit singkong","jagung pipil","gandum","tahu"],"jawaban":0,"pembahasan":"Combro digawe saka adonan kulit singkong kang diisi sambel."},
    {"tipe":"isian","q":"Sandhangan wulu ngasilake swara ....","jawaban":["i"],"pembahasan":"Sandhangan wulu yaiku tanda kanggo swara 'i'."},
    {"tipe":"isian","q":"Perkakas dapur kanggo ngisi banyu saka tilepan jenenge ....","jawaban":["siwur"],"pembahasan":"Siwur yaiku tempurung kanggo njupuk banyu."},
    {"tipe":"isian","q":"Alat tani kanggo mbajak lemah jenenge ....","jawaban":["luku","singkal"],"pembahasan":"Luku utawa singkal yaiku alat kanggo mbajak."}
]

# ===================================================================
# PR2 : 5 PG + 3 Isian = 8 soal (mixed)
# ===================================================================
data["PR2"] = [
    {"tipe":"pg","q":"Guru lagu ing geguritan yaiku pungkasan ...","opsi":["pumbarab (vokal) baris","wanda baris","baris","paraga"],"jawaban":0,"pembahasan":"Guru lagu mratelak pungkasan pumbarab (vokal) baris Geguritan."},
    {"tipe":"pg","q":"Wirama ing geguritan yaiku ...","opsi":["ritme kanggo ditalokake","pamilihan tembung","pamirahe paraga","gunggung baris"],"jawaban":0,"pembahasan":"Wirama yaiku ritme/irama kanggo mbedani endahing wacan."},
    {"tipe":"pg","q":"Crita wayang Bima ngajak bocah supaya ...","opsi":["wani mbangun kebecikan","janji goroh","nyolong dhuwit","mlaku goroh"],"jawaban":0,"pembahasan":"Crita wayang Bima ngajak bocah wani nindakake kabecikan."},
    {"tipe":"pg","q":"Cething iku perkakas dapur kanggo ...","opsi":["nampan segan/beras","masak beras","ngiris sayur","ngresiki"],"jawaban":0,"pembahasan":"Cething yaiku papan kanggo nampan segan utawa beras."},
    {"tipe":"pg","q":"Alat tani kanggo mbajak ngecrahake lemah jenenge ...","opsi":["singkal","ani-ani","garu","pacul"],"jawaban":0,"pembahasan":"Singkal yaiku alat kang dienggo mbajak ngecrahake lemah."},
    {"tipe":"isian","q":"Sandhangan suku ngasilake swara ....","jawaban":["u"],"pembahasan":"Sandhangan suku ngasilake swara 'u'."},
    {"tipe":"isian","q":"Panganan khas Banyumas digawe saka tempe dipacem jenenge ....","jawaban":["mendoan","mendo"],"pembahasan":"Mendoan yaiku tempe kang dipacem lan digoreng setengah mateng."},
    {"tipe":"isian","q":"Sifat Yudhistira yaiku jujur, sabar, lan ....","jawaban":["bijaksana"],"pembahasan":"Yudhistira diciri jujur (ngajaba), sabar, lan bijaksana."}
]

# ===================================================================
# PR3 : 5 PG + 3 Isian = 8 soal (mixed)
# ===================================================================
data["PR3"] = [
    {"tipe":"pg","q":"Guru wilangan tegese ...","opsi":["gunggung wanda saben baris","gunggung baris","pungkasan vokal","pamirahe paraga"],"jawaban":0,"pembahasan":"Guru wilangan yaiku gunggung wanda (suku kata) saben baris."},
    {"tipe":"pg","q":"Yen bocah maca geguritan banjur ngrasa sedhih, iku bukti anane ... ing tembung.","opsi":["wirasa","guru gatra","wanda","panggonan"],"jawaban":0,"pembahasan":"Wirasa yaiku rasa kang metu saka srana wacan tembung geguritan."},
    {"tipe":"pg","q":"Bocah kang nulis geguritan milih tembung krama lan mentes, iku nuduhake pahaming ...","opsi":["wirabasa","guru gatra","wanda","panggonan"],"jawaban":0,"pembahasan":"Wirabasa yaiku pilihan lan susunaning tembung kang mentes krama."},
    {"tipe":"pg","q":"Permainan rakyat kanggo rebutan pemain jenenge ...","opsi":["bentengan","lilingan","yoyo","merang"],"jawaban":0,"pembahasan":"Bentengan yaiku permainan rakyat kanggo rebutan pemain siji-sijine."},
    {"tipe":"pg","q":"Alat tani kanggo nggaru (nratake) lemah jenenge ...","opsi":["garu","luku","ani-ani","pacul"],"jawaban":0,"pembahasan":"Garu yaiku alat kanggo nggaru (nratake) lemah sawise dibajak."},
    {"tipe":"isian","q":"Sandhangan kang wujude pethet ing dhuwur aksara ngasilake swara ....","jawaban":["e"],"pembahasan":"Sandhangan pepet (tanda pethet) ngasilake swara 'e'."},
    {"tipe":"isian","q":"Irus dienggo wong tuwa kanggo ....","jawaban":["ngudhak","nguduk","ngudhak panganan"],"pembahasan":"Irus yaiku prabot dapur kanggo ngudhak panganan kaya sambel."},
    {"tipe":"isian","q":"Getuk digawe saka ....","jawaban":["singkong"],"pembahasan":"Getuk digawe saka singkong kang dilembi (diketok)."}
]

# ===================================================================
# PR4 : 5 PG + 3 Isian = 8 soal (mixed)
# ===================================================================
data["PR4"] = [
    {"tipe":"pg","q":"Begalan iku tradhisi khas Banyumas kang magepokan karo ...","opsi":["upacara manten","panen padi","lembar","temu boco"],"jawaban":0,"pembahasan":"Begalan iku upacara manten kang nggawa perkakas dapur khas Banyumas."},
    {"tipe":"pg","q":"Pangrupak ing Begalan yaiku wong kang ...","opsi":["ngaturake barang ing tamu","masak","nembang","ngiket kembang"],"jawaban":0,"pembahasan":"Pangrupak yaiku wong kang ngaturake (ngaruh) barang ing tamu manten."},
    {"tipe":"pg","q":"Siwur iku perkakas dapur kang dienggo ...","opsi":["ngisi banyu","masak beras","ngiris jangan","ngudhak sambel"],"jawaban":0,"pembahasan":"Siwur yaiku tempurung kanggo njupuk/nambah banyu."},
    {"tipe":"pg","q":"Tata krama ing sekolah ngajak bocah kanggo ...","opsi":["mikur marang guru lan kanca","mlaku goroh","nyolong jajan","abot ndhukan"],"jawaban":0,"pembahasan":"Tata krama ngajak bocah mikur marang guru lan kanca."},
    {"tipe":"pg","q":"Tembung 'tiri' yen ditulis aksara Jawa mbutuhake sandhangan ...","opsi":["wulu","suku","taling","pepet"],"jawaban":0,"pembahasan":"Swara 'i' ing tembung 'tiri' diasilake sandhangan wulu."},
    {"tipe":"isian","q":"Sandhangan taling ngasilake swara ....","jawaban":["a"],"pembahasan":"Sandhangan taling ngasilake swara 'a'."},
    {"tipe":"isian","q":"Pacul yaiku alat tani kanggo ....","jawaban":["nggali","ndhudhuk"],"pembahasan":"Pacul yaiku alat kanggo nggali utawa ndhudhuk lemah."},
    {"tipe":"isian","q":"Combo digawe saka bahan ....","jawaban":["singkong","kulit singkong"],"pembahasan":"Combro digawe saka kulit singkong kang diisi sambel."}
]

# ===================================================================
# PR5 : 5 PG + 3 Isian = 8 soal (mixed)
# ===================================================================
data["PR5"] = [
    {"tipe":"pg","q":"Pandhawa cacahé ... sadulur.","opsi":["lima","telu","papat","rolas"],"jawaban":0,"pembahasan":"Pandhawa iku cacahé lima: Yudhistira, Bima, Arjuna, Nakula, lan Sadewa."},
    {"tipe":"pg","q":"Ing permainan bentengan, pemain bakal dianggep kalah yen ...","opsi":["dikepruk/dipicuk wong saka pihak musuh","mlaku alon","nemoni kanca","banter"],"jawaban":0,"pembahasan":"Pemain kalah yen disentuh/dipicuk pemain musuh ing basa bentengan."},
    {"tipe":"pg","q":"Mendoan iku panganan khas Banyumas kang digawe saka ...","opsi":["tempe kang dipacem","kulit singkong","tahu","jagung pipil"],"jawaban":0,"pembahasan":"Mendoan digawe saka tempe kang dipacem (dipoco) banjur digoreng."},
    {"tipe":"pg","q":"Crita wayang Arjuna ngajak bocah supaya ...","opsi":["alus banget lan prigel ngembat","bodho nglakoni","denjing","kandha goroh"],"jawaban":0,"pembahasan":"Crita wayang Arjuna ngajak bocah alus lan prigel ngembat kabecikan."},
    {"tipe":"pg","q":"Ani-ani yaiku alat kanggo ...","opsi":["mutus/menyèni pari","mbajak lemah","ngiris singkong","nyiur beras"],"jawaban":0,"pembahasan":"Ani-ani yaiku alat kanggo mutus/menyèni pari saka bulune."},
    {"tipe":"isian","q":"Pandhawa lima yaiku Yudhistira, Bima, Arjuna, Nakula, lan ....","jawaban":["Sadewa"],"pembahasan":"Sadewa iku adhi pungkasan Pandhawa."},
    {"tipe":"isian","q":"Sandhangan wulu ing tembung 'rampi' ngasilake swara ....","jawaban":["i"],"pembahasan":"Sandhangan wulu ing 'rampi' ngasilake swara 'i'."},
    {"tipe":"isian","q":"Pangrupak ngasihi piwulang budi ....","jawaban":["luhur"],"pembahasan":"Pangrupak maringi piwulang budi luhur ing tamu manten."}
]

# ====== WRITE ======
out_path = "/home/z/my-project/scripts/data/baru_jawa.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

print("Written:", out_path)
for pk in data:
    pg = sum(1 for s in data[pk] if s['tipe']=='pg')
    isian = sum(1 for s in data[pk] if s['tipe']=='isian')
    print(f"  {pk}: {pg}PG + {isian}Isian = {len(data[pk])} soal")
print("TOTAL:", sum(len(d) for d in data.values()))
