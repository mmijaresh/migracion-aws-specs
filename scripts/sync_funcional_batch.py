#!/usr/bin/env python3
"""Script para sincronizar masivamente a Validado_Funcional las historias HU-FIJ-222 a HU-FIJ-239
y sus respectivos borradores en 04_borradores, aprovisionar staging en 05_historias/_validadas_funcional/
y actualizar la matriz de dominio matriz_fija.csv.
Sin dependencias externas (usa librería estándar de Python).
"""
import os
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRAFTS_DIR = os.path.join(ROOT, '04_borradores')
STORIES_DIR = os.path.join(ROOT, '05_historias')
STAGING_DIR = os.path.join(STORIES_DIR, '_validadas_funcional')
MATRIZ_FIJA = os.path.join(ROOT, '02_contexto', 'matrices', 'matriz_fija.csv')
RN_FIJA_PATH = os.path.join(ROOT, '01_glosario', 'reglas_negocio', 'fija.md')

TARGET_IDS = [f'HU-FIJ-{i}' for i in range(222, 240)]
TODAY = '2026-10-20'


def parse_simple_frontmatter(content):
    """Devuelve (dict_data, body, raw_lines) o (None, content, None)."""
    lines = content.splitlines(keepends=True)
    if not lines or lines[0].strip() != '---':
        return None, content, None
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            end_idx = i
            break
    if end_idx is None:
        return None, content, None
    
    fm_lines = lines[1:end_idx]
    body = ''.join(lines[end_idx + 1:])
    data = {}
    current_key = None
    
    for l in fm_lines:
        line_str = l.strip()
        if not line_str or line_str.startswith('#'):
            continue
        if ':' in line_str and not line_str.startswith('-'):
            parts = line_str.split(':', 1)
            key = parts[0].strip()
            val = parts[1].strip()
            if val == '' or val == '[]':
                data[key] = []
                current_key = key
            else:
                data[key] = val.strip('"\'')
                current_key = None
        elif line_str.startswith('-') and current_key:
            item = line_str.lstrip('-').strip().strip('"\'')
            if isinstance(data.get(current_key), list):
                data[current_key].append(item)
                
    return data, body, lines[1:end_idx]


def update_or_add_fm(content, new_fields, is_functional=False, is_technical=False, fallback_meta=None):
    """Actualiza o crea el frontmatter YAML."""
    fm, body, raw_lines = parse_simple_frontmatter(content)
    if fm is not None:
        lines = content.splitlines(keepends=True)
        end_idx = None
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                end_idx = i
                break
        
        fm_lines = lines[1:end_idx]
        new_fm_lines = []
        status_updated = False
        last_updated_updated = False
        
        for l in fm_lines:
            if re.match(r'^\s*status:', l):
                new_fm_lines.append(f"status: {new_fields['status']}\n")
                status_updated = True
            elif re.match(r'^\s*last_updated:', l):
                new_fm_lines.append(f"last_updated: {new_fields.get('last_updated', TODAY)}\n")
                last_updated_updated = True
            else:
                new_fm_lines.append(l)
                
        if not status_updated:
            new_fm_lines.append(f"status: {new_fields['status']}\n")
        if not last_updated_updated and 'last_updated' in new_fields:
            new_fm_lines.append(f"last_updated: {new_fields['last_updated']}\n")
            
        new_content = ''.join([lines[0]] + new_fm_lines + lines[end_idx:])
        return new_content
    else:
        # No tiene frontmatter, construir uno nuevo basado en fallback_meta
        meta = fallback_meta or {}
        hid = meta.get('id', '')
        title = meta.get('title', '')
        if is_functional:
            clean_title = re.sub(r'^(Especificación Funcional:\s*)+', '', title)
            doc_title = f"Especificación Funcional: {clean_title}"
        elif is_technical:
            clean_title = re.sub(r'^(Especificación Técnica:\s*)+', '', title)
            doc_title = f"Especificación Técnica: {clean_title}"
        else:
            doc_title = title
            
        epic = meta.get('epic', 'HL-133')
        domain = meta.get('domain', 'fija')
        bc = meta.get('bounded_context', 'obras_publicas')
        prio = meta.get('priority', 'High')
        rules = meta.get('applicable_business_rules', [])
        
        fm_str = "---\n"
        fm_str += f"id: {hid}\n"
        fm_str += f'title: "{doc_title}"\n'
        fm_str += f'epic: "{epic}"\n'
        fm_str += f"domain: {domain}\n"
        fm_str += f"bounded_context: {bc}\n"
        if is_functional and rules:
            fm_str += "applicable_business_rules:\n"
            for r in rules:
                fm_str += f"  - {r}\n"
        fm_str += f"status: {new_fields['status']}\n"
        fm_str += f"priority: {prio}\n"
        fm_str += f"last_updated: {new_fields.get('last_updated', TODAY)}\n"
        fm_str += "---\n\n"
        
        return fm_str + content.lstrip()


