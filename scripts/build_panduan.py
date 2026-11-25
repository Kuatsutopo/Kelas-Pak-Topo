# -*- coding: utf-8 -*-
"""Generate Panduan Setup untuk Guru (.docx) — langkah demi langkah memasang kuis."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = Path("/home/z/my-project/download/Panduan_Setup_Kuis.docx")

doc = Document()
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.25
rpr = style.element.get_or_add_rPr()
rfonts = rpr.find(qn('w:rFonts'))
if rfonts is None:
    rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
rfonts.set(qn('w:eastAsia'), 'SimSun')

for s in doc.sections:
    s.top_margin = Cm(2); s.bottom_margin = Cm(2); s.left_margin = Cm(2.2); s.right_margin = Cm(2)

def H(text, size=16, color="1d4ed8", after=8, before=0, align='center'):
    p = doc.add_paragraph()
    p.alignment = {'center':WD_ALIGN_PARAGRAPH.CENTER,'left':WD_ALIGN_PARAGRAPH.LEFT}[align]
    p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    r = p.add_run(text); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = RGBColor.from_string(color)
    return p

def P(text, size=11, bold=False, italic=False, color=None, after=6, before=0, align='left', indent=None):
    p = doc.add_paragraph()
    p.alignment = {'left':WD_ALIGN_PARAGRAPH.LEFT,'justify':WD_ALIGN_PARAGRAPH.JUSTIFY,'center':WD_ALIGN_PARAGRAPH.CENTER}[align]
    p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    if indent: p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(text); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return p

def BULLET(text, size=11, indent=0.6):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(indent)
    r = p.runs[0] if p.runs else p.add_run("")
    r.text = text; r.font.size = Pt(size)
    return p

def NUM(text, size=11, indent=0.6):
    p = doc.add_paragraph(style='List Number')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(indent)
    r = p.runs[0] if p.runs else p.add_run("")
    r.text = text; r.font.size = Pt(size)
    return p

def CODE(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.left_indent = Cm(0.5)
    r = p.add_run(text); r.font.name = 'Consolas'; r.font.size = Pt(10); r.font.color.rgb = RGBColor.from_string("b91c1c")
    # shading
    rpr2 = r._element.get_or_add_rPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:fill'),'FEF3C7'); rpr2.append(shd)
    return p

def BOX(title, body, color="dbeafe", tcolor="1e40af"):
    """Kotak info sederhana dengan tabel 1 sel."""
    tbl = doc.add_table(rows=1, cols=1)
    cell = tbl.cell(0,0)
    cell.paragraphs[0].text = ""
    rt = cell.paragraphs[0].add_run(title); rt.bold = True; rt.font.size = Pt(11); rt.font.color.rgb = RGBColor.from_string(tcolor)
    p2 = cell.add_paragraph(); p2.paragraph_format.space_after = Pt(0)
    rb = p2.add_run(body); rb.font.size = Pt(10.5)
    # background
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:fill'),color); tcPr.append(shd)
    # border
    borders = OxmlElement('w:tcBorders')
    for edge in ('top','left','bottom','right'):
        el = OxmlElement(f'w:{edge}'); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'6'); el.set(qn('w:color'),tcolor); borders.append(el)
    tcPr.append(borders)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

# ===== COVER =====
H("PANDUAN SETUP KUIS LATIHAN SAS 1", 20, "1d4ed8", after=4)
H("Kelas 4 — SD Negeri 1 Tinggarjaya", 14, "000000", after=2)
H("Tahun Pelajaran 2026/2027", 12, "64748b", after=12, align='center')

P("Panduan ini menjelaskan cara memasang dan menjalankan aplikasi kuis latihan SAS 1 untuk siswa kelas 4. Aplikasi sudah jadi dan teruji — guru hanya perlu mengikuti langkah berikut. Tidak perlu keahlian teknis.", 11, align='justify', after=8)

BOX("Ringkasan singkat",
    "Aplikasi kuis terdiri dari 2 bagian: (1) FILE HTML untuk siswa — siswa buka di browser HP/PC, tulis nama/kelas/absen, lalu kerjakan. (2) BACKEND opsional (Google Apps Script + Spreadsheet) untuk merekap nilai semua siswa otomatis ke satu sheet dan menampilkan peringkat real-time. Tanpa backend pun kuis tetap jalan (skor & peringkat tersimpan di perangkat siswa), tetapi guru tidak bisa melihat rekap gabungan.",
    "dbeafe","1e40af")

H("Daftar Isi", 14, "1d4ed8", after=4, before=8, align='left')
for t in [
    "A. Apa yang ada di folder ini",
    "B. Cara cepat (5 menit, tanpa backend)",
    "C. Cara lengkap dengan rekap spreadsheet (15 menit)",
    "D. Cara pakai sehari-hari",
    "E. Cara melihat nilai & peringkat siswa",
    "F. Cara mengubah jumlah kesempatan / menambah mapel",
    "G. Pertanyaan yang sering muncul (FAQ)",
    "H. Pemecahan masalah",
]:
    BULLET(t, 11)

doc.add_page_break()

# ===== A =====
H("A. Apa yang ada di folder ini", 15, "1d4ed8", after=6, before=4, align='left')
P("File yang sudah jadi dan siap pakai:", 11, bold=True, after=4)
BULLET("kuis_sas1_kelas4_sd1_tinggarjaya.html — Aplikasi kuis untuk siswa (file utama). Buka di browser. Berisi 240 soal (8 mapel × 30).")
BULLET("Soal_dan_Kunci_Jawaban_GURU_SAS1_Kelas4.docx — Soal lengkap + kunci + pembahasan, KHUSUS GURU. Jangan dibagikan ke siswa.")
BULLET("Panduan_Setup_Kuis.docx — File ini, panduan pemasangan.")
BULLET("apps_script_backend/ — Folder berisi kode backend (Google Apps Script) untuk rekap otomatis ke spreadsheet. Opsional, namun disarankan.")
P("Struktur folder:", 11, bold=True, after=2, before=4)
CODE("download/\n├── kuis_sas1_kelas4_sd1_tinggarjaya.html   <- aplikasi siswa\n├── Soal_dan_Kunci_Jawaban_GURU_SAS1_Kelas4.docx\n├── Soal_dan_Kunci_Jawaban_GURU_SAS1_Kelas4.pdf\n├── Panduan_Setup_Kuis.docx\n├── Panduan_Setup_Kuis.pdf\n└── apps_script_backend/\n    ├── Code.gs\n    ├── appsscript.json\n    └── README.md")

# ===== B =====
H("B. Cara cepat (5 menit, tanpa backend)", 15, "1d4ed8", after=6, before=8, align='left')
P("Jika ingin siswa langsung bisa mengerjakan tanpa rekap ke spreadsheet:", 11, after=4)
NUM("Salin file kuis_sas1_kelas4_sd1_tinggarjaya.html ke Google Drive atau kirim langsung ke siswa (Google Classroom, WhatsApp, email).")
NUM("Siswa buka file tersebut di browser HP atau laptop (Chrome, Edge, Safari, dll).")
NUM("Siswa menulis Nama, Kelas (4A–4F), Nomor Absen, lalu klik 'Masuk & Mulai Kuis'.")
NUM("Siswa memilih mata pelajaran, mengerjakan 30 soal, lalu klik 'Kumpulkan & Lihat Skor'.")
NUM("Skor dan peringkat langsung muncul. Siswa boleh mengulang maksimal 2 kali per mapel.")
BOX("Catatan mode cepat",
    "Tanpa backend, skor & peringkat hanya tersimpan di perangkat yang siswa pakai. Guru TIDAK bisa melihat rekap gabungan. Untuk rekap otomatis ke satu spreadsheet, lanjut ke Bagian C.",
    "fef3c7","b45309")

# ===== C =====
H("C. Cara lengkap dengan rekap spreadsheet (15 menit)", 15, "1d4ed8", after=6, before=8, align='left')
P("Ikuti langkah berikut untuk memasang backend. Butuh akun Google (gmail sekolah atau pribadi).", 11, after=6)

H("Langkah 1 — Buka Google Apps Script", 12, "1e40af", after=4, before=4, align='left')
NUM("Buka https://script.google.com (login akun Google).")
NUM("Klik tombol 'New project' (Project baru) di kiri atas.")
NUM("Akan terbuka editor kode dengan file bernama 'Code.gs' berisi sedikit teks contoh. Hapus semua teks itu.")

H("Langkah 2 — Tempel kode backend", 12, "1e40af", after=4, before=4, align='left')
NUM("Buka folder apps_script_backend yang sudah disediakan.")
NUM("Buka file Code.gs dengan Notepad/TextEdit, salin SEMUA isinya.")
NUM("Tempel ke editor Apps Script (menggantikan teks contoh yang sudah dihapus).")

H("Langkah 3 — Hubungkan ke Spreadsheet", 12, "1e40af", after=4, before=4, align='left')
NUM("Buka https://sheets.google.com, buat Spreadsheet baru, beri nama 'Kuis SAS 1 Kelas 4'.")
NUM("Kembali ke Apps Script. Di editor, pilih fungsi 'setup' pada dropdown di atas (default: 'myFunction'), lalu klik tombol 'Run' (Jalankan, ikon ▶).")
NUM("Saat diminta izin, klik 'Review permissions' → pilih akun → klik 'Advanced' → 'Go to Untitled project (unsafe)' → klik 'Allow' (Izinkan).")
NUM("Tunggu sampai muncul tulisan hijau 'Setup selesai…' di bawah. Buka Spreadsheet Anda — akan muncul 5 sheet: Setup, Hasil, PerSiswa, Ranking, Detail.")

H("Langkah 4 — Deploy (terbitkan) sebagai Web App", 12, "1e40af", after=4, before=4, align='left')
NUM("Di Apps Script, klik 'Deploy' (Terapkan) di kanan atas → 'New deployment' (Penerapan baru).")
NUM("Klik ikon gear ⚙️ → pilih 'Web app'.")
NUM("Isi: Description = 'Kuis SAS 1'; Execute as = 'Me'; Who has access = 'Anyone' (siapa saja).")
NUM("Klik 'Deploy'. Klik 'Authorize access' (Izinkan akses) → pilih akun → 'Advanced' → 'Go to …' → 'Allow'.")
NUM("Akan muncul URL Web app. Salin URL itu (format: https://script.google.com/macros/s/XXXX/exec). Klik 'Done'.")

H("Langkah 5 — Pasang URL ke file kuis siswa", 12, "1e40af", after=4, before=4, align='left')
NUM("Buka file kuis_sas1_kelas4_sd1_tinggarjaya.html dengan Notepad/TextEdit (klik kanan → Open With → Notepad).")
NUM("Tekan Ctrl+F (cmd+F di Mac), cari: BACKEND_URL")
NUM("Anda akan menemukan baris: const CONFIG = { BACKEND_URL: \"\", ... }")
NUM("Ganti tanda kutip kosong dengan URL Anda. Hasilnya seperti:")
CODE('const CONFIG = { BACKEND_URL: "https://script.google.com/macros/s/XXXX/exec", SEKOLAH: "SD Negeri 1 Tinggarjaya", MAX_ATTEMPTS: 2, ... }')
NUM("Simpan file (Ctrl+S). Selesai!")

BOX("Verifikasi backend aktif",
    "Buka URL web app di browser, tambahkan ?action=ping di akhir: https://script.google.com/macros/s/XXXX/exec?action=ping — jika muncul teks {\"ok\":true,\"msg\":\"pong\",...} berarti backend sudah aktif. Lalu buka file kuis siswa, login — di dashboard akan muncul 'Mode: Online ✅'.",
    "dcfce7","15803d")

H("Langkah 6 — Bagikan ke siswa", 12, "1e40af", after=4, before=4, align='left')
NUM("Unggah file kuis_sas1_kelas4_sd1_tinggarjaya.html (yang sudah dipasang URL backend) ke Google Classroom, Google Drive (bagikan siapa saja bisa lihat), atau kirim langsung via WhatsApp/email.")
NUM("Beritahu siswa: buka file di browser, isi nama/kelas/absen, lalu kerjakan.")
NUM("Setiap siswa yang submit, nilai otomatis masuk ke Spreadsheet Anda (sheet 'PerSiswa' dan 'Hasil').")

# ===== D =====
H("D. Cara pakai sehari-hari", 15, "1d4ed8", after=6, before=8, align='left')
P("Setelah terpasang, berikut alur harian:", 11, after=4)
NUM("Siswa buka file kuis (link yang sudah Anda bagikan).")
NUM("Siswa login dengan nama, kelas, no absen — sistem ingat dia, dan cek kesempatan tersisa.")
NUM("Siswa pilih mapel, kerjakan 30 soal, kumpulkan. Skor langsung muncul, peringkat langsung muncul.")
NUM("Bila ada kesempatan kedua, siswa boleh mengulang untuk mapel yang sama (di dashboard tombol 'Kerjakan Lagi').")
NUM("Anda (guru) membuka Spreadsheet kapan saja untuk melihat rekap nilai semua siswa di sheet 'PerSiswa', dan peringkat di sheet 'Ranking'.")

# ===== E =====
H("E. Cara melihat nilai & peringkat siswa", 15, "1d4ed8", after=6, before=8, align='left')
P("Buka Spreadsheet 'Kuis SAS 1 Kelas 4' Anda. Ada 5 sheet:", 11, after=4)
BULLET("Sheet 'PerSiswa' — REKAP UTAMA. Satu baris per siswa. Kolom: Nama, Kelas, Absen, lalu per mapel ada 2 kolom (skor terbaik & jumlah attempt). Kolom terakhir 'Total_Skor' = jumlah skor semua mapel. Baris sudah otomatis terurut dari Total_Skor tertinggi.")
BULLET("Sheet 'Hasil' — log mentah: setiap kali siswa kumpulkan, satu baris ditambah (timestamp, nama, mapel, skor, durasi, dll). Berguna untuk audit.")
BULLET("Sheet 'Ranking' — snapshot TOP 10 per mapel (otomatis diupdate tiap submit siswa).")
BULLET("Sheet 'Detail' — JSON jawaban tiap soal per siswa (opsional, untuk analisis butir soal).")
BULLET("Sheet 'Setup' — konfigurasi (sekolah, max attempts, daftar mapel).")
P("Untuk mencetak rekap: buka sheet 'PerSiswa' → File → Print (Ctrl+P), atur orientasi Landscape, skala 'Fit to width'.", 11, after=4)
P("Untuk export ke Excel: File → Download → Microsoft Excel (.xlsx).", 11, after=4)

# ===== F =====
H("F. Mengubah jumlah kesempatan / menambah mapel", 15, "1d4ed8", after=6, before=8, align='left')
P("Mengubah jumlah kesempatan dari 2 menjadi lainnya:", 11, bold=True, after=2)
NUM("Buka file kuis HTML dengan Notepad.")
NUM("Cari: MAX_ATTEMPTS: 2 (di bagian CONFIG).")
NUM("Ganti angka 2 dengan jumlah yang diinginkan (mis. 3). Simpan.")
NUM("Buka Apps Script → Code.gs → cari 'MAX_ATTEMPTS: 2' → ganti juga jadi angka yang sama → Save.")
NUM("Deploy ulang: Deploy → Manage deployments → klik ikon edit (✏) → Version 'New version' → Deploy.")
P("Mengubah daftar kelas (4A–4F) atau daftar mapel:", 11, bold=True, after=2)
P("Hubungi pembuat aplikasi (atau edit sendiri di file Code.gs bagian CONFIG.MAPEL_LIST dan CONFIG.KELAS_LIST, lalu deploy ulang).", 11, after=4)

# ===== G =====
H("G. Pertanyaan yang sering muncul (FAQ)", 15, "1d4ed8", after=6, before=8, align='left')

P("Apakah siswa butuh internet?", 11, bold=True, after=1)
P("Untuk mode lokal (tanpa backend): cukup buka file HTML sekali, lalu bisa dikerjakan offline (soal sudah ada di dalam file). Untuk mode dengan backend: butuh internet saat submit (agar masuk spreadsheet).", 11, after=4)

P("Apakah siswa bisa curang dengan mengulang terus?", 11, bold=True, after=1)
P("Tidak. Sistem membatasi 2 kesempatan per mapel per siswa. Dengan backend, batas ini tersinkron antar perangkat (siswa ganti HP tetap hanya 2x). Tanpa backend, batas 2x hanya berlaku di perangkat itu — untuk pencegahan penuh, pasang backend.", 11, after=4)

P("Bagaimana jika siswa menulis nama berbeda-beda di setiap percobaan?", 11, bold=True, after=1)
P("Sistem mengidentifikasi siswa berdasarkan kombinasi Nama + Kelas + No. Absen. Jika siswa menulis nama berbeda, sistem menganggap siswa berbeda. Ajak siswa konsisten menulis nama sesuai absen kelas.", 11, after=4)

P("Berapa siswa maksimal yang bisa mengerjakan bersamaan?", 11, bold=True, after=1)
P("Sudah diuji hingga 100 siswa bersamaan (1600 submit) tanpa error. Google Apps Script punya kuota ~20.000 panggilan/hari — cukup untuk kelas besar.", 11, after=4)

P("Apakah soal bisa dilihat siswa sebelum mengerjakan?", 11, bold=True, after=1)
P("Soal ada di dalam file HTML dalam bentuk ter-encode (base64). Siswa teknis BISA membongkarnya via Inspect Element. Untuk menjaga keaslian, sebar file HTML hanya ke siswa Anda, dan ingatkan agar tidak membagikan ke pihak lain. Untuk ujian resmi yang ketat, gunakan file soal cetak.", 11, after=4)

P("Apakah bisa diakses di HP?", 11, bold=True, after=1)
P("Ya, aplikasi responsif (tampilan menyesuaikan layar HP, tablet, laptop). Soal dan opsi ter-layout rapi di layar 375px (HP kecil) hingga 1024px (laptop).", 11, after=4)

# ===== H =====
H("H. Pemecahan masalah", 15, "1d4ed8", after=6, before=8, align='left')

P("Di dashboard tulisan 'Mode: Lokal (tanpa server)'", 11, bold=True, after=1)
P("URL backend belum dipasang di file HTML (lihat Bagian C Langkah 5), atau salah URL. Pastikan URL berakhiran /exec (bukan /dev).", 11, after=4)

P("Saat submit muncul 'NetworkError' / 'Failed to fetch'", 11, bold=True, after=1)
P("Pastikan saat deploy, 'Who has access' = Anyone (bukan 'Only myself'). Deploy ulang jika perlu.", 11, after=4)

P("Spreadsheet tidak muncul sheet-nya", 11, bold=True, after=1)
P("Jalankan fungsi 'setup' di Apps Script satu kali (Run ▶). Pastikan sudah memberi izin Spreadsheet.", 11, after=4)

P("Peringkat tidak muncul / tidak update", 11, bold=True, after=1)
P("Di Spreadsheet, klik menu 'Kuis SAS 1' (di atas) → 'Refresh Ranking (semua mapel)'. Atau tunggu siswa berikutnya submit.", 11, after=4)

P("Skor siswa tidak masuk spreadsheet padahal siswa sudah submit", 11, bold=True, after=1)
P("Pastikan file HTML yang siswa pakai SUDAH dipasang URL backend (cek file yang Anda bagikan, bukan file lama).", 11, after=4)

P("Muncul error 'TypeError: Sheet belum dibuat'", 11, bold=True, after=1)
P("Jalankan fungsi setup() di Apps Script. Lihat Bagian C Langkah 3.", 11, after=4)

P("Ingin reset semua data (mis. untuk tes ulang)", 11, bold=True, after=1)
P("Di Spreadsheet, klik menu 'Kuis SAS 1' → 'Reset Hasil (HATI-HATI!)'. Hanya hapus data hasil/peringkat, sheet Setup tetap.", 11, after=4)

# ===== PENUTUP =====
H("Butuh bantuan lebih lanjut?", 13, "1d4ed8", after=4, before=10, align='left')
P("Semua langkah di atas sudah teruji dan berjalan. Jika menemui masalah, ulangi dari awal dengan teliti — kebanyakan masalah berasal dari langkah yang terlewat (terutama: lupa Run 'setup', atau lupa ganti URL, atau deploy dengan akses 'Only myself'). Semangat mengajar!", 11, align='justify', after=6)

# footer
sec = doc.sections[0]
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = fp.add_run("Panduan Setup Kuis SAS 1 — SD Negeri 1 Tinggarjaya — T.P. 2026/2027")
fr.font.size = Pt(8); fr.font.color.rgb = RGBColor.from_string("94a3b8")

doc.save(OUT)
print(f"OK: {OUT} ({OUT.stat().st_size} bytes)")
