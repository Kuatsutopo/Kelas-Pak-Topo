# Backend Google Apps Script — Kuis Latihan SAS 1 Kelas 4

Folder ini berisi backend untuk aplikasi kuis yang berfungsi:
- Menyimpan skor siswa ke Google Spreadsheet (rekap otomatis)
- Menghitung peringkat real-time per mata pelajaran
- Membatasi kesempatan mengerjakan (maksimal 2 kali per mapel)
- Menyinkronkan kesempatan antar perangkat (siswa ganti HP tetap terbatas 2x)
- **[BARU] Mencatat nilai Remidi & Pengayaan v2/v3 ke tab terpisah** (siswa hanya melihat nilai, tanpa kunci/pembahasan)

## Isi folder

| File | Fungsi |
|------|--------|
| `Code.gs` | Seluruh kode backend (server logic) |
| `appsscript.json` | Manifest project (timezone, akses) |

## Cara memasang (5 langkah, ~10 menit)

### Langkah 1 — Buka Apps Script
1. Buka https://script.google.com di browser (login akun Google sekolah/guru).
2. Klik **New project** (Project baru).

### Langkah 2 — Tempel kode
1. Hapus seluruh isi file `Code.gs` default.
2. Buka file `Code.gs` di folder ini, **salin seluruh isinya**, tempel ke editor Apps Script.
3. Klik ikon **gear ⚙️ (Project Settings)**, pastikan **Runtime version = V8**.

### Langkah 3 — Buat Spreadsheet & jalankan setup
1. Buka https://sheets.google.com, buat Spreadsheet baru, beri nama: **Kuis SAS 1 Kelas 4**.
2. Salin ID Spreadsheet dari URL: `https://docs.google.com/spreadsheets/d/`**`<ID_INI>`**`/edit`.
3. Kembali ke Apps Script. Klik **gear ⚙️ → Project Settings → "Show appsscript.json"** = centang.
4. Buka file `appsscript.json` di folder ini, ganti `appsscript.json` default di editor dengan isinya (sudah cocok untuk akses publik).
5. **PENTING — hubungkan Spreadsheet**: di Apps Script, klik **Overview (ringkasan)** di kiri → cari "Linked Google Spreadsheet" atau tambahkan manual lewat kode:
   - Buat file baru di Apps Script? Tidak perlu. Cukup **klik "Run" (Jalankan)** pada fungsi `setup` di editor.
   - Saat diminta, **pilih akun Google → izinkan** akses Spreadsheet.
   - Buka Spreadsheet Anda — akan muncul sheet: `Setup`, `Hasil`, `PerSiswa`, `Ranking`, `Detail`.

### Langkah 4 — Deploy sebagai Web App
1. Klik **Deploy (Terapkan) → New deployment (Penerapan baru)**.
2. Klik ikon **gear ⚙️ → Web app**.
3. Isi:
   - **Description (deskripsi)**: `Kuis SAS 1`
   - **Execute as (Jalankan sebagai)**: `Me (saya)` (akun Anda)
   - **Who has access (Siapa yang memiliki akses)**: `Anyone (siapa saja)` — agar siswa bisa akses tanpa login Google.
4. Klik **Deploy**. Klik **Authorize access (Izinkan akses)**, izinkan semua permintaan.
5. Salin **URL Web app** yang muncul (format: `https://script.google.com/macros/s/XXXXXX/exec`).
   - Klik selesai (Done).

### Langkah 5 — Pasang URL ke file kuis siswa
1. Buka file `kuis_sas1_kelas4_sd1_tinggarjaya.html` (di folder ini) dengan editor teks (Notepad/TextEdit/VS Code).
2. Cari baris: `const CONFIG = {` (di bagian atas `<script>`).
3. Ganti: `BACKEND_URL: ""` → `BACKEND_URL: "https://script.google.com/macros/s/XXXXXX/exec"` (URL Anda).
4. Simpan file.

### Selesai. Sebar file HTML ke siswa
Kirim file `kuis_sas1_kelas4_sd1_tinggarjaya.html` ke siswa via:
- Google Classroom (lampiran/announcement)
- Email / WhatsApp (kirim file)
- Upload ke Google Drive, bagikan link (siapa saja dengan link bisa lihat)

