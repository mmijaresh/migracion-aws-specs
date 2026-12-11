#!/usr/bin/env python3
"""Validación de Historias de Usuario (05_historias)
Comprueba:
 - Que cada .md tenga frontmatter con campo 'domain'
 - Que el 'id' cumpla formato HU-[DOMINIO]-NNN
 - Que cada RN listado en 'applicable_business_rules' exista en los archivos bajo 01_glosario/reglas_negocio/

Uso:
    python scripts/validate_hus.py

Requiere: pyyaml (recomendado). Si no está, el script intentará usar un parser simple.
"""
import os
import re
import sys
from glob import glob

ROOT = os.path.dirname(os.path.dirname(__file__))
HUS_DIR = os.path.join(ROOT, '05_historias')
RN_DIR = os.path.join(ROOT, '01_glosario', 'reglas_negocio')

ID_RE = re.compile(r'^HU-[A-Z]+-\d{3,}$')
ALLOWED_DOMAINS = {'sites_inventory', 'fija', 'mas_despliegue', 'pangeaco', 'ticketera', 'usuarios'}

try:
    import yaml
    has_yaml = True
except Exception:
    has_yaml = False


def read_frontmatter(path):
    """Extrae y parsea frontmatter YAML de un archivo Markdown.
    Devuelve diccionario (o None si no hay frontmatter).
    """
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()
    if len(lines) < 3 or lines[0].strip() != '---':
        return None
    # find closing ---
    try:
        end = lines[1:].index('---') + 1
    except ValueError:
        return None
    fm_lines = lines[1:end]
    fm_text = '\n'.join(fm_lines)
    if has_yaml:
        try:
            data = yaml.safe_load(fm_text)
            return data if isinstance(data, dict) else {}
        except Exception:
            # fall through to simple parser
            pass
    # simple parser: very limited, handles lists and simple scalars
    data = {}
    key = None
    for line in fm_lines:
        if re.match(r'^\s*#', line):
            continue
        if ':' in line and not line.strip().startswith('-'):
            parts = line.split(':',1)
            key = parts[0].strip()
            val = parts[1].strip()
            if val == '':
                # expect list
                data[key] = []
            else:
                # remove surrounding quotes
                val = val.strip().strip('"').strip("'")
                data[key] = val
        elif line.strip().startswith('-') and key:
            item = line.strip().lstrip('-').strip()
            data.setdefault(key, []).append(item)
    return data


def load_all_rn_codes():
    """Lee todos los archivos RN en RN_DIR y devuelve un set de códigos RN encontrados."""
    codes = set()
    for fp in glob(os.path.join(RN_DIR, '*.md')):
        try:
            with open(fp, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception:
            continue
        # buscar patrones RN-XXX-###, RN-GLO-### y códigos sub-clasificados (ej. RN-FIJ-OP-01)
        found = re.findall(r"(RN-[A-Z0-9]+(?:-[A-Z0-9]+)*)", text)
        for c in found:
            codes.add(c)
    return codes


def main():
    errors = []
    rn_codes = load_all_rn_codes()
    if not rn_codes:
        print('Advertencia: no se encontraron códigos RN en', RN_DIR)
    # recorrer HUs
    for md in glob(os.path.join(HUS_DIR, '**', '*.md'), recursive=True):
        if 'assets' in md.split(os.sep):
            continue
        fm = read_frontmatter(md)
        rel = os.path.relpath(md, ROOT)
        if fm is None:
            errors.append(f"{rel}: falta frontmatter YAML")
            continue
        # domain
        domain = fm.get('domain')
        if not domain:
            errors.append(f"{rel}: campo 'domain' faltante en frontmatter")
        else:
            if isinstance(domain, str):
                domval = domain.strip()
            else:
                domval = str(domain)
            if domval not in ALLOWED_DOMAINS:
                errors.append(f"{rel}: domain='{domval}' no está en la lista permitida {sorted(ALLOWED_DOMAINS)}")
        # id
        hid = fm.get('id')
        if not hid:
            errors.append(f"{rel}: campo 'id' faltante en frontmatter")
        else:
            if not ID_RE.match(hid):
                errors.append(f"{rel}: id='{hid}' no cumple patrón HU-[DOM]-NNN")
        # applicable_business_rules
        abr = fm.get('applicable_business_rules') or []
        if isinstance(abr, str):
            abr = [abr]
        for code in abr:
            code = code.strip()
            if code and code not in rn_codes:
                errors.append(f"{rel}: regla aplicable '{code}' no encontrada en {RN_DIR}")
    # report
    if errors:
        print('VALIDATION ERRORS FOUND:')
        for e in errors:
            print(' -', e)
        sys.exit(2)
    else:
        print('OK: Todas las historias contienen domain y las reglas aplicables existen (si están referenciadas).')

if __name__ == '__main__':
    main()

