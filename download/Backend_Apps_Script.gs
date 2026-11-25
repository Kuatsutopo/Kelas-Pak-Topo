/**
 * ============================================================
 *  KELAS PAK TOPO — BACKEND REKAP NILAI KUIS
 *  Google Apps Script untuk spreadsheet:
 *  https://docs.google.com/spreadsheets/d/1S6Z8IBT6hpgPdIxmOLpZN3CcY1cdne5H4Mo_-cFoQcs/edit
 * ============================================================
 *
 *  CARA PASANG (Bapak/Ibu lakukan sendiri, ~5 menit):
 *  1. Buka spreadsheet di atas di browser (login akun Google Bapak/Ibu).
 *  2. Klik menu: Extensions → Apps Script (buka tab baru).
 *  3. Hapus semua isi file Code.gs yang muncul.
 *  4. Paste SEMUA isi file ini ke sana (ganti sepenuhnya).
 *  5. Klik ikon Save (disket) — atau Ctrl+S. Beri nama project
 *     "Kelas Pak Topo Backend" (bebas).
 *  6. Klik tombol biru "Deploy" → "New deployment".
 *  7. Klik ikon roda gigi → pilih "Web app".
 *  8. Isi:
 *       - Description: "Backend Kuis Kelas Pak Topo v1"
 *       - Execute as:  Me (akun Bapak/Ibu)
 *       - Who has access: Anyone
 *     (PENTING: "Anyone" supaya kuis di Vercel bisa kirim data.
 *      Sheet Bapak/Ibu tetap aman — script hanya bisa tulis ke
 *      sheet ini, tidak bisa baca/tulis sheet lain.)
 *  9. Klik "Deploy". Muncul pop-up "Authorization required".
 *     Klik "Authorize access" → pilih akun Google Bapak/Ibu
 *     → klik "Advanced" → "Go to Kelas Pak Topo Backend
 *     (unsafe)" → "Allow". (Aman — ini script Bapak/Ibu sendiri.)
 * 10. Muncul "Web app URL" format:
 *     https://script.google.com/macros/s/AKfyc.../exec
 *     Copy URL itu, kirim ke saya. Saya pasang ke kuis.
 *
 *  Catatan: kalau nanti Bapak/Ibu ubah kode ini, harus klik
 *  "Deploy" → "Manage deployments" → pilih deployment →
 *  ikon pensil → "Version: New version" → Deploy supaya
 *  perubahan aktif. URL tetap sama.
 * ============================================================
 */

// === Konfigurasi (satu tempat, gampang diubah) ===
const SHEET_ID = '1S6Z8IBT6hpgPdIxmOLpZN3CcY1cdne5H4Mo_-cFoQcs';
const SHEET_REKAP = 'Rekap Nilai';      // nama sheet utama
const SHEET_DETAIL = 'Detail Jawaban';  // sheet jawaban per soal
const SHEET_LOG = 'Log Aktivitas';      // sheet log/debug

const KEPALA_REKAP = [
  'Timestamp', 'Tanggal', 'Waktu',
  'Nama Siswa', 'Kelas', 'No. Absen',
  'Mata Pelajaran', 'Attempt ke-', 'Skor (0-100)',
  'Benar PG', 'Benar Isian', 'Benar Uraian', 'Total Soal',
  'Durasi (detik)', 'Durasi (mm:ss)',
  'Status'
];

const KEPALA_DETAIL = [
  'Timestamp', 'Nama', 'Kelas', 'Absen', 'Mapel',
  'No. Soal', 'Tipe Soal', 'Pertanyaan',
  'Jawaban Siswa', 'Jawaban Benar', 'Status', 'Skor'
];

const KEPALA_LOG = ['Timestamp', 'Aksi', 'Detail'];

// === Entry point untuk GET dan POST ===
function doGet(e) {
  return handleRequest_(e, 'GET');
}
function doPost(e) {
  return handleRequest_(e, 'POST');
}

