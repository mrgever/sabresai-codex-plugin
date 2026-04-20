#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def bootstrap(source_dir: Path, python_bin: str) -> int:
    if not (source_dir / "pyproject.toml").exists():
        raise RuntimeError(f"No pyproject.toml found in {source_dir}")

    venv_dir = source_dir / ".venv"
    if not venv_dir.exists():
        subprocess.run([python_bin, "-m", "venv", str(venv_dir)], check=True)

    pip_bin = venv_dir / "bin" / "pip"
    subprocess.run([str(pip_bin), "install", "-e", ".[dev]"], cwd=str(source_dir), check=True)

    cli_bin = venv_dir / "bin" / "marketing-engine"
    if not cli_bin.exists():
        raise RuntimeError(f"Bootstrap completed but CLI not found at {cli_bin}")

    print(cli_bin)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Bootstrap marketing-engine from source checkout")
    parser.add_argument("--source-dir", required=True, help="Directory containing marketing-engine pyproject.toml")
    parser.add_argument("--python-bin", default=sys.executable, help="Python executable to create the virtualenv")
    args = parser.parse_args()

    try:
        return bootstrap(Path(args.source_dir).expanduser().resolve(), args.python_bin)
    except subprocess.CalledProcessError as exc:
        print(f"Bootstrap failed: {exc}", file=sys.stderr)
        return exc.returncode or 1
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
