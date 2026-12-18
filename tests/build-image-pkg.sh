#!/usr/bin/env bash
# Builds .work/image-pkg: applies patches/plasma-workspace-wallpaper-image to the
# plasma-workspace tarball, copies wallpapers/image/imagepackage and compiles tint.frag.qsb.
set -euo pipefail
cd "$(dirname "$0")/.."
tarball=${1:-"$HOME/.cache/ro-dev/plasma-workspace-6.8.4.tar.xz"}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tar -xf "$tarball" -C "$work"
src=$(find "$work" -maxdepth 1 -mindepth 1 -type d | head -1)
(
  cd "$src"
  for p in "$OLDPWD"/patches/plasma-workspace-wallpaper-image/*.patch; do
    patch -p1 -s --fuzz=0 --no-backup-if-mismatch -f < "$p"
  done
)
rm -rf .work/image-pkg
mkdir -p .work
cp -a "$src/wallpapers/image/imagepackage" .work/image-pkg
/usr/lib64/qt6/bin/qsb --glsl "100 es,120,150" --hlsl 50 --msl 12 \
  -o .work/image-pkg/contents/shaders/tint.frag.qsb \
  .work/image-pkg/contents/shaders/tint.frag
echo "built .work/image-pkg"
