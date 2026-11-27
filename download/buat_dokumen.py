#!/usr/bin/env python3
"""
buat_dokumen.py — Generator Bahan Ajar Pro
Membuat Word (.docx) + PowerPoint (.pptx) sekaligus dari satu materi.json,
lalu mengonversi ke PDF via LibreOffice headless (jika tersedia).

Pemakaian:
  python buat_dokumen.py <materi.json> <Bahan_Ajar.docx>

Author: bahan-ajar-pro skill (Z.ai AutoClaw)
"""
import sys
import json
import os
import subprocess

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

from pptx import Presentation
from pptx.util import Inches as PptInches, Pt as PptPt
from pptx.dml.color import RGBColor as PptRGBColor


def buat_bahan_ajar(json_path, output_docx):
    # === Baca JSON ===
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    out_dir = os.path.dirname(os.path.abspath(output_docx))
    os.makedirs(out_dir, exist_ok=True)

    # ============================================================
    # BAGIAN 1: GENERATE DOKUMEN WORD (.DOCX)
    # ============================================================
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    doc.styles['Normal'].font.name = 'Calibri'
    doc.styles['Normal'].font.size = Pt(11)

    # Judul utama
    judul = doc.add_heading(data.get('judul', 'Bahan Ajar'), level=0)
    judul.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in judul.runs:
        run.font.color.rgb = RGBColor(0x1A, 0x52, 0x76)

    # Info mapel/kelas
    info_p = doc.add_paragraph()
    info_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_run = info_p.add_run(
        f"Mata Pelajaran: {data.get('mapel', '-')}  |  Jenjang/Kelas: {data.get('kelas', '-')}"
    )
    info_run.bold = True

    # Tujuan Pembelajaran
    doc.add_heading('Tujuan Pembelajaran', level=1)
    doc.add_paragraph(data.get('tujuan', ''))

    # Apersepsi
    if data.get('apersepsi'):
        doc.add_heading('Mari Mengamati (Apersepsi)', level=1)
        ap_p = doc.add_paragraph(data.get('apersepsi', ''))
        for run in ap_p.runs:
            run.italic = True

    # Uraian Materi (dengan gambar + caption)
    doc.add_heading('Uraian Materi', level=1)
    for bagian in data.get('isi_materi', []):
        if bagian.get('subjudul'):
            doc.add_heading(bagian['subjudul'], level=2)
        if bagian.get('teks'):
            doc.add_paragraph(bagian['teks'])

        img_path = bagian.get('gambar')
        if img_path and os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p_img.add_run()
            run.add_picture(img_path, width=Inches(5.0))
            if bagian.get('caption'):
                p_cap = doc.add_paragraph(bagian['caption'])
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_cap.runs:
                    run.italic = True
                    run.font.size = Pt(9.5)

    # Lembar Aktivitas & Latihan
    doc.add_page_break()
    doc.add_heading('Lembar Aktivitas & Latihan Soal', level=1)
    for soal in data.get('latihan_soal', []):
        doc.add_paragraph(soal)

    # Kunci Jawaban
    if data.get('kunci_jawaban'):
        doc.add_page_break()
        doc.add_heading('Kunci Jawaban & Pembahasan', level=1)
        for kunci in data.get('kunci_jawaban', []):
            doc.add_paragraph(kunci)

    doc.save(output_docx)
    print(f"[OK] Word tersimpan: {output_docx}")

    # ============================================================
    # BAGIAN 2: GENERATE SLIDE POWERPOINT (.PPTX)
    # ============================================================
    prs = Presentation()
    prs.slide_width = PptInches(13.333)   # 16:9
    prs.slide_height = PptInches(7.5)

    blank = prs.slide_layouts[6]   # blank layout
    title_layout = prs.slide_layouts[5]  # title only

    # Slide 1: Sampul
    slide_sampul = prs.slides.add_slide(title_layout)
    if slide_sampul.shapes.title:
        slide_sampul.shapes.title.text = data.get('judul', 'Bahan Ajar')
    # subtitle placeholder (index 1)
    if len(slide_sampul.placeholders) > 1:
        slide_sampul.placeholders[1].text = (
            f"{data.get('mapel', '')} - {data.get('kelas', '')}\n"
            f"Tujuan: {data.get('tujuan', '')}"
        )

    # Slide materi (teks kiri, gambar kanan)
    for bagian in data.get('isi_materi', []):
        slide = prs.slides.add_slide(blank)
        # Judul slide (textbox manual agar fleksibel)
        tx_title = slide.shapes.add_textbox(PptInches(0.5), PptInches(0.3),
                                            PptInches(12.3), PptInches(0.9))
        tf_t = tx_title.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = bagian.get('subjudul', 'Materi')
        for run in p_t.runs:
            run.font.size = PptPt(32)
            run.font.bold = True
            run.font.color.rgb = PptRGBColor(0x1A, 0x52, 0x76)

        # Kotak teks di kiri
        tx_box = slide.shapes.add_textbox(PptInches(0.5), PptInches(1.5),
                                          PptInches(6.0), PptInches(5.5))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = bagian.get('teks', '')[:800]
        for run in p.runs:
            run.font.size = PptPt(16)

        # Gambar di kanan
        img_path = bagian.get('gambar')
        if img_path and os.path.exists(img_path):
            slide.shapes.add_picture(img_path, PptInches(7.0), PptInches(1.5),
                                     width=PptInches(5.8))

    # Slide penutup: Latihan Soal
    if data.get('latihan_soal'):
        slide_lat = prs.slides.add_slide(title_layout)
        if slide_lat.shapes.title:
            slide_lat.shapes.title.text = "Latihan Soal"
        if len(slide_lat.placeholders) > 1:
            teks_soal = "\n".join(data.get('latihan_soal', []))
            slide_lat.placeholders[1].text = teks_soal

    # Simpan pptx — perbaikan: splitext return tuple, ambil [0]
    base, _ = os.path.splitext(output_docx)
    output_pptx = base + '.pptx'
    prs.save(output_pptx)
    print(f"[OK] PowerPoint tersimpan: {output_pptx}")

    # ============================================================
    # BAGIAN 3: KONVERSI PDF (JIKA LIBREOFFICE ADA)
    # ============================================================
    try:
        subprocess.run(
            ['libreoffice', '--headless', '--convert-to', 'pdf',
             output_docx, '--outdir', out_dir],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print(f"[OK] PDF tersimpan di: {out_dir}")
    except Exception:
        print("[INFO] LibreOffice tidak tersedia — PDF dilewati (docx & pptx tetap dibuat).")


if __name__ == '__main__':
    if len(sys.argv) >= 3:
        buat_bahan_ajar(sys.argv[1], sys.argv[2])
    else:
        print("Pemakaian: python buat_dokumen.py <materi.json> <output.docx>")
        sys.exit(1)
