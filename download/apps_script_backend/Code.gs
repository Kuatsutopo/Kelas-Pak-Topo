/**
 * Backend Google Apps Script — Kuis Latihan SAS 1 Kelas 4 SD Negeri 1 Tinggarjaya
 *
 * Cara pasang:
 * 1. Buka https://script.google.com -> New Project
 * 2. Hapus isi Code.gs, tempel seluruh kode ini.
 * 3. Klik ikon + di samping "Libaries"? Tidak perlu library tambahan.
 * 4. Klik "Run" pada fungsi setup() sekali untuk membuat sheet-sheet.
 * 5. Klik Deploy > New deployment > Web app
 *    - Description: Kuis SAS 1
 *    - Execute as: Me
 *    - Who has access: Anyone
 *    - Klik Deploy, izinkan akses.
 * 6. Salin URL Web app (https://script.google.com/macros/s/.../exec).
 * 7. Buka file kuis_sas1_kelas4_sd1_tinggarjaya.html, cari CONFIG.BACKEND_URL = ""
 *    isi dengan URL tersebut.
 * 8. Sebar file HTML ke siswa (Google Classroom, email, WA).
 *
 * Sheet yang dibuat: Setup, Hasil, PerSiswa, Ranking
 */

// ====== KONFIGURASI ======
var CONFIG = {
  MAX_ATTEMPTS: 2,          // maks kesempatan per mapel per siswa
  SEKOLAH: "SD Negeri 1 Tinggarjaya",
  MAPEL_LIST: ["Matematika","Bahasa Indonesia","Bahasa Inggris","IPAS",
               "Pendidikan Pancasila","Bahasa Jawa","Seni Rupa","Budaya Banyumasan"]
};

// ====== ENTRY POINT (Web App) ======
function doGet(e) {
  return handleRequest(e || {});
}
function doPost(e) {
  return handleRequest(e || {});
}

function handleRequest(e) {
  try {
    var action = (e.parameter && e.parameter.action) || "";
    var params = e.parameter || {};
    var body = {};
    if (e.postData && e.postData.contents) {
      try { body = JSON.parse(e.postData.contents); } catch (err) { body = {}; }
    }
    var out;
    switch (action) {
      case "submit": out = handleSubmit(body || params); break;
      case "attempts": out = handleGetAttempts(params); break;
      case "ranking": out = handleRanking(params); break;
      // === Remidi & Pengayaan (v2 / v3) ===
      case "submitRemidi": out = handleSubmitRemidi(body || params); break;
      case "attemptsRemidi": out = handleGetAttemptsRemidi(params); break;
      // === PR (Pekerjaan Rumah) — 5 paket ===
      case "submitPR": out = handleSubmitPR(body || params); break;
      case "attemptsPR": out = handleGetAttemptsPR(params); break;
      case "ping": out = { ok: true, msg: "pong", time: new Date().toISOString() }; break;
      default: out = { ok: false, error: "action tidak dikenal: " + action };
    }
    return json(out);
  } catch (err) {
    return json({ ok: false, error: String(err) });
  }
}

