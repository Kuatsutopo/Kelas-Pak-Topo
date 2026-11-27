#!/usr/bin/env python3
"""Generate 8 hub game per mapel. Tiap halaman = daftar 9 mini-game
(kuis/cocok/ketik/urutan/bs + tambang/racing/memory/ranking).
Klik game -> mainkan mekaniknya.
Output: /home/z/my-project/github_repo/public/game-<mapel>.html
"""
import json
from pathlib import Path
from game_konten import GAME
from game_konten_v2 import GAME_V2

OUT = Path("/home/z/my-project/github_repo/public")

MEK_ICON = {"kuis":"🎯","cocok":"🔗","ketik":"⌨️","urutan":"📋","bs":"✓✗","tambang":"🪢","racing":"🏁","memory":"🧠","ranking":"🏆"}
MEK_LABEL = {"kuis":"Kuis Pilihan","cocok":"Cocokkan Pasangan","ketik":"Ketik Cepat","urutan":"Susun Urutan","bs":"Benar-Salah","tambang":"Tarik Tambang vs Robot","racing":"Balapan vs AI","memory":"Memory Kartu","ranking":"Ranking Urutan"}

# Merge V1 + V2 (V2 ditambah setelah V1 -> 9 game per mapel)
for k in GAME:
    if k in GAME_V2:
        GAME[k]["games"] = GAME[k]["games"] + GAME_V2[k]["games"]

