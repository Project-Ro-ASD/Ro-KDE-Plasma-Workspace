#!/usr/bin/env bash
# Each spec lists every patch in order and matches the pinned plasma-workspace version; the notifications spec matches VERSION
# (the system tray has its own version in its spec); the tarball checksum is pinned.
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(tr -d '[:space:]' < VERSION)
tag=$(python3 -c "import json;print(json.load(open('.roasd/upstreams.json'))['projects']['plasma-workspace']['base_tag'])")
sha=$(python3 -c "import json;print(json.load(open('.roasd/upstreams.json'))['projects']['plasma-workspace']['tarball_sha256'])")
[[ "$sha" =~ ^[0-9a-f]{64}$ ]] || { echo "tarball_sha256 is not a sha256"; exit 1; }

check_one() {
  local spec="$1"
  local cmake_file="$2"
  local patch_dir="$3"
  local expected_version="${4:-}"

  local spec_version
  spec_version=$(awk '/^Version:/ { print $2; exit }' "$spec")
  [[ "$spec_version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "$spec Version $spec_version is not X.Y.Z"; exit 1; }
  [[ -z "$expected_version" || "$spec_version" == "$expected_version" ]] || { echo "$spec Version $spec_version != VERSION $expected_version"; exit 1; }

  local workspace
  workspace=$(awk '/^%global plasma_workspace_version/ { print $3; exit }' "$spec")
  [[ "v$workspace" == "$tag" ]] || { echo "$spec plasma_workspace_version v$workspace != upstreams base_tag $tag"; exit 1; }

  grep -q "^Source1:[[:space:]]*$cmake_file\$" "$spec" || { echo "$spec does not ship packaging/fedora/$cmake_file as Source1"; exit 1; }
  [[ -f "packaging/fedora/$cmake_file" ]] || { echo "missing packaging/fedora/$cmake_file"; exit 1; }
  grep -q '^Requires:[[:space:]]*plasma-workspace' "$spec" || { echo "$spec does not require plasma-workspace"; exit 1; }

  local n=0
  for p in "$patch_dir"/*.patch; do
    local b
    b=$(basename "$p")
    grep -q "^Patch$n:[[:space:]]*$b\$" "$spec" || { echo "$spec does not list $b as Patch$n"; exit 1; }
    n=$((n + 1))
  done
  [[ "$(grep -c '^Patch[0-9]*:' "$spec")" -eq "$n" ]] || { echo "$spec lists patches that do not exist"; exit 1; }
  grep -q '^%changelog' "$spec"
}

check_po_sources() {
  local spec="$1"
  local po_dir="$2"

  local n=0
  for p in "$po_dir"/*.po; do
    local b
    b=$(basename "$p")
    grep -q "^Source[0-9]*:[[:space:]]*$b\$" "$spec" || { echo "$spec does not list $b as a Source"; exit 1; }
    n=$((n + 1))
  done
  [[ "$(grep -cE '^Source[0-9]+:[[:space:]]*[^/]+\.po$' "$spec")" -eq "$n" ]] || { echo "$spec lists translation Sources that do not exist"; exit 1; }
}

check_one packaging/fedora/ro-plasma-notifications.spec standalone-CMakeLists.txt patches/plasma-workspace "$version"
check_one packaging/fedora/ro-plasma-systemtray.spec systemtray-CMakeLists.txt patches/plasma-workspace-systemtray
check_one packaging/fedora/ro-plasma-wallpaper-image.spec ro-wallpaper-image.sh patches/plasma-workspace-wallpaper-image
check_one packaging/fedora/ro-plasma-breeze-components.spec breeze-components-CMakeLists.txt patches/plasma-workspace-breeze-components
check_po_sources packaging/fedora/ro-plasma-wallpaper-image.spec po/ro-plasma-wallpaper-image
echo "Spec check passed."
