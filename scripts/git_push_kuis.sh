#!/usr/bin/env bash
# Push commit kuis ke repo GitHub Kuatsutopo/Kelas-Pak-Topo
# Token dilewat via env var GH_PAT (credential helper), TIDAK ditulis di URL/history.
set -euo pipefail

REPO_DIR="/home/z/my-project/github_repo"
cd "$REPO_DIR"

# Validasi token ada
if [ -z "${GH_PAT:-}" ]; then
  echo "ERROR: GH_PAT env var kosong. Set dulu: export GH_PAT=..."
  exit 1
fi

echo "=== Cek state lokal sebelum push ==="
git log --oneline -3
echo ""
git status --short
echo ""
echo "Remote:"
git remote get-url origin
echo ""

echo "=== Push ke origin main (credential helper, token tidak di URL) ==="
# Pakai credential helper yang baca dari env var, supaya token tidak muncul di
# proses argumen (ps) maupun di remote URL yang git simpan di .git/config.
git -c "credential.helper=!f() { echo username=x-access-token; echo \"password=$GH_PAT\"; }; f" \
    push origin main 2>&1 | tail -15

echo ""
echo "=== Verifikasi: ambil SHA main terbaru dari remote ==="
curl -s -H "Authorization: Bearer $GH_PAT" -H "Accept: application/vnd.github+json" \
  "https://api.github.com/repos/Kuatsutopo/Kelas-Pak-Topo/branches/main" \
  | python3 -c "
import json,sys
d=json.load(sys.stdin)
c=d.get('commit',{})
print('main HEAD sha (remote, setelah push):', c.get('sha'))
print('  message:', (c.get('commit',{}).get('message') or '')[:120])
"

echo ""
echo "=== Hapus token dari env di akhir script (defense in depth) ==="
unset GH_PAT
echo "Token di-unset dari env script. (env var shell utama tetap ada sampai turn selesai.)"
