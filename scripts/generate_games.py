#!/usr/bin/env python3
"""Generator 8 game interaktif HTML self-contained untuk portal SD Kelas 4.
Tiap game: Kuis Kilat (pilihan ganda + timer + nyawa + combo + sound + bintang).
Tema warna & soal berbeda per mapel. Self-contained (inline CSS+JS), mobile-friendly.
Output: /home/z/my-project/github_repo/public/game-<mapel>.html
"""
from pathlib import Path

OUT_DIR = Path("/home/z/my-project/github_repo/public")

# Tema warna per mapel (primary, soft bg, accent)
TEMA = {
    "matematika":   {"nama":"Petualangan Bilangan","warna":"#0f5132","soft":"#ecfdf5","icon":"📐"},
    "b_indonesia":  {"nama":"Tebak Kosakata","warna":"#1d4ed8","soft":"#eff6ff","icon":"📚"},
    "b_inggris":    {"nama":"Word Quest","warna":"#7c2d12","soft":"#fff7ed","icon":"🔤"},
    "ipas":         {"nama":"Petualang Alam","warna":"#065f46","soft":"#ecfdf5","icon":"🌱"},
    "pancasila":     {"nama":"Garuda Pancasila","warna":"#b45309","soft":"#fffbeb","icon":"🦅"},
    "b_jawa":        {"nama":"Aksara Jawa","warna":"#7e22ce","soft":"#faf5ff","icon":"🪯"},
    "seni_rupa":    {"nama":"Pelangi Seni","warna":"#be185d","soft":"#fdf2f8","icon":"🎨"},
    "b_banyumas":   {"nama":"Banyumasan Kuis","warna":"#15803d","soft":"#f0fdf4","icon":"🍛"},
}

