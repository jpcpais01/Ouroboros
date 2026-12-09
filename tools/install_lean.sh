#!/usr/bin/env bash
# Install elan + the pinned Lean toolchain, working around a blocked releases.lean-lang.org by unpacking the
# GitHub release asset by hand. Then fetch Mathlib (cache if reachable, else build from source).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VER="$(sed 's#.*:v##' "$ROOT/lean/lean-toolchain")"
if [ ! -x "$HOME/.elan/bin/elan" ]; then
  curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o /tmp/elan-init.sh
  bash /tmp/elan-init.sh -y --default-toolchain none
fi
export PATH="$HOME/.elan/bin:$PATH"
TC="$HOME/.elan/toolchains/leanprover--lean4---v$VER"
if [ ! -x "$TC/bin/lean" ]; then
  if ! elan toolchain install "leanprover/lean4:v$VER" 2>/dev/null; then
    echo "elan download failed; fetching the GitHub release asset instead"
    pip install --break-system-packages -q zstandard
    curl -sSfL -o /tmp/lean.tar.zst "https://github.com/leanprover/lean4/releases/download/v$VER/lean-$VER-linux.tar.zst"
    mkdir -p /tmp/leanx && python3 -c "
import zstandard, tarfile
with open('/tmp/lean.tar.zst','rb') as f:
    tarfile.open(fileobj=zstandard.ZstdDecompressor().stream_reader(f), mode='r|').extractall('/tmp/leanx')"
    rm -rf "$TC" && mv "/tmp/leanx/lean-$VER-linux" "$TC"
  fi
fi
cd "$ROOT/lean"
lean --version
if ! lake exe cache get; then
  echo "Mathlib cache unreachable: building from source (hours, resumable). Run: cd lean && lake build"
fi