def sync_draft(hid):
    path = os.path.join(DRAFTS_DIR, hid, f"{hid}-input.md")
    if not os.path.exists(path):
        print(f"⚠️ [Draft] No existe {path}")
        return False
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Actualizar YAML frontmatter
    content = update_or_add_fm(content, {'status': 'Validado_Funcional'})

    # Actualizar estado en cabecera si existe
    content = re.sub(
        r'> \*\*Estado:\*\* [^\n\r]+',
        r'> **Estado:** Validado Funcional',
        content
    )
    content = re.sub(
        r'> \*\*Estado del Documento:\*\* [^\n\r]+',
        r'> **Estado del Documento:** Validado Funcional',
        content
    )

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ [Draft] Actualizado a Validado_Funcional: {hid}")
    return True


def get_story_meta(hid):
    path = os.path.join(STORIES_DIR, hid, f"{hid}.md")
    if not os.path.exists(path):
        return {}
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    fm, _, _ = parse_simple_frontmatter(content)
    return fm or {}


def sync_unified_story(hid):
    path = os.path.join(STORIES_DIR, hid, f"{hid}.md")
    if not os.path.exists(path):
        return False
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    content = update_or_add_fm(content, {
        'status': 'Validado_Funcional',
        'last_updated': TODAY
    })

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return True


def sync_functional_spec(hid, meta):
    path = os.path.join(STORIES_DIR, hid, f"{hid}-funcional.md")
    if not os.path.exists(path):
        return False
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    content = update_or_add_fm(content, {
        'status': 'Validado_Funcional',
        'last_updated': TODAY
    }, is_functional=True, fallback_meta=meta)

    # Actualizar bloque de metadata narrativa en cabecera
    if re.search(r'> \*\*Estado:\*\*', content):
        content = re.sub(
            r'> \*\*Estado:\*\* [^\n\r]+',
            r'> **Estado:** Validado Funcional (Listo para Revisión Integratel)',
            content
        )
    else:
        # Insertar después del primer H1 y blockquotes
        first_h1 = re.search(r'(# HU-FIJ-\d+ [^\n\r]+)\n+', content)
        if first_h1:
            h1_end = first_h1.end()
            bq_match = re.search(r'(> [^\n\r]+\n)+', content[h1_end:])
            if bq_match:
                end_bq = h1_end + bq_match.end()
                insert_str = f"> **Estado:** Validado Funcional (Listo para Revisión Integratel)  \n> **Última Actualización:** {TODAY}  \n"
                if "Listo para Revisión Integratel" not in content[:end_bq]:
                    content = content[:end_bq] + insert_str + content[end_bq:]

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return True


def sync_technical_spec(hid, meta):
    path = os.path.join(STORIES_DIR, hid, f"{hid}-tecnica.md")
    if not os.path.exists(path):
        return False
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    content = update_or_add_fm(content, {
        'status': 'Validado_Funcional',
        'last_updated': TODAY
    }, is_technical=True, fallback_meta=meta)

    # Actualizar bloque de metadata narrativa en cabecera
    if re.search(r'> \*\*Estado:\*\*', content):
        content = re.sub(
            r'> \*\*Estado:\*\* [^\n\r]+',
            r'> **Estado:** Validado Funcional',
            content
        )

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return True