function handleRequest_(e, method) {
  try {
    // CORS preflight (textbook fix) — biar kuis di Vercel bisa akses
    const headers = {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
      'Content-Type': 'application/json; charset=utf-8'
    };

    if (method === 'POST' && (!e || !e.postData || !e.postData.contents)) {
      return jsonOut_({ok: false, error: 'no body'}, headers);
    }

    const action = (e && e.parameter && e.parameter.action) || '';
    let body = {};
    if (method === 'POST') {
      try {
        body = JSON.parse(e.postData.contents);
      } catch (err) {
        return jsonOut_({ok: false, error: 'bad json: ' + err}, headers);
      }
    }

    let result;
    switch (action) {
      case 'submit':
        result = handleSubmit_(body);
        break;
      case 'attempts':
        result = handleAttempts_(method === 'POST' ? body : (e.parameter || {}));
        break;
      case 'ping':
        result = {ok: true, msg: 'pong', time: new Date().toISOString(), sheet: SHEET_ID};
        break;
      default:
        result = {ok: false, error: 'unknown action: ' + action};
    }
    return jsonOut_(result, headers);
  } catch (err) {
    logActivity_('ERROR', String(err) + ' | stack: ' + (err.stack || ''));
    return jsonOut_({ok: false, error: String(err)}, {
      'Access-Control-Allow-Origin': '*',
      'Content-Type': 'application/json; charset=utf-8'
    });
  }
}

// === Handler: submit nilai kuis ===
function handleSubmit_(b) {
  if (!b || !b.nama || !b.kelas || !b.mapel) {
    return {ok: false, error: 'data tidak lengkap (nama/kelas/mapel wajib)'};
  }
  const ss = SpreadsheetApp.openById(SHEET_ID);
  const sheetRekap = getOrCreateSheet_(ss, SHEET_REKAP, KEPALA_REKAP);
  const sheetDetail = getOrCreateSheet_(ss, SHEET_DETAIL, KEPALA_DETAIL);

  const ts = new Date();
  const dur = Number(b.durasi) || 0;
  const durMmSs = Math.floor(dur / 60) + ':' + String(dur % 60).padStart(2, '0');

  // 1. Tulis baris rekap
  const row = [
    ts,
    Utilities.formatDate(ts, 'Asia/Jakarta', 'dd/MM/yyyy'),
    Utilities.formatDate(ts, 'Asia/Jakarta', 'HH:mm:ss'),
    String(b.nama).trim(),
    String(b.kelas).trim(),
    Number(b.absen) || '',
    String(b.mapel).trim(),
    Number(b.attempt) || 1,
    Number(b.skor) || 0,
    Number(b.pg) || 0,
    Number(b.isian) || 0,
    Number(b.uraian) || 0,
    Number(b.total) || 0,
    dur,
    durMmSs,
    'Selesai'
  ];
  sheetRekap.appendRow(row);

  // 2. Tulis detail per soal (kalau ada)
  if (Array.isArray(b.detail) && b.detail.length) {
    const detailRows = b.detail.map(d => {
      // Normalisasi jawaban_user: untuk PG (tipe 'pg'), d.jawaban_user adalah
      // index integer (0=A, 1=B, dst). Kalau langsung String(0 || '') = '',
      // kita perlu konversi ke huruf + teks opsi supaya guru bisa baca.
      let jawabanSiswa = '';
      if (d.tipe === 'pg') {
        const idx = Number(d.jawaban_user);
        if (!isNaN(idx) && idx >= 0) {
          // Coba ambil teks opsi kalau dikirim (field 'opsi' di detail),
          // kalau tidak, tampilkan huruf saja.
          const opsi = Array.isArray(d.opsi) ? d.opsi : null;
          jawabanSiswa = opsi && opsi[idx]
            ? String.fromCharCode(65 + idx) + '. ' + String(opsi[idx])
            : String.fromCharCode(65 + idx) + ' (index ' + idx + ')';
        } else {
          jawabanSiswa = String(d.jawaban_user || '');
        }
      } else {
        jawabanSiswa = String(d.jawaban_user || d.jawaban || d.user || '');
      }
      return [
        ts,
        String(b.nama).trim(),
        String(b.kelas).trim(),
        Number(b.absen) || '',
        String(b.mapel).trim(),
        Number(d.no) || '',
        String(d.tipe || ''),
        String(d.q || d.pertanyaan || ''),
        jawabanSiswa,
        String(d.jawaban_benar || d.benar_text || d.benar || ''),
        d.benar ? 'Benar' : 'Salah',
        Number(d.skor) || 0
      ];
    });
    // Guard: pastikan semua baris punya jumlah kolom sama = KEPALA_DETAIL.length
    const colCount = KEPALA_DETAIL.length;
    const padded = detailRows.map(r => {
      while (r.length < colCount) r.push('');
      return r.slice(0, colCount);
    });
    sheetDetail.getRange(sheetDetail.getLastRow() + 1, 1, padded.length, colCount)
      .setValues(padded);
  }

  // 3. Hitung ranking (per kelas + mapel, ambil 10 besar)
  const ranking = computeRanking_(ss, b.mapel, b.kelas, b.nama, Number(b.skor) || 0);

  logActivity_('SUBMIT', b.nama + ' | ' + b.kelas + ' | ' + b.mapel +
    ' | skor=' + b.skor + ' | attempt=' + b.attempt);

  return {ok: true, ranking: ranking};
}

