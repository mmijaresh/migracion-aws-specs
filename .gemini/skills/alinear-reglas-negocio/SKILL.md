---
name: alinear-reglas-negocio
description: Activar cuando el usuario solicite revisar, alinear, sincronizar o centralizar las reglas de negocio dictaminadas en los borradores de historias de usuario (04_borradores/) hacia el catálogo oficial del dominio en 01_glosario/reglas_negocio/<dominio>.md, detectando reglas huérfanas y manteniendo la Verdad Universal (SSOT).
---

# Habilidad: Alineación y Centralización de Reglas de Negocio (Docs-as-Code)

Esta habilidad permite al agente de IA auditar, comparar, centralizar y sincronizar las reglas de negocio dictaminadas en los borradores funcionales (`04_borradores/<codigo>/<codigo>-input.md`) directamente contra la **Fuente Única de Verdad (SSOT)** en `01_glosario/reglas_negocio/<dominio>.md`.

---

## 🛑 1. Principio de Verdad Universal (SSOT)

1. 🏛️ **Centralización Obligatoria por Dominio:** Toda regla de negocio del sistema **DEBE** residir exclusivamente dentro del archivo Markdown de su Bounded Context en `01_glosario/reglas_negocio/<dominio>.md` (o `01_glosario/reglas_negocio/globales.md` si es transversal).
2. 🚫 **Cero Reglas Huérfanas:** Ninguna regla de negocio dictaminada en una historia o borrador puede quedar aislada en `04_borradores/`. Toda regla detectada debe ser centralizada en el glosario de su dominio.
3. 🔄 **Alineación Bidireccional:**
   - Si la regla en el borrador es **nueva / huérfana**: Se inserta formalmente en `01_glosario/reglas_negocio/<dominio>.md`.
   - Si la regla en el borrador **ya existe o es homóloga**: Se actualiza el borrador para que referencie el código oficial del SSOT, evitando duplicidades.

---

## 🔄 2. Flujo de Ejecución para el Agente

Cuando se solicite alinear o sincronizar reglas de negocio:

### Paso 1: Ingesta del Borrador y Lectura de Reglas Declaradas
1. Lee el archivo borrador (`04_borradores/<codigo>/<codigo>-input.md`) utilizando `view_file`.
2. Identifica el **dominio** de la historia (`domain` en frontmatter o inferido: `fija`, `sites_inventory`, `usuarios`, `mas_despliegue`, `pangeaco`, `ticketera`).
3. Extrae todas las reglas declaradas en la **Sección 4 (Reglas de Negocio y Validaciones Aplicables)**:
   - Código declarado (ej: `RN-SIT-004`, `RN-01`, etc.).
   - Nombre de la regla.
   - Condición funcional / descripción.

### Paso 2: Consulta del Catálogo Oficial del Dominio
1. Lee el archivo oficial del dominio: `01_glosario/reglas_negocio/<dominio>.md` y `01_glosario/reglas_negocio/globales.md`.
2. Parsea todas las reglas oficiales existentes (`### RN-[DOM]-XXX: ...`).

### Paso 3: Evaluación y Cruce Semántico
Para cada regla declarada en el borrador:
* **Caso A (Regla ya existente en el SSOT):**
  - Si el código y contenido ya existen en `01_glosario/reglas_negocio/<dominio>.md`, verifica que el nombre y descripción en la tabla del borrador coincidan con la versión oficial.
  - Si el borrador utilizó un código provisional (ej. `RN-01`, `RN-SIT-008`), reemplaza el código en la tabla del borrador por el código oficial del SSOT (`RN-[DOM]-XXX`).
* **Caso B (Regla Huérfana / Nueva dictaminada en el borrador):**
  - Si la regla representa una nueva restricción o comportamiento de negocio y **NO** existe en `01_glosario/reglas_negocio/<dominio>.md`:
    1. Determina el código correlativo oficial correspondiente (`RN-[DOM]-XXX`).
    2. Procede al **Paso 4** para insertarla en el catálogo del dominio.

### Paso 4: Centralización en el Glosario de Dominio (`01_glosario/reglas_negocio/`)
1. Abre `01_glosario/reglas_negocio/<dominio>.md` y localiza la sección correspondiente (ej. *Reglas Generales*, *Reglas de Flujo*, etc.).
2. Utiliza `replace_file_content` para insertar la nueva regla con la estructura oficial:
   ```markdown
   ### `RN-[DOM]-XXX`: [Nombre Oficial de la Regla]
   * **Descripción:** [Condición funcional detallada de la regla].
   * **Tipo:** [Bloqueante funcional / Validación documental / Transición de Estado / Seguridad].
   * **Mensaje:** `MSG-[DOM]-XXX` (o `MSG-ERR-XXX`).
   ```

### Paso 5: Sincronización y Limpieza en el Borrador (`04_borradores/`)
1. Actualiza la tabla de la Sección 4 del borrador (`04_borradores/<codigo>/<codigo>-input.md`) asegurando que:
   - El código apunte al ID oficial recién centralizado (`RN-[DOM]-XXX`).
   - El nombre de la regla coincida con el glosario.
   - Se marque el estado como validado/catalogado (`✅ Validado y catalogado en SSOT`).

---

## 📋 3. Catálogo de Prefijos Oficiales por Dominio

| Dominio | Archivo SSOT | Prefijo Oficial de Reglas | Prefijo Oficial de Mensajes |
| :--- | :--- | :--- | :--- |
| **Red Fija** | `01_glosario/reglas_negocio/fija.md` | `RN-FIJ-XXX` | `MSG-FIJ-XXX` |
| **Sites Inventory** | `01_glosario/reglas_negocio/sites_inventory.md` | `RN-SIT-XXX` | `MSG-SIT-XXX` / `MSG-ERR-XXX` |
| **Usuarios y RBAC** | `01_glosario/reglas_negocio/usuarios.md` | `RN-USR-XXX` | `MSG-USR-XXX` |
| **Más Despliegue** | `01_glosario/reglas_negocio/mas_despliegue.md` | `RN-MAS-XXX` | `MSG-MAS-XXX` |
| **PangeaCo** | `01_glosario/reglas_negocio/pangeaco.md` | `RN-PAN-XXX` | `MSG-PAN-XXX` |
| **Ticketera** | `01_glosario/reglas_negocio/ticketera.md` | `RN-TCK-XXX` | `MSG-TCK-XXX` |
| **Transversales** | `01_glosario/reglas_negocio/globales.md` | `RN-GLO-XXX` | `MSG-GLO-XXX` |

---

## 📢 4. Notificación al Usuario

Al finalizar la alineación, informa:
1. **Reglas Centralizadas:** Reglas huérfanas que fueron extraídas del borrador e insertadas en `01_glosario/reglas_negocio/<dominio>.md`.
2. **Reglas Homologadas:** Referencias corregidas en el borrador para apuntar al SSOT oficial.
3. **Enlaces Directos:** Vínculos a los archivos modificados en Markdown puro.
