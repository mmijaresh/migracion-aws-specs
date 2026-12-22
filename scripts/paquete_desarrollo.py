#!/usr/bin/env python3
"""
Validador y exportador liviano del Paquete Técnico G1 (Repo 1 -> Repo 2).

Alcance estricto Docs-as-Code (migracion-aws-specs):
  - listar   : muestra el estado de empaquetado G1 de las HUs en 05_historias/_validadas_funcional/
  - verificar: valida completitud de entregables G1, 0 marcadores legacy, 0 bloqueantes DEC-NN y 0 rutas absolutas
  - exportar : copia el paquete contractual congelado a <repo-codigo>/docs/specs/<HU>/ para gesosis-agy-dev-plugin

Solo librería estándar de Python 3.9+. No ejecuta contenedores ni modifica repositorios de código sin --destino explícito.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDADAS_DIR = REPO_ROOT / "05_historias" / "_validadas_funcional"
HISTORIAS_DIR = REPO_ROOT / "05_historias"
DOMINIOS_JSON = REPO_ROOT / "02_contexto" / "dominios-gesosis.json"

REQUIRED_IMPL_SECTIONS = [
    "## 1.",
    "## 2.",
    "## 3.",
    "## 4.",
    "## 5.",
    "## 6.",
    "## 7.",
]

# Marcadores legacy prohibidos en especificaciones Genesis 4.0.0 (salvo mención negada explícitamente)
LEGACY_PATTERNS = [
    ("Java 21", re.compile(r"\bJava\s+21\b", re.IGNORECASE)),
    ("Spring Boot 3", re.compile(r"\bSpring\s+Boot\s+3(?:\.\d+)?\b", re.IGNORECASE)),
    ("Kafka / Amazon MSK", re.compile(r"\b(?:Apache\s+Kafka|Amazon\s+MSK|Kafka\s+MSK)\b", re.IGNORECASE)),
    ("Flyway", re.compile(r"\bFlyway\b", re.IGNORECASE)),
    ("ECS Fargate", re.compile(r"\bECS\s+Fargate\b", re.IGNORECASE)),
    ("spring-cloud-aws 3.x", re.compile(r"spring-cloud-aws-starter[^\n]*3\.", re.IGNORECASE)),
    ("Jackson 2 (com.fasterxml)", re.compile(r"\bcom\.fasterxml\.jackson\b")),
]

NEGATION_HINTS = re.compile(
    r"\b(?:no\s+usar|prohibid[oa]|descart[ao]|reemplaz[ao]|en\s+lugar\s+de|sin\s+|antiguo|anterior|legacy|legado|no\s+aplica|migrado\s+de)\b",
    re.IGNORECASE,
)

ABS_PATH_RE = re.compile(
    r"file:///|[A-Za-z]:\\Users\\|[A-Za-z]:/Users/|C:\\desarrollo|C:/desarrollo",
    re.IGNORECASE,
)


def parse_frontmatter(path: Path) -> dict[str, Any]:
    """Parsea el frontmatter YAML simple (clave: valor y listas inline [a, b])."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", text, re.DOTALL)
    if not m:
        return {}
    data: dict[str, Any] = {}
    for raw_line in m.group(1).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            items = [x.strip().strip("'\"") for x in inner.split(",") if x.strip()]
            data[key] = items
        else:
            data[key] = val.strip("'\"")
    return data


def load_domains() -> dict[str, Any]:
    if not DOMINIOS_JSON.exists():
        return {}
    raw = json.loads(DOMINIOS_JSON.read_text(encoding="utf-8"))
    return {k: v for k, v in raw.items() if not k.startswith("_")}


def infer_domain_from_hu(hu_id: str, domains: dict[str, Any]) -> str:
    upper = hu_id.upper()
    for dom, cfg in domains.items():
        prefix = cfg.get("prefix", "")
        if prefix and upper.startswith(prefix + "-"):
            return dom
    return "desconocido"