function json(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

// ====== SHEET HELPERS ======
function ss() { return SpreadsheetApp.getActiveSpreadsheet(); }
function sheet(name) {
  var s = ss().getSheetByName(name);
  if (!s) throw new Error("Sheet '" + name + "' belum dibuat. Jalankan setup() dulu.");
  return s;
}

function setup() {
  var s = ss();
  // Setup
  var sh = s.getSheetByName("Setup") || s.insertSheet("Setup");
  sh.clear();
  sh.getRange("A1:B5").setValues([
    ["Kunci", "Nilai"],
    ["SEKOLAH", CONFIG.SEKOLAH],
    ["MAX_ATTEMPTS", CONFIG.MAX_ATTEMPTS],
    ["MAPEL", CONFIG.MAPEL_LIST.join(", ")],
    ["Dibuat", new Date().toISOString()]
  ]);
  sh.setColumnWidth(1, 180); sh.setColumnWidth(2, 320);

  // Hasil (log mentah tiap submit)
  var hsl = s.getSheetByName("Hasil") || s.insertSheet("Hasil");
  hsl.clear();
  var heads = ["Timestamp","Nama","Kelas","Absen","Mapel","Attempt","Skor(0-100)","PG(0-15)","Isian(0-20)","Uraian(0-15)","Total(0-50)","Durasi(detik)","KunciUnik"];
  hsl.getRange(1,1,1,heads.length).setValues([heads]);
  hsl.getRange(1,1,1,heads.length).setFontWeight("bold").setBackground("#dbeafe");
  hsl.setFrozenRows(1);

  // PerSiswa (rekap: 1 baris per siswa, kolom per mapel = skor terbaik & jumlah attempt)
  var per = s.getSheetByName("PerSiswa") || s.insertSheet("PerSiswa");
  per.clear();
  var ph = ["Nama","Kelas","Absen","KunciUnik"];
  CONFIG.MAPEL_LIST.forEach(function(m){
    ph.push(m+"_skor");
    ph.push(m+"_attempt");
  });
  ph.push("Total_Skor"); ph.push("Total_Attempt");
  per.getRange(1,1,1,ph.length).setValues([ph]);
  per.getRange(1,1,1,ph.length).setFontWeight("bold").setBackground("#dcfce7");
  per.setFrozenRows(1);

  // Ranking (snapshot top 10 per mapel — diupdate tiap submit)
  var rk = s.getSheetByName("Ranking") || s.insertSheet("Ranking");
  rk.clear();
  var rh = ["Mapel","Peringkat","Nama","Kelas","Absen","Skor","Attempt","Timestamp"];
  rk.getRange(1,1,1,rh.length).setValues([rh]);
  rk.getRange(1,1,1,rh.length).setFontWeight("bold").setBackground("#fef3c7");
  rk.setFrozenRows(1);

  // Detail (jawaban per soal — opsional, simpan raw json)
  var det = s.getSheetByName("Detail") || s.insertSheet("Detail");
  det.clear();
  det.getRange(1,1,1,4).setValues([["KunciUnik","Mapel","Attempt","DetailJSON"]]);
  det.getRange(1,1,1,4).setFontWeight("bold").setBackground("#ede9fe");
  det.setFrozenRows(1);

  // Buat juga sheet Remidi & Pengayaan (v2/v3) — sekali jalan
  setupRemidi();
  setupPR();

  return "Setup selesai. Sheet dibuat: Setup, Hasil, PerSiswa, Ranking, Detail, Remidi_Hasil, Remidi_Rekap_v2, Remidi_Rekap_v3, PR_Hasil, PR_Rekap.";
}

// ====== HANDLER: SUBMIT ======
function handleSubmit(d) {
  var nama = String(d.nama||"").trim();
  var kelas = String(d.kelas||"").trim();
  var absen = parseInt(d.absen,10);
  var mapel = String(d.mapel||"").trim();
  var attempt = parseInt(d.attempt,10);
  var skor = parseFloat(d.skor);
  if (!nama || !kelas || !absen || !mapel || !attempt || isNaN(skor)) {
    return { ok:false, error:"Data tidak lengkap (nama, kelas, absen, mapel, attempt, skor wajib)." };
  }
  if (CONFIG.MAPEL_LIST.indexOf(mapel) < 0) {
    return { ok:false, error:"Mapel tidak dikenal: " + mapel };
  }
  if (attempt > CONFIG.MAX_ATTEMPTS) {
    return { ok:false, error:"Kesempatan sudah habis untuk " + mapel };
  }
  var now = new Date();
  var key = nama.toLowerCase() + "|" + kelas.toLowerCase() + "|" + absen;

  // 1) Tulis log ke Hasil
  var hsl = sheet("Hasil");
  hsl.appendRow([now, nama, kelas, absen, mapel, attempt, skor,
    d.pg||0, d.isian||0, d.uraian||0, d.total||0, d.durasi||0, key]);

  // 2) Update PerSiswa: ambil baris yang ada atau buat baru
  var per = sheet("PerSiswa");
  var data = per.getDataRange().getValues();
  var rowIdx = -1;
  for (var i=1;i<data.length;i++){
    if (String(data[i][3])===key){ rowIdx=i+1; break; }
  }
  // build header map
  var header = data[0];
  var colMap = {};
  header.forEach(function(h,i){ colMap[h]=i+1; });
  if (rowIdx<0){
    // buat baru
    var row = [nama,kelas,absen,key];
    CONFIG.MAPEL_LIST.forEach(function(m){
      row.push(0); row.push(0); // skor, attempt
    });
    row.push(0); row.push(0); // total
    per.appendRow(row);
    rowIdx = per.getLastRow();
    data = per.getDataRange().getValues();
  }
  // update kolom mapel: skor terbaik & jumlah attempt (max MAX_ATTEMPTS)
  var cSkor = colMap[mapel+"_skor"];
  var cAtt = colMap[mapel+"_attempt"];
  var curSkor = parseFloat(per.getRange(rowIdx, cSkor).getValue())||0;
  var curAtt = parseInt(per.getRange(rowIdx, cAtt).getValue(),10)||0;
  var newSkor = Math.max(curSkor, skor);
  var newAtt = Math.min(CONFIG.MAX_ATTEMPTS, Math.max(curAtt, attempt));
  per.getRange(rowIdx, cSkor).setValue(newSkor);
  per.getRange(rowIdx, cAtt).setValue(newAtt);
  // hitung total
  var totalSkor=0, totalAtt=0;
  CONFIG.MAPEL_LIST.forEach(function(m){
    totalSkor += parseFloat(per.getRange(rowIdx, colMap[m+"_skor"]).getValue())||0;
    totalAtt += parseInt(per.getRange(rowIdx, colMap[m+"_attempt"]).getValue(),10)||0;
  });
  per.getRange(rowIdx, colMap["Total_Skor"]).setValue(totalSkor);
  per.getRange(rowIdx, colMap["Total_Attempt"]).setValue(totalAtt);
  per.getRange(rowIdx,1,1,header.length).setFontWeight("normal"); // reset
  // sort PerSiswa by Total_Skor desc agar guru mudah lihat
  sortPerSiswa();

  // 3) Simpan detail jawaban (opsional)
  if (d.detail) {
    var det = sheet("Detail");
    det.appendRow([key, mapel, attempt, JSON.stringify(d.detail)]);
  }

  // 4) Update Ranking sheet (top 10 per mapel)
  refreshRanking(mapel);

  // 5) Hitung ranking siswa ini untuk mapel tsb
  var myRank = computeRank(mapel, key);

  return {
    ok: true,
    mapel: mapel,
    attempt: attempt,
    skor: skor,
    best_score: newSkor,
    ranking: { myRank: myRank, list: getTopN(mapel, 10) }
  };
}

function sortPerSiswa() {
  var per = sheet("PerSiswa");
  var last = per.getLastRow();
  if (last < 2) return;
  var range = per.getRange(2,1,last-1,per.getLastColumn());
  range.sort({column: per.getLastColumn(), ascending: false}); // Total_Skor desc
}

function computeRank(mapel, key) {
  var per = sheet("PerSiswa");
  var data = per.getDataRange().getValues();
  if (data.length<2) return 0;
  var header = data[0];
  var cSkor = header.indexOf(mapel+"_skor")+1;
  if (!cSkor) return 0;
  // urutkan desc
  var rows = [];
  for (var i=1;i<data.length;i++){
    rows.push({key:String(data[i][3]), skor:parseFloat(data[i][cSkor-1])||0, row:i+1});
  }
  rows.sort(function(a,b){ return b.skor - a.skor; });
  for (var j=0;j<rows.length;j++){
    if (rows[j].key===key) return j+1;
  }
  return 0;
}

function getTopN(mapel, n) {
  var per = sheet("PerSiswa");
  var data = per.getDataRange().getValues();
  if (data.length<2) return [];
  var header = data[0];
  var cSkor = header.indexOf(mapel+"_skor")+1;
  if (!cSkor) return [];
  var rows = [];
  for (var i=1;i<data.length;i++){
    var skor = parseFloat(data[i][cSkor-1])||0;
    if (skor>0){
      rows.push({nama:data[i][0], kelas:data[i][1], absen:data[i][2], skor:skor});
    }
  }
  rows.sort(function(a,b){ return b.skor - a.skor; });
  return rows.slice(0, n);
}

function refreshRanking(mapel) {
  var rk = sheet("Ranking");
  // hapus baris lama untuk mapel ini
  var data = rk.getDataRange().getValues();
  var keep = [];
  for (var i=1;i<data.length;i++){
    if (String(data[i][0])!==mapel) keep.push(data[i]);
  }
  // tulis ulang
  rk.clear();
  var rh = ["Mapel","Peringkat","Nama","Kelas","Absen","Skor","Attempt","Timestamp"];
  rk.getRange(1,1,1,rh.length).setValues([rh]);
  rk.getRange(1,1,1,rh.length).setFontWeight("bold").setBackground("#fef3c7");
  // restore keep
  if (keep.length) rk.getRange(2,1,keep.length,keep[0].length).setValues(keep);
  // ambil top 10 dari PerSiswa untuk mapel ini
  var per = sheet("PerSiswa");
  var pdata = per.getDataRange().getValues();
  if (pdata.length<2) return;
  var header = pdata[0];
  var cSkor = header.indexOf(mapel+"_skor")+1;
  var cAtt = header.indexOf(mapel+"_attempt")+1;
  var rows = [];
  for (var j=1;j<pdata.length;j++){
    var skor = parseFloat(pdata[j][cSkor-1])||0;
    if (skor>0){
      rows.push({nama:pdata[j][0],kelas:pdata[j][1],absen:pdata[j][2],skor:skor,att:pdata[j][cAtt-1]||0});
    }
  }
  rows.sort(function(a,b){ return b.skor-a.skor; });
  var top = rows.slice(0,10);
  var now = new Date();
  var out = top.map(function(r,i){
    return [mapel, i+1, r.nama, r.kelas, r.absen, r.skor, r.att, now];
  });
  if (out.length) rk.getRange(rk.getLastRow()+1,1,out.length,out[0].length).setValues(out);
}

// ====== HANDLER: GET ATTEMPTS ======
function handleGetAttempts(params) {
  var nama = String(params.nama||"").trim();
  var kelas = String(params.kelas||"").trim();
  var absen = parseInt(params.absen,10);
  if (!nama||!kelas||!absen) return { ok:false, error:"nama,kelas,absen wajib" };
  var key = nama.toLowerCase()+"|"+kelas.toLowerCase()+"|"+absen;
  var per = sheet("PerSiswa");
  var data = per.getDataRange().getValues();
  var header = data[0];
  var out = {};
  CONFIG.MAPEL_LIST.forEach(function(m){
    out[m] = { count:0, best_score:0 };
  });
  for (var i=1;i<data.length;i++){
    if (String(data[i][3])===key){
      CONFIG.MAPEL_LIST.forEach(function(m){
        var cSkor = header.indexOf(m+"_skor");
        var cAtt = header.indexOf(m+"_attempt");
        out[m] = {
          count: parseInt(data[i][cAtt],10)||0,
          best_score: parseFloat(data[i][cSkor])||0
        };
      });
      break;
    }
  }
  return { ok:true, attempts: out };
}

// ====== HANDLER: RANKING ======
function handleRanking(params) {
  var mapel = String(params.mapel||"").trim();
  if (!mapel) return { ok:false, error:"mapel wajib" };
  var key = (params.nama && params.kelas && params.absen)
    ? params.nama.toLowerCase()+"|"+params.kelas.toLowerCase()+"|"+params.absen : null;
  var myRank = key ? computeRank(mapel, key) : 0;
  return { ok:true, myRank: myRank, list: getTopN(mapel, 20) };
}

// ====== MENU (jalankan manual di Spreadsheet) ======
function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu("Kuis SAS 1")
    .addItem("Setup Sheet", "setup")
    .addItem("Setup Sheet Remidi/Pengayaan (v2/v3)", "setupRemidi")
    .addItem("Setup Sheet PR (5 paket)", "setupPR")
    .addItem("Refresh Ranking (semua mapel)", "refreshAllRanking")
    .addItem("Reset Hasil (HATI-HATI!)", "resetAll")
    .addToUi();
}

