# Halo3NX

**Halo 3 (Xbox 360) for Nintendo Switch — experimental static-recompilation port.**

This repository starts from [MW2NX](https://github.com/kyokoxdev/mw2nx). It reuses the Switch-facing ReXGlue runtime, Horizon/libnx integration, NVK/Vulkan build support, and packaging infrastructure. Halo 3 needs its own game code, imports, data preparation, graphics compatibility work, and performance tuning.

> **Status: early bring-up scaffolding.** The Halo 3 manifest, local dump-preparation tool, code-generation entry point, and Switch build target are being established. This branch has not yet produced a verified bootable Halo 3 build. A successful compile is not the same as a playable game.

## No game files are included

You need your own Xbox 360 copy of Halo 3. The ISO and all extracted or generated game-derived files stay on your PC in the ignored `work/` directory. Do not commit or distribute the ISO, extracted game assets, generated PowerPC C++, or generated shader data.

The first supported target is the original disc executable:

- `default.xex` SHA-1: `927a8c49062a55179d84116e33f8a5a0b3db13c1`
- Title ID: `4D5307E6`
- Title updates and other disc revisions are not part of the initial bring-up target.

## First local build attempt

Run these commands from Linux or WSL2 at the repository root:

```bash
# Extract the disc locally and verify default.xex.
python3 -I tools/install/halo3_setup.py /path/to/Halo3.iso

# Build the host-side ReXGlue code generator and XEX tools.
tools/build_host_linux.sh

# Build the Switch NVK/Vulkan SDK used by the cross-compile.
tools/build_mesa_linux.sh

# Generate Halo 3's PowerPC C++ from your local default.xex.
bash halo3/codegen.sh

# Cross-compile the first Switch NRO.
JOBS=2 bash halo3/build_switch.sh
```

The NRO is an early development target. It currently uses ReXGlue's stock Xenos GPU plugin as a correctness baseline; the MW2-specific native renderer is not assumed to work with Halo 3's Direct3D command patterns.

See [docs/halo3-porting.md](docs/halo3-porting.md) for architecture, known gaps, and the bring-up sequence.

## Important limitations

- Code generation and the Switch build have not yet been run against your local dump or tested on a console.
- The first pass recompiles the main `default.xex`; Halo 3's dynamically loaded audio/Waves modules and any additional runtime imports still need integration.
- A working renderer, audio path, saves, campaign loading, and acceptable performance remain separate milestones.
- The presence of an NRO does not imply that the game boots or is playable.

## Credits and upstreams

- [MW2NX](https://github.com/kyokoxdev/mw2nx) — Switch/ReXGlue foundation.
- [Halo 3 Recomp](https://github.com/george0815/halo-3-recomp) — Halo 3 executable analysis, known retail build identification, and PC runtime reference.
- [halo3recomp](https://github.com/Jauidev/halo3recomp) — ARM64/Vulkan port reference and Halo 3-specific runtime findings.
- [ReXGlue SDK](https://github.com/rexglue/rexglue-sdk), [Xenia](https://github.com/xenia-project/xenia), and [XenonRecomp](https://github.com/hedge-dev/XenonRecomp).

Each upstream component retains its own license. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Halo, Xbox 360, and Nintendo Switch are trademarks of their respective owners. This project is not affiliated with or endorsed by Microsoft, Bungie, Halo Studios, or Nintendo.
