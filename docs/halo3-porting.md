# Halo 3 NX porting notes

## Current design

Halo3NX uses the MW2NX Switch project as its platform base:

- ReXGlue SDK v0.10.0 and its PowerPC-to-C++ code generator.
- Horizon/libnx guest-memory, thread, exception, audio-output, and HID layers.
- devkitA64 cross-compilation and the Switch NVK/Vulkan SDK.
- ReXGlue's stock Xenos GPU plugin for the first graphics bring-up.

The MW2-specific application, game addresses, renderer hooks, shaders, and fastfile pipeline are **not** treated as Halo 3-compatible. Halo 3 has a different engine and D3D call patterns. The custom MW2 renderer must not be enabled for Halo 3 until its command stream and resource behavior have been audited.

## Dump target

The first pass expects the original Halo 3 Xbox 360 disc release:

| Field | Expected value |
| --- | --- |
| File | `default.xex` |
| SHA-1 | `927a8c49062a55179d84116e33f8a5a0b3db13c1` |
| Title ID | `4D5307E6` |
| Image base | `0x82000000` |
| Image size | `0x012A0000` |
| Entry point | `0x82582A98` |

The preparation tool extracts the user's ISO to `work/halo3/` and checks the executable hash. The ReXGlue manifest reads `work/halo3/default.xex`; no game file is staged in the Git repository.

## Initial pipeline

1. `tools/install/halo3_setup.py` extracts the user's ISO and validates `default.xex`.
2. `tools/build_host_linux.sh` builds the host ReXGlue code generator.
3. `tools/build_mesa_linux.sh` builds the Switch NVK/Vulkan SDK consumed by the cross-compile.
4. `halo3/codegen.sh` generates C++ and the ignored ReXGlue CMake glue under `halo3/generated/`.
5. `halo3/build_switch.sh` cross-compiles a development NRO using the Switch toolchain and stock Xenos GPU plugin.

The codegen config currently has empty manual overrides and gap declarations. The first run is expected to reveal analysis gaps, unresolved branches, or missing runtime imports; those reports must be resolved from the actual output, not guessed in advance.

## Milestones

### 0. Dump validation — scaffolded
- Extract the ISO locally.
- Confirm the known retail executable by SHA-1.
- Keep all game assets and generated output outside version control.

### 1. Static code generation — scaffolded, unverified
- Run ReXGlue against the original `default.xex`.
- Review codegen diagnostics and generated function coverage.
- Add only evidence-backed function-boundary, jump-table, and register overrides.
- Build the generated code for Switch.

### 2. Runtime bring-up — not started
- Resolve unresolved XEX imports and kernel/XAM behaviors as they are encountered.
- Verify guest memory layout, thread creation, TLS, fibers, exceptions, and module loading.
- Integrate the title's dynamically loaded modules, including its Waves audio DLL chain, where required.

### 3. Graphics — not started
- First compare the stock Xenos plugin against the original game's expected rendering behavior.
- Audit Halo 3's D3D device layout, draw calls, resolves, tessellation, instancing, and memexport.
- Only then decide whether to adapt the MW2 native renderer or implement a Halo-specific renderer path.

### 4. Audio and input — not started
- Validate XMA decoding, XAudio submission, and the audio processor's threading/barrier behavior.
- Map Switch HID input to the game's XInput expectations.

### 5. Performance and packaging — not started
- Profile CPU/GPU and memory on actual Switch hardware.
- Tune clocks and rendering quality only after correctness is established.
- Package an installable application only after the NRO and game-data layout are stable.

## References

- [george0815/halo-3-recomp](https://github.com/george0815/halo-3-recomp) — original-disc executable details, function analysis, and PC behavior.
- [Jauidev/halo3recomp](https://github.com/Jauidev/halo3recomp) — ARM64/Vulkan implementation and Halo 3-specific runtime hooks. Its Android platform layer is not directly reusable on Horizon.
- [kyokoxdev/mw2nx](https://github.com/kyokoxdev/mw2nx) — Switch runtime and packaging foundation.

## Validation status

The files in this initial scaffold were added through GitHub and have not been compiled in this environment. The first local build log and the first Switch log/crash report will determine the next code changes.
