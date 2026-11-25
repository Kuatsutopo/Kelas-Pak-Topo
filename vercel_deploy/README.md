# Kuis SAS1 Kelas 4 SD1 Tinggarjaya

Folder deployment Vercel untuk aplikasi kuis siswa.

## Deploy

```bash
vercel --prod --yes
```

## Struktur
- `public/index.html` — aplikasi kuis (self-contained, tanpa build)
- `vercel.json` — konfigurasi routing & header

## Catatan
Sebelum deploy, isi `BACKEND_URL` di `public/index.html` baris 200 dengan URL Web App Google Apps Script (lihat Panduan_Setup_Kuis.pdf Bagian C) jika ingin rekap nilai otomatis ke spreadsheet guru.