TEMPLATE_HEAD = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{judul} — Game Kelas 4 SD Negeri 1 Tinggarjaya</title>
<link rel="icon" type="image/png" href="/logo-sd-256.png">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--w:{warna};--soft:{soft};--grad:{grad}}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Plus Jakarta Sans',-apple-system,sans-serif;background:linear-gradient(135deg,#faf9f6,#f3f1ec);color:#18181b;min-height:100vh;padding:16px;-webkit-font-smoothing:antialiased}}
.top{{display:flex;align-items:center;gap:12px;max-width:760px;margin:0 auto 18px;text-decoration:none;color:#18181b}}
.top img{{width:42px;height:42px;border-radius:10px;object-fit:contain;background:#fff;border:1px solid #e4e4e7}}
.top strong{{display:block;font-size:.95rem;font-weight:700}}
.top span{{font-size:.78rem;color:#71717a}}
.hero{{max-width:760px;margin:0 auto 22px;background:linear-gradient(135deg,var(--w),var(--grad));color:#fff;border-radius:24px;padding:26px 22px;text-align:center;box-shadow:0 20px 50px -20px rgba(0,0,0,.18)}}
.hero .icon{{font-size:2.6rem;display:block;margin-bottom:6px}}
.hero h1{{font-family:'Fraunces',serif;font-size:clamp(1.3rem,5vw,1.9rem);font-weight:700;letter-spacing:-.01em}}
.hero p{{font-size:.9rem;opacity:.94;margin-top:4px}}
.nav{{max-width:760px;margin:0 auto 18px;display:flex;gap:10px;flex-wrap:wrap;justify-content:center}}
.nav a{{text-decoration:none;font-size:.84rem;font-weight:600;padding:9px 16px;border-radius:99px;background:#fff;border:1px solid #e4e4e7;color:#18181b;transition:all .15s}}
.nav a:hover{{border-color:var(--w);color:var(--w)}}
.nav a.primary{{background:var(--w);color:#fff;border-color:var(--w)}}
.hub{{max-width:760px;margin:0 auto;display:grid;gap:14px}}
.gcard{{background:#fff;border:1px solid #e4e4e7;border-radius:18px;padding:18px;display:flex;align-items:center;gap:16px;cursor:pointer;transition:all .15s;box-shadow:0 10px 24px -14px rgba(0,0,0,.08)}}
.gcard:hover{{transform:translateY(-2px);border-color:var(--w);box-shadow:0 16px 32px -16px rgba(0,0,0,.14)}}
.gico{{flex-shrink:0;width:56px;height:56px;border-radius:14px;background:var(--soft);display:grid;place-items:center;font-size:1.8rem;border:1px solid var(--w)22}}
.ginfo{{flex:1}}
.ginfo h3{{font-size:1.05rem;font-weight:700;color:#18181b;margin-bottom:2px}}
.ginfo .mek{{font-size:.74rem;font-weight:700;color:var(--w);text-transform:uppercase;letter-spacing:.04em}}
.ginfo p{{font-size:.84rem;color:#71717a;margin-top:2px}}
.ggo{{flex-shrink:0;color:var(--w);font-size:1.4rem;font-weight:800}}
.foot{{max-width:760px;margin:24px auto 0;text-align:center;font-size:.8rem;color:#71717a;padding:18px}}
/* PLAY SCREEN */
.play{{max-width:760px;margin:0 auto;background:#fff;border:1px solid #e4e4e7;border-radius:20px;overflow:hidden;box-shadow:0 20px 50px -20px rgba(0,0,0,.08)}}
.phead{{background:linear-gradient(135deg,var(--w),var(--grad));color:#fff;padding:18px 20px;display:flex;align-items:center;gap:14px}}
.pback{{background:rgba(255,255,255,.2);border:none;color:#fff;width:38px;height:38px;border-radius:10px;font-size:1.2rem;cursor:pointer;font-family:inherit}}
.phead h2{{font-family:'Fraunces',serif;font-size:1.15rem;font-weight:700;flex:1}}
.phead .pico{{font-size:1.6rem}}
.pbody{{padding:22px}}
.hud{{display:flex;justify-content:space-between;align-items:center;background:var(--soft);border:1px solid #e4e4e7;border-radius:12px;padding:10px 16px;margin-bottom:18px;font-weight:700;font-size:.88rem;flex-wrap:wrap;gap:8px}}
.hud .h{{display:flex;align-items:center;gap:6px}}
.hud .ny{{letter-spacing:3px}}
.hud .timer{{color:var(--w);font-variant-numeric:tabular-nums}}
.bar{{height:6px;background:#e4e4e7;border-radius:3px;overflow:hidden;margin-bottom:18px}}
.bar>div{{height:100%;background:var(--grad);transition:width .25s linear;width:100%}}
.q{{font-size:clamp(1.05rem,4vw,1.35rem);font-weight:700;line-height:1.4;margin-bottom:18px;text-align:center}}
.opts{{display:grid;gap:10px}}
.opt{{background:#fff;border:2px solid #e4e4e7;border-radius:12px;padding:14px 16px;font-size:1rem;font-weight:600;cursor:pointer;transition:all .15s;text-align:left;font-family:inherit;color:#18181b}}
.opt:hover:not(.dis){{border-color:var(--w);background:var(--soft);transform:translateY(-1px)}}
.opt.benar{{border-color:#10b981;background:#ecfdf5;color:#065f46}}
.opt.salah{{border-color:#ef4444;background:#fef2f2;color:#991b1b}}
.opt.dis{{cursor:default;opacity:.6}}
.ketik-box{{display:flex;gap:10px;margin-bottom:14px}}
.ketik-box input{{flex:1;padding:14px 16px;border:2px solid #e4e4e7;border-radius:12px;font-size:1rem;font-family:inherit;color:#18181b}}
.ketik-box input:focus{{outline:none;border-color:var(--w)}}
.ketik-box button{{background:var(--w);color:#fff;border:none;border-radius:12px;padding:14px 22px;font-size:.95rem;font-weight:700;cursor:pointer;font-family:inherit}}
.cocok-grid{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}}
.cocok-col{{display:grid;gap:8px}}
.citem{{background:#fff;border:2px solid #e4e4e7;border-radius:10px;padding:12px 14px;font-weight:600;cursor:pointer;transition:all .15s;font-size:.92rem;text-align:center}}
.citem:hover{{border-color:var(--w)}}
.citem.sel{{background:var(--soft);border-color:var(--w);color:var(--w)}}
.citem.done{{opacity:.45;background:#f4f4f5;cursor:default}}
.urut-list{{display:grid;gap:10px;margin-bottom:14px}}
.uitem{{background:#fff;border:2px solid #e4e4e7;border-radius:12px;padding:14px 16px;font-weight:600;cursor:pointer;display:flex;align-items:center;gap:12px}}
.uitem:hover{{border-color:var(--w)}}
.uitem.sel{{background:var(--soft);border-color:var(--w)}}
.uitem .unum{{width:28px;height:28px;border-radius:8px;background:var(--w);color:#fff;display:grid;place-items:center;font-weight:800;flex-shrink:0}}
.uitem .utxt{{flex:1}}
.bs-row{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0}}
.bsbtn{{padding:16px;border-radius:12px;border:2px solid #e4e4e7;font-weight:700;font-size:1rem;cursor:pointer;font-family:inherit;background:#fff;transition:all .15s}}
.bsbtn:hover{{transform:translateY(-1px)}}
.bsbtn.b{{border-color:#10b981;color:#065f46}}.bsbtn.b:hover{{background:#ecfdf5}}
.bsbtn.s{{border-color:#ef4444;color:#991b1b}}.bsbtn.s:hover{{background:#fef2f2}}
.bsbtn.dis{{opacity:.5;cursor:default}}
.fb{{text-align:center;font-weight:700;font-size:1rem;margin:14px 0;min-height:24px}}
.fb.ok{{color:#065f46}}.fb.no{{color:#991b1b}}
.btn-next{{display:block;width:100%;background:var(--w);color:#fff;border:none;border-radius:12px;padding:14px;font-size:1.05rem;font-weight:700;cursor:pointer;font-family:inherit;margin-top:8px;transition:opacity .15s}}
.btn-next:hover{{opacity:.88}}
.hasil{{text-align:center;padding:24px 10px}}
.hasil .star{{font-size:2.6rem;letter-spacing:4px;margin-bottom:10px}}
.hasil h2{{font-family:'Fraunces',serif;font-size:1.5rem;margin-bottom:6px;color:var(--w)}}
.hasil p{{color:#52525b;margin-bottom:16px}}
.hasil .skor{{font-size:1.1rem;font-weight:700;margin-bottom:16px}}
.hasil .btn-next{{max-width:280px;margin:0 auto 10px}}
.hidden{{display:none}}
/* TARIK TAMBANG */
.tambang{{text-align:center}}
.ta-arena{{position:relative;height:140px;background:linear-gradient(180deg,var(--soft) 0%,#fff 100%);border:2px solid var(--w);border-radius:16px;margin:12px 0 18px;overflow:hidden}}
.ta-rope{{position:absolute;top:50%;left:0;right:0;height:6px;background:repeating-linear-gradient(90deg,#92400e 0 12px,#b45309 12px 24px);transform:translateY(-50%);transition:left .4s ease,right .4s ease}}
.ta-flag{{position:absolute;top:50%;left:50%;width:20px;height:24px;background:#ef4444;clip-path:polygon(0 0,100% 0,100% 60%,0 100%);transform:translate(-50%,-50%);transition:transform .4s ease}}
.ta-player{{position:absolute;top:50%;left:10px;transform:translateY(-50%);font-size:3rem;transition:left .4s ease}}
.ta-robot{{position:absolute;top:50%;right:10px;transform:translateY(-50%);font-size:3rem;transition:right .4s ease}}
.ta-meter{{display:flex;gap:8px;justify-content:center;margin:8px 0 16px;font-size:.8rem;font-weight:700}}
.ta-meter .m{{padding:5px 12px;border-radius:99px;background:var(--soft);color:var(--w)}}
.ta-level{{display:flex;gap:8px;justify-content:center;margin-bottom:14px;flex-wrap:wrap}}
.ta-level .lv{{padding:8px 16px;border-radius:10px;background:#fff;border:2px solid #e4e4e7;cursor:pointer;font-weight:700;font-size:.85rem;font-family:inherit;transition:all .15s}}
.ta-level .lv:hover{{border-color:var(--w)}}
.ta-level .lv.active{{background:var(--w);color:#fff;border-color:var(--w)}}
/* RACING */
.race{{position:relative;height:260px;background:linear-gradient(180deg,#fef3c7 0%,#fff 100%);border:2px solid var(--w);border-radius:16px;margin:12px 0 18px;overflow:hidden}}
.race-track{{position:absolute;bottom:0;left:0;right:0;height:8px;background:#92400e}}
.race-finish{{position:absolute;right:20px;bottom:8px;height:80px;width:6px;background:repeating-linear-gradient(0deg,#fff 0 10px,#000 10px 20px)}}
.race-car{{position:absolute;bottom:14px;left:10px;font-size:2.2rem;transition:left .3s ease;z-index:2}}
.race-ai{{position:absolute;bottom:14px;right:10px;font-size:2.2rem;transition:right .3s ease;z-index:2;transform:scaleX(-1)}}
.race-info{{position:absolute;top:10px;left:50%;transform:translateX(-50%);background:rgba(255,255,255,.92);padding:4px 12px;border-radius:99px;font-size:.78rem;font-weight:700;color:var(--w);z-index:3}}
/* MEMORY */
.mem-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:14px 0}}
.mem-card{{aspect-ratio:3/4;background:linear-gradient(135deg,var(--w),var(--grad));border-radius:12px;cursor:pointer;display:grid;place-items:center;color:#fff;font-weight:700;text-align:center;padding:8px;font-size:.82rem;transition:transform .2s;border:2px solid transparent;user-select:none}}
.mem-card:hover{{transform:translateY(-2px)}}
.mem-card.flip{{background:#fff;color:#18181b;border-color:var(--w)}}
.mem-card.done{{background:#ecfdf5;color:#065f46;border-color:#10b981;cursor:default}}
.mem-card.hidden-card{{visibility:hidden}}
/* RANKING */
.rk-list{{display:grid;gap:8px;margin:14px 0}}
.rk-item{{background:#fff;border:2px solid #e4e4e7;border-radius:12px;padding:14px 16px;font-weight:600;cursor:grab;display:flex;align-items:center;gap:12px;transition:all .15s}}
.rk-item:hover{{border-color:var(--w)}}
.rk-item.sel{{background:var(--soft);border-color:var(--w)}}
.rk-rank{{width:32px;height:32px;border-radius:8px;background:var(--w);color:#fff;display:grid;place-items:center;font-weight:800;flex-shrink:0;font-size:.95rem}}
.rk-item .rk-txt{{flex:1}}
@media(max-width:520px){{.cocok-grid{{grid-template-columns:1fr}}.mem-grid{{grid-template-columns:repeat(2,1fr)}}.hud{{font-size:.8rem}}.opts{{gap:8px}}.opt{{padding:12px 14px;font-size:.95rem}}}}
</style>
</head>
<body>
<a href="/portal.html" class="top">
  <img src="/logo-sd-512.png" alt="Logo SD">
  <div><strong>Ruang Belajar Pak Topo</strong><span>SD Negeri 1 Tinggarjaya · Kelas 4</span></div>
</a>
<section class="hero">
  <span class="icon">{emoji}</span>
  <h1>{judul}</h1>
  <p>Pilih game dan asah pemahamanmu — 5 petualangan seru menanti!</p>
</section>
<nav class="nav">
  <a href="/materi.html?mapel={key}" class="primary">📖 Materi</a>
  <a href="/rangkuman-{key}.html">📋 Rangkuman</a>
  {lab_link}
  {rpg_link}
  <a href="/portal.html">🗂️ Mapel Lain</a>
</nav>
<div class="hub" id="hub">
{hub_cards}
</div>
<div class="play hidden" id="play">
  <div class="phead">
    <button class="pback" id="pback" title="Kembali">←</button>
    <span class="pico" id="p-ico">🎯</span>
    <h2 id="p-title">Game</h2>
  </div>
  <div class="pbody" id="p-body"></div>
</div>
<div class="foot">Game Edukatif {judul} · SD Negeri 1 Tinggarjaya · Kelas 4</div>
<script>
const MAP = {json_map};
const MEK_ICON = {mek_icon};
const MEK_LABEL = {mek_label};
{js_logic}
</script>
</body>
</html>"""

def build_hub_cards(games):
    cards = []
    for i, g in enumerate(games):
        cards.append(f'''  <div class="gcard" data-gi="{i}">
    <div class="gico">{MEK_ICON[g["mek"]]}</div>
    <div class="ginfo">
      <h3>{g["nama"]}</h3>
      <span class="mek">{MEK_LABEL[g["mek"]]}</span>
      <p>{g["desc"]}</p>
    </div>
    <div class="ggo">▶</div>
  </div>''')
    return "\n".join(cards)

# === JS LOGIC (game engine) ===
JS_LOGIC = r'''
let cur = null; // game aktif
let state = {};

const hub = document.getElementById('hub');
const play = document.getElementById('play');
const pBody = document.getElementById('p-body');
const pTitle = document.getElementById('p-title');
const pIco = document.getElementById('p-ico');

document.querySelectorAll('.gcard').forEach(c=>{
  c.addEventListener('click',()=>{
    const gi = +c.dataset.gi;
    startGame(gi);
  });
});
document.getElementById('pback').addEventListener('click',backHub);

function backHub(){
  hub.classList.remove('hidden');
  play.classList.add('hidden');
  pBody.innerHTML='';
  cur=null;
}

function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}

function startGame(gi){
  cur = MAP.games[gi];
  hub.classList.add('hidden');
  play.classList.remove('hidden');
  pIco.textContent = MEK_ICON[cur.mek];
  pTitle.textContent = cur.nama;
  state = {idx:0, skor:0, nyawa:3, total:0, selesai:false};
  if(cur.mek==='kuis') startKuis();
  else if(cur.mek==='cocok') startCocok();
  else if(cur.mek==='ketik') startKetik();
  else if(cur.mek==='urutan') startUrut();
  else if(cur.mek==='bs') startBS();
  else if(cur.mek==='tambang') startTambang();
  else if(cur.mek==='racing') startRacing();
  else if(cur.mek==='memory') startMemory();
  else if(cur.mek==='ranking') startRanking();
}

function hud(){return `<div class="hud"><div class="h">⭐ <span id="sk">${state.skor}</span></div><div class="h">❤️ <span class="ny" id="ny">${'❤'.repeat(state.nyawa)}</span></div><div class="h">📋 <span id="prog">0/0</span></div></div><div class="bar"><div id="bar-i"></div></div>`;}
function updateHud(total){
  document.getElementById('sk').textContent = state.skor;
  document.getElementById('ny').textContent = '❤'.repeat(Math.max(0,state.nyawa));
  document.getElementById('prog').textContent = state.idx+'/'+total;
  document.getElementById('bar-i').style.width = (100 - state.idx/total*100)+'%';
}
function fb(html, ok){const e=document.querySelector('.fb')||document.createElement('div');e.className='fb '+(ok?'ok':'no');e.innerHTML=html;if(!e.parentNode)pBody.appendChild(e);}
function showHasil(total){
  const pct = state.skor/total*100;
  let stars='⭐',msg='';
  if(pct>=90){stars='⭐⭐⭐⭐⭐';msg='Luar biasa! Kamu jago sekali!';}
  else if(pct>=70){stars='⭐⭐⭐⭐';msg='Hebat! Tinggal sedikit lagi!';}
  else if(pct>=50){stars='⭐⭐⭐';msg='Bagus! Ayo belajar lagi yuk!';}
  else{stars='⭐⭐';msg='Tetap semangat, coba lagi ya!';}
  pBody.innerHTML = `<div class="hasil"><div class="star">${stars}</div><h2>Selesai!</h2><p>${msg}</p><div class="skor">Skor: ${state.skor}/${total}</div><button class="btn-next" onclick="startGame(MAP.games.indexOf(cur))">🔁 Main Lagi</button><button class="btn-next" onclick="backHub()">🏠 Pilih Game Lain</button></div>`;
}

// === KUIS ===
function startKuis(){
  state.soal = shuffle(cur.soal);
  state.total = state.soal.length;
  renderKuis();
}
function renderKuis(){
  if(state.idx>=state.total){showHasil(state.total);return;}
  if(state.nyawa<=0){showHasil(state.total);return;}
  const s = state.soal[state.idx];
  pBody.innerHTML = hud()+`<div class="q">${s.q}</div><div class="opts" id="opts"></div>`;
  const opts = document.getElementById('opts');
  s.opts.forEach((o,i)=>{
    const b=document.createElement('button');
    b.className='opt';b.textContent=o;
    b.onclick=()=>kuisAnswer(i,b,s);
    opts.appendChild(b);
  });
  updateHud(state.total);
}
function kuisAnswer(i,btn,s){
  const all=[...document.querySelectorAll('.opt')];
  all.forEach(b=>b.classList.add('dis'));
  if(i===s.jawab){btn.classList.add('benar');state.skor++;fb('✓ Benar!',true);}
  else{btn.classList.add('salah');all[s.jawab].classList.add('benar');state.nyawa--;fb('✗ Salah. Jawaban: '+s.opts[s.jawab],false);}
  setTimeout(()=>{state.idx++;renderKuis();},1200);
}

// === KETIK ===
function startKetik(){
  state.soal = shuffle(cur.soal);
  state.total = state.soal.length;
  renderKetik();
}
function renderKetik(){
  if(state.idx>=state.total||state.nyawa<=0){showHasil(state.total);return;}
  const s=state.soal[state.idx];
  pBody.innerHTML = hud()+`<div class="q">${s.q}</div><div class="ketik-box"><input id="kin" placeholder="Ketik jawaban..." autocomplete="off"><button id="kbtn">Jawab</button></div><div class="fb"></div>`;
  updateHud(state.total);
  const inp=document.getElementById('kin');
  inp.focus();
  const submit=()=>ketikCheck(s,inp);
  document.getElementById('kbtn').onclick=submit;
  inp.onkeydown=e=>{if(e.key==='Enter')submit();};
}
function ketikCheck(s,inp){
  const ans=inp.value.trim().toLowerCase();
  if(!ans)return;
  if(ans===String(s.jawab).toLowerCase()){state.skor++;fb('✓ Benar!',true);}
  else{state.nyawa--;fb('✗ Jawaban: '+s.jawab,false);}
  setTimeout(()=>{state.idx++;renderKetik();},1100);
}

// === COCOK ===
function startCocok(){
  const ps=shuffle(cur.pasangan).slice(0,5);
  state.total=ps.length;
  state.kiri=shuffle(ps.map(p=>p.kiri));
  state.kanan=shuffle(ps.map(p=>p.kanan));
  state.map={};state.kiri.forEach((k,i)=>state.map[k]=ps[i].kanan);
  state.selKiri=null;state.doneK=[];state.doneR=[];
  renderCocok();
}
function renderCocok(){
  if(state.doneK.length>=state.total){showHasil(state.total);return;}
  if(state.nyawa<=0){showHasil(state.total);return;}
  let html=hud()+`<div class="q">Pasangkan: klik kiri lalu kanan yang cocok</div><div class="cocok-grid"><div class="cocok-col" id="colK"></div><div class="cocok-col" id="colR"></div></div><div class="fb"></div>`;
  pBody.innerHTML=html;
  const colK=document.getElementById('colK'),colR=document.getElementById('colR');
  state.kiri.forEach(k=>{
    const d=document.createElement('div');d.className='citem'+(state.doneK.includes(k)?' done':'')+(state.selKiri===k?' sel':'');d.textContent=k;
    if(!state.doneK.includes(k))d.onclick=()=>{state.selKiri=k;renderCocok();};
    colK.appendChild(d);
  });
  state.kanan.forEach(r=>{
    const d=document.createElement('div');d.className='citem'+(state.doneR.includes(r)?' done':'');d.textContent=r;
    if(!state.doneR.includes(r))d.onclick=()=>cocokCheck(r);
    colR.appendChild(d);
  });
  updateHud(state.total);
}
function cocokCheck(r){
  if(!state.selKiri){fb('Pilih dulu dari kolom kiri!',false);return;}
  const benar=state.map[state.selKiri];
  if(r===benar){state.skor++;state.doneK.push(state.selKiri);state.doneR.push(r);state.selKiri=null;fb('✓ Cocok!',true);}
  else{state.nyawa--;fb('✗ Tidak cocok',false);}
  setTimeout(renderCocok,800);
}

// === URUTAN ===
function startUrut(){
  state.soal=shuffle(cur.soal);state.total=state.soal.length;
  renderUrut();
}
function renderUrut(){
  if(state.idx>=state.total||state.nyawa<=0){showHasil(state.total);return;}
  const s=state.soal[state.idx];
  state.userOrder=[];state.langkahBenar=s.langkah.slice();
  state.shuffled=shuffle(s.langkah);
  let html=hud()+`<div class="q">${s.q}<br><small style="font-weight:500;color:#71717a;font-size:.82rem">Klik sesuai urutan yang benar</small></div><div class="urut-list" id="ul"></div><div class="fb"></div><button class="btn-next" id="ucheck" disabled style="opacity:.5">Periksa Urutan</button>`;
  pBody.innerHTML=html;
  const ul=document.getElementById('ul');
  state.shuffled.forEach((t,i)=>{
    const d=document.createElement('div');d.className='uitem';d.dataset.i=i;d.innerHTML=`<div class="utxt">${t}</div>`;
    d.onclick=()=>urutClick(i,d,t);
    ul.appendChild(d);
  });
  updateHud(state.total);
  document.getElementById('ucheck').onclick=urutCheck;
}
function urutClick(i,d,t){
  if(state.userOrder.length>=state.total)return;
  state.userOrder.push(t);
  d.classList.add('sel');
  const num=d.querySelector('.unum')||document.createElement('div');
  num.className='unum';num.textContent=state.userOrder.length;
  if(!d.querySelector('.unum'))d.insertBefore(num,d.firstChild);
  if(state.userOrder.length===state.total){
    const chk=document.getElementById('ucheck');chk.disabled=false;chk.style.opacity=1;
  }
}
function urutCheck(){
  const benar=state.langkahBenar.every((t,i)=>state.userOrder[i]===t);
  if(benar){state.skor++;fb('✓ Urutan benar!',true);}
  else{state.nyawa--;fb('✗ Urutan salah: '+state.langkahBenar.join(' → '),false);}
  setTimeout(()=>{state.idx++;renderUrut();},1500);
}

// === BENAR-SALAH ===
function startBS(){
  state.soal=shuffle(cur.soal);state.total=state.soal.length;
  renderBS();
}
function renderBS(){
  if(state.idx>=state.total||state.nyawa<=0){showHasil(state.total);return;}
  const s=state.soal[state.idx];
  pBody.innerHTML=hud()+`<div class="q">${s.q}</div><div class="bs-row"><button class="bsbtn b" id="bt">✓ Benar</button><button class="bsbtn s" id="st">✗ Salah</button></div><div class="fb"></div>`;
  updateHud(state.total);
  document.getElementById('bt').onclick=()=>bsAnswer(true,s);
  document.getElementById('st').onclick=()=>bsAnswer(false,s);
}
function bsAnswer(val,s){
  document.getElementById('bt').classList.add('dis');
  document.getElementById('st').classList.add('dis');
  if(val===s.jawab){state.skor++;fb('✓ Benar!',true);}
  else{state.nyawa--;fb('✗ Jawaban: '+(s.jawab?'Benar':'Salah'),false);}
  setTimeout(()=>{state.idx++;renderBS();},1100);
}

// === TARIK TAMBANG (vs Robot, 3 level) ===
function startTambang(){
  state.level=0;state.soalLeft=cur.levels.map(l=>l.soal.slice());
  startTambangLevel();
}
function startTambangLevel(){
  if(state.level>=cur.levels.length){showHasilTambang();return;}
  if(state.nyawa<=0){showHasilTambang();return;}
  const lv=cur.levels[state.level];
  state.taSoal=shuffle(lv.soal);
  state.taIdx=0;state.taPos=0; // -100 (robot menang) sampai +100 (pemain menang)
  state.taLevelBenar=0;
  renderTambang();
}
function renderTambang(){
  if(state.taIdx>=state.taSoal.length){return tambangNext();}
  if(state.nyawa<=0){return showHasilTambang();}
  const s=state.taSoal[state.taIdx];
  const lvName=cur.levels[state.level].nama;
  let html=`<div class="hud"><div class="h">⭐ ${state.skor}</div><div class="h">❤️ <span class="ny">${'❤'.repeat(Math.max(0,state.nyawa))}</span></div><div class="h">📋 ${state.taIdx}/${state.taSoal.length}</div></div>`;
  html+=`<div class="tambang">
    <div class="ta-level"><span class="lv active">${lvName}</span></div>
    <div class="ta-meter"><span class="m">Robot</span><span class="m">VS</span><span class="m">Kamu</span></div>
    <div class="ta-arena">
      <div class="ta-rope" id="ta-rope"></div>
      <div class="ta-flag" id="ta-flag"></div>
      <div class="ta-player">🧒</div>
      <div class="ta-robot">🤖</div>
    </div>
    <div class="q">${s.q}</div>
    <div class="opts" id="opts"></div>
    <div class="fb"></div>
  </div>`;
  pBody.innerHTML=html;
  updateTambangPos();
  const opts=document.getElementById('opts');
  s.opts.forEach((o,i)=>{
    const b=document.createElement('button');b.className='opt';b.textContent=o;
    b.onclick=()=>tambangAnswer(i,b,s);
    opts.appendChild(b);
  });
}
function updateTambangPos(){
  const rope=document.getElementById('ta-rope');
  const flag=document.getElementById('ta-flag');
  if(!rope||!flag)return;
  const shift=state.taPos; // -100..+100
  rope.style.left=Math.max(0,shift*0.4)+'%';
  rope.style.right=Math.max(0,-shift*0.4)+'%';
  flag.style.transform=`translate(calc(-50% + ${shift*0.4}%),-50%)`;
}
function tambangAnswer(i,btn,s){
  const all=[...document.querySelectorAll('.opt')];
  all.forEach(b=>b.classList.add('dis'));
  if(i===s.jawab){
    btn.classList.add('benar');state.skor++;state.taLevelBenar++;
    state.taPos=Math.min(100,state.taPos+30);
    fb('✓ Benar! Kamu menarik!',true);
  }else{
    btn.classList.add('salah');all[s.jawab].classList.add('benar');
    state.nyawa--;state.taPos=Math.max(-100,state.taPos-25);
    fb('✗ Salah! Robot menarik!',false);
  }
  updateTambangPos();
  setTimeout(()=>{
    if(state.taPos>=100){state.level++;startTambangLevel();}
    else if(state.taPos<=-100){state.nyawa=0;showHasilTambang();}
    else{state.taIdx++;renderTambang();}
  },1200);
}
function tambangNext(){
  // level selesai, naik level
  state.level++;
  if(state.level>=cur.levels.length){showHasilTambang();}
  else{startTambangLevel();}
}
function showHasilTambang(){
  const pct=state.skor/(cur.levels.reduce((a,l)=>a+l.soal.length,0))*100;
  let stars='⭐⭐',msg='Tetap semangat!';
  if(pct>=90){stars='⭐⭐⭐⭐⭐';msg='Kamu mengalahkan robot! Hebat!';}
  else if(pct>=70){stars='⭐⭐⭐⭐';msg='Hampir menang dari robot!';}
  else if(pct>=50){stars='⭐⭐⭐';msg='Bagus, kalah tipis dari robot.';}
  pBody.innerHTML=`<div class="hasil"><div class="star">${stars}</div><h2>${state.taPos>=100?'🏆 Kamu Menang!':'🤖 Robot Menang'}</h2><p>${msg}</p><div class="skor">Skor: ${state.skor}</div><button class="btn-next" onclick="startGame(MAP.games.indexOf(cur))">🔁 Main Lagi</button><button class="btn-next" onclick="backHub()">🏠 Pilih Game Lain</button></div>`;
}

// === RACING (vs AI) ===
function startRacing(){
  state.soal=shuffle(cur.soal);state.total=state.soal.length;
  state.rcPos=0;state.rcAiPos=0;state.rcIdx=0;state.rcRaceOver=false;
  renderRacing();
}
function renderRacing(){
  if(state.rcIdx>=state.total||state.nyawa<=0){return showHasilRacing();}
  const s=state.soal[state.rcIdx];
  let html=`<div class="hud"><div class="h">⭐ ${state.skor}</div><div class="h">❤️ ${'❤'.repeat(Math.max(0,state.nyawa))}</div><div class="h">📋 ${state.rcIdx}/${state.total}</div></div>`;
  html+=`<div class="q">${s.q}</div>`;
  html+=`<div class="race">
    <div class="race-info">Lap ${state.rcIdx+1}/${state.total}</div>
    <div class="race-track"></div>
    <div class="race-finish"></div>
    <div class="race-car" id="rc-car">🚗</div>
    <div class="race-ai" id="rc-ai">🏎️</div>
  </div>`;
  html+=`<div class="opts" id="opts"></div><div class="fb"></div>`;
  pBody.innerHTML=html;
  updateRacingPos();
  const opts=document.getElementById('opts');
  s.opts.forEach((o,i)=>{
    const b=document.createElement('button');b.className='opt';b.textContent=o;
    b.onclick=()=>racingAnswer(i,b,s);
    opts.appendChild(b);
  });
}
function updateRacingPos(){
  const car=document.getElementById('rc-car'),ai=document.getElementById('rc-ai');
  if(!car||!ai)return;
  const w=document.querySelector('.race').offsetWidth;
  car.style.left=(10+state.rcPos*0.8)+'px';
  ai.style.right=(10+state.rcAiPos*0.8)+'px';
}
function racingAnswer(i,btn,s){
  const all=[...document.querySelectorAll('.opt')];
  all.forEach(b=>b.classList.add('dis'));
  if(i===s.jawab){
    btn.classList.add('benar');state.skor++;
    state.rcPos=Math.min(w_track(),state.rcPos+60);
    fb('✓ Benar! Ngebut!',true);
  }else{
    btn.classList.add('salah');all[s.jawab].classList.add('benar');
    state.nyawa--;
    state.rcAiPos=Math.min(w_track(),state.rcAiPos+40);
    fb('✗ Salah! AI ngebut!',false);
  }
  updateRacingPos();
  setTimeout(()=>{
    // AI selalu maju sedikit tiap soal
    state.rcAiPos=Math.min(w_track(),state.rcAiPos+25);
    updateRacingPos();
    if(state.rcPos>=w_track()){state.skor+=2;return showHasilRacing(true);}
    if(state.rcAiPos>=w_track()){return showHasilRacing(false);}
    state.rcIdx++;renderRacing();
  },1200);
}
function w_track(){return 320;}
function showHasilRacing(win){
  const pct=state.skor/state.total*100;
  let stars='⭐⭐',msg='Tetap semangat!';
  if(win){stars='⭐⭐⭐⭐⭐';msg='🏁 Kamu menang balapan!';}
  else if(pct>=70){stars='⭐⭐⭐⭐';msg='Kalah tipis dari AI!';}
  else if(pct>=50){stars='⭐⭐⭐';msg='Bagus, kalah sedikit.';}
  pBody.innerHTML=`<div class="hasil"><div class="star">${stars}</div><h2>${win?'🏆 Menang!':'🤖 AI Menang'}</h2><p>${msg}</p><div class="skor">Skor: ${state.skor}/${state.total}</div><button class="btn-next" onclick="startGame(MAP.games.indexOf(cur))">🔁 Main Lagi</button><button class="btn-next" onclick="backHub()">🏠 Pilih Game Lain</button></div>`;
}

// === MEMORY (kartu pasangan) ===
function startMemory(){
  const ps=shuffle(cur.pasangan).slice(0,6);
  state.memTotal=ps.length;
  state.memCards=[];
  ps.forEach((p,i)=>{
    state.memCards.push({id:i,pair:0,txt:p.kiri,done:false,flip:false});
    state.memCards.push({id:i,pair:1,txt:p.kanan,done:false,flip:false});
  });
  state.memCards=shuffle(state.memCards);
  state.memFirst=null;state.memLock=false;state.memMatched=0;
  renderMemory();
}
function renderMemory(){
  if(state.nyawa<=0){return showHasilMemory(false);}
  let html=`<div class="hud"><div class="h">⭐ ${state.skor}</div><div class="h">❤️ ${'❤'.repeat(Math.max(0,state.nyawa))}</div><div class="h">🧠 ${state.memMatched}/${state.memTotal}</div></div>`;
  html+=`<div class="q">Cari pasangan yang cocok!</div>`;
  html+=`<div class="mem-grid" id="mem-grid"></div><div class="fb"></div>`;
  pBody.innerHTML=html;
  const grid=document.getElementById('mem-grid');
  state.memCards.forEach((c,ci)=>{
    const d=document.createElement('div');
    d.className='mem-card'+(c.flip?' flip':'')+(c.done?' done':'');
    d.textContent=c.flip||c.done?c.txt:'?';
    d.dataset.ci=ci;
    if(!c.done)d.onclick=()=>memFlip(ci);
    grid.appendChild(d);
  });
}
function memFlip(ci){
  if(state.memLock)return;
  const c=state.memCards[ci];
  if(c.flip||c.done)return;
  c.flip=true;
  renderMemory();
  if(state.memFirst===null){state.memFirst=ci;return;}
  const first=state.memCards[state.memFirst];
  if(first.id===c.id&&first.pair!==c.pair){
    // match!
    first.done=true;c.done=true;state.skor++;state.memMatched++;
    state.memFirst=null;state.memLock=true;
    fb('✓ Cocok!',true);
    setTimeout(()=>{state.memLock=false;if(state.memMatched>=state.memTotal){showHasilMemory(true);}else{renderMemory();}},700);
  }else{
    state.nyawa--;state.memFirst=null;state.memLock=true;
    fb('✗ Tidak cocok',false);
    setTimeout(()=>{first.flip=false;c.flip=false;state.memLock=false;renderMemory();},900);
  }
}
function showHasilMemory(win){
  const pct=state.skor/state.memTotal*100;
  let stars='⭐⭐',msg='Tetap semangat!';
  if(pct>=90){stars='⭐⭐⭐⭐⭐';msg='Memori super! Semua cocok!';}
  else if(pct>=70){stars='⭐⭐⭐⭐';msg='Hebat, ingatan kuat!';}
  else if(pct>=50){stars='⭐⭐⭐';msg='Bagus, terus latihan!';}
  pBody.innerHTML=`<div class="hasil"><div class="star">${stars}</div><h2>Selesai!</h2><p>${msg}</p><div class="skor">Skor: ${state.skor}/${state.memTotal}</div><button class="btn-next" onclick="startGame(MAP.games.indexOf(cur))">🔁 Main Lagi</button><button class="btn-next" onclick="backHub()">🏠 Pilih Game Lain</button></div>`;
}

// === RANKING (urut peringkat) ===
function startRanking(){
  state.soal=shuffle(cur.soal);state.total=state.soal.length;
  renderRanking();
}
function renderRanking(){
  if(state.idx>=state.total||state.nyawa<=0){return showHasilRanking();}
  const s=state.soal[state.idx];
  state.rkUser=[];state.rkShuffled=shuffle(s.item);state.rkBenar=s.item.slice();
  let html=`<div class="hud"><div class="h">⭐ ${state.skor}</div><div class="h">❤️ ${'❤'.repeat(Math.max(0,state.nyawa))}</div><div class="h">📋 ${state.idx}/${state.total}</div></div>`;
  html+=`<div class="q">${s.q}<br><small style="font-weight:500;color:#71717a;font-size:.82rem">Klik sesuai urutan peringkat benar</small></div>`;
  html+=`<div class="rk-list" id="rk-list"></div><div class="fb"></div>`;
  html+=`<button class="btn-next" id="rk-check" disabled style="opacity:.5">Periksa Peringkat</button>`;
  pBody.innerHTML=html;
  const list=document.getElementById('rk-list');
  state.rkShuffled.forEach((t,i)=>{
    const d=document.createElement('div');d.className='rk-item';d.dataset.i=i;
    d.innerHTML=`<div class="rk-rank" id="rk-r-${i}"></div><div class="rk-txt">${t}</div>`;
    d.onclick=()=>rkClick(i,d,t);
    list.appendChild(d);
  });
  document.getElementById('rk-check').onclick=rkCheck;
}
function rkClick(i,d,t){
  if(state.rkUser.length>=state.rkBenar.length)return;
  state.rkUser.push(t);
  const rank=document.getElementById('rk-r-'+i);
  rank.textContent=state.rkUser.length;
  d.classList.add('sel');
  if(state.rkUser.length===state.rkBenar.length){
    const chk=document.getElementById('rk-check');chk.disabled=false;chk.style.opacity=1;
  }
}
function rkCheck(){
  const benar=state.rkBenar.every((t,i)=>state.rkUser[i]===t);
  if(benar){state.skor++;fb('✓ Peringkat benar!',true);}
  else{state.nyawa--;fb('✗ Urutan salah: '+state.rkBenar.join(' → '),false);}
  setTimeout(()=>{state.idx++;renderRanking();},1500);
}
function showHasilRanking(){
  const pct=state.skor/state.total*100;
  let stars='⭐⭐',msg='Tetap semangat!';
  if(pct>=90){stars='⭐⭐⭐⭐⭐';msg='Ranking jago! Sempurna!';}
  else if(pct>=70){stars='⭐⭐⭐⭐';msg='Hebat, urutan tepat!';}
  else if(pct>=50){stars='⭐⭐⭐';msg='Bagus, terus latihan!';}
  pBody.innerHTML=`<div class="hasil"><div class="star">${stars}</div><h2>Selesai!</h2><p>${msg}</p><div class="skor">Skor: ${state.skor}/${state.total}</div><button class="btn-next" onclick="startGame(MAP.games.indexOf(cur))">🔁 Main Lagi</button><button class="btn-next" onclick="backHub()">🏠 Pilih Game Lain</button></div>`;
}
'''

for key, m in GAME.items():
    json_map = json.dumps({
        "games": m["games"]
    }, ensure_ascii=False)
    mek_icon = json.dumps(MEK_ICON, ensure_ascii=False)
    mek_label = json.dumps(MEK_LABEL, ensure_ascii=False)
    lab_link = '<a href="/lab-sains.html">🔬 Lab Sains Interaktif</a>' if key=='ipas' else ''
    if key == 'matematika':
        rpg_link = '<a href="/game3d-matematika.html">⚔️ Petualangan 3D RPG</a>'
    elif key == 'ipas':
        rpg_link = '<a href="/game3d-ipas.html">⚔️ Petualangan 3D RPG</a>'
    else:
        rpg_link = ''
    html = TEMPLATE_HEAD.format(
        judul=m["judul"], emoji=m["emoji"], warna=m["warna"], soft=m["soft"],
        grad=m["grad"], key=key,
        hub_cards=build_hub_cards(m["games"]),
        json_map=json_map, mek_icon=mek_icon, mek_label=mek_label,
        js_logic=JS_LOGIC,
        lab_link=lab_link, rpg_link=rpg_link,
    )
    out = OUT / f"game-{key}.html"
    out.write_text(html, encoding="utf-8")
    print(f"OK: {out.name} ({out.stat().st_size} bytes, {len(m['games'])} game)")

