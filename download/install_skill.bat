@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo ==================================================
echo   Pemasang skill 'bahan-ajar-pro' ke AutoClaw
echo ==================================================

set "SKILL_DIR=%USERPROFILE%\.autoclaw\skills\bahan-ajar-pro"

echo.
echo [1/4] Menginstal library Python: python-docx ^& python-pptx...
python -m pip install --user --quiet python-docx python-pptx
if errorlevel 1 (
  python -m pip install --quiet python-docx python-pptx
)
if errorlevel 1 (
  pip install --user --quiet python-docx python-pptx
)
echo     Selesai.

echo.
echo [2/4] Membuat folder: %SKILL_DIR%
mkdir "%SKILL_DIR%" 2>nul
mkdir "%SKILL_DIR%\references" 2>nul
mkdir "%SKILL_DIR%\scripts" 2>nul

echo.
echo [3/4] Menulis file skill...

> "%SKILL_DIR%\SKILL.md" (
echo ---
echo name: bahan-ajar-pro
echo description: Membuat paket bahan ajar lengkap Kurikulum Merdeka dalam bahasa Indonesia, otomatis dilengkapi gambar ilustrasi edukatif dan ekspor ke Word ^(.docx^), PowerPoint ^(.pptx^), dan PDF ^(.pdf^).
echo ---
echo.
echo # Bahan Ajar Pro ^& Ilustrasi Generator
echo.
echo Gunakan skill ini setiap kali pengguna meminta bahan ajar, modul belajar, LKPD, atau materi presentasi bergambar.
echo.
echo ## Alur Kerja Wajib
echo 1. Susun naskah lengkap bahasa Indonesia ^(Identitas, Tujuan Pembelajaran, Apersepsi, Uraian Materi, Peta Konsep, Latihan Soal, Kunci Jawaban^).
echo 2. Panggil tool `glm-image-gen` minimal 2 kali ke folder `./output_bahan_ajar/`:
echo    - `gambar_1_utama.png` ^(rasio 16:9^) untuk diagram/ilustrasi konsep inti.
echo    - `gambar_2_infografis.png` ^(rasio 3:4^) untuk poster rangkuman bergaya ceria.
echo    - Baca `references/gaya-visual.md` sebelum membuat prompt. Semua teks dalam gambar wajib bahasa Indonesia singkat di dalam tanda kutip.
echo 3. Simpan data terstruktur ke `./output_bahan_ajar/materi.json`, lalu jalankan:
echo    `python "%USERPROFILE%\.autoclaw\skills\bahan-ajar-pro\scripts\buat_dokumen.py" ./output_bahan_ajar/materi.json ./output_bahan_ajar/Bahan_Ajar.docx`
echo 4. Tampilkan hasil ringkasan, gambar, serta lokasi file `.docx`, `.pptx`, dan `.pdf` ke pengguna.
)
echo     - SKILL.md

> "%SKILL_DIR%\references\gaya-visual.md" (
echo # Panduan Gaya Visual Ilustrasi
echo.
echo - **PAUD/SD Awal:** Flat vector children's book illustration, pastel colors, cute Indonesian kids characters, cream background.
echo - **SD Kelas 4-6:** Educational infographic poster, vertical 3:4, dashed borders, colorful washi tape, numbered boxes, clear arrows.
echo - **SMP/SMA:** Clean modern scientific textbook diagram, white background, crisp callout lines.
echo.
echo ## Rasio ^& resolusi
echo - `gambar_1_utama.png` - rasio **16:9** ^(1280x720^), diagram konsep inti, dipasang lebar di Word ^& slide.
echo - `gambar_2_infografis.png` - rasio **3:4** ^(900x1200^), poster rangkuman vertikal bergaya ceria.
echo.
echo ## Aturan teks dalam gambar
echo - Maksimal 5-7 kata per label, di dalam tanda kutip: "Energi Matahari", "Fotosintesis".
echo - Hindari kalimat panjang - gambar harus berbicara lewat visual.
)
echo     - references\gaya-visual.md

echo.
echo [4/4] Skrip Python `buat_dokumen.py` tidak dapat di-embed di .bat ^(terlalu panjang^).
echo    Silakan salin manual file buat_dokumen.py dari paket unduhan
echo    ke folder: %SKILL_DIR%\scripts\buat_dokumen.py
echo    ^(File buat_dokumen.py disertakan dalam paket unduhan ini.^)
echo.

echo ==================================================
echo   v Skill 'bahan-ajar-pro' siap! ^(~/.autoclaw/skills/bahan-ajar-pro^)
echo ==================================================
echo.
echo Langkah terakhir: salin file `buat_dokumen.py` ^(ada di paket unduhan^)
echo ke %SKILL_DIR%\scripts\
echo.
pause