def find_open_blockers(impl_text: str) -> list[dict[str, str]]:
    """Extrae decisiones DEC-NN con Bloqueante=Sí y Estado=Abierta de la tabla de decisiones."""
    blockers: list[dict[str, str]] = []
    for idx, line in enumerate(impl_text.splitlines(), start=1):
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        if not re.match(r"^DEC-\d+$", cells[0], re.IGNORECASE):
            continue
        desc = cells[1]
        blo = cells[2].lower()
        # Soporta tabla de 5 columnas (ID | Pregunta | Bloqueante | Estado | Responsable)
        # y tabla de 6 columnas con Ámbito intermedio.
        estado = cells[4].lower() if len(cells) >= 6 else cells[3].lower()
        if blo in {"sí", "si", "yes", "true"} and "abierta" in estado:
            blockers.append({"id": cells[0], "line": str(idx), "desc": desc})
    return blockers


def find_legacy_hits(path: Path) -> list[str]:
    hits: list[str] = []
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if NEGATION_HINTS.search(line):
            continue
        for label, pattern in LEGACY_PATTERNS:
            if pattern.search(line):
                hits.append(f"{path.name}:{idx} menciona '{label}'")
    return hits


def validate_feature_file(path: Path, hu_id: str) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    first_lines = "\n".join(text.splitlines()[:5])
    if "# language: es" not in first_lines:
        errors.append(f"{path.name}: falta cabecera '# language: es'")
    if f"@{hu_id}" not in text:
        errors.append(f"{path.name}: falta tag '@{hu_id}'")
    if not re.search(r"@CP-\d+", text):
        errors.append(f"{path.name}: falta al menos un tag '@CP-NNN'")
    if not re.search(r"@(?:smoke|regresion)", text):
        errors.append(f"{path.name}: falta tag de prioridad '@smoke' o '@regresion'")
    if not re.search(r"^\s*(?:Escenario|Esquema del escenario):", text, re.MULTILINE):
        errors.append(f"{path.name}: no contiene escenarios Gherkin en español")
    return errors


