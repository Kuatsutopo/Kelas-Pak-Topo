# -*- coding: utf-8 -*-
"""Generator aplikasi kuis HTML siswa (self-contained) dari data soal.

Output: download/kuis_sas1_kelas4_sd1_tinggarjaya.html
- Login: nama, kelas (4A-4F), nomor absen
- 8 mapel, 30 soal/mapel
- Maks 2 kesempatan per mapel (tracking lokal + backend)
- Skor langsung muncul + peringkat langsung
- Backend opsional (Google Apps Script); tanpa backend = mode lokal (localStorage)
- Soal+jawaban di-encode base64 (mild obfuscation, bukan keamanan sejati)
"""
import base64, json, importlib.util
from pathlib import Path

SOAL_DIR = Path("/home/z/my-project/scripts/soal")
OUT = Path("/home/z/my-project/download/kuis_sas1_kelas4_sd1_tinggarjaya.html")

# Muat semua modul soal
MAPEL_ORDER = ["matematika","b_indonesia","b_inggris","ipas","pancasila","b_jawa","seni_rupa","b_banyumas"]
MAPEL_LABEL = {
    "matematika":"Matematika",
    "b_indonesia":"Bahasa Indonesia",
    "b_inggris":"Bahasa Inggris",
    "ipas":"IPAS",
    "pancasila":"Pendidikan Pancasila",
    "b_jawa":"Bahasa Jawa",
    "seni_rupa":"Seni Rupa",
    "b_banyumas":"Budaya Banyumasan",
}
all_questions = {}
for stem in MAPEL_ORDER:
    spec = importlib.util.spec_from_file_location(stem, SOAL_DIR / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    all_questions[MAPEL_LABEL[stem]] = mod.SOAL

payload = json.dumps(all_questions, ensure_ascii=False)
encoded = base64.b64encode(payload.encode("utf-8")).decode("ascii")

HTML = r"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/png" href="/logo-sd-256.png">
<link rel="apple-touch-icon" href="/logo-sd-512.png">
<title>Kuis Latihan SAS 1 - Kelas 4 SD Negeri 1 Tinggarjaya</title>
<style>
:root{
  --biru:#1d4ed8; --biru2:#2563eb; --biru3:#3b82f6; --hijau:#16a34a; --hijau2:#22c55e;
  --merah:#dc2626; --kuning:#f59e0b; --abu:#64748b; --bg:#f1f5f9; --bg2:#e2e8f0;
  --putih:#ffffff; --teks:#0f172a; --teks2:#334155; --border:#cbd5e1;
  --shadow:0 4px 14px rgba(15,23,42,.08);
}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth}
body{font-family:'Segoe UI',system-ui,-apple-system,Roboto,Arial,sans-serif;background:var(--bg);color:var(--teks);line-height:1.5;font-size:16px;padding-bottom:20px}
.wrap{max-width:760px;margin:0 auto;padding:14px}
header.top{background:linear-gradient(135deg,var(--biru),var(--biru3));color:#fff;padding:18px 14px;border-radius:14px;box-shadow:var(--shadow);text-align:center;margin-bottom:14px}
header.top h1{font-size:clamp(1.1rem,4vw,1.5rem);font-weight:800;letter-spacing:.3px}
header.top p{font-size:clamp(.8rem,3vw,.95rem);opacity:.95;margin-top:4px}
.card{background:var(--putih);border-radius:14px;padding:18px 16px;box-shadow:var(--shadow);margin-bottom:14px;border:1px solid var(--border)}
.card h2{font-size:1.15rem;color:var(--biru);margin-bottom:10px}
label{display:block;font-weight:600;font-size:.92rem;margin:10px 0 4px;color:var(--teks2)}
input,select,textarea{width:100%;padding:11px 12px;border:1.5px solid var(--border);border-radius:10px;font-size:1rem;background:#fff;font-family:inherit;color:var(--teks)}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--biru3);box-shadow:0 0 0 3px rgba(59,130,246,.15)}
input.err,select.err{border-color:var(--merah);background:#fef2f2}
.row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:480px){.row{grid-template-columns:1fr}}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;width:100%;padding:13px 16px;border:none;border-radius:11px;font-size:1rem;font-weight:700;cursor:pointer;transition:transform .08s,opacity .15s;color:#fff;background:var(--biru)}
.btn:active{transform:scale(.98)}
.btn:disabled{opacity:.5;cursor:not-allowed}
.btn.hijau{background:var(--hijau)}
.btn.merah{background:var(--merah)}
.btn.abu{background:var(--abu)}
.btn.ghost{background:#fff;color:var(--teks2);border:1.5px solid var(--border)}
.btn.out{width:auto;padding:9px 16px}
.small{font-size:.82rem;color:var(--abu)}
.pill{display:inline-block;background:var(--bg2);color:var(--teks2);padding:3px 10px;border-radius:999px;font-size:.78rem;font-weight:600}
.pill.hijau{background:#dcfce7;color:#15803d}
.pill.kuning{background:#fef3c7;color:#b45309}
.pill.merah{background:#fee2e2;color:#b91c1c}
.pill.biru{background:#dbeafe;color:#1e40af}
.grid-mapel{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
@media(max-width:480px){.grid-mapel{grid-template-columns:1fr}}
.mcard{background:#fff;border:1.5px solid var(--border);border-radius:12px;padding:14px;cursor:pointer;transition:border-color .15s,transform .08s;display:flex;flex-direction:column;gap:6px}
.mcard:hover{border-color:var(--biru3)}
.mcard:active{transform:scale(.98)}
.mcard.selesai{opacity:.7;background:#f8fafc}
.mcard h3{font-size:1rem;color:var(--teks);display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.mcard .meta{font-size:.82rem;color:var(--abu)}
.skor-besar{font-size:clamp(2.4rem,12vw,3.4rem);font-weight:800;color:var(--biru);text-align:center;line-height:1}
.skor-besar.hijau{color:var(--hijau)}.skor-besar.kuning{color:var(--kuning)}.skor-besar.merah{color:var(--merah)}
.center{text-align:center}
.mt8{margin-top:8px}.mt12{margin-top:12px}.mt16{margin-top:16px}.mt20{margin-top:20px}
.q{border-bottom:1px dashed var(--border);padding:14px 0}
.q:first-child{padding-top:4px}
.q .qno{font-weight:800;color:var(--biru);margin-right:4px}
.q .qtipe{font-size:.72rem;font-weight:700;padding:2px 7px;border-radius:6px;margin-left:6px;vertical-align:middle}
.q .qtipe.pg{background:#dbeafe;color:#1e40af}
.q .qtipe.isian{background:#fef3c7;color:#b45309}
.q .qtipe.uraian{background:#ede9fe;color:#6d28d9}
.q .pertanyaan{margin:6px 0 8px;font-weight:600;color:var(--teks)}
.opsi{display:flex;gap:8px;align-items:flex-start;padding:9px 11px;border:1.5px solid var(--border);border-radius:9px;margin:6px 0;cursor:pointer;font-size:.95rem}
.opsi:hover{border-color:var(--biru3)}
.opsi input{margin-top:3px;width:auto}
.opsi label{cursor:pointer;font-weight:500;margin:0;color:var(--teks)}
.opsi.benar{background:#dcfce7;border-color:var(--hijau2)}
.opsi.salah{background:#fee2e2;border-color:var(--merah)}
.opsi.pilih{background:#dbeafe;border-color:var(--biru3)}
.nav-q{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;margin:10px 0}
.nav-q button{width:34px;height:34px;border:1.5px solid var(--border);background:#fff;border-radius:8px;font-size:.82rem;font-weight:700;cursor:pointer;color:var(--teks2)}
.nav-q button.aktif{background:var(--biru);color:#fff;border-color:var(--biru)}
.nav-q button.jawab{background:#dcfce7;border-color:var(--hijau2);color:#15803d}
.bar{height:8px;background:var(--bg2);border-radius:999px;overflow:hidden}
.bar>i{display:block;height:100%;background:linear-gradient(90deg,var(--biru3),var(--biru));transition:width .3s}
.tag-mem{font-size:.78rem;color:var(--abu);font-weight:600}
table{width:100%;border-collapse:collapse;font-size:.9rem;margin-top:8px}
table th,table td{padding:7px 8px;border-bottom:1px solid var(--border);text-align:left}
table th{background:var(--bg2);font-size:.82rem;color:var(--teks2)}
table tr.me{background:#fffbeb;font-weight:700}
.rv{background:#f8fafc;border:1px solid var(--border);border-radius:8px;padding:8px 10px;margin:6px 0;font-size:.9rem}
.rv .ok{color:var(--hijau);font-weight:700}.rv .no{color:var(--merah);font-weight:700}
.rv .kb{background:#fef3c7;padding:1px 6px;border-radius:5px;font-size:.78rem;margin:0 2px}
.alert{padding:10px 12px;border-radius:10px;font-size:.88rem;margin:8px 0}
.alert.info{background:#dbeafe;color:#1e40af;border:1px solid #93c5fd}
.alert.warn{background:#fef3c7;color:#b45309;border:1px solid #fcd34d}
.alert.err{background:#fee2e2;color:#b91c1c;border:1px solid #fca5a5}
.spinner{display:inline-block;width:18px;height:18px;border:2.5px solid var(--bg2);border-top-color:var(--biru);border-radius:50%;animation:sp .7s linear infinite;vertical-align:-3px}
@keyframes sp{to{transform:rotate(360deg)}}
.hidden{display:none!important}
.konf{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.box-info{background:#eff6ff;border-left:4px solid var(--biru3);padding:10px 12px;border-radius:0 8px 8px 0;font-size:.88rem;color:var(--teks2)}
.foot{text-align:center;color:var(--abu);font-size:.78rem;padding:10px 0 4px}
.timer{display:inline-flex;align-items:center;gap:5px;background:#0f172a;color:#fff;padding:5px 12px;border-radius:999px;font-size:.85rem;font-weight:700;font-variant-numeric:tabular-nums}
.topbar{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
.sticky-nav{position:sticky;top:0;background:var(--bg);padding:8px 0;z-index:10;margin:-6px -4px 6px}
</style>
</head>
<body>
<div class="wrap">

<header class="top">
  <img src="/logo-sd-512.png" alt="Logo SD Negeri 1 Tinggarjaya" style="width:44px;height:44px;border-radius:10px;object-fit:contain;background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.25);margin-bottom:6px">
  <h1>📚 Kuis Latihan SAS 1</h1>
  <p>Kelas 4 &mdash; SD Negeri 1 Tinggarjaya &middot; T.P. 2026/2027</p>
</header>

<!-- ============ WELCOME ============ -->
<section id="welcome">
  <div class="card">
    <h2>Selamat Datang, Ananda! 👋</h2>
    <p class="small">Tulis nama, kelas, dan nomor absenmu untuk memulai. Kerjakan dengan jujur dan tenang.</p>
    <div class="alert info">Petunjuk: Setiap mata pelajaran boleh dikerjakan <b>maksimal 2 kali</b>. Skor dan peringkat akan langsung muncul setelah kamu selesai.</div>
    <label for="in-nama">Nama Lengkap <span style="color:var(--merah)">*</span></label>
    <input id="in-nama" type="text" placeholder="Contoh: Siti Aisyah" autocomplete="off">
    <label for="in-kelas">Kelas <span style="color:var(--merah)">*</span></label>
    <select id="in-kelas">
      <option value="">— pilih kelas —</option>
      <option value="4A">4A</option><option value="4B">4B</option><option value="4C">4C</option>
      <option value="4D">4D</option><option value="4E">4E</option><option value="4F">4F</option>
      <option value="Kelas 4">Kelas 4 (Rombongan Tunggal)</option>
    </select>
    <label for="in-absen">Nomor Absen <span style="color:var(--merah)">*</span></label>
    <input id="in-absen" type="number" min="1" max="60" placeholder="Contoh: 12" autocomplete="off">
    <button class="btn mt16" id="btn-masuk">🚀 Masuk &amp; Mulai Kuis</button>
    <div class="alert warn hidden" id="welcome-err"></div>
  </div>
  <div class="box-info mt12">
    <b>Catatan untuk Guru:</b> Skor siswa akan otomatis tersimpan di spreadsheet Google jika backend sudah dipasang. Lihat panduan setup pada file <b>Panduan_Setup_Kuis.docx</b>. Jika backend belum dipasang, kuis tetap jalan dengan mode lokal (peringkat hanya dari perangkat yang dipakai).
  </div>
</section>

<!-- ============ DASHBOARD ============ -->
<section id="dashboard" class="hidden">
  <div class="card">
    <div class="konf">
      <div>
        <span class="pill biru" id="db-nama">-</span>
        <span class="pill" id="db-kelas">-</span>
        <span class="pill" id="db-absen">-</span>
      </div>
      <button class="btn abu out" id="btn-logout">Keluar</button>
    </div>
    <h2 class="mt12">Pilih Mata Pelajaran</h2>
    <p class="small">Klik salah satu kartu untuk mulai. Tanda <b>(x/2)</b> = kesempatan yang sudah dipakai.</p>
    <div class="grid-mapel mt12" id="grid-mapel"></div>
    <div class="alert info mt12" id="db-mode">Mode: <b>menunggu backend…</b></div>
  </div>
</section>

<!-- ============ QUIZ ============ -->
<section id="quiz" class="hidden">
  <div class="card sticky-nav">
    <div class="konf">
      <div>
        <span class="pill biru" id="q-mapel">-</span>
        <span class="pill" id="q-kesempatan">Kesempatan 1/2</span>
      </div>
      <span class="timer" id="q-timer">⏱ 00:00</span>
      <button class="btn merah out" id="btn-batal">Batal</button>
    </div>
    <div class="bar mt8"><i id="q-progress" style="width:0%"></i></div>
    <div class="nav-q mt8" id="nav-q"></div>
  </div>
  <div class="card">
    <div id="daftar-soal"></div>
    <button class="btn hijau mt16" id="btn-submit">✅ Kumpulkan &amp; Lihat Skor</button>
    <div class="alert warn hidden mt12" id="quiz-err"></div>
  </div>
</section>

<!-- ============ RESULT ============ -->
<section id="result" class="hidden">
  <div class="card center">
    <h2>Hasil Kuis</h2>
    <div class="pill" id="r-mapel">-</div>
    <div class="pill" id="r-kesempatan">-</div>
    <div class="skor-besar mt8" id="r-skor">0</div>
    <div class="small">dari skor 100</div>
    <div class="mt12" id="r-detail"></div>
    <div class="mt12" id="r-ranking"></div>
    <div class="mt16 konf">
      <button class="btn ghost" id="btn-ulasan">📖 Lihat Ulasan Jawaban</button>
      <button class="btn hijau" id="btn-coba-lagi">🔁 Kerjakan Lagi</button>
      <button class="btn" id="btn-kembali-dash">🏠 Pilih Mapel Lain</button>
    </div>
  </div>
  <div class="card hidden" id="ulasan-box">
    <h2>Ulasan Jawaban</h2>
    <p class="small">Tulisan hijau = jawaban benar, merah = jawaban kamu. Pembahasan di bawah setiap soal.</p>
    <div id="ulasan-list" class="mt12"></div>
  </div>
</section>

<div class="foot">Kuis Latihan SAS 1 &middot; SD Negeri 1 Tinggarjaya &middot; dibuat untuk pembelajaran siswa kelas 4</div>
</div>

<script>
// ============ CONFIG (guru dapat mengubah) ============
const CONFIG = {
  BACKEND_URL: "https://script.google.com/macros/s/AKfycbzCXP3aPfZaRiosp6Yhji92X3Le59YmvpuXr08EkE2vo30E9nYPJmNH4IULJASpKM0/exec",  // Backend Google Apps Script (rekap nilai ke spreadsheet guru)
  SEKOLAH: "SD Negeri 1 Tinggarjaya",
  MAX_ATTEMPTS: 2,
  KELAS_LIST: ["4A","4B","4C","4D","4E","4F","Kelas 4"],
};
// Soal+jawaban di-encode base64 (mild obfuscation)
const _Q = "__ENCODED__";
const QUESTIONS = JSON.parse(decodeURIComponent(escape(atob(_Q))));

// ============ STATE ============
const $ = id => document.getElementById(id);
const LS = {
  state:"kuis_sas1_state_v1",
  attempts:"kuis_sas1_attempts_v1",
  ranks:"kuis_sas1_ranks_v1",
};
let SISWA = null;     // {nama,kelas,absen}
let CUR_MAPEL = null;
let CUR_SOAL = [];
let CUR_JAWABAN = {};
let CUR_ATTEMPT = 1;
let TIMER_ID = null, TIMER_START = 0, TIMER_SEC = 0;
let SUBMIT_LOCK = false;

// ============ ANTI-KECURANGAN (hanya aktif saat kuis berjalan) ============
let AC_AKTIF = false, AC_PELANGGARAN = 0, AC_BATAS = 3, AC_LOCK = false, AC_FULLSCREEN_ON = false;
function acCatat(alasan){
  if(!AC_AKTIF || AC_LOCK) return;
  AC_LOCK = true; AC_PELANGGARAN++;
  // Simpan ke localStorage untuk rekap guru
  try{
    const log = JSON.parse(localStorage.getItem("ac_log")||"[]");
    log.push({t: new Date().toLocaleString("id-ID"), mapel: CUR_MAPEL, alasan, n: AC_PELANGGARAN});
    if(log.length>50) log.shift();
    localStorage.setItem("ac_log", JSON.stringify(log));
  }catch(e){}
  if(AC_PELANGGARAN >= AC_BATAS){
    alert("⚠️ PELANGGARAN MAKSIMAL ("+AC_PELANGGARAN+"/"+AC_BATAS+")\\n"+alasan+"\\nKuis otomatis dikumpulkan.");
    AC_LOCK = true; AC_AKTIF = false;
    try{ document.exitFullscreen&&document.exitFullscreen(); }catch(e){}
    setTimeout(()=>{ if($("btn-submit") && !$("btn-submit").disabled) $("btn-submit").click(); }, 200);
  } else {
    alert("🚨 PERINGATAN "+AC_PELANGGARAN+"/"+AC_BATAS+"\\nTerdeteksi: "+alasan+"\\nSampai "+AC_BATAS+"x, kuis otomatis berhenti.");
    setTimeout(()=>{ AC_LOCK=false; }, 800);
  }
}
function acStart(){ AC_AKTIF = true; AC_PELANGGARAN = 0; AC_LOCK = false;
  // Minta fullscreen otomatis
  const el = document.documentElement;
  if(el.requestFullscreen) el.requestFullscreen().then(()=>{AC_FULLSCREEN_ON=true;}).catch(()=>{});
}
function acStop(){ AC_AKTIF = false; AC_LOCK = false;
  if(document.fullscreenElement){ try{ document.exitFullscreen(); }catch(e){} }
}
document.addEventListener("visibilitychange", ()=>{ if(document.hidden) acCatat("Meninggalkan halaman / buka tab lain"); });
window.addEventListener("blur", ()=> acCatat("Keluar dari fokus jendela ujian"));
document.addEventListener("fullscreenchange", ()=>{ if(AC_AKTIF && !document.fullscreenElement) acCatat("Keluar dari mode layar penuh"); });
document.addEventListener("contextmenu", e=> e.preventDefault());
document.addEventListener("copy", e=> { if(AC_AKTIF) e.preventDefault(); });
document.addEventListener("keydown", e=>{
  if(!AC_AKTIF) return;
  if((e.ctrlKey && ["t","n","w","c","v","u","p","s"].includes(e.key.toLowerCase())) || ["F12","PrintScreen"].includes(e.key)){
    e.preventDefault(); acCatat("Menekan tombol terlarang ("+e.key+")");
  }
});

// ============ UTIL ============
function norm(s){return String(s==null?"":s).toLowerCase().trim().replace(/\s+/g," ").replace(/[.,!?;:'"`]/g,"").replace(/(\d{1,3})\s(\d{3})/g,"$1$2").trim();}

// Normalisasi LONGGAR untuk isian: lowercase, hapus semua tanda baca
// (termasuk /, -, ., ,, %, ", ', ;, :), hapus "rp", hapus "o'clock", hapus
// spasi ekstra, hapus "yang", "pita", "porsi", dll. Tujuan: "3/4" ~ "0,75" ~
// "75%" ~ "0.75" ~ "tiga perempat" bisa dibandingkan apples-to-apples.
function normIsian(s){
  return String(s==null?"":s).toLowerCase()
    .replace(/[\s\/\-\u2013\u2014.,!?;:'"`%()]/g,"")   // hapus tanda baca + slash + persen + tanda kurung
    .replace(/\brp\b/g,"")                            // hapus "rp"
    .replace(/\d{1,3}(\s)\d{3}/g,m=>m.replace(/\s/,"")) // "5 000" -> "5000"
    .replace(/o'clock|oclock/g,"")                    // hapus "o'clock"
    .replace(/\b(yang|pita|porsi|bilangan|kelipatan|harga|rp|bentuk|persen|persen dari)\b/g,"") // hapus kata umum konteks
    .replace(/\s+/g,"")
    .replace(/^0+(\d)/,"$1")                           // "0,75" -> hapus koma jadi "075", lalu "075"->"75" (leading zero)
    .trim();
}

// Ekuivalen matematis otomatis: pecahan <-> desimal <-> persen
// Mis. "3/4" -> ["3/4","0,75","0.75","75","75%","0.750","0,750"]
// Mis. "0,75" -> ["0,75","0.75","3/4","75","75%"]
// Mis. "75%" -> ["75%","75","0,75","0.75","3/4"]
function ekuiMatematika(s){
  const out = new Set([String(s).toLowerCase().trim()]);
  // pecahan a/b
  const m = /^(\d+)\/(\d+)$/.exec(String(s).trim());
  if(m){
    const a = parseInt(m[1]), b = parseInt(m[2]);
    const dec = a/b;                          // desimal
    const decId = dec.toString().replace(".",",");
    out.add(decId);
    out.add(dec.toString());
    out.add(dec.toFixed(2).replace(".",","));
    out.add(dec.toFixed(2));
    out.add(String(Math.round(dec*100)));      // persen tanpa %
    out.add(Math.round(dec*100)+"%");
    out.add(Math.round(dec*100)+" persen");
  }
  // desimal 0,75 atau 0.75
  const d = /^(\d+)[\.,](\d+)$/.exec(String(s).trim());
  if(d){
    const dec = parseFloat(d[1]+"."+d[2]);
    // cari pecahan sederhana (denom <= 100)
    for(let b=2;b<=100;b++){
      const a = dec*b;
      if(Math.abs(a-Math.round(a))<0.0001){
        out.add(Math.round(a)+"/"+b);
        break;   // ambil pecahan paling sederhana
      }
    }
    const p = Math.round(dec*100);
    out.add(String(p));
    out.add(p+"%");
    out.add(p+" persen");
  }
  // persen "75%" atau "75 %"
  const p = /^(\d+(?:[\.,]\d+)?)\s*%$/.exec(String(s).trim());
  if(p){
    const dec = parseFloat(p[1].replace(",","."))/100;
    out.add(dec.toString());
    out.add(dec.toString().replace(".",","));
    for(let b=2;b<=100;b++){
      const a = dec*b;
      if(Math.abs(a-Math.round(a))<0.0001){
        out.add(Math.round(a)+"/"+b);
        break;
      }
    }
  }
  // angka murni "75" -> bisa persen
  const n = /^(\d+)$/.exec(String(s).trim());
  if(n){
    const num = parseInt(n[1]);
    if(num<=100){
      out.add(num+"%");
      out.add(num+" persen");
      out.add((num/100).toString());
      out.add((num/100).toString().replace(".",","));
    }
  }
  return Array.from(out);
}

function nilaiIsian(s){
  const v = String(CUR_JAWABAN[s.no]||"").trim();
  if(!v) return 0;
  const keys = (s.jawaban||[]).filter(k=>k);
  if(!keys.length) return 0;

  // === DETEKSI LIST: HANYA jika jawaban siswa mengandung koma DAN BUKAN desimal ===
  // (Bukan dari kunci, karena "0,75" adalah desimal, bukan list.)
  // Desimal = pola "0,75" atau "3,14" (digit, koma/titik, digit). List = ada koma pemisah item.
  const isDecimal = /^\d+[\.,]\d+$/.test(v.trim());
  if(/,/.test(v) && !isDecimal){
    const vList = v.replace(/[;\u2013\u2014]/g," ").split(",").map(x=>normIsian(x)).filter(Boolean);
    if(vList.length>=2){
      for(const k of keys){
        const kList = String(k).replace(/[;\u2013\u2014]/g," ").split(",").map(x=>normIsian(x)).filter(Boolean);
        if(kList.length!==vList.length) continue;
        const allMatch = vList.every((x,i)=>{
          if(x===kList[i]) return true;
          const ev = new Set(); ekuiMatematika(v.split(",")[i]||x).forEach(e=>{ev.add(normIsian(e)); ev.add(norm(e)); ev.add(normNum(e));});
          const ek = new Set(); ekuiMatematika(k.split(",")[i]||kList[i]).forEach(e=>{ek.add(normIsian(e)); ek.add(norm(e)); ek.add(normNum(e));});
          for(const a of ev){ if(ek.has(a)) return true; }
          return false;
        });
        if(allMatch) return 2;
      }
      return 0;  // list tapi tidak match -> SALAH
    }
  }

  // === BUKAN LIST: cek string tunggal ===
  // Hasilkan semua ekuivalen v (matematika) + normalisasi longgar tiap ekuivalen
  const vSet = new Set();
  ekuiMatematika(v).forEach(x=>{ vSet.add(normIsian(x)); vSet.add(norm(x)); vSet.add(normNum(x)); });
  // Hasilkan semua ekuivalen tiap kunci + normalisasi longgar
  // (kunci yang punya koma seperti "0,75" tetap di-normalisasi sebagai string desimal)
  const keySet = new Set();
  keys.forEach(k=>{
    keySet.add(normIsian(k));
    keySet.add(norm(k));
    keySet.add(normNum(k));
    ekuiMatematika(k).forEach(x=>{ keySet.add(normIsian(x)); keySet.add(norm(x)); keySet.add(normNum(x)); });
  });
  // 1. Cocok persis (longgar) — utama, paling andal
  for(const vs of vSet){
    if(keySet.has(vs)) return 2;
  }
  // 2. Untuk list jawaban yang ditulis tanpa koma (mis. "5 10 15 20" untuk MTK No.20):
  //    cek apakah ada kunci list yang jika di-split berisi angka-angka yang sama persis.
  if(/\d/.test(v) && /\s/.test(v)){
    const vTokens = v.trim().split(/\s+/).map(normIsian).filter(x=>x && /\d/.test(x));
    if(vTokens.length>=2){
      for(const k of keys){
        if(!/,/.test(String(k))) continue;       // hanya kunci list
        const kTokens = String(k).split(",").map(x=>normIsian(x)).filter(Boolean);
        if(kTokens.length!==vTokens.length) continue;
        const allMatch = vTokens.every((x,i)=>{
          if(x===kTokens[i]) return true;
          const ev = new Set(); ekuiMatematika(vTokens[i]).forEach(e=>{ev.add(normIsian(e)); ev.add(norm(e)); ev.add(normNum(e));});
          const ek = new Set(); ekuiMatematika(kTokens[i]).forEach(e=>{ek.add(normIsian(e)); ek.add(norm(e)); ek.add(normNum(e));});
          for(const a of ev){ if(ek.has(a)) return true; }
          return false;
        });
        if(allMatch) return 2;
      }
    }
  }
  return 0;
}

function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function uid(){return Math.random().toString(36).slice(2,10);}
function show(id){["welcome","dashboard","quiz","result"].forEach(x=>$(x).classList.add("hidden"));$(id).classList.remove("hidden");window.scrollTo(0,0);}
function loadState(){
  try{const s=JSON.parse(localStorage.getItem(LS.state)||"null");if(s){SISWA=s;return true;}}catch(e){}
  return false;
}
function saveState(){localStorage.setItem(LS.state,JSON.stringify(SISWA));}
function getAttempts(){
  try{return JSON.parse(localStorage.getItem(LS.attempts)||"{}");}catch(e){return {};}
}
function setAttempts(a){localStorage.setItem(LS.attempts,JSON.stringify(a));}
function getLocalRanks(){
  try{return JSON.parse(localStorage.getItem(LS.ranks)||"{}");}catch(e){return {};}
}
function setLocalRanks(r){localStorage.setItem(LS.ranks,JSON.stringify(r));}

// ============ LOGIN ============
$("btn-masuk").onclick = ()=>{
  const nama=$("in-nama").value.trim();
  const kelas=$("in-kelas").value;
  const absen=parseInt($("in-absen").value,10);
  const err=$("welcome-err");
  err.classList.add("hidden");
  $("in-nama").classList.remove("err");$("in-kelas").classList.remove("err");$("in-absen").classList.remove("err");
  let e=[];
  if(!nama)e.push("nama"); if(!kelas)e.push("kelas"); if(!absen||absen<1||absen>60)e.push("absen");
  if(e.length){e.forEach(x=>$("in-"+x).classList.add("err"));err.textContent="Lengkapi: "+e.join(", ");err.classList.remove("hidden");return;}
  SISWA={nama,kelas,absen};saveState();
  enterDashboard();
};

function logout(){
  if(!confirm("Keluar dari kuis? Data kesempatan & skor tetap tersimpan di perangkat ini."))return;
  localStorage.removeItem(LS.state);SISWA=null;
  $("in-nama").value="";$("in-kelas").value="";$("in-absen").value="";
  show("welcome");
}
$("btn-logout").onclick = logout;

// ============ DASHBOARD ============
async function enterDashboard(){
  $("db-nama").textContent=SISWA.nama;
  $("db-kelas").textContent=SISWA.kelas;
  $("db-absen").textContent="No. "+SISWA.absen;
  // sync attempts dari backend
  let attempts=getAttempts();
  if(CONFIG.BACKEND_URL){
    $("db-mode").innerHTML="Mode: <b>menghubungi server…</b> ⏳";
    try{
      const r=await apiGet("attempts",{nama:SISWA.nama,kelas:SISWA.kelas,absen:SISWA.absen});
      if(r&&r.attempts){
        // merge: ambil max(local, server)
        for(const m in r.attempts){const sv=r.attempts[m]||{};const lo=attempts[m]||{};
          attempts[m]={count:Math.max(sv.count||0,lo.count||0),best_score:Math.max(sv.best_score||0,lo.best_score||0)};
        }
        setAttempts(attempts);
        $("db-mode").innerHTML="Mode: <b>Online</b> ✅ — skor tersimpan ke spreadsheet guru.";
      }
    }catch(e){
      $("db-mode").innerHTML="Mode: <b>Offline (lokal)</b> ⚠️ — server tidak terjangkau. Skor hanya tersimpan di perangkat ini.";
    }
  }else{
    $("db-mode").innerHTML="Mode: <b>Lokal (tanpa server)</b> ℹ️ — pasang backend agar rekap masuk spreadsheet. Lihat panduan setup.";
  }
  renderMapel(attempts);
  show("dashboard");
}

function renderMapel(attempts){
  const grid=$("grid-mapel");grid.innerHTML="";
  Object.keys(QUESTIONS).forEach(mapel=>{
    const st=attempts[mapel]||{count:0,best_score:0};
    const sisa=CONFIG.MAX_ATTEMPTS-st.count;
    const selesai=st.count>=CONFIG.MAX_ATTEMPTS;
    const d=document.createElement("div");
    d.className="mcard"+(selesai?" selesai":"");
    let badge="";
    if(st.count===0)badge='<span class="pill">Belum dikerjakan</span>';
    else if(selesai)badge='<span class="pill merah">Selesai (2/2)</span>';
    else badge='<span class="pill kuning">Sudah '+(st.count)+'/2</span>';
    d.innerHTML='<h3>'+esc(mapel)+'</h3>'+
      '<div class="meta">'+badge+'</div>'+
      '<div class="meta">Skor terbaik: <b>'+(st.best_score||0)+'/100</b></div>'+
      '<div class="meta">'+(sisa>0?'Sisa kesempatan: '+sisa:'Tidak bisa dikerjakan lagi')+'</div>';
    d.onclick=()=>{
      if(selesai){alert("Kesempatan untuk "+mapel+" sudah habis (2/2). Kamu sudah menyelesaikannya.");return;}
      startQuiz(mapel);
    };
    grid.appendChild(d);
  });
}

// ============ QUIZ START ============
function startQuiz(mapel){
  CUR_MAPEL=mapel;
  CUR_SOAL=JSON.parse(JSON.stringify(QUESTIONS[mapel]));
  const att=getAttempts()[mapel]||{count:0};
  CUR_ATTEMPT=(att.count||0)+1;
  if(CUR_ATTEMPT>CONFIG.MAX_ATTEMPTS){alert("Kesempatan sudah habis.");return;}
  CUR_JAWABAN={};
  CUR_SOAL.forEach(s=>{CUR_JAWABAN[s.no]=s.tipe==="pg"?null:"";});
  $("q-mapel").textContent=mapel;
  $("q-kesempatan").textContent="Kesempatan "+CUR_ATTEMPT+"/"+CONFIG.MAX_ATTEMPTS;
  renderSoal();
  renderNav();
  $("quiz-err").classList.add("hidden");
  TIMER_SEC=0;TIMER_START=Date.now();
  if(TIMER_ID)clearInterval(TIMER_ID);
  TIMER_ID=setInterval(tickTimer,1000);
  tickTimer();
  show("quiz");
  acStart();
}

function tickTimer(){
  TIMER_SEC=Math.floor((Date.now()-TIMER_START)/1000);
  const m=String(Math.floor(TIMER_SEC/60)).padStart(2,"0");
  const s=String(TIMER_SEC%60).padStart(2,"0");
  $("q-timer").textContent="⏱ "+m+":"+s;
}

function renderSoal(){
  const box=$("daftar-soal");box.innerHTML="";
  CUR_SOAL.forEach(s=>{
    const div=document.createElement("div");div.className="q";div.id="soal-"+s.no;
    let tipeBadge='<span class="qtipe '+s.tipe+'">'+(s.tipe==="pg"?"Pilihan Ganda":s.tipe==="isian"?"Isian":"Uraian")+'</span>';
    let isi="";
    if(s.tipe==="pg"){
      isi='<div class="pertanyaan"><span class="qno">'+s.no+'.</span>'+esc(s.q)+tipeBadge+'</div>';
      s.opsi.forEach((op,i)=>{
        isi+='<div class="opsi" data-no="'+s.no+'" data-i="'+i+'"><input type="radio" name="soal-'+s.no+'" id="op-'+s.no+'-'+i+'" value="'+i+'"><label for="op-'+s.no+'-'+i+'"><b>'+String.fromCharCode(65+i)+'.</b> '+esc(op)+'</label></div>';
      });
    }else if(s.tipe==="isian"){
      isi='<div class="pertanyaan"><span class="qno">'+s.no+'.</span>'+esc(s.q)+tipeBadge+'</div>';
      isi+='<input type="text" id="isian-'+s.no+'" placeholder="Tulis jawaban singkatmu di sini" autocomplete="off">';
    }else{
      isi='<div class="pertanyaan"><span class="qno">'+s.no+'.</span>'+esc(s.q)+tipeBadge+'</div>';
      isi+='<textarea id="uraian-'+s.no+'" rows="3" placeholder="Tulis jawabanmu (boleh beberapa kalimat)"></textarea>';
    }
    div.innerHTML=isi;box.appendChild(div);
  });
  // bind
  CUR_SOAL.forEach(s=>{
    if(s.tipe==="pg"){
      document.querySelectorAll('.opsi[data-no="'+s.no+'"]').forEach(el=>{
        el.onclick=()=>{
          const i=+el.dataset.i;
          CUR_JAWABAN[s.no]=i;
          document.querySelectorAll('.opsi[data-no="'+s.no+'"]').forEach(x=>x.classList.remove("pilih"));
          el.classList.add("pilih");
          $("op-"+s.no+"-"+i).checked=true;
          updateNavProgress();
        };
      });
    }else if(s.tipe==="isian"){
      const inp=$("isian-"+s.no);
      inp.oninput=()=>{CUR_JAWABAN[s.no]=inp.value;updateNavProgress();};
    }else{
      const ta=$("uraian-"+s.no);
      ta.oninput=()=>{CUR_JAWABAN[s.no]=ta.value;updateNavProgress();};
    }
  });
}

function renderNav(){
  const box=$("nav-q");box.innerHTML="";
  CUR_SOAL.forEach(s=>{
    const b=document.createElement("button");b.textContent=s.no;b.dataset.no=s.no;
    b.onclick=()=>{const t=document.getElementById("soal-"+s.no);if(t&&t.scrollIntoView)t.scrollIntoView({behavior:"smooth",block:"start"});else if(t)window.scrollTo(0,t.offsetTop);};
    box.appendChild(b);
  });
  updateNavProgress();
}
function updateNavProgress(){
  let jawab=0;CUR_SOAL.forEach(s=>{
    const v=CUR_JAWABAN[s.no];
    const filled = s.tipe==="pg" ? v!==null : (v&&v.trim());
    const b=$("nav-q").querySelector('button[data-no="'+s.no+'"]');
    if(!b)return;
    b.classList.toggle("jawab",!!filled);
    if(filled)jawab++;
  });
  $("q-progress").style.width=(jawab/CUR_SOAL.length*100)+"%";
  // highlight nav yang aktif via scroll? skip, biar simple
}

$("btn-batal").onclick=()=>{
  if(!confirm("Batalkan pengerjaan? Jawabanmu belum dikumpulkan dan tidak dihitung."))return;
  if(TIMER_ID)clearInterval(TIMER_ID);
  enterDashboard();
};

// ============ GRADING ============
function nilaiPG(s){const v=CUR_JAWABAN[s.no];return v===s.jawaban?1:0;}
function nilaiUraian(s){
  const v=normNum(CUR_JAWABAN[s.no]||"");
  if(!v.trim())return 0;
  const keys=(s.kata_kunci||[]).filter(k=>k);
  if(!keys.length)return 1.5; // tanpa keyword, kasih setengah
  let hit=0;keys.forEach(k=>{if(k&&v.includes(normNum(k)))hit++;});
  const ratio=hit/keys.length;
  let sc=3*ratio;
  // lebih adil: penuh jika >=50% keyword, parsial jika ada
  if(ratio>=0.5)sc=3;
  else if(ratio>=0.3)sc=2;
  else if(ratio>=0.15)sc=1.5;
  else if(hit>0)sc=1;
  else sc=0;
  return Math.round(sc*10)/10;
}
function normNum(s){return String(s==null?"":s).toLowerCase().replace(/\b(\d{1,3})[\.,](\d{3})\b/g,"$1$2").trim();}
function gradeAll(){
  let pg=0,isian=0,uraian=0;const detail=[];
  CUR_SOAL.forEach(s=>{
    let sc=0,benar=false;
    if(s.tipe==="pg"){sc=nilaiPG(s);benar=sc>0;pg+=sc;}
    else if(s.tipe==="isian"){sc=nilaiIsian(s);benar=sc>0;isian+=sc;}
    else{sc=nilaiUraian(s);uraian+=sc;}
    // jawaban_benar untuk rekap guru (string yang bisa dibaca)
    let jawaban_benar="";
    if(s.tipe==="pg"&&Array.isArray(s.opsi)&&typeof s.jawaban==="number"){
      jawaban_benar=String.fromCharCode(65+s.jawaban)+". "+(s.opsi[s.jawaban]||"");
    }else if(s.tipe==="isian"&&Array.isArray(s.jawaban)){
      jawaban_benar=s.jawaban.join(" / ");
    }else if(s.tipe==="uraian"&&Array.isArray(s.kata_kunci)){
      jawaban_benar=s.kata_kunci.join(", ");
    }
    detail.push({
      no:s.no,tipe:s.tipe,q:s.q||"",
      jawaban_user:CUR_JAWABAN[s.no],
      opsi:(s.tipe==="pg"&&Array.isArray(s.opsi))?s.opsi:null,
      jawaban_benar:jawaban_benar,
      skor:sc,benar:benar
    });
  });
  const total=pg+isian+uraian; // max 15+20+15=50
  const skor100=Math.round(total*2*10)/10; // ×2 → 100
  return {pg,isian,uraian,total,skor100,detail};
}

// ============ SUBMIT ============
$("btn-submit").onclick = async ()=>{
  if(SUBMIT_LOCK)return;
  acStop();
  const err=$("quiz-err");err.classList.add("hidden");
  // cek apakah semua terisi
  let kosong=0;CUR_SOAL.forEach(s=>{
    const v=CUR_JAWABAN[s.no];
    const filled = s.tipe==="pg"?v!==null:(v&&v.trim());
    if(!filled)kosong++;
  });
  if(kosong>0){
    if(!confirm("Masih ada "+kosong+" soal yang belum dijawab. Tetap kumpulkan?"))return;
  }
  SUBMIT_LOCK=true;
  const btn=$("btn-submit");const old=btn.textContent;btn.disabled=true;btn.innerHTML='<span class="spinner"></span> Mengoreksi…';
  try{
    const hasil=gradeAll();
    // simpan lokal
    let att=getAttempts();
    const prev=att[CUR_MAPEL]||{count:0,best_score:0};
    const newCount=prev.count+1;
    const best=Math.max(prev.best_score||0,hasil.skor100);
    att[CUR_MAPEL]={count:newCount,best_score:best};setAttempts(att);
    // simpan ranking lokal
    let ranks=getLocalRanks();
    if(!ranks[CUR_MAPEL])ranks[CUR_MAPEL]=[];
    ranks[CUR_MAPEL].push({nama:SISWA.nama,kelas:SISWA.kelas,absen:SISWA.absen,skor:hasil.skor100,attempt:newCount,waktu:new Date().toISOString(),durasi:TIMER_SEC});
    // keep max 200 entries local
    if(ranks[CUR_MAPEL].length>200)ranks[CUR_MAPEL]=ranks[CUR_MAPEL].slice(-200);
    setLocalRanks(ranks);
    // kirim ke backend
    let online=false,rankInfo=null;
    if(CONFIG.BACKEND_URL){
      try{
        const r=await apiPost("submit",{
          nama:SISWA.nama,kelas:SISWA.kelas,absen:SISWA.absen,
          mapel:CUR_MAPEL,attempt:newCount,skor:hasil.skor100,
          pg:hasil.pg,isian:hasil.isian,uraian:hasil.uraian,total:hasil.total,
          durasi:TIMER_SEC,
          detail:hasil.detail
        });
        if(r&&r.ok){online=true;}
        if(r&&r.ranking){rankInfo=r.ranking;}
      }catch(e){online=false;}
    }
    showResult(hasil,online,rankInfo);
  }catch(e){
    err.textContent="Terjadi kesalahan saat mengoreksi: "+e.message;err.classList.remove("hidden");
  }finally{
    SUBMIT_LOCK=false;btn.disabled=false;btn.textContent=old;
  }
};

// ============ RESULT ============
function showResult(hasil,online,rankInfo){
  if(TIMER_ID)clearInterval(TIMER_ID);
  $("r-mapel").textContent=CUR_MAPEL;
  $("r-kesempatan").textContent="Kesempatan "+CUR_ATTEMPT+"/"+CONFIG.MAX_ATTEMPTS;
  const sk=$("r-skor");sk.textContent=hasil.skor100;
  sk.className="skor-besar mt12"+(hasil.skor100>=80?" hijau":hasil.skor100>=60?" kuning":" merah");
  $("r-detail").innerHTML=
    '<table>'+
    '<tr><th>Bagian</th><th>Skor</th><th>Maks</th></tr>'+
    '<tr><td>Pilihan Ganda</td><td>'+hasil.pg+'</td><td>15</td></tr>'+
    '<tr><td>Isian</td><td>'+hasil.isian+'</td><td>20</td></tr>'+
    '<tr><td>Uraian</td><td>'+hasil.uraian+'</td><td>15</td></tr>'+
    '<tr style="font-weight:800"><td>Total</td><td>'+hasil.total+'</td><td>50</td></tr>'+
    '<tr style="font-weight:800;color:var(--biru)"><td>Nilai Akhir</td><td colspan="2">'+hasil.skor100+' / 100</td></tr>'+
    '</table>'+
    '<div class="small mt8">Durasi: '+Math.floor(TIMER_SEC/60)+' menit '+(TIMER_SEC%60)+' detik '+(online?'· tersimpan ke spreadsheet ✅':'· tersimpan lokal di perangkat ini')+'</div>';
  // ranking
  renderRanking(rankInfo,online);
  // tombol coba lagi
  const att=getAttempts()[CUR_MAPEL]||{count:CUR_ATTEMPT};
  const sisa=CONFIG.MAX_ATTEMPTS-att.count;
  const btnLagi=$("btn-coba-lagi");
  if(sisa>0){btnLagi.disabled=false;btnLagi.textContent="🔁 Kerjakan Lagi ("+sisa+" kesempatan)";}
  else{btnLagi.disabled=true;btnLagi.textContent="✅ Selesai (kesempatan habis)";}
  $("ulasan-box").classList.add("hidden");
  show("result");
}

function renderRanking(rankInfo,online){
  const box=$("r-ranking");
  let rows=[],meRank="-",meFound=false,mode="";
  if(rankInfo&&Array.isArray(rankInfo.list)){
    rows=rankInfo.list;
    meRank=rankInfo.myRank||"-";
    meFound=rankInfo.myRank>0;
    mode="Online (spreadsheet guru)";
  }else{
    // lokal
    const ranks=getLocalRanks()[CUR_MAPEL]||[];
    // ambil skor terbaik tiap siswa (nama+kelas+absen)
    const map={};
    ranks.forEach(r=>{
      const key=r.nama+"|"+r.kelas+"|"+r.absen;
      if(!map[key]||r.skor>map[key].skor)map[key]=r;
    });
    rows=Object.values(map).sort((a,b)=>b.skor-a.skor);
    // my rank
    const meKey=SISWA.nama+"|"+SISWA.kelas+"|"+SISWA.absen;
    const idx=rows.findIndex(r=>(r.nama+"|"+r.kelas+"|"+r.absen)===meKey);
    if(idx>=0){meRank=idx+1;meFound=true;}
    mode="Lokal (perangkat ini)";
  }
  const top=rows.slice(0,10);
  let html='<div class="alert info">🏆 Peringkat — '+mode+' (mapel: '+esc(CUR_MAPEL)+')'+
    '<br>Peringkat kamu: <b>'+(meFound?("#"+meRank+" dari "+rows.length):"belum ada data")+'</b></div>';
  if(top.length){
    html+='<table><tr><th>Rank</th><th>Nama</th><th>Kelas</th><th>Absen</th><th>Skor</th></tr>';
    top.forEach((r,i)=>{
      const isMe=(r.nama===SISWA.nama&&r.kelas===SISWA.kelas&&r.absen===SISWA.absen);
      html+='<tr class="'+(isMe?"me":"")+'"><td>'+(i+1)+'</td><td>'+esc(r.nama)+'</td><td>'+esc(r.kelas)+'</td><td>'+esc(r.absen)+'</td><td>'+r.skor+'</td></tr>';
    });
    html+='</table><div class="small">Menampilkan 10 besar dari '+rows.length+' siswa.</div>';
  }else{
    html+='<div class="small">Belum ada data peringkat.</div>';
  }
  box.innerHTML=html;
}

// ulasan
$("btn-ulasan").onclick = ()=>{
  const b=$("ulasan-box");
  if(!b.classList.contains("hidden")){b.classList.add("hidden");return;}
  const hasil=gradeAll();
  const list=$("ulasan-list");list.innerHTML="";
  CUR_SOAL.forEach(s=>{
    const d=hasil.detail.find(x=>x.no===s.no);
    const div=document.createElement("div");div.className="q";
    let isi='<div class="pertanyaan"><span class="qno">'+s.no+'.</span>'+esc(s.q)+' <span class="qtipe '+s.tipe+'">'+(s.tipe==="pg"?"PG":s.tipe==="isian"?"Isian":"Uraian")+'</span></div>';
    if(s.tipe==="pg"){
      s.opsi.forEach((op,i)=>{
        const cls=[i===s.jawaban?"benar":"",i===d.jawaban_user&&i!==s.jawaban?"salah":"",i===d.jawaban_user?"pilih":""].filter(Boolean).join(" ");
        isi+='<div class="opsi '+cls+'"><input type="radio" disabled '+(i===d.jawaban_user?"checked":"")+'><label><b>'+String.fromCharCode(65+i)+'.</b> '+esc(op)+(i===s.jawaban?' ✅':'')+(i===d.jawaban_user&&i!==s.jawaban?' ❌ (jawabanmu)':'')+'</label></div>';
      });
    }else if(s.tipe==="isian"){
      const v=(d.jawaban_user||"").trim();
      isi+='<div class="rv"><b>Jawaban kamu:</b> "'+esc(v)+'" '+ (d.benar?'<span class="ok">✅ Benar</span>':'<span class="no">❌ Kurang tepat</span>')+'</div>';
      isi+='<div class="rv"><b>Jawaban yang benar:</b> '+esc((s.jawaban||[]).join(" / "))+'</div>';
    }else{
      isi+='<div class="rv"><b>Jawaban kamu:</b> "'+esc((d.jawaban_user||"").trim())+'" — Skor: '+d.skor+'/3</div>';
      const hits=(s.kata_kunci||[]).filter(k=>(d.jawaban_user||"").toLowerCase().includes(k.toLowerCase()));
      isi+='<div class="rv"><b>Kata kunci:</b> '+(s.kata_kunci||[]).map(k=>'<span class="kb">'+esc(k)+'</span>').join(" ")+' — yang muncul: '+hits.length+'/'+(s.kata_kunci||[]).length+'</div>';
      isi+='<div class="rv"><b>Contoh jawaban:</b> '+esc(s.jawaban||"")+'</div>';
    }
    isi+='<div class="rv"><b>Pembahasan:</b> '+esc(s.pembahasan||"")+'</div>';
    div.innerHTML=isi;list.appendChild(div);
  });
  b.classList.remove("hidden");
  if(b.scrollIntoView)b.scrollIntoView({behavior:"smooth"});else window.scrollTo(0,b.offsetTop);
};

$("btn-coba-lagi").onclick = ()=>{startQuiz(CUR_MAPEL);};
$("btn-kembali-dash").onclick = ()=>{acStop();enterDashboard();};

// ============ API ============
async function apiGet(action,params){
  const u=CONFIG.BACKEND_URL+(CONFIG.BACKEND_URL.includes("?")?"&":"?")+"action="+encodeURIComponent(action)+
    Object.keys(params).map(k=>"&"+encodeURIComponent(k)+"="+encodeURIComponent(params[k])).join("");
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
  if(loadState()){enterDashboard();}
  else{show("welcome");}
})();
</script>
</body>
</html>
"""
HTML = HTML.replace("__ENCODED__", encoded)
OUT.write_text(HTML, encoding="utf-8")
print(f"OK: {OUT}  ({len(HTML)} bytes, payload soal {len(payload)} chars)")
