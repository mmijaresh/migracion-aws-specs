#!/usr/bin/env python3
"""Genera un índice local de correlación entre historias generadas y validadas.

Salida: 05_historias/relacion_historias_estado.csv
"""

from __future__ import annotations

import csv
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


REPO_ROOT = Path(__file__).resolve().parents[1]
HISTORIAS_DIR = REPO_ROOT / "05_historias"
VALIDADAS_DIR = HISTORIAS_DIR / "_validadas_funcional"
BORRADORES_DIR = REPO_ROOT / "04_borradores"
CSV_PATH = HISTORIAS_DIR / "relacion_historias_estado.csv"
HU_DIR_PATTERN = re.compile(r"^HU-[A-Z]+-\d{3}$")


def read_frontmatter(path: Path) -> Dict[str, str]:
    if not path.exists():
        return {}
    # utf-8-sig elimina BOM automáticamente para no romper la detección de frontmatter.
    text = path.read_text(encoding="utf-8-sig", errors="ignore")
    if not text.startswith("---"):
        return {}

    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    block = parts[1]
    lines = block.splitlines()

    result: Dict[str, str] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if ":" not in line:
            i += 1
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if key == "domain":
            if not value:
                domains: List[str] = []
                j = i + 1
                while j < len(lines):
                    item = lines[j].strip()
                    if item.startswith("- "):
                        domains.append(item[2:].strip().strip('"').strip("'"))
                        j += 1
                        continue
                    break
                if domains:
                    result[key] = "|".join([d for d in domains if d])
                    i = j
                    continue
            else:
                value = value.strip('"').strip("'")
                if value.startswith("[") and value.endswith("]"):
                    raw = value[1:-1].strip()
                    if raw:
                        domains = [p.strip().strip('"').strip("'") for p in raw.split(",")]
                        result[key] = "|".join([d for d in domains if d])
                    else:
                        result[key] = ""
                else:
                    result[key] = value
                i += 1
                continue

        result[key] = value.strip('"').strip("'")
        i += 1

    return result


def find_file(base_dir: Path, code: str, suffix: str) -> Optional[Path]:
    expected = base_dir / code / f"{code}{suffix}"
    if expected.exists():
        return expected
    return None


def borrador_path(code: str) -> Path:
    return BORRADORES_DIR / code / f"{code}-input.md"


def normalize_date(value: str) -> str:
    value = (value or "").strip()
    if not value:
        return ""
    # Admite YYYY-MM-DD o timestamps ISO y normaliza a YYYY-MM-DD.
    return value[:10] if len(value) >= 10 else value


def extract_last_updated(code: str) -> str:
    funcional = find_file(HISTORIAS_DIR, code, "-funcional.md")
    unificada = find_file(HISTORIAS_DIR, code, ".md")
    source = funcional or unificada
    if source is None:
        return ""

    frontmatter = read_frontmatter(source)
    yaml_last_updated = frontmatter.get("last_updated", "").strip()
    if yaml_last_updated:
        return normalize_date(yaml_last_updated)

    mtime = source.stat().st_mtime
    return datetime.fromtimestamp(mtime).strftime("%Y-%m-%d")


def load_previous(csv_path: Path) -> Dict[str, Dict[str, str]]:
    if not csv_path.exists():
        return {}
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return {row["codigo_historia"]: row for row in reader if row.get("codigo_historia")}


def historia_codes() -> List[str]:
    codes: List[str] = []
    for item in HISTORIAS_DIR.iterdir():
        if not item.is_dir():
            continue
        if item.name.startswith("_"):
            continue
        if HU_DIR_PATTERN.match(item.name):
            codes.append(item.name)
    return sorted(codes)


def build_row(code: str, prev: Dict[str, Dict[str, str]], now_iso: str) -> Dict[str, str]:
    funcional = find_file(HISTORIAS_DIR, code, "-funcional.md")
    tecnica = find_file(HISTORIAS_DIR, code, "-tecnica.md")
    main_hu = find_file(HISTORIAS_DIR, code, ".md")

    validated_funcional = find_file(VALIDADAS_DIR, code, "-funcional.md")
    validada = validated_funcional is not None

    fm_source = main_hu or funcional
    fm = read_frontmatter(fm_source) if fm_source else {}
    domain = fm.get("domain", "")
    borrador_meta = read_frontmatter(borrador_path(code))
    estado_borrador = borrador_meta.get("status", "")

    fecha_actualizacion = extract_last_updated(code)

    if validada:
        prev_first = prev.get(code, {}).get("fecha_primera_deteccion_validada", "")
        first_detected = normalize_date(prev_first) or now_iso
    else:
        first_detected = normalize_date(prev.get(code, {}).get("fecha_primera_deteccion_validada", ""))

    missing: List[str] = []
    if funcional is None:
        missing.append("funcional")
    if tecnica is None:
        missing.append("tecnica")
    if main_hu is None:
        missing.append("unificada")

    return {
        "codigo_historia": code,
        "domain": domain,
        "tiene_unificada": str(main_hu is not None).lower(),
        "tiene_funcional": str(funcional is not None).lower(),
        "tiene_tecnica": str(tecnica is not None).lower(),
        "estado_borrador": estado_borrador,
        "validada_funcional": str(validada).lower(),
        "no_modificar_funcional": str(validada).lower(),
        "fecha_primera_deteccion_validada": first_detected,
        "fecha_last_updated_historia": fecha_actualizacion,
        "fecha_ultima_revision": now_iso,
        "faltantes": "|".join(missing),
    }


def main() -> int:
    if not HISTORIAS_DIR.exists():
        raise FileNotFoundError(f"No existe el directorio: {HISTORIAS_DIR}")

    prev = load_previous(CSV_PATH)
    now_iso = datetime.now().strftime("%Y-%m-%d")

    rows = [build_row(code, prev, now_iso) for code in historia_codes()]

    fields = [
        "codigo_historia",
        "domain",
        "tiene_unificada",
        "tiene_funcional",
        "tiene_tecnica",
        "estado_borrador",
        "validada_funcional",
        "no_modificar_funcional",
        "fecha_primera_deteccion_validada",
        "fecha_last_updated_historia",
        "fecha_ultima_revision",
        "faltantes",
    ]

    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"OK: CSV actualizado en {CSV_PATH}")
    print(f"Historias procesadas: {len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