# Soal per mapel (10 soal, pilihan ganda). Relevan dgn materi kelas 4 SAS 1.
SOAL = {
  "matematika": [
    {"q":"Hasil dari 234 × 3 adalah ...","o":["602","702","802","712"],"a":1},
    {"q":"Angka 3 pada bilangan 8.395 menempati nilai tempat ...","o":["Satuan","Puluhan","Ratusan","Ribuan"],"a":2},
    {"q":"Himpunan faktor dari 12 adalah ...","o":["{1,2,3,4,6,12}","{1,2,3,4,5,12}","{1,3,6,12}","{2,4,6,12}"],"a":0},
    {"q":"Kelipatan 5 yang pertama adalah ...","o":["5,10,15,20","5,15,25,35","10,20,30,40","5,10,20,40"],"a":0},
    {"q":"Pecahan senilai dengan 1/2 adalah ...","o":["2/3","2/4","3/5","1/3"],"a":1},
    {"q":"Desimal 0,25 sama dengan pecahan ...","o":["1/2","1/4","1/5","1/3"],"a":1},
    {"q":"40% sama dengan ...","o":["0,04","0,4","4,0","0,44"],"a":1},
    {"q":"Pola naik 5,10,15,20,... suku ke-7 adalah ...","o":["30","35","40","45"],"a":1},
    {"q":"Dekomposisi 5.382 yang benar adalah ...","o":["5+3+8+2","5000+300+80+2","500+30+8+2","5+300+80+2"],"a":1},
    {"q":"36 kue dibagi rata ke 6 anak, tiap anak dapat ...","o":["4","5","6","7"],"a":2},
  ],
  "b_indonesia": [
    {"q":"Sinonim dari 'pintar' adalah ...","o":["bodoh","cerdas","malas","lelah"],"a":1},
    {"q":"Antonim dari 'tinggi' adalah ...","o":["rendah","besar","luas","panjang"],"a":0},
    {"q":"Kalimat 'Ibu memasak nasi' termasuk kalimat ...","o":["tanya","berita","perintah","seru"],"a":1},
    {"q":"Pokok kalimat dalam 'Adik bermain bola di lapangan' adalah ...","o":["Adik","bermain","bola","lapangan"],"a":0},
    {"q":"Tanda baca akhir kalimat tanya adalah ...","o":[".","?","!",","],"a":1},
    {"q":"Kata 'membaca' adalah contoh kata ...","o":["benda","kerja","sifat","bilangan"],"a":1},
    {"q":"Kalimat 'Tutuplah pintu itu!' termasuk kalimat ...","o":["tanya","berita","perintah","seru"],"a":2},
    {"q":"Synonym dari 'ramah' adalah ...","o":["jahat","bersahabat","kasar","diam"],"a":1},
    {"q":"Kata ulang 'kupu-kupu' bermakna ...","o":["banyak","satu","mirip","berbeda"],"a":1},
    {"q":"Kalimat 'Bunga mawar sangat harum' predikatnya adalah ...","o":["Bunga","mawar","sangat","harum"],"a":3},
  ],
  "b_inggris": [
    {"q":"What is 'meja' in English?","o":["chair","table","door","book"],"a":1},
    {"q":"The opposite of 'big' is ...","o":["small","tall","long","short"],"a":0},
    {"q":"'I ___ a student.' Isi yang benar ...","o":["am","is","are","be"],"a":0},
    {"q":"'Buku' in English is ...","o":["pen","book","bag","pencil"],"a":1},
    {"q":"What is 'makan' in English?","o":["drink","eat","read","write"],"a":1},
    {"q":"'She ___ my sister.' Isi yang benar ...","o":["am","is","are","be"],"a":1},
    {"q":"Days in a week are ...","o":["5","6","7","8"],"a":2},
    {"q":"What is 'sekolah' in English?","o":["school","house","class","office"],"a":0},
    {"q":"'They ___ friends.' Isi yang benar ...","o":["am","is","are","be"],"a":2},
    {"q":"What is 'merah' in English?","o":["blue","red","green","yellow"],"a":1},
  ],
  "ipas": [
    {"q":"Tumbuhan membuat makanan melalui proses ...","o":["respirasi","fotosintesis","transpirasi","digesti"],"a":1},
    {"q":"Hewan yang memakan tumbuhan saja disebut ...","o":["karnivora","herbivora","omnivora","insektivora"],"a":1},
    {"q":"Bagian tumbuhan yang menyerap air adalah ...","o":["daun","akar","batang","bunga"],"a":1},
    {"q":"Siklus hidup kupu-kupu yang benar ...","o":["telur-ngengat-larva-pupa","telur-larva-pupa-ngengat","larva-telur-pupa-ngengat","pupa-telur-larva-ngengat"],"a":1},
    {"q":"Hewan berkembang biak dengan bertelur, kecuali ...","o":["ayam","bebek","kucing","penyu"],"a":2},
    {"q":"Tumbuhan bernapas melalui ...","o":["akar","daun","bunga","buah"],"a":1},
    {"q":"Contoh hewan karnivora adalah ...","o":["sapi","harimau","kambing","kelinci"],"a":1},
    {"q":"Sinar matahari membantu tumbuhan untuk ...","o":["fotosintesis","respirasi","transpirasi","reproduksi"],"a":0},
    {"q":"Bagian bunga berfungsi untuk ...","o":["respirasi","reproduksi","penyerapan","pengangkutan"],"a":1},
    {"q":"Perubahan wujud benda padat ke cair disebut ...","o":["menyublim","membeku","mencair","menguap"],"a":2},
  ],
  "pancasila": [
    {"q":"Lambang sila pertama Pancasila adalah ...","o":["bintang","rantai","pohon","padi"],"a":0},
    {"q":"Pohon beringin melambangkan sila ke-...","o":["1","2","3","4"],"a":2},
    {"q":"'Kemanusiaan yang adil dan beradab' adalah sila ke-...","o":["1","2","3","4"],"a":1},
    {"q":"Kepala banteng melambangkan sila ke-4 yang berarti ...","o":["ketuhanan","permusyawaratan","keadilan sosial","kemanusiaan"],"a":1},
    {"q":"Sila kelima Pancasila berbunyi ...","o":["Ketuhanan","Kemanusiaan","Persatuan","Keadilan Sosial bagi Seluruh Rakyat Indonesia"],"a":3},
    {"q":"Rantai melambangkan ...","o":["persatuan","keadilan","demokrasi","ketuhanan"],"a":0},
    {"q":"Padi dan kapas melambangkan sila ke-5 yang berarti ...","o":["kemakmuran/keadilan","persatuan","demokrasi","kemanusiaan"],"a":0},
    {"q":"Bintang melambangkan sila pertama yaitu ...","o":["Ketuhanan Yang Maha Esa","Kemanusiaan","Persatuan","Demokrasi"],"a":0},
    {"q":"Jumlah sila Pancasila ada ...","o":["3","4","5","6"],"a":2},
    {"q":"Sila ketiga Pancasila berbunyi ...","o":["Persatuan Indonesia","Ketuhanan","Kemanusiaan","Keadilan"],"a":0},
  ],
  "b_jawa": [
    {"q":"'Pramila' ing Basa Jawa tegese ...","o":["anggota kelas","ketua kelas","guru","murid"],"a":1},
    {"q":"'Ngasuh' ing Basa Jawa tegese ...","o":["mengajar","bermain","membaca","menulis"],"a":0},
    {"q":"Undha usuk (tatakrama) marang guru yaiku ...","o":["sungkan","dhemen","ewa","gumun"],"a":0},
    {"q":"'Sowan' tegese ...","o":["dateng","sumangga","nuwun","maturnuwun"],"a":0},
    {"q":"Unggah-ungguh basa sing paling dhuwur yaiku ...","o":["krama inggil","ngoko","krama","madya"],"a":0},
    {"q":"'Arep tindak ngendi?' tegese basa Indonesia ...","o":["Mau ke mana?","Akan ke mana?","Sudah makan?","Siapa namamu?"],"a":1},
    {"q":"'Matur nuwun' tegese ...","o":["maaf","terima kasih","selamat pagi","sampai jumpa"],"a":1},
    {"q":"'Nuwun sewu' digunakake kanggo ...","o":["ngucap","nyuwun","matur","nyuwun","nyuwun pangapunten"],"a":3},
    {"q":"Aksara Jawa 'na' ditulis ...","o":["ꦤ","ꦚ","ꦟ","ꦝ"],"a":0},
    {"q":"'Kula' ing Basa Jawa tegese basa Indonesia ...","o":["kamu","dia","saya","kita"],"a":2},
  ],
  "seni_rupa": [
    {"q":"Warna primer (dasar) adalah ...","o":["merah, kuning, biru","merah, hijau, biru","kuning, hijau, ungu","merah, jingga, ungu"],"a":0},
    {"q":"Campuran merah + kuning menghasilkan warna ...","o":["hijau","ungu","jingga (oranye)","biru"],"a":2},
    {"q":"Campuran biru + kuning menghasilkan warna ...","o":["hijau","ungu","oranye","merah"],"a":0},
    {"q":"Warna sekunder adalah ...","o":["merah, kuning, biru","hijau, oranye, ungu","putih, hitam, abu","merah, hijau, biru"],"a":1},
    {"q":"Alat melukis yang menggunakan cat minyak adalah ...","o":["kuas","pensil","spidol","kapur"],"a":0},
    {"q":"Teknik melukis dengan sapuan warna datar disebut ...","o":["arsir","ploak","block (datar)","pointilisme"],"a":2},
    {"q":"Warna yang menyatakan kesan hangat adalah ...","o":["biru, hijau","merah, kuning, jingga","ungu, biru","hitam, putih"],"a":1},
    {"q":"Warna yang menyatakan kesan sejuk adalah ...","o":["merah, jingga","biru, hijau, ungu","kuning, oranye","hitam, abu"],"a":1},
    {"q":"Karya seni rupa dua dimensi contohnya ...","o":["lukisan","patung","keramik","patung kayu"],"a":0},
    {"q":"Karya seni rupa tiga dimensi contohnya ...","o":["lukisan","gambar","patung","poster"],"a":2},
  ],
  "b_banyumas": [
    {"q":"Combro dibuat dari bahan dasar ...","o":["tempe","singkong","ubi","jagung"],"a":1},
    {"q":"Mendoan terbuat dari ... dibalut tepung lalu digoreng setengah matang.","o":["tempe","tahu","singkong","jagung"],"a":0},
    {"q":"Permainan tradisional Banyumas dengan 2 regu & markas disebut ...","o":["bentengan","gobak sodor","congklak","engklek"],"a":0},
    {"q":"Jumlah pemain Bentengan biasanya ...","o":["2-4 orang","8-12 orang","4-6 orang","15-20 orang"],"a":1},
    {"q":"Kesenian tradisi Banyumas berhubungan dgn upacara perkawinan disebut ...","o":["bengok","begalan","ebeg","calung"],"a":1},
    {"q":"Tokoh pemeran dalam kesenian Begalan disebut ...","o":["pak glamet","pak bangsok","pak uwo","panjak"],"a":1},
    {"q":"Ilir (pengayak) dalam Begalan melambangkan ...","o":["ketenangan","kesabaran","kekuatan","kemakmuran"],"a":0},
    {"q":"Tampah dalam Begalan melambangkan ...","o":["ketenangan","kesabaran","kekuatan","kemakmuran"],"a":1},
    {"q":"Alat pertanian untuk membajak sawah disebut ...","o":["luku","ani-ani","garu","arit"],"a":0},
    {"q":"Alat untuk memotong padi saat panen adalah ...","o":["luku","ani-ani","cangkul","arit"],"a":1},
  ],
}

