#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = PLUGIN_ROOT.parents[1] / "dist" / "plugins"


def build_zip(output_dir: Path, version: str) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    archive_path = output_dir / f"marketing-engine-plugin-{version}.zip"

    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(PLUGIN_ROOT.rglob("*")):
            if path.is_dir():
                continue
            if path == archive_path:
                continue
            arcname = Path("marketing-engine") / path.relative_to(PLUGIN_ROOT)
            zf.write(path, arcname.as_posix())

    return archive_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Package the marketing-engine plugin as a downloadable ZIP")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR), help="Directory to place the archive")
    parser.add_argument("--version", default="0.1.1", help="Archive version suffix")
    args = parser.parse_args()

    try:
        archive = build_zip(Path(args.output_dir).expanduser().resolve(), args.version)
        print(archive)
        return 0
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