Siswa cukup **buka file HTML** di browser HP/PC → masukkan nama, kelas, no absen → mulai kuis.

## Verifikasi backend sudah jalan
Buka URL web app di browser dengan menambahkan `?action=ping`:
```
https://script.google.com/macros/s/XXXXXX/exec?action=ping
```
Jika muncul JSON seperti `{"ok":true,"msg":"pong","time":"..."}` berarti backend aktif.

## Sheet yang otomatis dibuat

| Sheet | Isi | Kegunaan |
|-------|-----|----------|
| **Setup** | Konfigurasi (sekolah, max attempts, daftar mapel) | Info |
| **Hasil** | Log mentah tiap submit (timestamp, siswa, mapel, skor, durasi) | Audit |
| **PerSiswa** | 1 baris per siswa, kolom skor & attempt tiap mapel + total | **Rekap nilai utama** |
| **Ranking** | Top 10 per mapel (snapshot, diupdate tiap submit) | Lihat peringkat |
| **Detail** | JSON jawaban per soal (opsional, untuk analisis) | Analisis butir soal |

### Sheet Remidi & Pengayaan (v2 / v3) — TAB BARU

| Sheet | Isi | Kegunaan |
|-------|-----|----------|
| **Remidi_Hasil** | Log mentah tiap submit Remidi/Pengayaan (timestamp, versi, siswa, mapel, jenis, attempt, skor, PG/Isian benar-total, durasi) | Audit |
| **Remidi_Rekap_v2** | 1 baris per siswa, kolom skor & attempt per (mapel × jenis) untuk versi v2 + total | **Rekap nilai Remidi/Pengayaan v2** |
| **Remidi_Rekap_v3** | Sama seperti di atas, untuk versi v3 | **Rekap nilai Remidi/Pengayaan v3** |

Kolom per mapel-jenis di `Remidi_Rekap_v2` / `Remidi_Rekap_v3`:
`Matematika_Remidian_skor`, `Matematika_Remidian_attempt`, `Matematika_Pengayaan_skor`, `Matematika_Pengayaan_attempt`, … (7 mapel × 2 jenis × 2 kolom = 28 kolom) + `Total_Skor` + `Total_Attempt`.

**Mapel yang didukung Remidi/Pengayaan & PR (7 mapel):** Matematika, Bahasa Indonesia, IPAS, Pendidikan Pancasila, **Bahasa Inggris, Bahasa Jawa, Seni Rupa**.

**Cara pakai:**
1. Buka Apps Script (project lama yang sama — tidak perlu buat baru).
2. Buka file `Code.gs`, **timpa seluruh isinya** dengan `Code.gs` baru di folder ini (sudah mencakup kode lama + fungsi Remidi). URL Web app TIDAK berubah.
3. Klik **Run** pada fungsi `setup()` (atau menu **Kuis SAS 1 → Setup Sheet** di Spreadsheet). Sheet `Remidi_Hasil`, `Remidi_Rekap_v2`, `Remidi_Rekap_v3` otomatis dibuat.
4. Tidak perlu deploy ulang — URL backend tetap sama, langsung dipakai `kuis_remidi_pengayaan_v2.html` & `kuis_remidi_pengayaan_v3.html`.

> ⚠️ Jika kamu sudah memakai backend lama dan tidak ingin mengganggu data kuis utama: cukup jalankan **menu Kuis SAS 1 → Setup Sheet Remidi/Pengayaan (v2/v3)** — hanya membuat 3 sheet baru tanpa mengubah sheet lama.

### Sheet PR (Pekerjaan Rumah) — 5 Paket (PR1..PR5) — TAB BARU

| Sheet | Isi | Kegunaan |
|-------|-----|----------|
| **PR_Hasil** | Log mentah tiap submit PR (timestamp, paket, siswa, mapel, attempt, skor, PG/Isian benar-total, durasi) | Audit |
| **PR_Rekap** | 1 baris per siswa, kolom skor & attempt per (paket × mapel) — 5 paket × 7 mapel × 2 = 70 kolom + Total | **Rekap nilai PR semua paket** |