function refreshAllRanking() {
  CONFIG.MAPEL_LIST.forEach(refreshRanking);
  return "Ranking semua mapel di-refresh.";
}

function resetAll() {
  ["Hasil","PerSiswa","Ranking","Detail","Remidi_Hasil","Remidi_Rekap_v2","Remidi_Rekap_v3","PR_Hasil","PR_Rekap"].forEach(function(n){
    var s = ss().getSheetByName(n);
    if (s) {
      var last = s.getLastRow();
      if (last>1) s.getRange(2,1,last-1,s.getLastColumn()).clearContent();
    }
  });
  return "Data hasil/peringkat (termasuk Remidi & Pengayaan v2/v3 dan PR) direset. Sheet Setup tidak diubah.";
}

// ============================================================
// === REMIDI & PENGAYAAN (v2 / v3) ===
// Tambahan untuk kuis_remidi_pengayaan_v2.html / _v3.html
//
// Sheet yang dibuat (dijalankan via setupRemidi() atau setup()):
//   Remidi_Hasil    — log mentah tiap submit (audit)
//   Remidi_Rekap_v2 — 1 baris/siswa, kolom skor & attempt per mapel-jenis (v2)
//   Remidi_Rekap_v3 — 1 baris/siswa, kolom skor & attempt per mapel-jenis (v3)
//
// Kunci unik siswa: nama|kelas|absen (sama seperti kuis lama).
// ============================================================

