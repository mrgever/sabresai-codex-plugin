#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from shutil import which
from pathlib import Path


def find_repo_root(start: Path) -> Path | None:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "content-agent" / "pyproject.toml").exists():
            return candidate
    return None


SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = find_repo_root(SCRIPT_PATH)
CONTENT_AGENT_DIR = REPO_ROOT / "content-agent" if REPO_ROOT else None


class CliError(RuntimeError):
    pass


def _env_cli() -> tuple[Path | None, Path | None]:
    explicit_bin = os.getenv("MARKETING_ENGINE_BIN")
    if explicit_bin:
        cli_path = Path(explicit_bin).expanduser().resolve()
        return cli_path if cli_path.exists() else None, cli_path.parent.parent if cli_path.exists() else None

    explicit_home = os.getenv("MARKETING_ENGINE_HOME")
    if explicit_home:
        home = Path(explicit_home).expanduser().resolve()
        cli_path = home / ".venv" / "bin" / "marketing-engine"
        return (cli_path if cli_path.exists() else None), home

    return None, None


def ensure_cli() -> tuple[Path, Path | None]:
    env_cli, env_home = _env_cli()
    if env_cli is not None:
        return env_cli, env_home

    on_path = which("marketing-engine")
    if on_path:
        return Path(on_path).resolve(), None

    if CONTENT_AGENT_DIR is not None:
        repo_cli = CONTENT_AGENT_DIR / ".venv" / "bin" / "marketing-engine"
        if repo_cli.exists():
            return repo_cli, CONTENT_AGENT_DIR

    raise CliError(
        "marketing-engine CLI is not installed. Set MARKETING_ENGINE_BIN, or set "
        "MARKETING_ENGINE_HOME, or install `marketing-engine` on PATH, or bootstrap "
        "from source with the companion bootstrap script."
    )


def run_cli(args: list[str]) -> int:
    cli, cwd = ensure_cli()
    proc = subprocess.run([str(cli), *args], cwd=str(cwd) if cwd else None)
    return proc.returncode


def cmd_analyze(args: argparse.Namespace) -> int:
    return run_cli(["analyze", "--file", str(Path(args.file).resolve())])


def cmd_generate(args: argparse.Namespace) -> int:
    command = [
        "content",
        "generate",
        "--file",
        str(Path(args.file).resolve()),
        "--platform",
        args.platform,
        "--variants",
        str(args.variants),
    ]
    if args.tone:
        command.extend(["--tone", args.tone])
    if args.language:
        command.extend(["--language", args.language])
    if args.brand_config:
        command.extend(["--brand-config", str(Path(args.brand_config).resolve())])
    return run_cli(command)


def cmd_batch(args: argparse.Namespace) -> int:
    command = [
        "content",
        "batch",
        "--input-dir",
        str(Path(args.input_dir).resolve()),
        "--platform",
        args.platform,
        "--variants",
        str(args.variants),
    ]
    if args.brand_config:
        command.extend(["--brand-config", str(Path(args.brand_config).resolve())])
    return run_cli(command)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Portable wrapper for the SabresAi marketing-engine CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    analyze = sub.add_parser("analyze", help="Analyze one media file")
    analyze.add_argument("--file", required=True)
    analyze.set_defaults(func=cmd_analyze)

    generate = sub.add_parser("generate", help="Generate post variants from one file")
    generate.add_argument("--file", required=True)
    generate.add_argument("--platform", default="instagram")
    generate.add_argument("--tone")
    generate.add_argument("--language")
    generate.add_argument("--variants", type=int, default=4)
    generate.add_argument("--brand-config")
    generate.set_defaults(func=cmd_generate)

    batch = sub.add_parser("batch", help="Generate content for a directory")
    batch.add_argument("--input-dir", required=True)
    batch.add_argument("--platform", default="instagram")
    batch.add_argument("--variants", type=int, default=4)
    batch.add_argument("--brand-config")
    batch.set_defaults(func=cmd_batch)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except CliError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
