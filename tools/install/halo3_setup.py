#!/usr/bin/env python3
"""Extract a Halo 3 Xbox 360 ISO into work/halo3 and verify its default.xex.

No game data is written into the repository's tracked source tree. The
executable hash is tied to the original retail disc build used for the
initial Halo 3 recompilation configuration.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from xiso import Xiso, XisoError  # noqa: E402

EXPECTED_SHA1 = "927a8c49062a55179d84116e33f8a5a0b3db13c1"


def sha1_file(path: Path) -> str:
    digest = hashlib.sha1()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("iso", type=Path, help="your Halo 3 Xbox 360 ISO")
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "work" / "halo3",
        help="local extraction folder (default: work/halo3)",
    )
    args = parser.parse_args()

    source = args.iso.expanduser().resolve()
    output = args.out.expanduser().resolve()
    if not source.is_file():
        parser.error(f"ISO does not exist or is not a file: {source}")

    output.mkdir(parents=True, exist_ok=True)
    try:
        with Xiso(str(source)) as image:
            print(f"Xbox 360 XISO detected: {source}")
            print(f"Extracting disc files into: {output}")
            last_percent = -1

            def report(done: int, total: int, relative_path: str) -> None:
                nonlocal last_percent
                percent = int(done * 100 / total)
                if percent != last_percent:
                    print(f"  {percent:3d}%  {relative_path}", flush=True)
                    last_percent = percent

            count = image.extract(str(output), progress=report)
    except (XisoError, OSError) as exc:
        print(f"ERROR: could not extract the ISO: {exc}", file=sys.stderr)
        return 1

    executable = output / "default.xex"
    if not executable.is_file():
        # Some extracted images include an extra top-level directory.
        matches = list(output.rglob("default.xex"))
        if len(matches) == 1:
            executable = matches[0]
            root_copy = output / "default.xex"
            root_copy.write_bytes(executable.read_bytes())
            executable = root_copy
        else:
            print(
                "ERROR: could not identify one unambiguous default.xex in the extracted disc.",
                file=sys.stderr,
            )
            return 1

    actual = sha1_file(executable)
    print(f"Extracted {count} files.")
    print(f"default.xex SHA-1: {actual}")
    if actual.lower() != EXPECTED_SHA1:
        print(
            "ERROR: this is not the currently supported original retail executable. "
            "The initial Halo 3 address/configuration data is tied to SHA-1 "
            f"{EXPECTED_SHA1}. Keep the extracted files local; do not run codegen on this build yet.",
            file=sys.stderr,
        )
        return 2

    print("Verified original retail Halo 3 executable.")
    print(f"Game files are ready at: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