var REMIDI_MAPEL = ["Matematika","Bahasa Indonesia","IPAS","Pendidikan Pancasila","Bahasa Inggris","Bahasa Jawa","Seni Rupa","Budaya Banyumasan"];
var REMIDI_JENIS = ["Remidian","Pengayaan"];
var REMIDI_VERSI = ["v2","v3"];

function setupRemidi() {
  var s = ss();

  // ---- Remidi_Hasil (log mentah) ----
  var hsl = s.getSheetByName("Remidi_Hasil") || s.insertSheet("Remidi_Hasil");
  hsl.clear();
  var heads = ["Timestamp","Versi","Nama","Kelas","Absen","Mapel","Jenis","Attempt",
               "Skor(0-100)","PG_benar","PG_total","Isian_benar","Isian_total",
               "Durasi(detik)","KunciUnik"];
  hsl.getRange(1,1,1,heads.length).setValues([heads]);
  hsl.getRange(1,1,1,heads.length).setFontWeight("bold").setBackground("#dbeafe");
  hsl.setFrozenRows(1);

  // ---- Remidi_Rekap_v2 & v3 ----
  REMIDI_VERSI.forEach(function(ver){
    var nm = "Remidi_Rekap_" + ver;
    var per = s.getSheetByName(nm) || s.insertSheet(nm);
    per.clear();
    var ph = ["Nama","Kelas","Absen","KunciUnik"];
    REMIDI_MAPEL.forEach(function(m){
      REMIDI_JENIS.forEach(function(j){
        ph.push(m+"_"+j+"_skor");
        ph.push(m+"_"+j+"_attempt");
      });
    });
    ph.push("Total_Skor");
    ph.push("Total_Attempt");
    per.getRange(1,1,1,ph.length).setValues([ph]);
    per.getRange(1,1,1,ph.length).setFontWeight("bold").setBackground("#dcfce7");
    per.setFrozenRows(1);
  });

  return "Setup Remidi selesai. Sheet dibuat: Remidi_Hasil, Remidi_Rekap_v2, Remidi_Rekap_v3.";
}