def verify_hu(hu_id: str, check_deps: bool = True) -> dict[str, Any]:
    hu_id = hu_id.upper()
    domains = load_domains()
    val_dir = VALIDADAS_DIR / hu_id
    hu_dir = HISTORIAS_DIR / hu_id

    errors: list[str] = []
    warnings: list[str] = []
    deliverables: list[str] = []

    if not val_dir.exists():
        errors.append(f"La historia no existe en 05_historias/_validadas_funcional/{hu_id}/ (no supera Quality Gate funcional).")

    func_file = val_dir / f"{hu_id}-funcional.md"
    if not func_file.exists():
        func_file = hu_dir / f"{hu_id}-funcional.md"
    if func_file.exists():
        deliverables.append(str(func_file.relative_to(REPO_ROOT)).replace("\\", "/"))
    else:
        warnings.append(f"No se encontró {hu_id}-funcional.md de referencia.")

    tech_file = hu_dir / f"{hu_id}-tecnica.md"
    if tech_file.exists():
        deliverables.append(str(tech_file.relative_to(REPO_ROOT)).replace("\\", "/"))
        for hit in find_legacy_hits(tech_file):
            errors.append(f"Legado en técnica: {hit}")
        if ABS_PATH_RE.search(tech_file.read_text(encoding="utf-8")):
            errors.append(f"{tech_file.name}: contiene ruta absoluta prohibida.")
    else:
        errors.append(f"Falta historia técnica: 05_historias/{hu_id}/{hu_id}-tecnica.md")

    impl_file = hu_dir / f"{hu_id}-implementacion.md"
    fm: dict[str, Any] = {}
    blockers: list[dict[str, str]] = []
    if impl_file.exists():
        deliverables.append(str(impl_file.relative_to(REPO_ROOT)).replace("\\", "/"))
        impl_text = impl_file.read_text(encoding="utf-8")
        fm = parse_frontmatter(impl_file)
        for sec in REQUIRED_IMPL_SECTIONS:
            if sec not in impl_text:
                errors.append(f"{impl_file.name}: falta sección obligatoria '{sec}'")
        for hit in find_legacy_hits(impl_file):
            errors.append(f"Legado en implementación: {hit}")
        if ABS_PATH_RE.search(impl_text):
            errors.append(f"{impl_file.name}: contiene ruta absoluta prohibida.")
        blockers = find_open_blockers(impl_text)
        for b in blockers:
            errors.append(f"Decisión bloqueante abierta {b['id']} ({impl_file.name}:{b['line']}): {b['desc']}")
        if check_deps:
            for dep in fm.get("depends_on", []):
                if isinstance(dep, str) and re.match(r"^HU-[A-Z]+-\d+$", dep.upper()):
                    dep_res = verify_hu(dep.upper(), check_deps=False)
                    if not dep_res["ok"]:
                        errors.append(f"Dependencia superior '{dep.upper()}' aún tiene errores o bloqueantes abiertos.")
    else:
        errors.append(f"Falta especificación de implementación: 05_historias/{hu_id}/{hu_id}-implementacion.md")

    # Contratos: OpenAPI (opcional solo si no hay endpoints REST) y Liquibase (condicional)
    openapi_candidates = [
        hu_dir / "contratos" / "openapi.yaml",
        hu_dir / "contratos" / f"{hu_id}-openapi.yaml",
        hu_dir / f"{hu_id}-openapi.yaml",
    ]
    openapi_file = next((p for p in openapi_candidates if p.exists()), None)
    if openapi_file:
        deliverables.append(str(openapi_file.relative_to(REPO_ROOT)).replace("\\", "/"))
    else:
        warnings.append(f"No se encontró contrato OpenAPI en 05_historias/{hu_id}/contratos/openapi.yaml (requerido si la HU expone API REST).")

    liquibase_candidates = [
        hu_dir / "contratos" / f"{hu_id}-liquibase.sql",
        hu_dir / f"{hu_id}-liquibase.sql",
    ]
    liquibase_file = next((p for p in liquibase_candidates if p.exists()), None)
    if liquibase_file:
        deliverables.append(str(liquibase_file.relative_to(REPO_ROOT)).replace("\\", "/"))
        sql_txt = liquibase_file.read_text(encoding="utf-8")
        if "--liquibase formatted sql" not in sql_txt.lower():
            errors.append(f"{liquibase_file.name}: falta cabecera '--liquibase formatted sql' (CoE DevOps A10).")

    # Pruebas Gherkin (.feature)
    pruebas_dir = hu_dir / "pruebas"
    feature_files = sorted(pruebas_dir.glob("*.feature")) if pruebas_dir.exists() else []
    if not feature_files:
        errors.append(f"Faltan escenarios Gherkin en 05_historias/{hu_id}/pruebas/*.feature")
    else:
        for ff in feature_files:
            deliverables.append(str(ff.relative_to(REPO_ROOT)).replace("\\", "/"))
            errors.extend(validate_feature_file(ff, hu_id))

    status = str(fm.get("status", "Pendiente_Paquete" if not impl_file.exists() else "Sin_Estado"))
    domain = str(fm.get("domain", infer_domain_from_hu(hu_id, domains)))

    return {
        "hu": hu_id,
        "domain": domain,
        "status": status,
        "ok": len(errors) == 0,
        "ready_for_g1_export": len(errors) == 0 and status == "Aprobado_Tecnico",
        "deliverables": deliverables,
        "blockers": blockers,
        "errors": errors,
        "warnings": warnings,
    }


