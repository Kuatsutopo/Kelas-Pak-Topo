import json
d=json.load(open('/home/z/my-project/scripts/data/baru_rupa.json'))
def norm(s): return ''.join(c.lower() for c in s if c.isalnum())
seen={}; dup=[]
for pk in d:
    for s in d[pk]:
        k=norm(s['q'])
        if k in seen: dup.append((pk,s['q'],seen[k]))
        else: seen[k]=(pk,s['q'])
print('dup internal baru:',len(dup))
for x in dup: print(' ',x)
for pk in d:
    pg=sum(1 for s in d[pk] if s['tipe']=='pg')
    isian=sum(1 for s in d[pk] if s['tipe']=='isian')
    print(f'  {pk}: {pg}PG + {isian}Isian')

# also validate JSON structure
for pk, soal in d.items():
    for i, s in enumerate(soal):
        assert s["tipe"] in ("pg", "isian"), f"{pk}[{i}] bad tipe"
        if s["tipe"] == "pg":
            assert len(s["opsi"]) == 4, f"{pk}[{i}] opsi!=4"
            assert s["jawaban"] == 0, f"{pk}[{i}] jawaban!=0"
        else:
            assert isinstance(s["jawaban"], list) and len(s["jawaban"]) >= 1
        assert s.get("pembahasan"), f"{pk}[{i}] no pembahasan"
print("STRUCTURE OK")