function handleSubmitRemidi(d) {
  var nama = String(d.nama||"").trim();
  var kelas = String(d.kelas||"").trim();
  var absen = parseInt(d.absen,10);
  var mapel = String(d.mapel||"").trim();
  var jenis = String(d.jenis||"").trim();
  var versi = String(d.versi||"").trim();
  var attempt = parseInt(d.attempt,10);
  var skor = parseFloat(d.skor);
  if (!nama || !kelas || !absen || !mapel || !jenis || !versi || !attempt || isNaN(skor)) {
    return { ok:false, error:"Data tidak lengkap (nama, kelas, absen, mapel, jenis, versi, attempt, skor wajib)." };
  }
  if (REMIDI_MAPEL.indexOf(mapel) < 0) return { ok:false, error:"Mapel tidak dikenal: " + mapel };
  if (REMIDI_JENIS.indexOf(jenis) < 0) return { ok:false, error:"Jenis tidak dikenal: " + jenis };
  if (REMIDI_VERSI.indexOf(versi) < 0) return { ok:false, error:"Versi tidak dikenal: " + versi };
  if (attempt > CONFIG.MAX_ATTEMPTS) return { ok:false, error:"Kesempatan sudah habis untuk " + mapel + " (" + jenis + ")" };
  var now = new Date();
  var key = nama.toLowerCase() + "|" + kelas.toLowerCase() + "|" + absen;
  var kode = mapel + "_" + jenis;

  // 1) log ke Remidi_Hasil
  var hsl = sheet("Remidi_Hasil");
  hsl.appendRow([now, versi, nama, kelas, absen, mapel, jenis, attempt, skor,
    d.pg||0, d.totalPG||0, d.isian||0, d.totalIs||0, d.durasi||0, key]);

  // 2) update Remidi_Rekap_<versi>
  var per = sheet("Remidi_Rekap_" + versi);
  var data = per.getDataRange().getValues();
  var rowIdx = -1;
  for (var i=1;i<data.length;i++){
    if (String(data[i][3])===key){ rowIdx=i+1; break; }
  }
  var header = data[0];
  var colMap = {};
  header.forEach(function(h,i){ colMap[h]=i+1; });
  if (rowIdx<0){
    var row = [nama,kelas,absen,key];
    REMIDI_MAPEL.forEach(function(m){
      REMIDI_JENIS.forEach(function(j){
        row.push(0); row.push(0); // skor, attempt
      });
    });
    row.push(0); row.push(0); // total
    per.appendRow(row);
    rowIdx = per.getLastRow();
    data = per.getDataRange().getValues();
    header = data[0];
    colMap = {};
    header.forEach(function(h,i){ colMap[h]=i+1; });
  }
  var cSkor = colMap[kode + "_skor"];
  var cAtt = colMap[kode + "_attempt"];
  var curSkor = parseFloat(per.getRange(rowIdx, cSkor).getValue())||0;
  var curAtt = parseInt(per.getRange(rowIdx, cAtt).getValue(),10)||0;
  var newSkor = Math.max(curSkor, skor);
  var newAtt = Math.min(CONFIG.MAX_ATTEMPTS, Math.max(curAtt, attempt));
  per.getRange(rowIdx, cSkor).setValue(newSkor);
  per.getRange(rowIdx, cAtt).setValue(newAtt);
  // total skor & total attempt
  var totalSkor=0, totalAtt=0;
  REMIDI_MAPEL.forEach(function(m){
    REMIDI_JENIS.forEach(function(j){
      var kk = m+"_"+j;
      totalSkor += parseFloat(per.getRange(rowIdx, colMap[kk+"_skor"]).getValue())||0;
      totalAtt += parseInt(per.getRange(rowIdx, colMap[kk+"_attempt"]).getValue(),10)||0;
    });
  });
  per.getRange(rowIdx, colMap["Total_Skor"]).setValue(totalSkor);
  per.getRange(rowIdx, colMap["Total_Attempt"]).setValue(totalAtt);
  per.getRange(rowIdx,1,1,header.length).setFontWeight("normal");
  sortRemidiRekap(versi);

  return { ok:true, versi:versi, mapel:mapel, jenis:jenis, attempt:attempt,
    skor:skor, best_score:newSkor };
}

