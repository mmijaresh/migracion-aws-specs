#!/usr/bin/env python3
"""
Valida y opcionalmente corrige UTF-8 BOM en archivos de texto del repositorio.

Uso recomendado:
- Hook local:  python scripts/check_no_bom.py --staged --fix
- CI (PR):     python scripts/check_no_bom.py --all
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

BOM = b"\xef\xbb\xbf"
TEXT_EXTS = {
    ".md",
    ".json",
    ".py",
    ".html",
    ".yml",
    ".yaml",
    ".txt",
    ".csv",
    ".xml",
    ".js",
    ".ts",
    ".tsx",
    ".css",
    ".scss",
    ".sql",
}

SKIP_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "target",
    "__pycache__",
    ".venv",
    "venv",
    "env",
}


def run_git(args: list[str]) -> str:
    return subprocess.check_output(["git", *args], text=True).strip()


def staged_files() -> list[Path]:
    output = run_git(["diff", "--cached", "--name-only", "--diff-filter=ACMR"])
    if not output:
        return []
    return [Path(line) for line in output.splitlines() if line.strip()]


def all_repo_files(root: Path) -> list[Path]:
    result: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        result.append(path)
    return result


def is_text_candidate(path: Path) -> bool:
    if path.suffix.lower() in TEXT_EXTS:
        return True
    # Sin extensión: se omite por seguridad.
    return False


def has_bom(path: Path) -> bool:
    try:
        with path.open("rb") as f:
            return f.read(3) == BOM
    except FileNotFoundError:
        return False


def strip_bom(path: Path) -> bool:
    data = path.read_bytes()
    if not data.startswith(BOM):
        return False
    path.write_bytes(data[3:])
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Detecta/corrige BOM UTF-8 en el repo.")
    parser.add_argument("--staged", action="store_true", help="Solo archivos staged.")
    parser.add_argument("--all", action="store_true", help="Escanear todo el repositorio.")
    parser.add_argument("--fix", action="store_true", help="Eliminar BOM automáticamente.")
    args = parser.parse_args()

    if args.staged and args.all:
        print("Usa solo una opción: --staged o --all", file=sys.stderr)
        return 2
    if not args.staged and not args.all:
        print("Debes indicar --staged o --all", file=sys.stderr)
        return 2

    repo_root = Path(run_git(["rev-parse", "--show-toplevel"]))
    candidates = staged_files() if args.staged else all_repo_files(repo_root)

    bom_files: list[Path] = []
    fixed_files: list[Path] = []

    for rel in candidates:
        file_path = rel if rel.is_absolute() else repo_root / rel
        if not file_path.exists() or not is_text_candidate(file_path):
            continue
        if has_bom(file_path):
            bom_files.append(file_path)
            if args.fix and strip_bom(file_path):
                fixed_files.append(file_path)

    if fixed_files:
        for f in fixed_files:
            subprocess.run(["git", "add", str(f)], check=False)

    if bom_files:
        print("Se detectaron archivos con BOM UTF-8:")
        for f in bom_files:
            print(f" - {f.relative_to(repo_root)}")
        if args.fix:
            print("\nBOM eliminado automáticamente en los archivos listados.")
        else:
            print("\nEjecuta con --fix para corregir localmente.")
        return 1

    print("OK: no se detectó BOM UTF-8 en los archivos evaluados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

