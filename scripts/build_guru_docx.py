# -*- coding: utf-8 -*-
"""Generate dokumen soal + kunci jawaban + pembahasan khusus GURU (.docx)
Format: 1 file gabungan berisi 8 mapel. Khusus guru, bukan untuk siswa.
"""
import importlib.util
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SOAL_DIR = Path("/home/z/my-project/scripts/soal")
OUT = Path("/home/z/my-project/download/Soal_dan_Kunci_Jawaban_GURU_SAS1_Kelas4.docx")

MAPEL_ORDER = ["matematika","b_indonesia","b_inggris","ipas","pancasila","b_jawa","seni_rupa","b_banyumas"]
MAPEL_LABEL = {
    "matematika":"Matematika","b_indonesia":"Bahasa Indonesia","b_inggris":"Bahasa Inggris",
    "ipas":"IPAS","pancasila":"Pendidikan Pancasila","b_jawa":"Bahasa Jawa",
    "seni_rupa":"Seni Rupa","b_banyumas":"Budaya Banyumasan",
}

def load(stem):
    spec = importlib.util.spec_from_file_location(stem, SOAL_DIR / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

doc = Document()
# Style default
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.line_spacing = 1.15
# set eastAsia font
rpr = style.element.get_or_add_rPr()
rfonts = rpr.find(qn('w:rFonts'))
if rfonts is None:
    rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
rfonts.set(qn('w:eastAsia'), 'SimSun')

# margins
for s in doc.sections:
    s.top_margin = Cm(2); s.bottom_margin = Cm(2); s.left_margin = Cm(2.2); s.right_margin = Cm(2)

def add_h(text, size=16, bold=True, align='center', color=None, after=8, before=0):
    p = doc.add_paragraph()
    p.alignment = {'center':WD_ALIGN_PARAGRAPH.CENTER,'left':WD_ALIGN_PARAGRAPH.LEFT,'right':WD_ALIGN_PARAGRAPH.RIGHT}[align]
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    r = p.add_run(text); r.bold = bold; r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return p

def add_p(text, size=11, bold=False, italic=False, color=None, after=4, align='left', indent=None):
    p = doc.add_paragraph()
    p.alignment = {'center':WD_ALIGN_PARAGRAPH.CENTER,'left':WD_ALIGN_PARAGRAPH.LEFT,'right':WD_ALIGN_PARAGRAPH.RIGHT,'justify':WD_ALIGN_PARAGRAPH.JUSTIFY}[align]
    p.paragraph_format.space_after = Pt(after)
    if indent: p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(text); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return p

def add_opsi_table(opsi, jawaban_idx):
    """Tabel borderless 2 kolom untuk opsi PG, highlight jawaban benar."""
    tbl = doc.add_table(rows=(len(opsi)+1)//2, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    for i, op in enumerate(opsi):
        row = i // 2; col = i % 2
        cell = tbl.cell(row, col)
        cell.paragraphs[0].text = ""
        r = cell.paragraphs[0].add_run(f"{chr(65+i)}. {op}")
        r.font.size = Pt(11)
        if i == jawaban_idx:
            r.bold = True
            r.font.color.rgb = RGBColor.from_string("15803D")
        # cell margins tipis
        tc = cell._tc; tcPr = tc.get_or_add_tcPr()
    # set tabel borders none
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}'); el.set(qn('w:val'),'none'); el.set(qn('w:sz'),'0'); borders.append(el)
    tblPr.append(borders)

# ===== COVER/HEADER =====
add_h("SOAL DAN KUNCI JAWABAN — KHUSUS GURU", 18, True, 'center', "1d4ed8", after=4)
add_h("Kuis Latihan Sumatif Akhir Semester (SAS) 1", 14, True, 'center', after=2)
add_h("Kelas 4 — SD Negeri 1 Tinggarjaya", 13, True, 'center', after=2)
add_h("Tahun Pelajaran 2026/2027", 12, False, 'center', "64748b", after=10)

# box peringatan
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
r = p.add_run("⚠ DOKUMEN INI KHUSUS GURU. ")
r.bold = True; r.font.color.rgb = RGBColor.from_string("dc2626"); r.font.size = Pt(11)
r2 = p.add_run("Berisi semua soal (30 butir per mapel × 8 mapel = 240 soal), kunci jawaban, dan pembahasan. JANGAN dibagikan ke siswa. Siswa hanya boleh mengakses kuis melalui file aplikasi kuis (kuis_sas1_kelas4_sd1_tinggarjaya.html).")
r2.font.size = Pt(10); r2.font.color.rgb = RGBColor.from_string("334155")

add_p("Petunjuk penilaian (otomatis di aplikasi kuis):", 11, True, after=2)
add_p("• Pilihan Ganda: 1 poin per soal benar (maks 15).", 10, after=1)
add_p("• Isian: 2 poin per soal benar (maks 20). Jawaban dinilai cocok dengan kunci (toleransi huruf besar/kecil, tanda baca, pemisah ribuan).", 10, after=1)
add_p("• Uraian: 3 poin per soal (maks 15). Dinilai berdasarkan kemunculan kata kunci (≥50% kata kunci = penuh, ≥30% = 2, ≥15% = 1,5, ada jawaban = 1).", 10, after=1)
add_p("• Total maksimal = 50 poin → dikonversi ×2 = skor 0–100.", 10, after=10)

# ===== DAFTAR ISI SINGKAT =====
add_h("Daftar Mata Pelajaran", 13, True, 'left', "1d4ed8", after=4, before=6)
for i, stem in enumerate(MAPEL_ORDER, 1):
    mod = load(stem)
    pg = len([s for s in mod.SOAL if s['tipe']=='pg'])
    isi = len([s for s in mod.SOAL if s['tipe']=='isian'])
    ur = len([s for s in mod.SOAL if s['tipe']=='uraian'])
    add_p(f"{i}. {MAPEL_LABEL[stem]} — {pg} PG, {isi} Isian, {ur} Uraian (30 soal)", 11, False, after=2)

doc.add_page_break()

# ===== PER MAPEL =====
for idx, stem in enumerate(MAPEL_ORDER):
    mod = load(stem)
    soal = mod.SOAL
    add_h(f"{idx+1}. MATA PELAJARAN: {MAPEL_LABEL[stem].upper()}", 15, True, 'center', "1d4ed8", after=6, before=4)
    add_p(f"Jumlah soal: 30 butir (15 Pilihan Ganda + 10 Isian + 5 Uraian). Skor maks 100.", 10, italic=True, color="64748b", after=8)

    # Bagian A: PG
    add_h("A. Pilihan Ganda (1 poin per soal)", 12, True, 'left', "15803D", after=4)
    for s in [x for x in soal if x['tipe']=='pg']:
        add_p(f"{s['no']}. {s['q']}", 11, after=2)
        add_opsi_table(s['opsi'], s['jawaban'])
        # kunci + pembahasan
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.left_indent = Cm(0.5)
        rk = p.add_run(f"Kunci: {chr(65+s['jawaban'])}. "); rk.bold = True; rk.font.color.rgb = RGBColor.from_string("15803D"); rk.font.size = Pt(10)
        rp = p.add_run(f"Pembahasan: {s['pembahasan']}"); rp.italic = True; rp.font.size = Pt(10); rp.font.color.rgb = RGBColor.from_string("475569")

    # Bagian B: Isian
    add_h("B. Isian (2 poin per soal)", 12, True, 'left', "15803D", after=4)
    for s in [x for x in soal if x['tipe']=='isian']:
        add_p(f"{s['no']}. {s['q']}", 11, after=2)
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.left_indent = Cm(0.5)
        rk = p.add_run(f"Kunci: {' / '.join(str(k) for k in s['jawaban'])}. "); rk.bold = True; rk.font.color.rgb = RGBColor.from_string("15803D"); rk.font.size = Pt(10)
        rp = p.add_run(f"Pembahasan: {s['pembahasan']}"); rp.italic = True; rp.font.size = Pt(10); rp.font.color.rgb = RGBColor.from_string("475569")

    # Bagian C: Uraian
    add_h("C. Uraian (3 poin per soal)", 12, True, 'left', "15803D", after=4)
    for s in [x for x in soal if x['tipe']=='uraian']:
        add_p(f"{s['no']}. {s['q']}", 11, after=2)
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.left_indent = Cm(0.5)
        rk = p.add_run("Kata kunci: "); rk.bold = True; rk.font.size = Pt(10); rk.font.color.rgb = RGBColor.from_string("b45309")
        rk2 = p.add_run(", ".join(str(k) for k in s.get('kata_kunci',[]))); rk2.font.size = Pt(10); rk2.font.color.rgb = RGBColor.from_string("b45309")
        p2 = doc.add_paragraph()
        p2.paragraph_format.space_after = Pt(2)
        p2.paragraph_format.left_indent = Cm(0.5)
        rj = p2.add_run(f"Contoh jawaban: {s.get('jawaban','')}"); rj.font.size = Pt(10); rj.italic = True; rj.font.color.rgb = RGBColor.from_string("15803D")
        p3 = doc.add_paragraph()
        p3.paragraph_format.space_after = Pt(6)
        p3.paragraph_format.left_indent = Cm(0.5)
        rp = p3.add_run(f"Pembahasan: {s.get('pembahasan','')}"); rp.italic = True; rp.font.size = Pt(10); rp.font.color.rgb = RGBColor.from_string("475569")

    if idx < len(MAPEL_ORDER)-1:
        doc.add_page_break()

# footer catatan
sec = doc.sections[0]
footer = sec.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = fp.add_run("Dokumen khusus guru — Kuis SAS 1 Kelas 4 SD Negeri 1 Tinggarjaya — T.P. 2026/2027")
fr.font.size = Pt(8); fr.font.color.rgb = RGBColor.from_string("94a3b8")

doc.save(OUT)
print(f"OK: {OUT}  ({OUT.stat().st_size} bytes)")

# Verifikasi
d2 = Document(OUT)
heads = [p.text for p in d2.paragraphs if p.text.startswith(('1.','2.','3.','4.','5.','6.','7.','8.')) and 'MATA PELAJARAN' in p.text]
print(f"Mata pelajaran section: {len(heads)}")
for h in heads: print(" -", h)
print(f"Total paragraph: {len(d2.paragraphs)}, total tabel: {len(d2.tables)}")
