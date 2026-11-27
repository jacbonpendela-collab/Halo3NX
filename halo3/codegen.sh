#!/usr/bin/env bash
# Generate Halo 3 PPC C++ with the host-side ReXGlue code generator.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
APP="$ROOT/halo3"
REXGLUE="${REXGLUE:-$ROOT/sdk/out/linux-amd64/rexglue}"

if [ ! -x "$REXGLUE" ]; then
  echo "ReXGlue host tool not found at: $REXGLUE" >&2
  echo "Run tools/build_host_linux.sh first, or set REXGLUE=/path/to/rexglue." >&2
  exit 1
fi

if [ ! -f "$ROOT/work/halo3/default.xex" ]; then
  echo "Missing work/halo3/default.xex. Run tools/install/halo3_setup.py with your ISO first." >&2
  exit 1
fi

cd "$APP"
"$REXGLUE" codegen --ignore-stamp halo3_manifest.toml