function sortRemidiRekap(versi) {
  var per = sheet("Remidi_Rekap_" + versi);
  var last = per.getLastRow();
  if (last < 2) return;
  var range = per.getRange(2,1,last-1,per.getLastColumn());
  range.sort({column: per.getLastColumn()-1, ascending: false}); // Total_Skor desc (kolol ke-2 dari akhir)
}

function handleGetAttemptsRemidi(params) {
  var nama = String(params.nama||"").trim();
  var kelas = String(params.kelas||"").trim();
  var absen = parseInt(params.absen,10);
  var versi = String(params.versi||"").trim();
  if (!nama||!kelas||!absen) return { ok:false, error:"nama,kelas,absen wajib" };
  if (REMIDI_VERSI.indexOf(versi) < 0) return { ok:false, error:"versi tidak dikenal: " + versi };
  var key = nama.toLowerCase()+"|"+kelas.toLowerCase()+"|"+absen;
  var per;
  try { per = sheet("Remidi_Rekap_" + versi); } catch(e){ return {ok:false,error:"Sheet Remidi belum dibuat. Jalankan setupRemidi() di Apps Script."}; }
  var data = per.getDataRange().getValues();
  var header = data[0];
  var out = {};
  REMIDI_MAPEL.forEach(function(m){
    REMIDI_JENIS.forEach(function(j){
      out[m+"|"+j] = { count:0, best_score:0 };
    });
  });
  for (var i=1;i<data.length;i++){
    if (String(data[i][3])===key){
      REMIDI_MAPEL.forEach(function(m){
        REMIDI_JENIS.forEach(function(j){
          var kode = m+"_"+j;
          var cSkor = header.indexOf(kode+"_skor");
          var cAtt = header.indexOf(kode+"_attempt");
          out[m+"|"+j] = {
            count: parseInt(data[i][cAtt],10)||0,
            best_score: parseFloat(data[i][cSkor])||0
          };
        });
      });
      break;
    }
  }
  return { ok:true, attempts: out };
}

