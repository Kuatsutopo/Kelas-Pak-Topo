#!/usr/bin/env python3
"""Generate 8 hub game per mapel. Tiap halaman = daftar 5 mini-game
(kuis/cocok/ketik/urutan/bs). Klik game -> mainkan mekaniknya.
Output: /home/z/my-project/github_repo/public/game-<mapel>.html
"""
import json
from pathlib import Path
from game_konten import GAME

OUT = Path("/home/z/my-project/github_repo/public")

MEK_ICON = {"kuis":"🎯","cocok":"🔗","ketik":"⌨️","urutan":"📋","bs":"✓✗"}
MEK_LABEL = {"kuis":"Kuis Pilihan","cocok":"Cocokkan Pasangan","ketik":"Ketik Cepat","urutan":"Susun Urutan","bs":"Benar-Salah"}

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
@media(max-width:520px){{.cocok-grid{{grid-template-columns:1fr}}.hud{{font-size:.8rem}}.opts{{gap:8px}}.opt{{padding:12px 14px;font-size:.95rem}}}}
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
'''

for key, m in GAME.items():
    json_map = json.dumps({
        "games": m["games"]
    }, ensure_ascii=False)
    mek_icon = json.dumps(MEK_ICON, ensure_ascii=False)
    mek_label = json.dumps(MEK_LABEL, ensure_ascii=False)
    html = TEMPLATE_HEAD.format(
        judul=m["judul"], emoji=m["emoji"], warna=m["warna"], soft=m["soft"],
        grad=m["grad"], key=key,
        hub_cards=build_hub_cards(m["games"]),
        json_map=json_map, mek_icon=mek_icon, mek_label=mek_label,
        js_logic=JS_LOGIC,
    )
    out = OUT / f"game-{key}.html"
    out.write_text(html, encoding="utf-8")
    print(f"OK: {out.name} ({out.stat().st_size} bytes, {len(m['games'])} game)")

