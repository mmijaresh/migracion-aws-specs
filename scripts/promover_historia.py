#!/usr/bin/env python3
r"""Script de Promoción Atómica de Historias Funcionales Validadas (Quality Gate Staging).

========================================================================================
PROPÓSITO Y CONTEXTO EN EL FRAMEWORK HUB LEAN (DOCS-AS-CODE):
========================================================================================
Este script implementa el paso transaccional del **Quality Gate Funcional** entre
la fase de generación (`05_historias/<ID>/`) y el staging de revisión formal
(`05_historias/_validadas_funcional/<ID>/`).

Su objetivo es desacoplar la manipulación física de archivos del modelo de lenguaje (LLM),
asegurando una promoción atómica, determinista, libre de consumo de tokens ($0.00) y 100%
portable entre sistemas operativos (Linux, macOS, Windows) sin depender de comandos de shell
(`cp`, `sed`, `rsync`).

========================================================================================
¿QUÉ HACE ESTE SCRIPT? (MECANISMO OPERATIVO PASO A PASO):
========================================================================================
1. Valida el formato canónico del identificador (regex `^HU-[A-Z]+-\d{3}$`).
2. Verifica la existencia obligatoria en origen de la especificación funcional:
   - `05_historias/<ID>/<ID>-funcional.md`
   - `05_historias/<ID>/<ID>-funcional.html`
3. Prepara un espacio temporal de staging (`.tmp_<ID>`) para garantizar atomicidad:
   si el proceso falla a mitad de camino, el destino previo no se corrompe.
4. Copia los archivos funcionales y el directorio de evidencias visuales (`assets/`)
   preservando enlaces relativos e imágenes.
5. Aplica una edición quirúrgica en el YAML Frontmatter del Markdown destino:
   - Sobrescribe la clave `status:` a `status: Validado_Funcional`.
6. Aplica una edición quirúrgica en el visor HTML interactivo destino:
   - Actualiza el badge visual superior a `Estado: Validado Funcional`.
7. Mueve atómicamente el directorio temporal al destino final:
   - `05_historias/_validadas_funcional/<ID>/` (reemplazando versiones previas si existían).

========================================================================================
MODO DE USO:
========================================================================================
Uso directo por terminal:
    python scripts/promover_historia.py <ID>

Ejemplos:
    python scripts/promover_historia.py HU-PO-001
    python scripts/promover_historia.py HU-FIJ-074
    python scripts/promover_historia.py HU-USR-004

Uso orquestado por agentes de IA:
    Invocado automáticamente por la skill `.gemini/skills/sincronizar-historias-funcionales/`
    tras verificar la elegibilidad en `05_historias/relacion_historias_estado.csv`.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path


# Patrón estricto de nomenclatura de Historias de Usuario (ej: HU-FIJ-001, HU-MAS-012)
ID_PATTERN = re.compile(r"^HU-[A-Z]+-\d{3}$")

# Patrón para localizar la clave status en el bloque YAML Frontmatter
STATUS_MD_PATTERN = re.compile(r"(?m)^status:\s*.*$")

# Patrón para localizar el badge visual de estado en las plantillas HTML
STATUS_HTML_PATTERN = re.compile(r"Estado:\s*.*?</span>", re.DOTALL)


def _rewrite_markdown_status(path: Path) -> None:
    """Sobrescribe quirúrgicamente el frontmatter YAML a status: Validado_Funcional.
    
    Args:
        path: Ruta absoluta o relativa al archivo Markdown (<ID>-funcional.md).
    """
    text = path.read_text(encoding="utf-8", errors="ignore")
    updated = STATUS_MD_PATTERN.sub("status: Validado_Funcional", text, count=1)
    path.write_text(updated, encoding="utf-8", newline="\n")


def _rewrite_html_badge(path: Path) -> None:
    """Sobrescribe el badge superior en el visor HTML a Estado: Validado Funcional.
    
    Args:
        path: Ruta absoluta o relativa al archivo HTML (<ID>-funcional.html).
    """
    text = path.read_text(encoding="utf-8", errors="ignore")
    updated = STATUS_HTML_PATTERN.sub("Estado: Validado Funcional</span>", text, count=1)
    path.write_text(updated, encoding="utf-8", newline="\n")


def main() -> int:
    """Función principal de ejecución del script de promoción.
    
    Returns:
        0 si la promoción fue exitosa, 1 si ocurrió algún error de validación o filesystem.
    """
    if len(sys.argv) != 2:
        print("Uso: python scripts/promover_historia.py <ID>")
        print("Ejemplo: python scripts/promover_historia.py HU-PO-001")
        return 1

    historia_id = sys.argv[1].strip()
    if not ID_PATTERN.match(historia_id):
        print(f"Error: ID con formato inválido '{historia_id}'. Debe cumplir con el patrón HU-[DOM]-XXX (ej. HU-FIJ-001)")
        return 1

    # Resolución de rutas relativas al workspace raíz
    repo_root = Path(__file__).resolve().parents[1]
    origen = repo_root / "05_historias" / historia_id
    staging_root = repo_root / "05_historias" / "_validadas_funcional"
    destino = staging_root / historia_id
    temporal = staging_root / f".tmp_{historia_id}"

    origen_md = origen / f"{historia_id}-funcional.md"
    origen_html = origen / f"{historia_id}-funcional.html"
    origen_assets = origen / "assets"

    # Verificación de integridad: ambos archivos funcionales deben existir en la suite generada
    if not origen_md.exists() or not origen_html.exists():
        print(f"Error: No se encontraron los archivos funcionales requeridos en {origen}/")
        print(f"  - Markdown: {'OK' if origen_md.exists() else 'FALTANTE'} ({origen_md.name})")
        print(f"  - HTML:     {'OK' if origen_html.exists() else 'FALTANTE'} ({origen_html.name})")
        return 1

    # Preparación del staging temporal para atomicidad transaccional
    staging_root.mkdir(parents=True, exist_ok=True)
    if temporal.exists():
        shutil.rmtree(temporal)
    temporal.mkdir(parents=True, exist_ok=True)

    tmp_md = temporal / origen_md.name
    tmp_html = temporal / origen_html.name

    # Copia de artefactos funcionales
    shutil.copy2(origen_md, tmp_md)
    shutil.copy2(origen_html, tmp_html)

    # Preservación de evidencias visuales locales (assets)
    if origen_assets.exists() and origen_assets.is_dir():
        shutil.copytree(origen_assets, temporal / "assets")

    # Actualización quirúrgica de estados
    _rewrite_markdown_status(tmp_md)
    _rewrite_html_badge(tmp_html)

    # Reemplazo atómico del directorio de destino final
    if destino.exists():
        shutil.rmtree(destino)
    shutil.move(str(temporal), str(destino))

    print(f"OK: Historia {historia_id} promovida exitosamente a staging:")
    print(f"    Destino: {destino}")
    print(f"    Estado:  Validado_Funcional")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