def cmd_listar(args: argparse.Namespace) -> int:
    domains = load_domains()
    if not VALIDADAS_DIR.exists():
        print("No existe 05_historias/_validadas_funcional/", file=sys.stderr)
        return 1

    rows = []
    for entry in sorted(VALIDADAS_DIR.iterdir()):
        if not entry.is_dir() or not re.match(r"^HU-[A-Z]+-\d+$", entry.name.upper()):
            continue
        hu_id = entry.name.upper()
        dom = infer_domain_from_hu(hu_id, domains)
        if args.dominio and dom != args.dominio:
            continue
        hu_dir = HISTORIAS_DIR / hu_id
        impl_file = hu_dir / f"{hu_id}-implementacion.md"
        has_openapi = any(
            p.exists()
            for p in [hu_dir / "contratos" / "openapi.yaml", hu_dir / "contratos" / f"{hu_id}-openapi.yaml"]
        )
        pruebas_dir = hu_dir / "pruebas"
        n_features = len(list(pruebas_dir.glob("*.feature"))) if pruebas_dir.exists() else 0
        if impl_file.exists():
            fm = parse_frontmatter(impl_file)
            status = str(fm.get("status", "Disenado_Tecnico"))
            blockers = len(find_open_blockers(impl_file.read_text(encoding="utf-8")))
        else:
            status = "Pendiente_Paquete"
            blockers = 0

        if args.pendientes and status == "Aprobado_Tecnico":
            continue
        rows.append(
            {
                "hu": hu_id,
                "domain": dom,
                "status": status,
                "openapi": "Sí" if has_openapi else "No",
                "features": n_features,
                "bloqueantes": blockers,
            }
        )

    if args.formato == "json":
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0

    by_domain: dict[str, dict[str, int]] = {}
    for r in rows:
        d = by_domain.setdefault(r["domain"], {"total": 0, "pendiente": 0, "disenado": 0, "aprobado": 0})
        d["total"] += 1
        if r["status"] == "Aprobado_Tecnico":
            d["aprobado"] += 1
        elif r["status"] == "Pendiente_Paquete":
            d["pendiente"] += 1
        else:
            d["disenado"] += 1

    print("Resumen Paquete G1 (05_historias/_validadas_funcional/):")
    print(f"{'Dominio':<18} {'Total':>6} {'Pendiente':>10} {'Disenado':>10} {'Aprobado_G1':>12}")
    print("-" * 60)
    for dom, c in sorted(by_domain.items()):
        print(f"{dom:<18} {c['total']:>6} {c['pendiente']:>10} {c['disenado']:>10} {c['aprobado']:>12}")
    print("-" * 60)
    print(f"{'TOTAL':<18} {len(rows):>6}")

    if args.dominio or args.detalle:
        print("\nDetalle por historia:")
        print(f"{'HU':<12} {'Dominio':<16} {'Estado':<18} {'OpenAPI':>8} {'.feature':>9} {'Bloq.':>6}")
        print("-" * 74)
        for r in rows:
            print(
                f"{r['hu']:<12} {r['domain']:<16} {r['status']:<18} {r['openapi']:>8} {r['features']:>9} {r['bloqueantes']:>6}"
            )
    return 0


def cmd_verificar(args: argparse.Namespace) -> int:
    res = verify_hu(args.hu)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"HU: {res['hu']} | Dominio: {res['domain']} | Estado: {res['status']}")
        print(f"Entregables encontrados ({len(res['deliverables'])}):")
        for d in res["deliverables"]:
            print(f"  - {d}")
        if res["warnings"]:
            print("Advertencias:")
            for w in res["warnings"]:
                print(f"  [WARN] {w}")
        if res["errors"]:
            print("Errores bloqueantes:")
            for e in res["errors"]:
                print(f"  [ERROR] {e}")
            print("Resultado: NO APTA para G1.")
        else:
            print("Resultado: VERIFICACIÓN OK" + (" (Lista para exportar G1)" if res["ready_for_g1_export"] else " (Cambiar status a Aprobado_Tecnico para congelar G1)"))
    return 0 if res["ok"] else 1