Kolom `PR_Rekap`: `PR1_Matematika_skor`, `PR1_Matematika_attempt`, `PR1_Bahasa Indonesia_skor`, …, `PR5_Seni Rupa_attempt`, `Total_Skor`, `Total_Attempt`.

**File siswa:** `pr1.html`, `pr2.html`, `pr3.html`, `pr4.html`, `pr5.html` (di folder `download/`). Tiap paket berisi 7 mapel × (5 PG + 3 Isian). Soal tiap paket berbeda, dan tidak ada yang sama persis dengan v2/v3 maupun antar paket PR.

**Cara pakai (sama seperti Remidi):**
1. Timpa `Code.gs` dengan yang baru (sudah mencakup kode lama + Remidi + PR).
2. Klik **Run** pada `setup()` — sheet `PR_Hasil` & `PR_Rekap` otomatis dibuat (bersama sheet lain).
3. Atau jalankan menu **Kuis SAS 1 → Setup Sheet PR (5 paket)** — hanya membuat 2 sheet PR baru tanpa mengubah sheet lain.
4. Tidak perlu deploy ulang — URL backend tetap, langsung dipakai `pr1.html` .. `pr5.html`.

## Menu tambahan di Spreadsheet
Buka Spreadsheet → menu **Kuis SAS 1** muncul di atas:
- **Setup Sheet** — buat ulang sheet kuis utama (jika sheet belum ada)
- **Setup Sheet Remidi/Pengayaan (v2/v3)** — buat 3 sheet baru: Remidi_Hasil, Remidi_Rekap_v2, Remidi_Rekap_v3
- **Setup Sheet PR (5 paket)** — buat 2 sheet baru: PR_Hasil, PR_Rekap (untuk pr1.html .. pr5.html)
- **Refresh Ranking (semua mapel)** — hitung ulang peringkat semua mapel (kuis utama)
- **Reset Hasil (HATI-HATI!)** — hapus semua data hasil/peringkat termasuk Remidi v2/v3 & PR (sheet Setup tetap)

## Mencegah siswa curang / mengulang tanpa batas
- Backend membatasi **maks 2 kesempatan** per mapel per siswa (berdasarkan nama+kelas+absen).
- Sinkron antar perangkat: jika siswa ganti HP, kesempatan tetap dihitung dari server.
- Untuk **mode lokal (tanpa backend)**: batas 2x hanya tersimpan di perangkat itu — siswa bisa ganti perangkat untuk mengulang. Untuk pencegahan penuh, pasang backend.

## Kapasitas
- Logic diuji dengan **100 siswa × 8 mapel × 2 attempt = 1600 submit**, semua tersimpan benar, ranking akurat, 0 error.
- Google Apps Script punya kuota: ~20.000 panggilan/hari (cukup untuk kelas besar).
- Spreadsheet mampu menampung jutaan baris.

## Troubleshooting
| Gejala | Solusi |
|--------|--------|
| Kuis siswa tulisan "Mode: Lokal" | URL backend belum dipasang di CONFIG.BACKEND_URL, atau salah URL. |
| `{"ok":false,"error":"action tidak dikenal"}` | URL benar, tapi parameter action tidak terkirim. Pastikan pakai URL `/exec` (bukan `/dev`). |
| `TypeError: Sheet belum dibuat` | Jalankan fungsi `setup()` satu kali di Apps Script (Run). |
| Ranking tidak update | Klik menu "Refresh Ranking" di Spreadsheet, atau tunggu submit berikutnya. |
| Siswa tidak bisa submit (NetworkError) | Pastikan deploy "Who has access = Anyone" (bukan "Only myself"). |
| Skor siswa beda device beda hasil | Pastikan backend sudah dipasang; tanpa backend, data hanya lokal per device. |

## Bantuan
Buka kembali file `Panduan_Setup_Kuis.docx` di folder `download/` untuk panduan bergambar langkah demi langkah.