// ============================================================
// === PR (PEKERJAAN RUMAH) — 5 PAKET (PR1..PR5) ===
// Tambahan untuk pr1.html .. pr5.html
//
// Sheet yang dibuat (via setupPR() atau setup()):
//   PR_Hasil   — log mentah tiap submit (audit)
//   PR_Rekap   — 1 baris/siswa, kolom: Nama,Kelas,Absen,KunciUnik,
//                PR1_Matematika_skor, PR1_Matematika_attempt, ..., PR5_<mapel>_attempt,
//                Total_Skor, Total_Attempt
//
// Kunci unik siswa: nama|kelas|absen (sama seperti kuis lama).
// ============================================================

var PR_PAKET = ["PR1","PR2","PR3","PR4","PR5"];
var PR_MAPEL = ["Matematika","Bahasa Indonesia","IPAS","Pendidikan Pancasila","Bahasa Inggris","Bahasa Jawa","Seni Rupa","Budaya Banyumasan"];

function setupPR() {
  var s = ss();

  // ---- PR_Hasil (log mentah) ----
  var hsl = s.getSheetByName("PR_Hasil") || s.insertSheet("PR_Hasil");
  hsl.clear();
  var heads = ["Timestamp","Paket","Nama","Kelas","Absen","Mapel","Attempt",
               "Skor(0-100)","PG_benar","PG_total","Isian_benar","Isian_total",
               "Durasi(detik)","KunciUnik"];
  hsl.getRange(1,1,1,heads.length).setValues([heads]);
  hsl.getRange(1,1,1,heads.length).setFontWeight("bold").setBackground("#dbeafe");
  hsl.setFrozenRows(1);

  // ---- PR_Rekap (1 baris/siswa, kolom per paket-mapel) ----
  var per = s.getSheetByName("PR_Rekap") || s.insertSheet("PR_Rekap");
  per.clear();
  var ph = ["Nama","Kelas","Absen","KunciUnik"];
  PR_PAKET.forEach(function(pk){
    PR_MAPEL.forEach(function(m){
      ph.push(pk+"_"+m+"_skor");
      ph.push(pk+"_"+m+"_attempt");
    });
  });
  ph.push("Total_Skor");
  ph.push("Total_Attempt");
  per.getRange(1,1,1,ph.length).setValues([ph]);
  per.getRange(1,1,1,ph.length).setFontWeight("bold").setBackground("#dcfce7");
  per.setFrozenRows(1);

  return "Setup PR selesai. Sheet dibuat: PR_Hasil, PR_Rekap.";
}

