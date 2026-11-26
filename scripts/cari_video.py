#!/usr/bin/env python3
"""Cari video YouTube relevan per topik untuk 8 mapel kelas 4.
Output: /tmp/video_candidates.json - {mapel: [{id,judul,snippet}]}
"""
import subprocess, json, re, time

QUERIES = {
  "matematika": [
    "site:youtube.com Nilai Tempat Bilangan Kelas 4 SD kurikulum merdeka",
    "site:youtube.com Faktor dan Kelipatan Bilangan Kelas 4 SD",
    "site:youtube.com Pola Bilangan Matematika Kelas 4 SD",
    "site:youtube.com Pecahan Desimal Persen Matematika Kelas 4 SD",
    "site:youtube.com Perkalian Pembagian Bilangan Kelas 4 SD",
    "site:youtube.com FPB KPK Matematika kelas 4 SD",
  ],
  "ipas": [
    "site:youtube.com Fotosintesis tumbuhan IPAS kelas 4 SD",
    "site:youtube.com Hewan karnivora herbivora omnivora kelas 4 SD",
    "site:youtube.com Siklus hidup kupu-kupu IPAS kelas 4 SD",
    "site:youtube.com Gaya magnet listrik IPAS kelas 4 SD",
    "site:youtube.com Perubahan wujud benda padat cair gas kelas 4",
    "site:youtube.com praktikum percobaan fotosintesis SD sederhana",
  ],
  "b_indonesia": [
    "site:youtube.com Sinonim antonim kelas 4 SD Bahasa Indonesia",
    "site:youtube.com Pokok kalimat predikat kelas 4 SD",
    "site:youtube.com Kalimat tanya berita perintah seru kelas 4 SD",
    "site:youtube.com Kata kerja kata benda kelas 4 SD Bahasa Indonesia",
    "site:youtube.com Membaca puisi kelas 4 SD praktik",
    "site:youtube.com Teks cerita narrative kelas 4 SD",
  ],
  "pancasila": [
    "site:youtube.com Sila Pancasila lambang bintang rantai kelas 4 SD",
    "site:youtube.com Hak dan kewajiban siswa PPKn kelas 4 SD",
    "site:youtube.com Pancasila dasar negara kelas 4 SD",
    "site:youtube.com Keberagaman masyarakat Indonesia PPKn kelas 4",
    "site:youtube.com Lagu Garuda Pancasila wajib baru kelas 4 SD",
    "site:youtube.com Sikap positif Pancasila kelas 4 SD",
  ],
  "b_inggris": [
    "site:youtube.com Daily activities daily routine Bahasa Inggris kelas 4 SD",
    "site:youtube.com Telling time jam Bahasa Inggris kelas 4 SD",
    "site:youtube.com Animals pets Bahasa Inggris kelas 4 SD",
    "site:youtube.com My family members Bahasa Inggris kelas 4 SD",
    "site:youtube.com Fruits food Bahasa Inggris kelas 4 SD",
    "site:youtube.com Conversation perkenalan diri Bahasa Inggris SD",
  ],
  "b_jawa": [
    "site:youtube.com Aksara Jawa nglegena kelas 4 SD tutorial",
    "site:youtube.com Sandhangan aksara Jawa kelas 4 SD",
    "site:youtube.com Unggah-ungguh basa krama ngoko kelas 4",
    "site:youtube.com Tembang macapat Basa Jawa kelas 4 SD",
    "site:youtube.com Tata krama basa Jawa sekolah kelas 4",
    "site:youtube.com Cara nulis aksara Jawa dasar SD",
  ],
  "seni_rupa": [
    "site:youtube.com Warna primer sekunder Seni Rupa kelas 4 SD",
    "site:youtube.com Teknik lukis block plakat kelas 4 SD",
    "site:youtube.com Membuat gerabah tanah liat praktikum SD",
    "site:youtube.com Diorama rumah adat Nusantara kelas 4",
    "site:youtube.com Membuat poster kelas 4 SD praktik",
    "site:youtube.com Seni rupa dua dimensi tiga dimensi kelas 4",
  ],
  "b_banyumas": [
    "site:youtube.com Cara membuat combro mendoan praktik",
    "site:youtube.com Kesenian Begalan Banyumasan tradisi",
    "site:youtube.com Permainan tradisional bentengan gobak sodor",
    "site:youtube.com Alat pertanian tradisional luku ani-ani",
    "site:youtube.com Tari ebeg Banyumasan kesenian rakyat",
    "site:youtube.com Budaya Banyumasan kelas 4 SD materi",
  ],
}

def search(query, num=4, retries=3):
    for attempt in range(retries):
        try:
            r = subprocess.run(
                ["z-ai", "function", "-n", "web_search", "-a",
                 json.dumps({"query": query, "num": num})],
                capture_output=True, text=True, timeout=45
            )
            out = r.stdout
            if '429' in r.stderr or 'Too many requests' in out:
                print(f"    [retry {attempt+1}] rate limit, tunggu 15s...", flush=True)
                time.sleep(15)
                continue
            s = out.find('['); e = out.rfind(']')+1
            if s < 0: return []
            data = json.loads(out[s:e])
            results = []
            for it in data:
                u = it.get('url','')
                m = re.search(r'(?:youtu\.be/|v=|embed/|shorts/)([A-Za-z0-9_-]{8,})', u)
                if m and ('youtube' in u.lower() or 'youtu.be' in u.lower()):
                    results.append({
                        "id": m.group(1),
                        "judul": it.get('name','').replace(' - YouTube','').replace(' | YouTube','')[:60],
                        "url": u
                    })
            return results
        except Exception as e:
            print(f"    [retry {attempt+1}] err: {str(e)[:50]}", flush=True)
            time.sleep(10)
    return []

hasil = {}
for mapel, qs in QUERIES.items():
    print(f"\n=== {mapel} ===", flush=True)
    found = []
    for q in qs:
        rs = search(q)
        for r in rs:
            if r['id'] and not any(r['id']==x['id'] for x in found):
                found.append(r)
                print(f"  {r['id']}: {r['judul'][:50]}", flush=True)
        time.sleep(10)  # jeda antar query untuk hindari rate limit
    hasil[mapel] = found[:8]  # max 8 per mapel
    time.sleep(15)  # jeda antar mapel untuk hindari rate limit

open('/tmp/video_candidates.json','w').write(json.dumps(hasil, ensure_ascii=False, indent=2))
print(f"\n\nTotal: {sum(len(v) for v in hasil.values())} video kandidat di /tmp/video_candidates.json")