def sync_functional_html(hid):
    path = os.path.join(STORIES_DIR, hid, f"{hid}-funcional.html")
    if not os.path.exists(path):
        return False
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    badge_html = '<span class="inline-flex items-center px-2.5 py-1 rounded-md text-xs font-semibold bg-emerald-100 text-emerald-800">Validado Funcional</span>'
    
    # Reemplazar badge en lista de badges de la tarjeta principal
    content = re.sub(
        r'<span class="px-2\.5 py-1 rounded-md text-xs font-semibold bg-[a-z]+-100 text-[a-z]+-700">Estado:\s*[^<]+</span>',
        f'<span class="px-2.5 py-1 rounded-md text-xs font-semibold bg-emerald-100 text-emerald-800">Estado: Validado Funcional</span>',
        content
    )
    # Reemplazar badges tipo 'Generado' o 'DoR_Ready' o 'Draft'
    content = re.sub(
        r'<span class="inline-flex items-center px-2\.5 py-1 rounded-md text-xs font-semibold bg-blue-100 text-blue-800">Generado</span>',
        badge_html,
        content
    )
    content = re.sub(
        r'<span class="inline-flex items-center px-2\.5 py-1 rounded-md text-xs font-semibold bg-blue-100 text-blue-700">DoR_Ready</span>',
        badge_html,
        content
    )

    # Asegurar que en el header superior se muestre el badge
    if 'Validado Funcional' not in content:
        content = re.sub(
            r'(<span class="inline-flex items-center px-2\.5 py-1 rounded-md text-xs font-semibold bg-[^"]+">[^<]+</span>)',
            r'\1\n        ' + badge_html,
            content,
            count=1
        )

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return True


def provision_staging(hid):
    src_dir = os.path.join(STORIES_DIR, hid)
    dst_dir = os.path.join(STAGING_DIR, hid)
    os.makedirs(dst_dir, exist_ok=True)

    f_md = os.path.join(src_dir, f"{hid}-funcional.md")
    f_html = os.path.join(src_dir, f"{hid}-funcional.html")
    dst_md = os.path.join(dst_dir, f"{hid}-funcional.md")
    dst_html = os.path.join(dst_dir, f"{hid}-funcional.html")

    if os.path.exists(f_md):
        shutil.copy2(f_md, dst_md)
    if os.path.exists(f_html):
        shutil.copy2(f_html, dst_html)

    # assets si existen
    src_assets = os.path.join(src_dir, 'assets')
    dst_assets = os.path.join(dst_dir, 'assets')
    if os.path.exists(src_assets) and os.listdir(src_assets):
        os.makedirs(dst_assets, exist_ok=True)
        for item in os.listdir(src_assets):
            s = os.path.join(src_assets, item)
            d = os.path.join(dst_assets, item)
            if os.path.isfile(s):
                shutil.copy2(s, d)
    print(f"📦 [Staging] Aprovisionado en _validadas_funcional/{hid}")