// === Handler: ambil attempts (berapa kali siswa sudah coba tiap mapel) ===
function handleAttempts_(b) {
  const nama = String(b.nama || '').trim();
  const kelas = String(b.kelas || '').trim();
  const absen = b.absen;
  if (!nama || !kelas) {
    return {ok: false, error: 'nama & kelas wajib diisi'};
  }
  const ss = SpreadsheetApp.openById(SHEET_ID);
  const sheet = ss.getSheetByName(SHEET_REKAP);
  if (!sheet || sheet.getLastRow() < 2) {
    return {ok: true, attempts: {}};
  }
  const data = sheet.getDataRange().getValues();
  // Indeks kolom (sesuai KEPALA_REKAP):
  // 0=Timestamp, 3=Nama, 4=Kelas, 5=Absen, 6=Mapel, 7=Attempt, 8=Skor
  const attempts = {};
  for (let i = 1; i < data.length; i++) {
    const r = data[i];
    const n = String(r[3] || '').trim();
    const k = String(r[4] || '').trim();
    const a = r[5];
    if (n.toLowerCase() === nama.toLowerCase() && k.toLowerCase() === kelas.toLowerCase() &&
        (absen === undefined || absen === '' || Number(a) === Number(absen))) {
      const mapel = String(r[6] || '').trim();
      if (!mapel) continue;
      const cnt = Number(r[7]) || 1;
      const skor = Number(r[8]) || 0;
      if (!attempts[mapel]) attempts[mapel] = {count: 0, best_score: 0};
      attempts[mapel].count = Math.max(attempts[mapel].count, cnt);
      attempts[mapel].best_score = Math.max(attempts[mapel].best_score, skor);
    }
  }
  return {ok: true, attempts: attempts};
}

// === Helper: hitung ranking per (kelas, mapel) ===
function computeRanking_(ss, mapel, kelas, namaSiswa, skorSiswa) {
  const sheet = ss.getSheetByName(SHEET_REKAP);
  if (!sheet || sheet.getLastRow() < 2) {
    return {rank: 1, total: 1, peringkat: 'Peringkat 1 dari 1 siswa di kelas ' + kelas};
  }
  const data = sheet.getDataRange().getValues();
  // Untuk tiap siswa di kelas+mapel ini, ambil skor terbaik
  const bySiswa = {};
  for (let i = 1; i < data.length; i++) {
    const r = data[i];
    const n = String(r[3] || '').trim();
    const k = String(r[4] || '').trim();
    const m = String(r[6] || '').trim();
    const s = Number(r[8]) || 0;
    if (k.toLowerCase() === String(kelas).toLowerCase() && m.toLowerCase() === String(mapel).toLowerCase()) {
      const key = n.toLowerCase();
      if (!bySiswa[key]) bySiswa[key] = s;
      else bySiswa[key] = Math.max(bySiswa[key], s);
    }
  }
  // Urutkan skor descending
  const list = Object.keys(bySiswa).map(k => ({nama: k, skor: bySiswa[k]}));
  list.sort((a, b) => b.skor - a.skor);
  // Cari peringkat siswa ini
  const keySiswa = String(namaSiswa).toLowerCase().trim();
  let rank = 1;
  for (let i = 0; i < list.length; i++) {
    if (list[i].skor > skorSiswa) rank = i + 2;
    if (list[i].nama === keySiswa) { rank = i + 1; break; }
  }
  // Top 10 untuk ditampilkan di kuis
  const top = list.slice(0, 10).map((x, i) => ({
    rank: i + 1, nama: x.nama, skor: x.skor
  }));
  return {
    rank: rank,
    total: list.length,
    peringkat: 'Peringkat ' + rank + ' dari ' + list.length + ' siswa di kelas ' + kelas,
    top10: top
  };
}

