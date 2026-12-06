#!/usr/bin/env bash
# Builds the guest filesystem for v86 into vendor/vm/ (gitignored):
#   rootfs.json       the 9p filesystem index (zstd-compressed JSON)
#   rootfs/           one zstd file per file, named by hash and fetched on demand
#   seabios.bin, vgabios.bin, v86.wasm
# Then run scripts/vm/build-state.ts (npm run vm:state) to boot it once and save the state.
# Needs Docker, zstd, and Python with the zstandard module (or uv, which fetches it).
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$DIR/../.."
OUT="$ROOT/vendor/vm"
WORK="$ROOT/node_modules/.tmp/vm"
IMAGE=dser/vm
CONTAINER=dser-vm-export

if python3 -c 'import zstandard' 2> /dev/null; then
  PY=(python3 -I)
elif command -v uv > /dev/null; then
  PY=(uv run --quiet --no-project --with zstandard python3 -I)
else
  echo "build-image: needs the Python module zstandard (pip install zstandard) or uv" >&2
  exit 1
fi

mkdir -p "$OUT" "$WORK"

docker build "$DIR" --platform linux/386 --tag "$IMAGE"

docker rm "$CONTAINER" > /dev/null 2>&1 || true
docker create --platform linux/386 --name "$CONTAINER" "$IMAGE" > /dev/null
docker export "$CONTAINER" > "$WORK/rootfs.tar"
docker rm "$CONTAINER" > /dev/null

"${PY[@]}" "$DIR/v86/fs2json.py" --zstd --out "$OUT/rootfs.json" "$WORK/rootfs.tar"
rm -rf "$OUT/rootfs"
mkdir -p "$OUT/rootfs"
"${PY[@]}" "$DIR/v86/copy-to-sha256.py" --zstd "$WORK/rootfs.tar" "$OUT/rootfs"
rm "$WORK/rootfs.tar"

cp "$DIR/v86/seabios.bin" "$DIR/v86/vgabios.bin" "$OUT/"
cp "$ROOT/node_modules/v86/build/v86.wasm" "$OUT/"

echo "Built $OUT ($(du -sh "$OUT" | cut -f1)). Next: npm run vm:state"
