#!/usr/bin/env python3
"""Verifikasi ID YouTube via oEmbed (cek valid + ambil judul resmi).
Hapus video yang unavailable/private. Output: /tmp/video_verified.json
"""
import json, urllib.request, urllib.error, concurrent.futures, time

data = json.load(open('/tmp/video_candidates.json'))

def check(vid_id):
    url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid_id}&format=json"
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=10)
        d = json.loads(r.read())
        return {"id": vid_id, "ok": True, "title": d.get('title','')[:80], "author": d.get('author_name','')}
    except urllib.error.HTTPError as e:
        return {"id": vid_id, "ok": False, "err": str(e.code)}
    except Exception as e:
        return {"id": vid_id, "ok": False, "err": str(e)[:40]}

hasil = {}
for mapel, vids in data.items():
    print(f"Verifying {mapel} ({len(vids)} video)...", flush=True)
    ids = [v['id'] for v in vids]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(check, ids))
    ok_vids = []
    for v, r in zip(vids, results):
        if r['ok']:
            v['judul_real'] = r['title']
            v['author'] = r['author']
            ok_vids.append(v)
            print(f"  OK {v['id']}: {r['title'][:50]}")
        else:
            print(f"  FAIL {v['id']}: {r.get('err','?')}")
    hasil[mapel] = ok_vids
    time.sleep(2)

open('/tmp/video_verified.json','w').write(json.dumps(hasil, ensure_ascii=False, indent=2))
print(f"\nTotal valid: {sum(len(v) for v in hasil.values())}")
for k,v in hasil.items():
    print(f"  {k}: {len(v)}")