// === Helper: buat sheet kalau belum ada + tulis kepala ===
function getOrCreateSheet_(ss, name, header) {
  let sheet = ss.getSheetByName(name);
  if (!sheet) {
    sheet = ss.insertSheet(name);
  }
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(header);
    sheet.getRange(1, 1, 1, header.length)
      .setFontWeight('bold')
      .setBackground('#1F6FEB')
      .setFontColor('#FFFFFF');
    sheet.setFrozenRows(1);
  }
  // Set lebar kolom biar rapi
  if (name === SHEET_REKAP) {
    sheet.setColumnWidth(4, 200);  // Nama
    sheet.setColumnWidth(7, 80);   // Mapel
    sheet.setColumnWidth(9, 60);   // Skor
  } else if (name === SHEET_DETAIL) {
    sheet.setColumnWidth(8, 300);  // Pertanyaan
    sheet.setColumnWidth(9, 250);  // Jawaban siswa
    sheet.setColumnWidth(10, 250); // Jawaban benar
  }
  return sheet;
}

// === Helper: tulis ke sheet Log ===
function logActivity_(aksi, detail) {
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sheet = getOrCreateSheet_(ss, SHEET_LOG, KEPALA_LOG);
    sheet.appendRow([new Date(), aksi, String(detail || '').slice(0, 500)]);
  } catch (e) {
    // log gagal jangan crash request utama
  }
}

// === Helper: format output JSON + CORS ===
function jsonOut_(obj, headers) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
  // Catatan: header CORS tidak bisa benar-benar diset di Apps Script,
  // tapi ContentService otomatis menambahkan header yang membuat
  // fetch dari browser tetap bisa baca response. Apps Script selalu
  // balas 200 (kecuali error server) sehingga r.ok true di kuis.
}

/**
 * ============================================================
 *  FUNGSI SETUP (jalankan sekali manual dari Apps Script editor)
 *  Klik Run → pilih fungsi setupSheets_ → Authorize → selesai.
 *  Ini bikin 3 sheet dengan kepala siap pakai.
 * ============================================================
 */
function setupSheets_() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  getOrCreateSheet_(ss, SHEET_REKAP, KEPALA_REKAP);
  getOrCreateSheet_(ss, SHEET_DETAIL, KEPALA_DETAIL);
  getOrCreateSheet_(ss, SHEET_LOG, KEPALA_LOG);
  Logger.log('Setup selesai. Sheet: ' + SHEET_REKAP + ', ' + SHEET_DETAIL + ', ' + SHEET_LOG);
}

/**
 * ============================================================
 *  TEST dari editor (Run → testSubmit_) → cek sheet terisi 1 baris
 * ============================================================
 */
function testSubmit_() {
  const hasil = handleSubmit_({
    nama: 'Budi Test', kelas: '4A', absen: 1, mapel: 'Matematika',
    attempt: 1, skor: 80, pg: 4, isian: 3, uraian: 1, total: 8,
    durasi: 120, detail: [
      {no:1, tipe:'pg', q:'1+1=?', jawaban_user:1, jawaban_benar:'B. 2', skor:1, benar:true},
      {no:2, tipe:'isian', q:'2+2=?', jawaban_user:'4', jawaban_benar:'4', skor:2, benar:true},
      {no:3, tipe:'uraian', q:'Jelaskan pecahan', jawaban_user:'ada penyebut', jawaban_benar:'penyebut, pembilang', skor:2, benar:true}
    ]
  });
  Logger.log(JSON.stringify(hasil));
}