def cmd_exportar(args: argparse.Namespace) -> int:
    hu_id = args.hu.upper()
    res = verify_hu(hu_id)
    if not res["ok"]:
        print(f"Exportación bloqueada: {hu_id} tiene errores de verificación:", file=sys.stderr)
        for e in res["errors"]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    if res["status"] != "Aprobado_Tecnico" and not args.permitir_borrador:
        print(
            f"Exportación bloqueada: {hu_id} tiene status='{res['status']}' (se requiere 'Aprobado_Tecnico' en Gate G1, o usar --permitir-borrador para previsualización).",
            file=sys.stderr,
        )
        return 1

    target_repo = Path(args.destino).resolve()
    if target_repo == REPO_ROOT or REPO_ROOT in target_repo.parents:
        print("Error: --destino debe apuntar a un repositorio de código externo, nunca dentro de migracion-aws-specs.", file=sys.stderr)
        return 1

    spec_out = target_repo / "docs" / "specs" / hu_id
    pruebas_out = spec_out / "pruebas"
    pruebas_out.mkdir(parents=True, exist_ok=True)

    hu_dir = HISTORIAS_DIR / hu_id
    val_dir = VALIDADAS_DIR / hu_id

    copied: list[str] = []

    def copy_if_exists(src: Path, dst: Path) -> None:
        if src.exists():
            shutil.copy2(src, dst)
            copied.append(str(dst.relative_to(target_repo)).replace("\\", "/"))

    copy_if_exists(hu_dir / f"{hu_id}-tecnica.md", spec_out / f"{hu_id}-tecnica.md")
    copy_if_exists(hu_dir / f"{hu_id}-implementacion.md", spec_out / f"{hu_id}-implementacion.md")

    func_src = val_dir / f"{hu_id}-funcional.md"
    if not func_src.exists():
        func_src = hu_dir / f"{hu_id}-funcional.md"
    copy_if_exists(func_src, spec_out / f"{hu_id}-funcional.md")

    for cand in [hu_dir / "contratos" / "openapi.yaml", hu_dir / "contratos" / f"{hu_id}-openapi.yaml", hu_dir / f"{hu_id}-openapi.yaml"]:
        if cand.exists():
            copy_if_exists(cand, spec_out / f"{hu_id}-openapi.yaml")
            break

    for cand in [hu_dir / "contratos" / f"{hu_id}-liquibase.sql", hu_dir / f"{hu_id}-liquibase.sql"]:
        if cand.exists():
            copy_if_exists(cand, spec_out / f"{hu_id}-liquibase.sql")
            break

    pruebas_src = hu_dir / "pruebas"
    if pruebas_src.exists():
        for ff in sorted(pruebas_src.glob("*.feature")):
            copy_if_exists(ff, pruebas_out / ff.name)

    print(f"Paquete G1 de {hu_id} exportado correctamente ({len(copied)} archivos):")
    for c in copied:
        print(f"  - {c}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Validador y exportador del Paquete Técnico G1 (Repo 1 -> Repo 2).")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("listar", help="Lista estado de empaquetado G1 de HUs validadas funcionalmente.")
    p_list.add_argument("--dominio", help="Filtrar por dominio (fija, mas_despliegue, sites_inventory, pangeaco, ticketera, usuarios)")
    p_list.add_argument("--pendientes", action="store_true", help="Omitir historias ya en Aprobado_Tecnico")
    p_list.add_argument("--detalle", action="store_true", help="Mostrar detalle fila por fila")
    p_list.add_argument("--formato", choices=["tabla", "json"], default="tabla")
    p_list.set_defaults(func=cmd_listar)

    p_ver = sub.add_parser("verificar", help="Verifica que una HU cumpla calidad G1 sin legado ni bloqueantes.")
    p_ver.add_argument("hu", help="Código de historia (ej. HU-SIT-001)")
    p_ver.add_argument("--json", action="store_true", help="Salida en formato JSON")
    p_ver.set_defaults(func=cmd_verificar)

    p_exp = sub.add_parser("exportar", help="Exporta el paquete congelado a <repo-codigo>/docs/specs/<HU>/.")
    p_exp.add_argument("hu", help="Código de historia (ej. HU-SIT-001)")
    p_exp.add_argument("--destino", required=True, help="Ruta raíz del repositorio de código destino (fuera de migracion-aws-specs)")
    p_exp.add_argument("--permitir-borrador", action="store_true", help="Permite exportar en estado Disenado_Tecnico solo para pruebas locales")
    p_exp.set_defaults(func=cmd_exportar)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
