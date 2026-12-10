#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deploy SEMUA file kuis HTML + logo ke Vercel via /v13/deployments
dengan inline base64 array (token project-scoped, /v2/files diblokir).
"""
import os, sys, json, base64, urllib.request, urllib.error, time

TOKEN = os.environ["VERCEL_TOKEN"]
TEAM = "team_Q9R1HwHoVl3HW6B6L2iOcrye"
OUT = "/home/z/my-project/vercel_kuis"

def api(path, body):
    url = f"https://api.vercel.com{path}?teamId={TEAM}"
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST", headers={
        "Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())

# Kumpulkan semua file → inline base64
print("=== Bundling files (inline base64) ===")
files_arr = []
total_bytes = 0
for f in sorted(os.listdir(OUT)):
    p = os.path.join(OUT, f)
    if os.path.isfile(p):
        data = open(p, "rb").read()
        b64 = base64.b64encode(data).decode("ascii")
        files_arr.append({"file": f, "data": b64, "encoding": "base64"})
        total_bytes += len(data)
        print(f"  + {f}: {len(data):,} bytes")
print(f"Total: {len(files_arr)} files, {total_bytes:,} bytes raw")

body = {
    "name": "kelas-pak-topo",
    "files": files_arr,
    "projectSettings": {
        "framework": None, "buildCommand": None,
        "outputDirectory": None, "installCommand": None, "devCommand": None
    },
}
print(f"\n=== Create deployment ({len(json.dumps(body))//1024} KB payload) ===")
st, d = api("/v13/deployments", body)
print(f"Status: {st}")
if st == 200:
    dep_url = d.get("url")
    dep_id = d.get("id")
    print(f"Deployment URL: https://{dep_url}")
    print(f"ID: {dep_id}")
    print(f"readyState: {d.get('readyState')}")

    # Poll sampai READY
    print("\n=== Polling sampai READY ===")
    for i in range(30):
        time.sleep(4)
        url2 = f"https://api.vercel.com/v13/deployments/{dep_id}?teamId={TEAM}"
        req = urllib.request.Request(url2, headers={"Authorization": f"Bearer {TOKEN}"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                dd = json.loads(r.read())
                state = dd.get("readyState")
                err = dd.get("readySubstate")
                print(f"  [{i+1}] {state} / {err}")
                if state == "READY":
                    print(f"\n✅ READY!")
                    print(f"Live URL: https://{dep_url}")
                    print(f"Alias: {[a.get('domain') if isinstance(a,dict) else a for a in dd.get('alias',[])]}")
                    json.dump(dd, open("/home/z/my-project/scripts/_vercel_final.json", "w"), indent=2)
                    break
                if state == "ERROR":
                    print(f"\n❌ ERROR: {dd}")
                    json.dump(dd, open("/home/z/my-project/scripts/_vercel_final.json", "w"), indent=2)
                    sys.exit(1)
        except Exception as e:
            print(f"  [{i+1}] poll err: {e}")
    else:
        print("Timeout 120s. Cek manual:", dep_url)
else:
    print("GAGAL:", json.dumps(d)[:800])
    sys.exit(1)