function handleSubmitPR(d) {
  var nama = String(d.nama||"").trim();
  var kelas = String(d.kelas||"").trim();
  var absen = parseInt(d.absen,10);
  var mapel = String(d.mapel||"").trim();
  var paket = String(d.paket||"").trim();
  var attempt = parseInt(d.attempt,10);
  var skor = parseFloat(d.skor);
  if (!nama || !kelas || !absen || !mapel || !paket || !attempt || isNaN(skor)) {
    return { ok:false, error:"Data tidak lengkap (nama, kelas, absen, mapel, paket, attempt, skor wajib)." };
  }
  if (PR_MAPEL.indexOf(mapel) < 0) return { ok:false, error:"Mapel tidak dikenal: " + mapel };
  if (PR_PAKET.indexOf(paket) < 0) return { ok:false, error:"Paket tidak dikenal: " + paket };
  if (attempt > CONFIG.MAX_ATTEMPTS) return { ok:false, error:"Kesempatan sudah habis untuk " + mapel + " (" + paket + ")" };
  var now = new Date();
  var key = nama.toLowerCase() + "|" + kelas.toLowerCase() + "|" + absen;
  var kode = paket + "_" + mapel;

  // 1) log ke PR_Hasil
  var hsl = sheet("PR_Hasil");
  hsl.appendRow([now, paket, nama, kelas, absen, mapel, attempt, skor,
    d.pg||0, d.totalPG||0, d.isian||0, d.totalIs||0, d.durasi||0, key]);

  // 2) update PR_Rekap
  var per = sheet("PR_Rekap");
  var data = per.getDataRange().getValues();
  var rowIdx = -1;
  for (var i=1;i<data.length;i++){
    if (String(data[i][3])===key){ rowIdx=i+1; break; }
  }
  var header = data[0];
  var colMap = {};
  header.forEach(function(h,i){ colMap[h]=i+1; });
  if (rowIdx<0){
    var row = [nama,kelas,absen,key];
    PR_PAKET.forEach(function(pk){
      PR_MAPEL.forEach(function(m){
        row.push(0); row.push(0); // skor, attempt
      });
    });
    row.push(0); row.push(0); // total
    per.appendRow(row);
    rowIdx = per.getLastRow();
    data = per.getDataRange().getValues();
    header = data[0];
    colMap = {};
    header.forEach(function(h,i){ colMap[h]=i+1; });
  }
  var cSkor = colMap[kode + "_skor"];
  var cAtt = colMap[kode + "_attempt"];
  var curSkor = parseFloat(per.getRange(rowIdx, cSkor).getValue())||0;
  var curAtt = parseInt(per.getRange(rowIdx, cAtt).getValue(),10)||0;
  var newSkor = Math.max(curSkor, skor);
  var newAtt = Math.min(CONFIG.MAX_ATTEMPTS, Math.max(curAtt, attempt));
  per.getRange(rowIdx, cSkor).setValue(newSkor);
  per.getRange(rowIdx, cAtt).setValue(newAtt);
  // total skor & total attempt
  var totalSkor=0, totalAtt=0;
  PR_PAKET.forEach(function(pk){
    PR_MAPEL.forEach(function(m){
      var kk = pk+"_"+m;
      totalSkor += parseFloat(per.getRange(rowIdx, colMap[kk+"_skor"]).getValue())||0;
      totalAtt += parseInt(per.getRange(rowIdx, colMap[kk+"_attempt"]).getValue(),10)||0;
    });
  });
  per.getRange(rowIdx, colMap["Total_Skor"]).setValue(totalSkor);
  per.getRange(rowIdx, colMap["Total_Attempt"]).setValue(totalAtt);
  per.getRange(rowIdx,1,1,header.length).setFontWeight("normal");
  sortPRRekap();

  return { ok:true, paket:paket, mapel:mapel, attempt:attempt,
    skor:skor, best_score:newSkor };
}

function sortPRRekap() {
  var per = sheet("PR_Rekap");
  var last = per.getLastRow();
  if (last < 2) return;
  var range = per.getRange(2,1,last-1,per.getLastColumn());
  range.sort({column: per.getLastColumn()-1, ascending: false}); // Total_Skor desc
}

function handleGetAttemptsPR(params) {
  var nama = String(params.nama||"").trim();
  var kelas = String(params.kelas||"").trim();
  var absen = parseInt(params.absen,10);
  var paket = String(params.paket||"").trim();
  if (!nama||!kelas||!absen) return { ok:false, error:"nama,kelas,absen wajib" };
  if (PR_PAKET.indexOf(paket) < 0) return { ok:false, error:"paket tidak dikenal: " + paket };
  var key = nama.toLowerCase()+"|"+kelas.toLowerCase()+"|"+absen;
  var per;
  try { per = sheet("PR_Rekap"); } catch(e){ return {ok:false,error:"Sheet PR belum dibuat. Jalankan setupPR() di Apps Script."}; }
  var data = per.getDataRange().getValues();
  var header = data[0];
  var out = {};
  PR_MAPEL.forEach(function(m){ out[m] = { count:0, best_score:0 }; });
  for (var i=1;i<data.length;i++){
    if (String(data[i][3])===key){
      PR_MAPEL.forEach(function(m){
        var kode = paket+"_"+m;
        var cSkor = header.indexOf(kode+"_skor");
        var cAtt = header.indexOf(kode+"_attempt");
        out[m] = {
          count: parseInt(data[i][cAtt],10)||0,
          best_score: parseFloat(data[i][cSkor])||0
        };
      });
      break;
    }
  }
  return { ok:true, attempts: out };
}