# Logo SD (pakai yang sudah ada di repo)
LOGO = "/logo-sd-512.png"

TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{nama} — Game Kelas 4 SD Negeri 1 Tinggarjaya</title>
<link rel="icon" type="image/png" href="/logo-sd-256.png">
<style>
:root{{--warna:{warna};--soft:{soft};--ijo:#0f5132}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Plus Jakarta Sans',-apple-system,sans-serif;background:linear-gradient(135deg,#faf9f6,#f3f1ec);color:#18181b;min-height:100vh;padding:16px;-webkit-font-smoothing:antialiased}}
.top{{display:flex;align-items:center;gap:12px;max-width:720px;margin:0 auto 18px;text-decoration:none;color:#18181b}}
.top img{{width:42px;height:42px;border-radius:10px;object-fit:contain;background:#fff;border:1px solid #e4e4e7}}
.top strong{{display:block;font-size:.95rem;font-weight:700}}
.top span{{font-size:.78rem;color:#71717a}}
.wrap{{max-width:720px;margin:0 auto;background:#fff;border:1px solid #e4e4e7;border-radius:20px;overflow:hidden;box-shadow:0 20px 50px -20px rgba(0,0,0,.08)}}
.head{{background:linear-gradient(135deg,{warna},{warna}dd);color:#fff;padding:24px 20px;text-align:center}}
.head h1{{font-size:clamp(1.3rem,5vw,1.9rem);font-weight:800;letter-spacing:-.01em}}
.head p{{font-size:.88rem;opacity:.92;margin-top:6px}}
.head .icon{{font-size:2.4rem;display:block;margin-bottom:8px}}
.body{{padding:20px}}
.hud{{display:flex;justify-content:space-between;align-items:center;background:{soft};border:1px solid #e4e4e7;border-radius:12px;padding:12px 16px;margin-bottom:18px;font-weight:700;font-size:.9rem;flex-wrap:wrap;gap:8px}}
.hud .h{{display:flex;align-items:center;gap:6px}}
.hud .ny{{letter-spacing:2px}}
.hud .timer{{color:{warna};font-variant-numeric:tabular-nums}}
.bar{{height:6px;background:#e4e4e7;border-radius:3px;overflow:hidden;margin-bottom:18px}}
.bar>div{{height:100%;background:{warna};transition:width .2s linear;width:100%}}
.q{{font-size:clamp(1.1rem,4vw,1.4rem);font-weight:700;line-height:1.35;margin-bottom:18px;text-align:center}}
.opts{{display:grid;gap:10px}}
.opt{{background:#fff;border:2px solid #e4e4e7;border-radius:12px;padding:14px 16px;font-size:1rem;font-weight:600;cursor:pointer;transition:all .15s;text-align:left;font-family:inherit;color:#18181b}}
.opt:hover:not(.dis){{border-color:{warna};background:{soft};transform:translateY(-1px)}}
.opt.benar{{border-color:#10b981;background:#ecfdf5;color:#065f46}}
.opt.salah{{border-color:#ef4444;background:#fef2f2;color:#991b1b}}
.opt.dis{{cursor:default;opacity:.6}}
.fb{{text-align:center;font-weight:700;font-size:1rem;margin:14px 0;min-height:24px}}
.fb.ok{{color:#065f46}}.fb.no{{color:#991b1b}}
.foot{{text-align:center;padding:14px;border-top:1px solid #e4e4e7;font-size:.8rem;color:#71717a}}
.start,.next,.ulang{{display:block;width:100%;background:{warna};color:#fff;border:none;border-radius:12px;padding:14px;font-size:1.05rem;font-weight:700;cursor:pointer;font-family:inherit;margin-top:8px;transition:background .15s}}
.start:hover,.next:hover,.ulang:hover{{background:{warna}cc}}
.hasil{{text-align:center;padding:20px 10px}}
.hasil .star{{font-size:2.6rem;letter-spacing:4px;margin-bottom:10px}}
.hasil h2{{font-size:1.5rem;margin-bottom:6px;color:{warna}}}
.hasil p{{color:#52525b;margin-bottom:16px}}
.hasil .skor{{font-size:1.1rem;font-weight:700;margin-bottom:16px}}
.hasil .ulang{{max-width:280px;margin:0 auto}}
.hidden{{display:none}}
@media(max-width:480px){{.hud{{font-size:.82rem}}.opts{{gap:8px}}.opt{{padding:12px 14px;font-size:.95rem}}}}
</style>
</head>
<body>
<a href="/portal.html" class="top">
  <img src="{logo}" alt="Logo SD">
  <div><strong>Ruang Belajar Pak Topo</strong><span>SD Negeri 1 Tinggarjaya · Kelas 4</span></div>
</a>
<div class="wrap">
  <div class="head">
    <span class="icon">{icon}</span>
    <h1>{nama}</h1>
    <p>Game interaktif materi {label} · Kumpulkan bintang!</p>
  </div>
  <div class="body">
    <!-- START -->
    <div id="screen-start">
      <div style="text-align:center;padding:16px 0">
        <div style="font-size:3rem;margin-bottom:10px">{icon}</div>
        <h2 style="font-size:1.3rem;margin-bottom:8px;color:{warna}">Cara Main</h2>
        <p style="color:#52525b;margin-bottom:6px">✦ 10 soal pilihan ganda</p>
        <p style="color:#52525b;margin-bottom:6px">✦ Tiap soal 20 detik</p>
        <p style="color:#52525b;margin-bottom:6px">✦ 3 nyawa — salah 3x game over</p>
        <p style="color:#52525b;margin-bottom:18px">✦ Combo berturut-turut dapat bonus!</p>
      </div>
      <button class="start" onclick="mulai()">Mulai Bermain!</button>
    </div>
    <!-- GAME -->
    <div id="screen-game" class="hidden">
      <div class="hud">
        <div class="h">Soal <span id="qnum">1</span>/10</div>
        <div class="h ny" id="lives">❤❤❤</div>
        <div class="h">Skor: <span id="skor">0</span></div>
        <div class="h timer">⏱ <span id="timer">20</span>s</div>
      </div>
      <div class="bar"><div id="bar"></div></div>
      <div class="q" id="q"></div>
      <div class="opts" id="opts"></div>
      <div class="fb" id="fb"></div>
    </div>
    <!-- HASIL -->
    <div id="screen-hasil" class="hidden">
      <div class="hasil">
        <div class="star" id="bintang">⭐</div>
        <h2 id="judul-hasil">Selesai!</h2>
        <p id="sub-hasil">Kerja bagus, Ananda!</p>
        <div class="skor" id="skor-akhir">Skor: 0 · Benar: 0/10</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center">
          <button class="ulang" onclick="mulai()">Main Lagi</button>
          <a href="/portal.html" class="ulang" style="background:#fff;border:2px solid {warna};color:{warna};text-decoration:none">Kembali ke Portal</a>
        </div>
      </div>
    </div>
  </div>
  <div class="foot">Game Edukasi {label} · SD Negeri 1 Tinggarjaya · dibuat untuk pembelajaran siswa kelas 4</div>
</div>
<script>
const SOAL = {soal_json};
const TOTAL = SOAL.length;
let idx=0, skor=0, nyawa=3, combo=0, timer=null, waktu=20, lock=false;
function beep(f,ms){{try{{const c=new(AudioContext||webkitAudioContext)();const o=c.createOscillator(),g=c.createGain();o.connect(g);g.connect(c.destination);o.frequency.value=f;o.type='sine';g.gain.setValueAtTime(.15,c.currentTime);g.gain.exponentialRampToValueAtTime(.001,c.currentTime+ms/1000);o.start();o.stop(c.currentTime+ms/1000)}}catch(e){{}}}}
function mulai(){{idx=0;skor=0;nyawa=3;combo=0;document.getElementById('screen-start').classList.add('hidden');document.getElementById('screen-hasil').classList.add('hidden');document.getElementById('screen-game').classList.remove('hidden');tampil()}}
function tampil(){{lock=false;document.getElementById('fb').textContent='';document.getElementById('fb').className='fb';if(idx>=TOTAL){{selesai();return}}
  const s=SOAL[idx];document.getElementById('qnum').textContent=idx+1;document.getElementById('skor').textContent=skor;document.getElementById('lives').textContent='❤'.repeat(nyawa)+'🖤'.repeat(3-nyawa);document.getElementById('q').textContent=s.q;
  const o=document.getElementById('opts');o.innerHTML='';s.o.forEach((t,i)=>{{const b=document.createElement('button');b.className='opt';b.textContent=t;b.onclick=()=>jawab(i,b);o.appendChild(b)}});
  waktu=20;document.getElementById('timer').textContent=waktu;document.getElementById('bar').style.width='100%';if(timer)clearInterval(timer);timer=setInterval(()=>{{waktu--;document.getElementById('timer').textContent=waktu;document.getElementById('bar').style.width=(waktu/20*100)+'%';if(waktu<=0){{clearInterval(timer);jawab(-1,null)}}}},1000)}}
function jawab(i,btn){{if(lock)return;lock=true;if(timer)clearInterval(timer);
  const s=SOAL[idx];const semua=document.querySelectorAll('.opt');
  semua.forEach(b=>b.classList.add('dis'));
  if(i===s.a){{btn.classList.add('benar');combo++;const bonus=Math.min(combo*5,20);skor+=10+bonus;beep(660,120);setTimeout(()=>beep(880,120),120);document.getElementById('fb').textContent=bonus>0?'✓ Benar! +'+(10+bonus)+' (combo '+combo+'x)':'✓ Benar! +10';document.getElementById('fb').className='fb ok'}}
  else{{if(btn)btn.classList.add('salah');semua[s.a].classList.add('benar');nyawa--;combo=0;beep(180,250);document.getElementById('fb').textContent=i<0?'⏰ Waktu habis!':'✗ Kurang tepat';document.getElementById('fb').className='fb no'}}
  document.getElementById('skor').textContent=skor;document.getElementById('lives').textContent='❤'.repeat(Math.max(0,nyawa))+'🖤'.repeat(3-Math.max(0,nyawa));
  setTimeout(()=>{{if(nyawa<=0){{selesai(true)}}else{{idx++;tampil()}}}},1300)}}
function selesai(kalah){{if(timer)clearInterval(timer);document.getElementById('screen-game').classList.add('hidden');const h=document.getElementById('screen-hasil');h.classList.remove('hidden');
  const benar=Math.round(skor/10);const maks=TOTAL*10+20;const persen=Math.round(skor/maks*100);
  let star,ttl,sub;
  if(kalah){{star='💔';ttl='Yah, Nyawa Habis!';sub='Jangan menyerah, coba lagi ya, Ananda!'}}
  else if(persen>=85){{star='⭐⭐⭐';ttl='Luar Biasa!';sub='Ananda jago sekali! Pertahankan!'}}
  else if(persen>=60){{star='⭐⭐';ttl='Bagus!';sub='Sedikit lagi menuju sempurna!'}}
  else{{star='⭐';ttl='Tetap Semangat!';sub='Belajar lagi yuk, Ananda pasti bisa!'}}
  document.getElementById('bintang').textContent=star;document.getElementById('judul-hasil').textContent=ttl;document.getElementById('sub-hasil').textContent=sub;document.getElementById('skor-akhir').textContent='Skor: '+skor+' · Benar: '+benar+'/'+TOTAL+' ('+persen+'%)';beep(523,150);setTimeout(()=>beep(659,150),150);setTimeout(()=>beep(784,200),300)}}
</script>
</body>
</html>"""

for key, soal in SOAL.items():
    t = TEMA[key]
    import json
    html = TEMPLATE.format(
        nama=t["nama"], warna=t["warna"], soft=t["soft"], icon=t["icon"],
        label=t["nama"].split()[0] if " " in t["nama"] else t["nama"],
        logo=LOGO,
        soal_json=json.dumps(soal, ensure_ascii=False),
    )
    out = OUT_DIR / f"game-{key}.html"
    out.write_text(html, encoding="utf-8")
    print(f"OK: {out.name} ({out.stat().st_size} bytes, {len(soal)} soal)")

print(f"\nTotal {len(SOAL)} game dibuat di {OUT_DIR}")
