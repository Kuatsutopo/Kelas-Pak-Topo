#!/usr/bin/env python3
"""Ekstrak isi semua file kisi-kisi (docx & xlsx) di folder upload."""
import os
import sys
from pathlib import Path

UPLOAD_DIR = Path("/home/z/my-project/upload")
OUT_DIR = Path("/home/z/my-project/scripts/_extracted")
OUT_DIR.mkdir(parents=True, exist_ok=True)

try:
    from docx import Document
except ImportError:
    os.system("pip install python-docx openpyxl -q")
    from docx import Document

from openpyxl import load_workbook


def extract_docx(path: Path) -> str:
    doc = Document(path)
    parts = []
    # Tables first (kisi-kisi usually in tables)
    for ti, table in enumerate(doc.tables):
        parts.append(f"\n===== TABLE {ti} (docx) from {path.name} =====")
        for row in table.rows:
            cells = [c.text.strip().replace("\n", " ") for c in row.cells]
            parts.append(" | ".join(cells))
    # Paragraphs
    parts.append(f"\n===== PARAGRAPHS from {path.name} =====")
    for p in doc.paragraphs:
        t = p.text.strip()
        if t:
            parts.append(t)
    return "\n".join(parts)


def extract_xlsx(path: Path) -> str:
    wb = load_workbook(path, data_only=True)
    parts = []
    for ws in wb.worksheets:
        parts.append(f"\n===== SHEET '{ws.title}' from {path.name} =====")
        for row in ws.iter_rows(values_only=True):
            if any(c is not None and str(c).strip() for c in row):
                cells = [("" if c is None else str(c).strip().replace("\n", " ")) for c in row]
                parts.append(" | ".join(cells))
    return "\n".join(parts)


def main():
    files = sorted(UPLOAD_DIR.iterdir())
    for f in files:
        if f.suffix.lower() == ".docx":
            content = extract_docx(f)
        elif f.suffix.lower() == ".xlsx":
            content = extract_xlsx(f)
        else:
            continue
        out = OUT_DIR / (f.stem + ".txt")
        out.write_text(content, encoding="utf-8")
        print(f"OK: {f.name} -> {out.name} ({len(content)} chars)")


if __name__ == "__main__":
    main()
