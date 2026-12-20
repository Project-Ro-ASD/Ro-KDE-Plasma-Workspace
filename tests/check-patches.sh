#!/usr/bin/env bash
# Every patch applies, in order, to the upstream tarball named in .roasd/upstreams.json.
# Same strictness as rpmbuild %autosetup (patch --fuzz=0): a patch that only applies with fuzz fails here.
set -euo pipefail
for tool in python3 curl tar git patch mktemp find head basename cp; do
  command -v "$tool" >/dev/null 2>&1 || { echo "missing required tool: $tool" >&2; exit 1; }
done
cd "$(dirname "$0")/.."
url=$(python3 -c "import json;print(json.load(open('.roasd/upstreams.json'))['projects']['plasma-workspace']['tarball'])")
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
if [ "$#" -gt 0 ]; then
  cp -- "$1" "$work/src.tar.xz"
else
  curl --connect-timeout 10 --max-time 600 -fsSL -o "$work/src.tar.xz" "$url"
fi
python3 - "$work/src.tar.xz" <<'PY'
import hashlib
import json
from pathlib import Path
import sys

expected = json.loads(Path('.roasd/upstreams.json').read_text())['projects']['plasma-workspace']['tarball_sha256']
actual = hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()
if actual != expected:
    sys.exit(f'Plasma workspace source checksum mismatch: expected {expected}, got {actual}')
PY

apply_series() {
  local dir="$1"
  local sub="$work/$2"
  mkdir -p "$sub"
  tar -xf "$work/src.tar.xz" -C "$sub"
  local src
  src=$(find "$sub" -maxdepth 1 -mindepth 1 -type d | head -1)
  (
    cd "$src"
    git init -q
    for p in "$OLDPWD"/"$dir"/*.patch; do
      echo "applying $(basename "$p") ($dir)"
      patch -p1 -s --fuzz=0 --no-backup-if-mismatch -f --dry-run < "$p"
      patch -p1 -s --fuzz=0 --no-backup-if-mismatch -f < "$p"
    done
  )
}

apply_series patches/plasma-workspace notifications
if [ -d patches/plasma-workspace-systemtray ]; then
  apply_series patches/plasma-workspace-systemtray systemtray
fi
if [ -d patches/plasma-workspace-wallpaper-image ]; then
  apply_series patches/plasma-workspace-wallpaper-image wallpaper-image
fi
if [ -d patches/plasma-workspace-breeze-components ]; then
  apply_series patches/plasma-workspace-breeze-components breeze-components
fi
echo "all patches apply"
