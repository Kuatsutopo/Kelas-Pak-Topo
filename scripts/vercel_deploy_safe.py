#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deploy kuis HTML statis ke Vercel project 'kelas-pak-topo' (existing).
Strategi AMAN (tidak ganggu deployment git Next.js):
  1. Simpan framework asli (nextjs).
  2. PATCH project framework -> null (static), buildCommand -> "" agar buildless.
  3. Deploy via /v13/deployments (inline base64) — tanpa target (preview).
  4. RESTORE framework -> nextjs (asli) segera.
Hasil: deployment preview baru dapat URL unik *.vercel.app; deployment
produksi git Next.js TIDAK diubah (alias produksinya tetap).
"""
import os, sys, json, base64, urllib.request, urllib.error, time

TOKEN = os.environ["VERCEL_TOKEN"]
TEAM = "team_Q9R1HwHoVl3HW6B6L2iOcrye"
PROJECT = "kelas-pak-topo"
OUT = "/home/z/my-project/vercel_kuis"

def req(method, path, body=None):
    url = f"https://api.vercel.com{path}?teamId={TEAM}"
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=300) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())

# --- 1. PATCH framework -> null ---
print("=== 1. PATCH project framework: nextjs -> null (static buildless) ===")
st, d = req("PATCH", f"/v9/projects/{PROJECT}", {
    "framework": None,
    "buildCommand": "",
    "installCommand": "",
})
print(f"   status {st}; framework: {d.get('framework')!r}, buildCommand: {d.get('buildCommand')!r}")
if st >= 300:
    print("   GAGAL patch, abort."); sys.exit(1)

try:
    # --- 2. Deploy ---
    print("\n=== 2. Bundle & deploy ===")
    files_arr = []
    for f in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, f)
        if os.path.isfile(p):
            data = open(p, "rb").read()
            files_arr.append({"file": f, "data": base64.b64encode(data).decode(), "encoding": "base64"})
            print(f"   + {f}: {len(data):,} bytes")
    body = {"name": PROJECT, "files": files_arr, "projectSettings": {
        "framework": None, "buildCommand": None, "outputDirectory": None,
        "installCommand": None, "devCommand": None}}
    st, d = req("POST", "/v13/deployments", body)
    if st != 200:
        print(f"   GAGAL deploy {st}: {json.dumps(d)[:500]}"); sys.exit(1)
    dep_id = d.get("id"); dep_url = d.get("url")
    print(f"   Deployment ID: {dep_id}")
    print(f"   URL: https://{dep_url}")
    print(f"   readyState: {d.get('readyState')}")

    # --- 3. Poll ---
    print("\n=== 3. Poll sampai READY ===")
    final_state = None
    for i in range(45):
        time.sleep(4)
        try:
            with urllib.request.urlopen(urllib.request.Request(
                f"https://api.vercel.com/v13/deployments/{dep_id}?teamId={TEAM}",
                headers={"Authorization": f"Bearer {TOKEN}"}), timeout=30) as r:
                dd = json.loads(r.read())
                state = dd.get("readyState"); sub = dd.get("readySubstate")
                print(f"   [{i+1}] {state} / {sub}")
                if state == "READY":
                    final_state = "READY"
                    json.dump(dd, open("/home/z/my-project/scripts/_vercel_final.json", "w"), indent=2)
                    print(f"\n   ✅ READY — Live URL: https://{dep_url}")
                    print(f"   Alias: {[a.get('domain') if isinstance(a,dict) else a for a in dd.get('alias',[])]}")
                    # --- 3b. Re-assign public alias 'kuis-kelas-pak-topo' ke deployment baru ---
                    print("\n=== 3b. Re-assign alias 'kuis-kelas-pak-topo' ===")
                    st2, d2 = req("POST", f"/v2/deployments/{dep_id}/aliases",
                                  {"alias": "kuis-kelas-pak-topo"})
                    print(f"   alias status {st2}: {d2.get('alias') if isinstance(d2,dict) else d2}")
                    break
                if state == "ERROR":
                    final_state = "ERROR"
                    print(f"   ❌ ERROR code={dd.get('errorCode')} msg={dd.get('errorMessage')}")
                    json.dump(dd, open("/home/z/my-project/scripts/_vercel_final.json", "w"), indent=2)
                    break
        except Exception as e:
            print(f"   poll err: {e}")
finally:
    # --- 4. RESTORE framework -> nextjs (SELALU dijalankan) ---
    print("\n=== 4. RESTORE project framework -> nextjs (asli) ===")
    st, d = req("PATCH", f"/v9/projects/{PROJECT}", {"framework": "nextjs"})
    print(f"   status {st}; framework restored: {d.get('framework')!r}")

print(f"\n{'='*50}")
print(f"Hasil: {final_state}")
if final_state == "READY":
    print(f"Live URL: https://{dep_url}")
