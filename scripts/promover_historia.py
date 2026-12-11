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
4. Actualiza quirúrgicamente el estado a `status: Validado_Funcional` en los archivos
   oficiales de ORIGEN (`05_historias/<ID>/`), satisfaciendo la Regla de Oro 12 de AGENTS.md:
   - `<ID>-funcional.md`
   - `<ID>-funcional.html` (badge visual)
   - `<ID>.md` (entregable unificado, si existe).
5. Copia los archivos funcionales actualizados y el directorio de evidencias visuales (`assets/`)
   hacia el directorio temporal preservando enlaces relativos e imágenes.
6. Mueve atómicamente el directorio temporal al destino final de staging para Integratel:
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

    # Actualización quirúrgica de estados en ORIGEN (05_historias/<ID>/) según Regla 12 de AGENTS.md
    _rewrite_markdown_status(origen_md)
    _rewrite_html_badge(origen_html)

    # Si existe el entregable unificado en origen (<ID>.md), actualizar también su frontmatter
    origen_unificada = origen / f"{historia_id}.md"
    if origen_unificada.exists():
        _rewrite_markdown_status(origen_unificada)

    # Copia de artefactos funcionales ya actualizados hacia el staging temporal
    shutil.copy2(origen_md, tmp_md)
    shutil.copy2(origen_html, tmp_html)

    # Preservación de evidencias visuales locales (assets)
    if origen_assets.exists() and origen_assets.is_dir():
        shutil.copytree(origen_assets, temporal / "assets")

    # Reemplazo atómico del directorio de destino final
    if destino.exists():
        shutil.rmtree(destino)
    shutil.move(str(temporal), str(destino))

    print(f"OK: Historia {historia_id} promovida exitosamente:")
    print(f"    Origen:  {origen} (Estado actualizado a Validado_Funcional)")
    print(f"    Destino: {destino} (Staging para Integratel)")
    print(f"    Estado:  Validado_Funcional")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
