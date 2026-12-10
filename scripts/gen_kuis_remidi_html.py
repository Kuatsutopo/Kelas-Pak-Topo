#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator HTML kuis Remidian & Pengayaan v2 + v3.
Menghasilkan:
  download/kuis_remidi_pengayaan_v2.html
  download/kuis_remidi_pengayaan_v3.html

Fitur (per permintaan Bapak):
- Siswa hanya melihat NILAI akhir (skor 0-100) + rincian PG/Isian.
- NO kunci jawaban, NO pembahasan, NO tombol ulasan, NO ranking.
- Nilai dikirim ke spreadsheet SAS 1 yang sama (backend lama), di tab baru:
  Remidi_Rekap_v2 / Remidi_Rekap_v3 (1 baris/siswa, kolom skor per mapel-jenis).
- Maks 2 kesempatan per (mapel, jenis, versi) per siswa.
- Backend dipanggil lewat action baru: "submitRemidi" & "attemptsRemidi"
  (kompatibel dengan backend lama — backend lama akan tetap menerima & menolak
   action tak dikenal secara default, jadi backend HARUS di-update — lihat
   update Code.gs).
"""
import os, json, base64

DL = "/home/z/my-project/download"
DATA_DIR = "/home/z/my-project/scripts/data"

# URL backend lama (dari kuis v1) — siswa akan pakai ini juga
BACKEND_URL = "https://script.google.com/macros/s/AKfycbzCXP3aPfZaRiosp6Yhji92X3Le59YmvpuXr08EkE2vo30E9nYPJmNH4IULJASpKM0/exec"

def build_html(versi, data):
    q_b64 = base64.b64encode(json.dumps(data, ensure_ascii=False).encode("utf-8")).decode("ascii")
    html = TEMPLATE.replace("__VERSI__", versi)
    html = html.replace("__BACKEND_URL__", BACKEND_URL)
    html = html.replace("__Q_B64__", q_b64)
    return html

TEMPLATE = r"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kuis Remidi __VERSI__ — SD Negeri 1 Tinggarjaya</title>
<style>
:root{
  --biru:#1d4ed8; --biru2:#3b82f6; --hijau:#16a34a; --hijau2:#86efac;
  --kuning:#f59e0b; --merah:#dc2626; --abu:#f3f4f6; --abu2:#e5e7eb;
  --border:#d1d5db; --bg:#f8fafc; --txt:#1f2937;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;
  margin:0;padding:0;background:var(--bg);color:var(--txt);line-height:1.5;
  font-size:clamp(14px,3.6vw,16px)}
.wrap{max-width:680px;margin:0 auto;padding:clamp(10px,3vw,18px);min-height:100vh}
.hidden{display:none!important}
h1{font-size:clamp(1.3rem,5vw,1.7rem);color:var(--biru);text-align:center;margin:0 0 6px}
h2{font-size:clamp(1.05rem,4vw,1.3rem);color:var(--biru);margin:18px 0 8px}
.small{font-size:clamp(11px,3vw,13px);color:#6b7280}
.center{text-align:center}
.card{background:#fff;border:1px solid var(--border);border-radius:14px;
  padding:clamp(14px,4vw,22px);box-shadow:0 2px 8px rgba(0,0,0,.04);margin-bottom:14px}
.btn{display:inline-block;border:none;border-radius:12px;padding:12px 20px;
  font-size:clamp(14px,3.6vw,16px);font-weight:700;cursor:pointer;text-align:center;
  width:100%;transition:.15s;background:var(--biru);color:#fff;text-decoration:none}
.btn:active{transform:scale(.98)}
.btn:disabled{background:#cbd5e1;cursor:not-allowed;color:#fff}
.btn.green{background:var(--hijau)}.btn.kuning{background:var(--kuning)}
.btn.merah{background:var(--merah)}.btn.outline{background:#fff;color:var(--biru);border:2px solid var(--biru)}
.btn.small{width:auto;padding:8px 14px;font-size:14px}
.row{display:flex;gap:10px;flex-wrap:wrap}
.row>*{flex:1 1 200px}
input,select,textarea{width:100%;padding:12px;border:1.5px solid var(--border);
  border-radius:10px;font-size:clamp(14px,3.6vw,16px);background:#fff;color:var(--txt)}
label{display:block;font-weight:600;margin:10px 0 5px;font-size:14px}
.alert{padding:10px 14px;border-radius:10px;margin:10px 0;font-size:13px}
.alert.info{background:#dbeafe;color:#1e40af;border:1px solid #93c5fd}
.alert.warn{background:#fef3c7;color:#92400e;border:1px solid #fcd34d}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.mp-card{background:#fff;border:2px solid var(--border);border-radius:12px;padding:14px;
  cursor:pointer;transition:.15s;text-align:left}
.mp-card:hover,.mp-card:active{border-color:var(--biru);background:#eff6ff}
.mp-card h3{margin:0 0 4px;font-size:15px;color:var(--biru)}
.mp-card .badge{display:inline-block;background:var(--abu2);border-radius:6px;
  padding:2px 8px;font-size:11px;margin-top:6px;color:#374151}
.mp-card .badge.full{background:#fef3c7;color:#92400e}
.mp-card .badge.done{background:#dcfce7;color:#166534}
.quiz-q{background:#fff;border:1px solid var(--border);border-radius:12px;
  padding:14px;margin-bottom:12px}
.qno{font-weight:800;color:var(--biru);margin-right:6px}
.qtipe{display:inline-block;background:var(--abu2);color:#374151;border-radius:6px;
  padding:1px 8px;font-size:11px;margin-left:6px}
.opsi{display:flex;align-items:flex-start;gap:8px;padding:10px;margin:6px 0;
  border:1.5px solid var(--border);border-radius:10px;cursor:pointer;font-size:14px}
.opsi:active{background:#eff6ff}
.opsi.pilih{border-color:var(--biru);background:#dbeafe}
.opsi input{margin-top:3px;flex:0 0 auto;width:auto}
.opsi label{margin:0;cursor:pointer;flex:1;font-weight:400}
.topbar{position:sticky;top:0;z-index:10;background:var(--bg);
  padding:8px 0;display:flex;justify-content:space-between;align-items:center;gap:8px}
.pill{background:#fff;border:1.5px solid var(--border);border-radius:999px;
  padding:4px 12px;font-size:12px;font-weight:700;color:var(--biru)}
.timer{background:var(--biru);color:#fff}
textarea.jawab{min-height:60px;resize:vertical}
.skor-besar{font-size:clamp(2.6rem,13vw,3.6rem);font-weight:800;text-align:center;line-height:1}
.skor-besar.hijau{color:var(--hijau)}.skor-besar.kuning{color:var(--kuning)}.skor-besar.merah{color:var(--merah)}
table{width:100%;border-collapse:collapse;margin:8px 0;font-size:14px}
th,td{border:1px solid var(--border);padding:7px 9px;text-align:left}
th{background:#eff6ff;color:var(--biru);font-weight:700}
.nav-row{display:flex;justify-content:space-between;gap:8px;margin:10px 0}
.spinner{display:inline-block;width:18px;height:18px;border:3px solid #fff;
  border-top-color:transparent;border-radius:50%;animation:spin 1s linear infinite;vertical-align:middle}
@keyframes spin{to{transform:rotate(360deg)}}
@media(max-width:480px){
  .grid2{grid-template-columns:1fr 1fr}
  .opsi{padding:8px;font-size:13px}
}
.footer-note{margin-top:10px;padding:8px 12px;background:#fff;
  border:1px dashed var(--border);border-radius:8px;font-size:12px;color:#6b7280;text-align:center}
</style>
</head>
<body>
<div class="wrap">

<!-- ====== WELCOME ====== -->
<section id="welcome" class="hidden">
  <div class="card">
    <h1>📝 Kuis Remidi <span id="ver-tag">__VERSI__</span></h1>
    <p class="center small">SD Negeri 1 Tinggarjaya · Kelas 4 · T.P. 2026/2027 · SAS 1</p>
    <div class="alert info" style="margin-top:14px">
      <b>Petunjuk:</b> Setiap mapel terdiri dari <b>Remidian</b> (10 PG + 5 Isian) dan
      <b>Pengayaan</b> (3 PG + 2 Isian). Kamu memiliki <b>2 kesempatan</b> untuk tiap
      mapel &amp; jenis. Setelah selesai, kamu <b>hanya akan melihat nilai</b> akhir —
      kunci dan pembahasan tidak ditampilkan.
    </div>
    <label>Nama Lengkap</label>
    <input id="in-nama" placeholder="Tulis nama lengkap" autocomplete="name">
    <label>Kelas</label>
    <select id="in-kelas">
      <option value="">— Pilih kelas —</option>
      <option>4A</option><option>4B</option><option>4C</option>
      <option>4D</option><option>4E</option><option>4F</option><option>Kelas 4</option>
    </select>
    <label>No. Absen</label>
    <input id="in-absen" type="number" placeholder="Contoh: 5" min="1" max="50">
    <button class="btn" style="margin-top:16px" onclick="enterDashboard()">Masuk →</button>
    <p class="small center" style="margin-top:8px">Nilaimu akan tersimpan otomatis ke rekap nilai guru.</p>
  </div>
</section>

<!-- ====== DASHBOARD ====== -->
<section id="dashboard" class="hidden">
  <div class="topbar">
    <span class="pill" id="db-siswa">—</span>
    <span class="pill" id="db-mode">Mode: —</span>
  </div>
  <h2>Pilih Mapel &amp; Jenis</h2>
  <p class="small">Setiap papan bisa dikerjakan 2× kesempatan. Klik untuk mulai.</p>
  <div id="mp-list" class="grid2" style="margin-top:10px"></div>
  <div class="nav-row">
    <button class="btn outline small" onclick="logout()">↩ Ganti Siswa</button>
  </div>
  <div id="sync-status" class="small center" style="margin-top:8px"></div>
</section>

<!-- ====== QUIZ ====== -->
<section id="quiz" class="hidden">
  <div class="topbar">
    <span class="pill" id="q-judul">—</span>
    <span class="pill timer" id="q-timer">00:00</span>
    <span class="pill" id="q-kesempatan">—</span>
  </div>
  <div class="nav-row">
    <button class="btn outline small" onclick="keluarQuiz()">← Keluar</button>
  </div>
  <div id="soal-list"></div>
  <button class="btn green" id="btn-submit" onclick="kumpulkan()">Kumpulkan &amp; Lihat Nilai</button>
  <p class="small center" style="margin-top:8px">Sesudah dikumpulkan, nilai langsung tampil. Kunci &amp; pembahasan tidak ditampilkan.</p>
</section>

<!-- ====== RESULT ====== -->
<section id="result" class="hidden">
  <div class="topbar">
    <span class="pill" id="r-judul">—</span>
    <span class="pill" id="r-kesempatan">—</span>
  </div>
  <div class="card">
    <p class="center small">Nilai kamu untuk</p>
    <h2 class="center" id="r-mapel" style="margin:4px 0">—</h2>
    <div class="skor-besar" id="r-skor">0</div>
    <div class="center small">dari skor 100</div>
    <div id="r-detail" class="center" style="margin-top:10px"></div>
  </div>
  <div class="nav-row">
    <button class="btn outline small" onclick="kembaliDashboard()">← Kembali</button>
    <button class="btn green small" id="btn-lagi" onclick="kerjakanLagi()">Kerjakan Lagi</button>
  </div>
  <div class="footer-note" id="r-foot"></div>
</section>

</div>

<script>
// ============ CONFIG ============
const CONFIG = {
  BACKEND_URL: "__BACKEND_URL__",
  SEKOLAH: "SD Negeri 1 Tinggarjaya",
  VERSI: "__VERSI__",
  MAX_ATTEMPTS: 2,
  // kunci pengaman soal di localStorage (per versi)
  LS_ATTEMPTS: "remidi_pengayaan_attempts___VERSI__",
};
const MAPEL_LIST = ["Matematika","Bahasa Indonesia","IPAS","Pendidikan Pancasila","Bahasa Inggris","Bahasa Jawa","Seni Rupa","Budaya Banyumasan"];
const JENIS_LIST = ["Remidian","Pengayaan"];

// ============ DATA SOAL (base64) ============
const _Q = "__Q_B64__";
let SOAL = {};
try {
  SOAL = JSON.parse(atob(_Q));
}catch(e){
  alert("Data soal rusak. Hubungi guru.");
  throw e;
}

// ============ STATE ============
let SISWA = null;
let CUR = {mapel:null, jenis:null, attempt:0, soal:[], jawaban:{}, start:0, timer:null};

// ============ UTIL ============
const $ = (id)=>document.getElementById(id);
const esc = (s)=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function show(id){
  ["welcome","dashboard","quiz","result"].forEach(x=>$(x).classList.add("hidden"));
  $(id).classList.remove("hidden");
  window.scrollTo(0,0);
}
function loadSiswa(){
  try{return JSON.parse(localStorage.getItem("remidi_pengayaan_siswa_"+CONFIG.VERSI)||"null");}catch(e){return null;}
}
function saveSiswa(){localStorage.setItem("remidi_pengayaan_siswa_"+CONFIG.VERSI,JSON.stringify(SISWA));}
function loadAttempts(){try{return JSON.parse(localStorage.getItem(CONFIG.LS_ATTEMPTS)||"{}");}catch(e){return {};}}
function saveAttempts(a){localStorage.setItem(CONFIG.LS_ATTEMPTS,JSON.stringify(a));}
function keySiswa(){return (SISWA.nama.toLowerCase()+"|"+SISWA.kelas.toLowerCase()+"|"+SISWA.absen);}

// ============ WELCOME → DASHBOARD ============
function enterDashboard(){
  const nama=$("in-nama").value.trim();
  const kelas=$("in-kelas").value;
  const absen=parseInt($("in-absen").value,10);
  if(!nama){alert("Nama harus diisi.");return;}
  if(!kelas){alert("Kelas harus dipilih.");return;}
  if(!absen||absen<1){alert("No. absen tidak valid.");return;}
  SISWA={nama:nama,kelas:kelas,absen:absen};
  saveSiswa();
  startDashboard();
}
function logout(){
  if(!confirm("Ganti siswa? Data kesempatan tetap tersimpan di perangkat ini & di server."))return;
  SISWA=null;
  localStorage.removeItem("remidi_pengayaan_siswa_"+CONFIG.VERSI);
  show("welcome");
}
function startDashboard(){
  $("db-siswa").textContent=SISWA.nama+" · "+SISWA.kelas+" · absen "+SISWA.absen;
  $("db-mode").innerHTML="Mode: <b>—</b>";
  syncAttempts();
  show("dashboard");
}
async function syncAttempts(){
  let att=loadAttempts();
  // ambil dari backend
  if(CONFIG.BACKEND_URL){
    try{
      const r=await apiGet("attemptsRemidi",{nama:SISWA.nama,kelas:SISWA.kelas,absen:SISWA.absen,versi:CONFIG.VERSI});
      if(r&&r.attempts){
        const sv=r.attempts;
        for(const k in sv){
          const sk=sv[k]||{count:0,best_score:0};
          const lo=att[k]||{count:0,best_score:0};
          att[k]={count:Math.max(sk.count||0,lo.count||0),best_score:Math.max(sk.best_score||0,lo.best_score||0)};
        }
        saveAttempts(att);
        $("db-mode").innerHTML="Mode: <b>Online</b> ✅ — kesempatan tersinkron dari server";
      }else{
        $("db-mode").innerHTML="Mode: <b>Lokal</b> (perangkat ini)";
      }
    }catch(e){
      $("db-mode").innerHTML="Mode: <b>Lokal</b> (perangkat ini)";
    }
  }else{
    $("db-mode").innerHTML="Mode: <b>Lokal</b> (URL backend belum dipasang)";
  }
  renderMapel(att);
}
function renderMapel(att){
  const box=$("mp-list");box.innerHTML="";
  // mapel x jenis = 8 kartu
  MAPEL_LIST.forEach(mp=>{
    JENIS_LIST.forEach(jn=>{
      const kode=mp+"|"+jn;
      const st=att[kode]||{count:0,best_score:0};
      const sisa=CONFIG.MAX_ATTEMPTS-st.count;
      const full=st.count>=CONFIG.MAX_ATTEMPTS;
      const div=document.createElement("div");
      div.className="mp-card";
      const badge=full
        ? '<span class="badge done">✅ '+st.best_score+'/100 · selesai</span>'
        : (st.count>0?'<span class="badge">terbaik '+st.best_score+' · sisa '+sisa+'×</span>':'<span class="badge">sisa '+sisa+'×</span>');
      div.innerHTML='<h3>'+mp+'</h3><div class="small">'+jn+'</div>'+badge;
      div.onclick=()=>startQuiz(mp,jn);
      if(full)div.style.opacity="0.6";
      box.appendChild(div);
    });
  });
}

// ============ QUIZ ============
function startQuiz(mp,jn){
  let att=loadAttempts();
  const kode=mp+"|"+jn;
  const st=att[kode]||{count:0,best_score:0};
  if(st.count>=CONFIG.MAX_ATTEMPTS){
    alert("Kesempatan untuk "+mp+" ("+jn+") sudah habis.");
    return;
  }
  CUR.mapel=mp;CUR.jenis=jn;CUR.attempt=st.count+1;
  CUR.soal=SOAL[mp][jn];
  CUR.jawaban={};
  CUR.start=Date.now();
  $("q-judul").textContent="Kuis Remidi "+mp+" "+CONFIG.VERSI+" · "+jn;
  $("q-kesempatan").textContent="Kesempatan "+CUR.attempt+"/"+CONFIG.MAX_ATTEMPTS;
  renderSoal();
  startTimer();
  show("quiz");
}
function renderSoal(){
  const box=$("soal-list");box.innerHTML="";
  CUR.soal.forEach((s,i)=>{
    const div=document.createElement("div");
    div.className="quiz-q";
    const tipeLabel=s.tipe==="pg"?"PG":s.tipe==="isian"?"Isian":"Uraian";
    let isi='<div><span class="qno">'+(i+1)+'</span>'+esc(s.q)+' <span class="qtipe">'+tipeLabel+'</span></div>';
    if(s.tipe==="pg"){
      s.opsi.forEach((op,idx)=>{
        isi+='<div class="opsi" data-no="'+i+'" data-idx="'+idx+'" onclick="pilihPG(this)">'+
          '<input type="radio" name="q'+i+'" value="'+idx+'" id="q'+i+'o'+idx+'">'+
          '<label for="q'+i+'o'+idx+'"><b>'+String.fromCharCode(65+idx)+'.</b> '+esc(op)+'</label></div>';
      });
    }else{
      isi+='<textarea class="jawab" data-no="'+i+'" placeholder="Tulis jawaban singkat di sini..." oninput="ketikIsian(this)"></textarea>';
    }
    div.innerHTML=isi;
    box.appendChild(div);
  });
}
function pilihPG(el){
  const no=parseInt(el.dataset.no,10);
  const idx=parseInt(el.dataset.idx,10);
  CUR.jawaban[no]=idx;
  // visual
  const sibs=el.parentNode.querySelectorAll(".opsi[data-no='"+no+"']");
  sibs.forEach(s=>s.classList.remove("pilih"));
  el.classList.add("pilih");
  const r=el.querySelector("input[type=radio]");
  if(r)r.checked=true;
}
function ketikIsian(el){
  const no=parseInt(el.dataset.no,10);
  CUR.jawaban[no]=el.value;
}
function startTimer(){
  if(CUR.timer)clearInterval(CUR.timer);
  CUR.timer=setInterval(()=>{
    const s=Math.floor((Date.now()-CUR.start)/1000);
    const mm=String(Math.floor(s/60)).padStart(2,"0");
    const ss=String(s%60).padStart(2,"0");
    $("q-timer").textContent=mm+":"+ss;
  },1000);
}
function stopTimer(){if(CUR.timer){clearInterval(CUR.timer);CUR.timer=null;}}
function keluarQuiz(){
  if(!confirm("Keluar dari kuis? Jawaban sementara akan hilang (kesempatan tidak berkurang)."))return;
  stopTimer();startDashboard();
}

// ============ GRADING ============
function norm(s){return String(s==null?"":s).trim().toLowerCase().replace(/\s+/g," ").replace(/[.,]/g,function(c){return c==="."?"":",";});}
// normalisasi longgar: hapus titik, koma, spasi ganda, lower
function normLoose(s){return String(s==null?"":s).trim().toLowerCase().replace(/[\s.,]/g,"");}
function nilaiIsian(jawabanUser, kunci){
  // kunci bisa string atau array string
  const keys=Array.isArray(kunci)?kunci:[kunci];
  const u=normLoose(jawabanUser);
  if(!u)return 0;
  for(const k of keys){
    if(normLoose(k)===u)return 1; // 1 poin penuh
  }
  // cek partial: kunci mengandung "= 1/2" artinya dua jawaban benar diterima
  return 0;
}
function gradeAll(){
  let pg=0,isian=0;
  CUR.soal.forEach((s,i)=>{
    const u=CUR.jawaban[i];
    if(s.tipe==="pg"){
      if(u===s.jawaban)pg++;
    }else if(s.tipe==="isian"){
      if(nilaiIsian(u,s.jawaban)===1)isian++;
    }
  });
  // skor 0-100: PG = (benar/totalPG)*60, Isian=(benar/totalIsian)*40
  const tPG=CUR.soal.filter(s=>s.tipe==="pg").length;
  const tIs=CUR.soal.filter(s=>s.tipe==="isian").length;
  const pPG=tPG?Math.round(pg/tPG*60*10)/10:0;
  const pIs=tIs?Math.round(isian/tIs*40*10)/10:0;
  const skor100=Math.round((pPG+pIs)*10)/10;
  return {pg,isian,tPG,tIs,skor100};
}

// ============ SUBMIT ============
let SUBMIT_LOCK=false;
async function kumpulkan(){
  // cek soal kosong
  let kosong=0;
  CUR.soal.forEach((s,i)=>{
    const u=CUR.jawaban[i];
    const filled=s.tipe==="pg"?(u!==null&&u!==undefined):(u&&u.trim());
    if(!filled)kosong++;
  });
  if(kosong>0){
    if(!confirm("Masih ada "+kosong+" soal yang belum dijawab. Tetap kumpulkan?"))return;
  }
  if(SUBMIT_LOCK)return;
  SUBMIT_LOCK=true;
  const btn=$("btn-submit");const old=btn.textContent;btn.disabled=true;
  btn.innerHTML='<span class="spinner"></span> Mengoreksi…';
  try{
    const hasil=gradeAll();
    const durasi=Math.floor((Date.now()-CUR.start)/1000);
    // simpan lokal
    let att=loadAttempts();
    const kode=CUR.mapel+"|"+CUR.jenis;
    const prev=att[kode]||{count:0,best_score:0};
    const newCount=prev.count+1;
    const best=Math.max(prev.best_score||0,hasil.skor100);
    att[kode]={count:newCount,best_score:best};
    saveAttempts(att);
    // kirim backend
    let online=false;
    if(CONFIG.BACKEND_URL){
      try{
        const r=await apiPost("submitRemidi",{
          nama:SISWA.nama,kelas:SISWA.kelas,absen:SISWA.absen,
          mapel:CUR.mapel,jenis:CUR.jenis,versi:CONFIG.VERSI,
          attempt:newCount,skor:hasil.skor100,
          pg:hasil.pg,isian:hasil.isian,
          totalPG:hasil.tPG,totalIs:hasil.tIs,
          durasi:durasi
        });
        if(r&&r.ok)online=true;
      }catch(e){online=false;}
    }
    showResult(hasil,online);
  }catch(e){
    alert("Terjadi kesalahan saat mengoreksi: "+e.message);
  }finally{
    SUBMIT_LOCK=false;btn.disabled=false;btn.textContent=old;
  }
}

// ============ RESULT (HANYA nilai) ============
function showResult(hasil,online){
  stopTimer();
  $("r-judul").textContent="Kuis Remidi "+CUR.mapel+" "+CONFIG.VERSI+" · "+CUR.jenis;
  $("r-kesempatan").textContent="Kesempatan "+CUR.attempt+"/"+CONFIG.MAX_ATTEMPTS;
  $("r-mapel").textContent="Kuis Remidi "+CUR.mapel+" "+CONFIG.VERSI+" ("+CUR.jenis+")";
  const sk=$("r-skor");sk.textContent=hasil.skor100;
  sk.className="skor-besar"+(hasil.skor100>=80?" hijau":hasil.skor100>=60?" kuning":" merah");
  $("r-detail").innerHTML=
    '<table>'+
    '<tr><th>Bagian</th><th>Benar</th><th>Total</th><th>Bobot</th></tr>'+
    '<tr><td>Pilihan Ganda</td><td>'+hasil.pg+'</td><td>'+hasil.tPG+'</td><td>60</td></tr>'+
    '<tr><td>Isian Singkat</td><td>'+hasil.isian+'</td><td>'+hasil.tIs+'</td><td>40</td></tr>'+
    '<tr style="font-weight:800;color:var(--biru)"><td>Nilai Akhir</td><td colspan="3">'+hasil.skor100+' / 100</td></tr>'+
    '</table>'+
    '<div class="small">Durasi: '+Math.floor((Date.now()-CUR.start)/60000)+' menit · '+(online?'✅ tersimpan ke rekap guru':'tersimpan lokal di perangkat ini')+'</div>';
  // tombol lagi
  const att=loadAttempts()[CUR.mapel+"|"+CUR.jenis]||{count:CUR.attempt};
  const sisa=CONFIG.MAX_ATTEMPTS-att.count;
  const btn=$("btn-lagi");
  if(sisa>0){btn.disabled=false;btn.textContent="🔁 Kerjakan Lagi ("+sisa+"× tersisa)";}
  else{btn.disabled=true;btn.textContent="✅ Selesai (kesempatan habis)";}
  $("r-foot").innerHTML='<b>Catatan:</b> Kunci jawaban &amp; pembahasan tidak ditampilkan. '+(online?'Nilai sudah masuk rekap guru.':'Nilai tersimpan di perangkat ini; hubungi guru jika nilaimu belum masuk rekap.');
  show("result");
}
function kerjakanLagi(){startQuiz(CUR.mapel,CUR.jenis);}
function kembaliDashboard(){startDashboard();}

// ============ API ============
async function apiGet(action,params){
  let u=CONFIG.BACKEND_URL+(CONFIG.BACKEND_URL.includes("?")?"&":"?")+"action="+encodeURIComponent(action);
  for(const k in params)u+="&"+encodeURIComponent(k)+"="+encodeURIComponent(params[k]);
  const r=await fetch(u,{method:"GET"});
  if(!r.ok)throw new Error("HTTP "+r.status);
  return await r.json();
}
async function apiPost(action,body){
  const u=CONFIG.BACKEND_URL+(CONFIG.BACKEND_URL.includes("?")?"&":"?")+"action="+encodeURIComponent(action);
  const r=await fetch(u,{method:"POST",body:JSON.stringify(body),headers:{"Content-Type":"text/plain;charset=utf-8"}});
  if(!r.ok)throw new Error("HTTP "+r.status);
  return await r.json();
}

// ============ INIT ============
(function init(){
  $("ver-tag").textContent=CONFIG.VERSI;
  const s=loadSiswa();
  if(s){SISWA=s;startDashboard();}
  else{show("welcome");}
})();
</script>
</body>
</html>
"""

for ver, fn in [("v2","kuis_remidi_pengayaan_v2.html"),("v3","kuis_remidi_pengayaan_v3.html")]:
    data = json.load(open(os.path.join(DATA_DIR, f"soal_{ver}.json"), encoding="utf-8"))
    html = build_html(ver, data)
    out = os.path.join(DL, fn)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{fn}: {len(html):,} bytes  ({os.path.getsize(out)} di disk)")
print("DONE")
