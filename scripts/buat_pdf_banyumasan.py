#!/usr/bin/env python3
"""Buat PDF ringkas materi Budaya Banyumasan Kelas 4, sesuai soal kuis SAS 1."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Register font Noto Serif SC untuk body (mendukung Indonesia)
pdfmetrics.registerFont(TTFont('NotoSerif', '/usr/share/fonts/truetype/noto-serif-sc/NotoSerifSC-Regular.ttf'))
pdfmetrics.registerFont(TTFont('NotoSerif-Bold', '/usr/share/fonts/truetype/noto-serif-sc/NotoSerifSC-Bold.ttf'))

OUT = "/home/z/my-project/github_repo/public/materi-budaya-banyumasan-kelas4.pdf"

styles = getSampleStyleSheet()
judul = ParagraphStyle('Judul', parent=styles['Title'], fontName='NotoSerif-Bold', fontSize=20, alignment=TA_CENTER, spaceAfter=6, textColor=colors.HexColor('#0f5132'))
subjudul = ParagraphStyle('Sub', parent=styles['Normal'], fontName='NotoSerif', fontSize=10, alignment=TA_CENTER, textColor=colors.HexColor('#52525b'), spaceAfter=20)
h2 = ParagraphStyle('H2', parent=styles['Heading2'], fontName='NotoSerif-Bold', fontSize=14, spaceBefore=14, spaceAfter=6, textColor=colors.HexColor('#0f5132'))
body = ParagraphStyle('Body', parent=styles['Normal'], fontName='NotoSerif', fontSize=11, leading=16, alignment=TA_LEFT, spaceAfter=8)

doc = SimpleDocTemplate(OUT, pagesize=A4, topMargin=22*mm, bottomMargin=22*mm, leftMargin=20*mm, rightMargin=20*mm)
story = []
story.append(Paragraph("Materi Budaya Banyumasan", judul))
story.append(Paragraph("Kelas 4 SD &middot; Sumatif Akhir Semester 1 &middot; T.P. 2026/2027", subjudul))

materi = [
  ("1. Tata Krama di Sekolah",
   "Tata krama yang baik saat tiba di sekolah adalah mengucapkan salam kepada guru dan teman. Saat pelajaran dimulai, kita mendoakan bersama dan menjaga ketenangan kelas. Jika terlambat, kita wajib meminta izin dan meminta maaf kepada guru sebelum masuk kelas. Saat pelajaran berlangsung, sikap kita yang baik adalah menyimak dengan tenang kepada guru. Saat pulang sekolah, kita ucapkan terima kasih dan salam kepada guru."),
  ("2. Makanan Khas Banyumas",
   "Makanan khas Banyumas banyak berbahan dasar singkong, antara lain combro, mendoan, getuk singkong, dan timus. Combro dibuat dengan cara digoreng, isinya kelapa. Mendoan dibuat dari tempe dibalut tepung lalu digoreng setengah matang. Tempat wadah disesuaikan bahan: getuk biasanya dibungkus daun pisang. Bahan membuat combro: singkong parut, kelapa, bumbu, dan garam."),
  ("3. Permainan Tradisional Bentengan",
   "Bentengan adalah permainan tradisional dari daerah Banyumas. Jumlah pemain biasanya 8-12 orang yang dibagi menjadi 2 regu. Aturan permainan: tiap regu wajib menjaga benteng (markas) masing-masing supaya tidak dikuasai lawan. Nilai luhur yang terkandung dalam permainan Bentengan adalah kerja sama, sportivitas, dan kekompakan. Istilah 'bentengan' di daerah Jawa Timur dikenal dengan nama gobak sodor."),
  ("4. Kesenian Begalan",
   "Begalan adalah kesenian tradisi dari Banyumas, yang berhubungan dengan upacara perkawinan (srah-terima). Tokoh pemeran disebut 'pak bangsok' atau 'warok begalan'. Perkakas dapur yang dibawa diberi makna filosofis: ilir (pengayak) melambangkan ketenangan, tampah melambangkan kesabaran. Perlengkapan yang dibawa: ilir, tampah, kemenyan, saringan, dan sebagainya. Piwulang yang tersimpan: semua perkakas memiliki makna filosofis tentang kehidupan berumah tangga."),
  ("5. Alat Pertanian Tradisional",
   "Alat pertanian tradisional Banyumas antara lain: luku untuk membajak sawah, ani-ani untuk memotong padi saat panen, garu untuk meratakan tanah, cangkul untuk menggemburkan tanah, dan arit untuk memotong rumput atau gulma. Luku ditarik hewan (kerbau atau sapi) untuk mengolah sawah. Alat-alat ini mencerminkan kearifan lokal masyarakat tani Banyumas."),
]
for j, i in materi:
    story.append(Paragraph(j, h2))
    story.append(Paragraph(i, body))

story.append(Spacer(1, 18))
story.append(Paragraph("Selamat belajar, Ananda! Materi ini disusun sesuai soal Kuis SAS 1.", ParagraphStyle('Note', parent=body, fontSize=9, textColor=colors.HexColor('#71717a'), alignment=TA_CENTER)))

doc.build(story)
print("OK:", OUT)

import os
print("Size:", os.path.getsize(OUT), "bytes")
