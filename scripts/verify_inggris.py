import json, os

d = json.load(open('/home/z/my-project/scripts/data/baru_inggris.json'))

def norm(s):
    return ''.join(c.lower() for c in s if c.isalnum())

# 1) validasi struktur tiap paket
expected = {
    'v2_Remidian': 15, 'v2_Pengayaan': 5,
    'v3_Remidian': 15, 'v3_Pengayaan': 5,
    'PR1': 8, 'PR2': 8, 'PR3': 8, 'PR4': 8, 'PR5': 8,
}
pg_expected = {'v2_Remidian':10,'v3_Remidian':10,'v2_Pengayaan':3,'v3_Pengayaan':3}
for k in ['PR1','PR2','PR3','PR4','PR5']:
    pg_expected[k] = 5

print("=== Per-paket counts ===")
total = 0
for pk in expected:
    items = d.get(pk, [])
    pg = sum(1 for s in items if s['tipe']=='pg')
    isian = sum(1 for s in items if s['tipe']=='isian')
    n = len(items)
    total += n
    ok = (n == expected[pk] and pg == pg_expected[pk] and isian == n - pg)
    print(f"  {pk}: {n} soal ({pg}PG + {isian}Isian) -- expected {expected[pk]} ({pg_expected[pk]}PG+{expected[pk]-pg_expected[pk]}Isian) -> {'OK' if ok else 'MISMATCH'}")
print("TOTAL soal:", total)

# 2) duplikat internal + cross-paket baru
seen = {}
dup = []
for pk in d:
    for s in d[pk]:
        k = norm(s['q'])
        if k in seen:
            dup.append((pk, s['q'], seen[k]))
        else:
            seen[k] = (pk, s['q'])
print("\n=== Duplicate check (internal baru_inggris) ===")
print("dup internal baru:", len(dup))
for x in dup:
    print("  DUP:", x)

# 3) cek vs file lama (lintas mapel - struktur berbeda jadi skip per-mapel)
# Tapi cek apakah ada teks q yang sama persis (normalized)
old_norms = set()
for f in ['soal_v2','soal_v3','soal_pr1','soal_pr2','soal_pr3','soal_pr4','soal_pr5']:
    p = f'/home/z/my-project/scripts/data/{f}.json'
    if os.path.exists(p):
        od = json.load(open(p))
        # struktur lama: mapel -> (Remidian/Pengayaan) atau langsung list
        for mp, v in od.items():
            if isinstance(v, dict):
                for sub in v.values():
                    for s in sub:
                        old_norms.add(norm(s['q']))
            elif isinstance(v, list):
                for s in v:
                    old_norms.add(norm(s['q']))
cross = []
for pk in d:
    for s in d[pk]:
        if norm(s['q']) in old_norms:
            cross.append((pk, s['q']))
print("dup cross vs file lama:", len(cross))
for x in cross:
    print("  CROSS:", x)

# 4) validasi tipe/jawaban struktur
print("\n=== Struktur soal ===")
bad = []
for pk in d:
    for i, s in enumerate(d[pk]):
        if s['tipe'] not in ('pg','isian'):
            bad.append((pk,i,'tipe',s['tipe']))
        if s['tipe']=='pg':
            if 'opsi' not in s or len(s['opsi'])!=4:
                bad.append((pk,i,'opsi',s.get('opsi')))
            if s.get('jawaban') not in (0,1,2,3):
                bad.append((pk,i,'jawaban',s.get('jawaban')))
        if 'q' not in s or not s['q']:
            bad.append((pk,i,'q',s.get('q')))
        if 'pembahasan' not in s or not s['pembahasan']:
            bad.append((pk,i,'pembahasan'))
print("struktur bermasalah:", len(bad))
for b in bad[:20]:
    print("  BAD:", b)

print("\n=== Selesai ===")
print("JSON valid, total", total, "soal,", len(dup), "dup internal,", len(cross), "cross lama,", len(bad), "struktur bermasalah.")