def update_matriz_fija():
    if not os.path.exists(MATRIZ_FIJA):
        print(f"⚠️ No existe matriz {MATRIZ_FIJA}")
        return

    with open(MATRIZ_FIJA, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    new_lines = []
    updated_count = 0
    for line in lines:
        for hid in TARGET_IDS:
            if f",{hid}," in line or line.startswith(f"{hid},"):
                # Column 10 (0-indexed: 11th column) is "Estado documentación"
                parts = line.split(',')
                if len(parts) >= 11:
                    if parts[10] != 'Validado Funcional':
                        parts[10] = 'Validado Funcional'
                        line = ','.join(parts)
                        updated_count += 1
                break
        new_lines.append(line)

    with open(MATRIZ_FIJA, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print(f"📊 [Matriz Fija] Actualizadas {updated_count} filas a 'Validado Funcional'.")


def append_op_rules_if_missing():
    if not os.path.exists(RN_FIJA_PATH):
        return
    with open(RN_FIJA_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    rules_to_add = []
    
    if 'RN-FIJ-OP-01' not in content:
        rules_to_add.append("""
### `RN-FIJ-OP-01`: Consistencia Territorial de Contrata en Ruta Estándar de Obras Públicas
* **Descripción:** En la ruta estándar `/getRegItemOp`, al procesar un nuevo Itemplan Hijo de Obra Pública, la Empresa Colaboradora (EECC) resuelta geoespacialmente por coordenadas debe ser estrictamente idéntica a la EECC titular del ItemPlan Madre asociado (`eecc_hijo == eecc_madre`). Si se detecta discrepancia territorial, el sistema bloquea preventivamente el registro desplegando la alerta `MSG-FIJ-702` ("La EECC no coincide con la del Itemplan Madre").
* **Tipo:** Control Bloqueante de Consistencia Territorial.
* **Mensaje:** `MSG-FIJ-702`.
""")

    if 'RN-FIJ-OP-02' not in content:
        rules_to_add.append("""
### `RN-FIJ-OP-02`: Excepción de Asignación Libre de Contrata en Ruta Sin Restricción de Zona
* **Descripción:** En la ruta operativa sin restricción territorial `/getRegItemOp?zona=true` (habilitada bajo permiso específico `423`), la validación bloqueante de concordancia territorial de contrata queda desactivada. El sistema renderiza un selector interactivo libre (`cboEmpresaColaboradora`), facultando al gestor autorizado a seleccionar manualmente cualquier EECC activa del catálogo corporativo.
* **Tipo:** Regla de Excepción Operativa / Flexibilidad Territorial.
* **Mensaje:** `MSG-FIJ-037`.
""")

    if 'RN-FIJ-OP-03' not in content:
        rules_to_add.append("""
### `RN-FIJ-OP-03`: Validación Bloqueante de Cronograma No Retroactivo
* **Descripción:** La `FECHA DE INICIO` programada para el nuevo Itemplan Hijo debe ser estrictamente mayor o igual que la fecha actual del sistema (`fechaInicio >= fechaActual`). Si el usuario ingresa una fecha pretérita o anterior al día en curso, el sistema interrumpe el procesamiento transaccional emitiendo el mensaje bloqueante `MSG-FIJ-701` ("Verificar la fecha ingresada, no puede ser anterior a la actual").
* **Tipo:** Control Bloqueante de Calidad de Datos / Cronograma.
* **Mensaje:** `MSG-FIJ-701`.
""")

    if 'RN-FIJ-OP-04' not in content:
        rules_to_add.append("""
### `RN-FIJ-OP-04`: Estructura Canónica, Estado Inicial y Pase Automático a DISEÑO
* **Descripción:** Al persistir un nuevo Itemplan Hijo de Obra Pública, el sistema autogenera un código unívoco de 10 dígitos precedido por la fase anual activa (`[FASE]-[10 DÍGITOS]`). La persistencia transaccional se ejecuta en dos etapas inmediatas: nace formalmente en estado `PRE-REGISTRO` y transiciona de manera automática y desatendida al estado `DISEÑO`, desplegando la confirmación modal con check verde y conteo exitoso `MSG-FIJ-703`.
* **Tipo:** Ciclo de Vida de Estados / Automatización Transaccional.
* **Mensaje:** `MSG-FIJ-703`.
""")

    if 'RN-FIJ-OP-05' not in content:
        rules_to_add.append("""
### `RN-FIJ-OP-05`: Filtrado Exclusivo de ItemPlan Madre Elegibles en Selector de Registro
* **Descripción:** En el formulario de alta de Obras Públicas, el selector reactivo de expedientes macro (`cboItemplanMadre`) lista única y exclusivamente los ItemPlan Madre que cumplan simultáneamente con tres condiciones bloqueantes: (1) Pertenecer al mismo subproyecto seleccionado (`subproyecto_id == subproyecto_seleccionado`), (2) Encontrarse en estado operativo activo (`estado != 'CANCELADO'`), y (3) No registrar certificación final (`estado != 'CERTIFICADO'`).
* **Tipo:** Filtro de Integridad de Catálogo y Dependencia Jerárquica.
* **Mensaje:** `MSG-FIJ-007`.
""")

    if rules_to_add:
        content = content.rstrip() + "\n\n" + "\n".join(rules_to_add) + "\n"
        with open(RN_FIJA_PATH, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"📖 [Reglas Negocio] Agregadas {len(rules_to_add)} reglas RN-FIJ-OP-01..05 a fija.md.")


def main():
    print("🚀 Iniciando proceso de sincronización masiva para HU-FIJ-222..239...")
    append_op_rules_if_missing()

    for hid in TARGET_IDS:
        print(f"\n--- Procesando {hid} ---")
        meta = get_story_meta(hid)
        sync_draft(hid)
        sync_unified_story(hid)
        sync_functional_spec(hid, meta)
        sync_technical_spec(hid, meta)
        sync_functional_html(hid)
        provision_staging(hid)

    update_matriz_fija()
    print("\n🏁 Proceso de sincronización completado exitosamente.")


if __name__ == '__main__':
    main()
