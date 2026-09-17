#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auditor Automatizado de Definiciones y Elementos Pendientes (Docs-as-Code)
=============================================================================
Escanea los archivos de borrador en '04_borradores/' para detectar exclusivamente
definiciones faltantes, catálogos pendientes, inconsistencias y campos marcados con
'⚠️ [FALTA AGREGAR / POR DEFINIR]'.

Genera el documento de seguimiento en '06_docs/ELEMENTOS_PENDIENTES_POR_DEFINICION.md'
utilizando enlaces relativos portables ('../04_borradores/...') y segmentación por Dominio.

Uso:
    python scripts/auditar_advertencias.py
"""

import os
import re
import sys
from datetime import datetime
from glob import glob

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BORRADORES_DIR = os.path.join(ROOT, "04_borradores")
DOCS_DIR = os.path.join(ROOT, "06_docs")
OUTPUT_MD = os.path.join(DOCS_DIR, "ELEMENTOS_PENDIENTES_POR_DEFINICION.md")
OLD_MD = os.path.join(DOCS_DIR, "matriz_advertencias_pendientes.md")

DOMAIN_MAP = {
    "FIJ": "fija",
    "SIT": "sites_inventory",
    "PO": "sites_inventory",
    "USR": "usuarios",
    "MAS": "mas_despliegue",
    "PAN": "pangeaco",
    "TCK": "ticketera",
}

DOMAIN_NAMES = {
    "fija": "Red Fija (Plan Obra 2.0)",
    "sites_inventory": "Sites Inventory / Plan de Obras",
    "usuarios": "Administración de Usuarios y RBAC",
    "mas_despliegue": "Más Despliegue (Plan Obra 2.1)",
    "pangeaco": "PangeaCo / Compartición",
    "ticketera": "Gestión de Tickets y Averías",
}

def infer_domain(story_id, text_content=""):
    """Infiere el dominio a partir del ID de la historia o del contenido."""
    m = re.search(r"HU-([A-Z]+)-\d+", story_id)
    if m:
        prefix = m.group(1)
        if prefix in DOMAIN_MAP:
            return DOMAIN_MAP[prefix]
    
    # Fallback por búsqueda en frontmatter o texto
    if "domain: fija" in text_content or "Dominio: fija" in text_content:
        return "fija"
    if "domain: sites_inventory" in text_content or "Sites Inventory" in text_content:
        return "sites_inventory"
    if "domain: usuarios" in text_content or "usuarios" in text_content:
        return "usuarios"
    return "general"

def classify_gap_type(line_content):
    """Clasifica el tipo de definición faltante o requerimiento pendiente."""
    lower = line_content.lower()
    if "contradicción" in lower or "contradiccion" in lower:
        return "Contradicción en Requerimiento"
    if "catálogo" in lower or "catalogo" in lower or "opciones" in lower:
        return "Catálogo No Definido"
    if "regla" in lower or "rn-" in lower or "condición" in lower:
        return "Regla de Negocio / Validación"
    if "técnica" in lower or "decimal" in lower or "topología" in lower or "sso" in lower or "kafka" in lower:
        return "Definición Técnica / Arquitectura"
    if "paso previo" in lower or "paso posterior" in lower or "flujo" in lower:
        return "Flujo Operativo / Navegabilidad"
    if "mockup" in lower or "figma" in lower or "diseño" in lower or "ux" in lower:
        return "UX / Mockup To-Be"
    if "mensaje" in lower or "msg-" in lower:
        return "Mensajería Oficial"
    if "permiso" in lower or "rol" in lower or "rbac" in lower or "acceso" in lower:
        return "Permisos / Matriz RBAC"
    return "Definición Funcional Pendiente"

def clean_description(text):
    """Limpia el formato Markdown redundante para la tabla."""
    text = re.sub(r"^\|\s*", "", text)
    text = re.sub(r"\s*\|$", "", text)
    
    parts = text.split("|")
    if len(parts) > 1:
        desc = parts[-1].strip()
    else:
        desc = text.strip()
        
    desc = re.sub(r"^[-*]\s*", "", desc)
    desc = re.sub(r"^>\s*[-*]?\s*", "", desc)
    desc = re.sub(r"^\*\*(.*?)\*\*:?\s*", r"\1: ", desc)
    desc = desc.replace("⚠️", "").strip()
    desc = re.sub(r"^\[FALTA AGREGAR / POR DEFINIR\]:?\s*", "", desc, flags=re.IGNORECASE)
    desc = re.sub(r"^\[FALTA AGREGAR POR EL FUNCIONAL\]:?\s*", "", desc, flags=re.IGNORECASE)
    desc = re.sub(r"^\*\[FALTA AGREGAR / POR DEFINIR\]:?\s*", "", desc, flags=re.IGNORECASE)
    desc = desc.strip(" *`()")
    return desc

def extract_element_name(line_content, current_section):
    """Extrae el nombre del campo o elemento afectado."""
    m = re.search(r"\|\s*\*\*([^*]+)\*\*", line_content)
    if m:
        return m.group(1).strip()
    m_code = re.search(r"\|\s*`([^`]+)`", line_content)
    if m_code:
        return m_code.group(1).strip()
    if "paso previo" in line_content.lower():
        return "Paso Previo en la Operación"
    if "paso posterior" in line_content.lower():
        return "Paso Posterior en la Operación"
    if "figma" in line_content.lower():
        return "Mockup / Prototipo Figma"
    if "jira" in line_content.lower():
        return "ID de Jira / Sprint"
    return current_section if current_section else "General"

def scan_drafts():
    """Escanea los borradores y extrae las definiciones pendientes."""
    draft_files = sorted(glob(os.path.join(BORRADORES_DIR, "**", "*-input.md"), recursive=True))
    if not draft_files:
        draft_files = sorted(glob(os.path.join(BORRADORES_DIR, "**", "*.md"), recursive=True))
        
    results = []
    
    for file_path in draft_files:
        if file_path.endswith(".gitkeep"):
            continue
            
        story_folder = os.path.basename(os.path.dirname(file_path))
        file_name = os.path.basename(file_path)
        
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        text_content = "".join(lines)
        domain = infer_domain(story_folder, text_content)
        
        current_section = "General"
        
        for idx, raw_line in enumerate(lines):
            line_num = idx + 1
            line = raw_line.strip()
            
            # Encabezados de sección
            if line.startswith("#"):
                current_section = re.sub(r"^#+\s*", "", line)
                current_section = re.sub(r"^\d+(\.\d+)*\s*", "", current_section)
                continue
                
            # Ignorar encabezados de tabla de plantilla
            if re.search(r"\|\s*⚠️\s*Estado", line, re.I) or re.search(r"\|\s*⚠️\s*Qué falta", line, re.I) or re.search(r"\|\s*Estado / Qué falta", line, re.I):
                continue
            if re.match(r"^>\s*-\s*⚠️\s*\*\*\[FALTA AGREGAR / POR DEFINIR\]:\*\*\s*$", line):
                continue
                
            # Detectar faltantes reales
            has_warning = bool(re.search(r"⚠️|\[FALTA AGREGAR|\[POR DEFINIR|POR DEFINIR:|FALTA DEFINIR|POR PRECISAR|PENDIENTE|TBD", line, re.I))
            
            if has_warning:
                desc = clean_description(line)
                if not desc or len(desc) < 3 or desc in ["✅ Validado.", "✅ Dato entregado."]:
                    continue
                    
                element = extract_element_name(line, current_section)
                gap_type = classify_gap_type(line + " " + desc)
                
                results.append({
                    "domain": domain,
                    "story_id": story_folder,
                    "file_rel": f"04_borradores/{story_folder}/{file_name}",
                    "line_num": line_num,
                    "section": current_section,
                    "element": element,
                    "gap_type": gap_type,
                    "description": desc,
                    "raw_line": line
                })
                
    return results

def generate_report(findings):
    """Genera el documento Markdown consolidado con rutas relativas al repo."""
    os.makedirs(DOCS_DIR, exist_ok=True)
    
    # Remover archivo antiguo si existe
    if os.path.exists(OLD_MD):
        try:
            os.remove(OLD_MD)
        except Exception:
            pass
            
    # Asignar correlativo único por dominio
    domain_counters = {}
    for item in findings:
        dom = item["domain"]
        prefix = dom[:3].upper()
        if dom == "sites_inventory":
            prefix = "SIT"
        elif dom == "mas_despliegue":
            prefix = "MAS"
        elif dom == "pangeaco":
            prefix = "PAN"
        elif dom == "usuarios":
            prefix = "USR"
        elif dom == "fija":
            prefix = "FIJ"
        elif dom == "ticketera":
            prefix = "TCK"
            
        count = domain_counters.get(prefix, 0) + 1
        domain_counters[prefix] = count
        item["gap_id"] = f"DEF-{prefix}-{count:03d}"
        
    total_gaps = len(findings)
    gaps_by_domain = {}
    for item in findings:
        dom = item["domain"]
        gaps_by_domain[dom] = gaps_by_domain.get(dom, 0) + 1
        
    gaps_by_type = {}
    for item in findings:
        t = item["gap_type"]
        gaps_by_type[t] = gaps_by_type.get(t, 0) + 1
        
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    md = []
    md.append("# Elementos y Definiciones Pendientes por Dominio")
    md.append("")
    md.append("> **Propósito:** Registro único, centralizado y correlativo de todas las **definiciones pendientes, catálogos faltantes, contradicciones y requerimientos por precisar** identificados en los borradores funcionales de `04_borradores/`.")
    md.append(f"> **Última Actualización:** `{now_str}`  ")
    md.append("> **Portabilidad:** Todas las referencias utilizan rutas relativas (`../04_borradores/...`) compatibles con cualquier clon del repositorio.  ")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 📊 1. Resumen Ejecutivo de Definiciones Pendientes")
    md.append("")
    md.append("| Métrica Global | Valor |")
    md.append("| :--- | :---: |")
    md.append(f"| **Total de Definiciones Pendientes** | **{total_gaps}** |")
    md.append(f"| **Historias de Usuario / Borradores Auditados** | **{len(set(item['story_id'] for item in findings))}** |")
    md.append(f"| **Dominios Involucrados** | **{len(gaps_by_domain)}** |")
    md.append("")
    md.append("### 1.1 Distribución por Dominio de Negocio (Bounded Context)")
    md.append("")
    md.append("| Dominio | Nombre del Bounded Context | Definiciones Pendientes | % del Total |")
    md.append("| :--- | :--- | :---: | :---: |")
    for dom, count in sorted(gaps_by_domain.items(), key=lambda x: x[1], reverse=True):
        dom_name = DOMAIN_NAMES.get(dom, dom.capitalize())
        pct = (count / total_gaps) * 100 if total_gaps > 0 else 0
        md.append(f"| `{dom}` | {dom_name} | **{count}** | {pct:.1f}% |")
    md.append("")
    md.append("### 1.2 Clasificación por Tipo de Faltante")
    md.append("")
    md.append("| Tipo de Definición Pendiente | Total Ítems | Impacto Operativo |")
    md.append("| :--- | :---: | :--- |")
    for gap_t, count in sorted(gaps_by_type.items(), key=lambda x: x[1], reverse=True):
        impact = "🔴 Bloqueante Funcional" if "Contradicción" in gap_t or "Regla" in gap_t else "🟡 Precisión Requerida"
        md.append(f"| **{gap_t}** | {count} | {impact} |")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 📋 2. Gestión Detallada de Definiciones Pendientes por Dominio")
    md.append("")
    
    # Agrupar por dominio para visibilidad clara y gestión independiente por equipo
    domains_present = sorted(list(set(item["domain"] for item in findings)))
    for dom in domains_present:
        dom_name = DOMAIN_NAMES.get(dom, dom.capitalize())
        dom_findings = [f for f in findings if f["domain"] == dom]
        
        md.append(f"### 🏷️ Dominio: {dom_name} (`{dom}`)")
        md.append("")
        md.append(f"Definiciones por resolver en este dominio: **{len(dom_findings)}**")
        md.append("")
        md.append("| ID Correlativo | Historia | Elemento / Campo | Tipo de Faltante | Detalle de lo que Falta Definir | Archivo Origen (Borrador) | Estado |")
        md.append("| :--- | :--- | :--- | :--- | :--- | :--- | :---: |")
        
        for item in dom_findings:
            gap_id = item["gap_id"]
            story = f"`{item['story_id']}`"
            element = f"**{item['element']}**"
            gap_type = item["gap_type"]
            desc = item["description"].replace("|", "\\|")
            # Ruta relativa portable desde 06_docs/ hacia 04_borradores/
            file_link = f"[{item['file_rel']}#L{item['line_num']}](../{item['file_rel']}#L{item['line_num']})"
            status = "🔴 Por Definir"
            
            md.append(f"| `{gap_id}` | {story} | {element} | {gap_type} | {desc} | {file_link} | {status} |")
            
        md.append("")
        
    md.append("---")
    md.append("")
    md.append("## 🛠️ 3. Procedimiento de Gestión y Cierre de Definiciones")
    md.append("")
    md.append("1. **Levantamiento y Precisión Funcional:** El analista funcional o Product Owner revisa cada ítem de su dominio e ingresa la definición final en el borrador respectivo (`04_borradores/`).")
    md.append("2. **Actualización del Borrador:** Se reemplaza la etiqueta `⚠️ [FALTA AGREGAR / POR DEFINIR]` por el dato validado `✅ [Dato Entregado]` o por el catálogo correspondiente.")
    md.append("3. **Sincronización Automática:**")
    md.append("   - Ejecutar la habilidad escribiendo `/revisar-advertencias` o corriendo:")
    md.append("     ```bash")
    md.append("     python scripts/auditar_advertencias.py")
    md.append("     ```")
    md.append("   - El archivo se actualizará automáticamente retirando los elementos solventados y recalculando los totales.")
    md.append("")
    
    content = "\n".join(md)
    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"✅ Documento generado con éxito en: {OUTPUT_MD}")
    print(f"   Total de definiciones pendientes: {total_gaps}")

if __name__ == "__main__":
    findings = scan_drafts()
    generate_report(findings)
