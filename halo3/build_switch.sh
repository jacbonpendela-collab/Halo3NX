#!/usr/bin/env bash
# Cross-compile the Halo 3 development NRO for Nintendo Switch.
set -euo pipefail

APP="$(cd "$(dirname "$0")" && pwd)"
ROOT="$APP/.."
OUT="$APP/out/switch"

export DEVKITPRO="${DEVKITPRO:-$HOME/devkitpro}"
MESA_SDK="${MESA_SDK:-$(bash "$ROOT/tools/data_dir.sh")/mesa/mesa-unified-install/opt/devkitpro/portlibs/switch}"

if [ ! -f "$APP/generated/rexglue.cmake" ] || [ ! -f "$APP/generated/default/sources.cmake" ]; then
  echo "Generated Halo 3 sources are missing." >&2
  echo "Run tools/build_host_linux.sh, then bash halo3/codegen.sh." >&2
  exit 1
fi

JOBS="${JOBS:-2}"
cmake -S "$APP" -B "$OUT" -G Ninja \
  -DCMAKE_BUILD_TYPE=Release \
  "-DCMAKE_TOOLCHAIN_FILE=$ROOT/tools/switch/cmake/switch-devkitA64.cmake" \
  "-DREXSDK_DIR=$ROOT/sdk" \
  "-DREXGLUE_SWITCH_NVK_SDK=$MESA_SDK" \
  "-DCMAKE_EXE_LINKER_FLAGS=-specs=$OUT/switch.specs -Wl,--gc-sections -Wl,--allow-multiple-definition -Wl,--no-relax"

cmake --build "$OUT" --target halo3 -j "$JOBS"
ls -lh "$OUT/halo3.nro"
