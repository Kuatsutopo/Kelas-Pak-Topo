#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deploy kuis HTML statis ke Vercel via API (preview deployment under
existing 'kelas-pak-topo' project).
Token: project-scoped deploy token (no project-create / account-read perms).
Flow:
  1. Upload each file to /v2/files (x-vercel-digest header = sha256).
  2. Create deployment via /v13/deployments with file manifest (inlined content)
     + project name 'kelas-pak-topo' + target NOT production (preview).
"""
import os, sys, hashlib, json, urllib.request, urllib.error

TOKEN = os.environ["VERCEL_TOKEN"]
TEAM = "kuat-sutopos-projects"
PROJECT = "kelas-pak-topo"
OUT = "/home/z/my-project/vercel_kuis"
API = "https://api.vercel.com"

def api(method, path, body=None, raw=False, extra_headers=None):
    url = f"{API}{path}"
    sep = "&" if "?" in path else "?"
    url = f"{url}{sep}teamId=team_Q9R1HwHoVl3HW6B6L2iOcrye"
    headers = {"Authorization": f"Bearer {TOKEN}"}
    if extra_headers: headers.update(extra_headers)
    data = None
    if body is not None:
        data = body if raw else json.dumps(body).encode("utf-8")
        if not raw: headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, str(e)

# 1. Kumpulkan file + sha
files = []
for f in sorted(os.listdir(OUT)):
    p = os.path.join(OUT, f)
    if os.path.isfile(p):
        data = open(p, "rb").read()
        sha = hashlib.sha256(data).hexdigest()
        files.append((f, data, sha))
        print(f"  + {f}: {len(data)} bytes  sha={sha[:12]}")

# 2. Upload tiap file ke /v2/files
print("\n=== Upload files ===")
ok = 0
for f, data, sha in files:
    st, resp = api("POST", "/v2/files", body=data, raw=True,
                   extra_headers={"x-vercel-digest": sha})
    if st in (200, 202):
        ok += 1
        print(f"  OK {f} ({st})")
    else:
        print(f"  GAGAL {f} ({st}): {resp[:200]}")
print(f"Uploaded: {ok}/{len(files)}")

# 3. Buat deployment (preview, NOT production) dengan inline files
print("\n=== Create deployment ===")
manifest = {f: {"hash": sha, "size": len(data)} for f, data, sha in files}
# Vercel expects "files" sebagai object {path: content} ATAU list of SHAs.
# Pakai "files": list of sha strings + "projectSettings". Format buildless:
dep_body = {
    "name": PROJECT,
    "files": [{"file": f, "hash": sha, "size": len(data)} for f, data, sha in files],
    "projectSettings": {
        "framework": None,
        "buildCommand": None,
        "outputDirectory": None,
        "installCommand": None,
        "devCommand": None
    },
    "target": None,  # preview deployment
    "skipAutoDetectionConfirmation": True,
}
st, resp = api("POST", "/v13/deployments", body=dep_body)
print(f"Status: {st}")
try:
    d = json.loads(resp)
    if "url" in d or "readyState" in d:
        print("url:", d.get("url"))
        print("id:", d.get("id"))
        print("readyState:", d.get("readyState"))
        print("alias:", d.get("alias"))
        json.dump(d, open("/home/z/my-project/scripts/_vercel_deploy_resp.json", "w"), indent=2)
    else:
        print("RESP:", resp[:800])
except Exception as e:
    print(f"parse error: {e}")
    print("RESP:", resp[:800])
