---
name: sincronizar-historias-funcionales
description: Activar cuando el usuario solicite sincronizar, promover o registrar historias de usuario como revisadas o validadas por el funcional ("revisado funcional", "validado funcional", unitario, rango, lista o lote). Valida los borradores en 04_borradores/, verifica contra 05_historias/, actualiza el status a Validado_Funcional y aprovisiona/sobrescribe la copia de historias funcionales en 05_historias/_validadas_funcional/ listas para revisión por el equipo de Integratel.
---

# Habilidad: Sincronización y Promoción de Historias Funcionales Validadas (Docs-as-Code)

Esta habilidad orquesta el **Quality Gate de Validación Funcional**. Permite al agente de IA verificar los borradores funcionales (`04_borradores/<codigo>/<codigo>-input.md`) marcados como validados por el analista funcional de negocio, contrastarlos con las suites generadas en `05_historias/<codigo>/`, sincronizar de forma atómica su estado a `status: Validado_Funcional` y aprovisionar (o sobrescribir) una subcarpeta dedicada en `05_historias/_validadas_funcional/<codigo>/` con la especificación funcional, su visor interactivo y evidencias (`assets/`), dejándolas listas para la revisión y aprobación posterior del equipo de Integratel.

---

## 🧭 1. Cuándo Ejecutar Esta Habilidad (Patrones de Invocación)

El agente debe activar esta habilidad ante cualquiera de los siguientes patrones de lenguaje natural del usuario:

1. **Invocación Unitaria (Single Item):**
   - *"El borrador [HU-XXX] revisado funcional"*
   - *"Borrador [HU-XXX] validado funcional"*
   - *"Sincronizar [HU-XXX] a validado funcional"*
2. **Invocación por Rango (Range Expansion):**
   - *"Borradores [HU-XXX-001] a [HU-XXX-005] revisado funcional"*
   - *"Validar funcional del [HU-XXX-001] al [HU-XXX-010]"*
   - *(El agente expande automáticamente el rango con padding numérico de tres dígitos: 001, 002, 003, ...)*
3. **Invocación por Lista Explícita (Comma-separated List):**
   - *"Borradores [HU-XXX-001], [HU-XXX-003], [HU-XXX-005] revisado funcional"*
   - *"Sincronizar validados funcional: HU-SIT-001, HU-SIT-002"*
4. **Invocación Global / Lote (Batch Scan):**
   - *"Revisado funcional"*
   - *"Sincronizar revisados funcional"*
   - *"Promover historias validadas"*
   - *(El agente audita automáticamente toda la carpeta `04_borradores/` en busca de borradores aptos)*

---

## 🛑 2. Reglas de Oro, Precondiciones y Poka-Yoke

Para asegurar consistencia total e integridad en el repositorio:

1. 🏷️ **Estado Oficial Único:** El estado oficial que gobierna este gate es `Validado_Funcional` (en YAML Frontmatter: `status: Validado_Funcional`).
2. 🛡️ **Precondición en Borradores (`04_borradores/`):**
   - El archivo `04_borradores/<codigo>/<codigo>-input.md` debe tener en su Frontmatter `status: Validado_Funcional`.
   - Si un borrador tiene `status: Draft` o `status: DoR_Draft`, la skill **NO** lo promueve y advierte al usuario: *"El borrador <codigo> figura en estado Draft. El analista funcional debe cambiar el status a Validado_Funcional tras su revisión antes de promoverlo"*.
3. 📦 **Precondición de Generación Previa (`05_historias/`):**
   - Para que una historia pueda ser promovida a staging, su suite base debe existir en `05_historias/<codigo>/`.
   - Si no existe, se notifica: *"No se encontró la suite en 05_historias/<codigo>/. Debe ejecutarse primero la skill generar-historia-usuario"*.
4. 🔄 **Política de Sobrescritura (Chancado) vs. Idempotencia:**
   - **Caso Re-generación / Modificación:** Si una historia ya existía en staging (`05_historias/_validadas_funcional/<codigo>/`), pero el borrador fue corregido y la historia fue vuelta a generar con `generar-historia-usuario`, la skill **DEBE sobrescribir (chancar)** la subcarpeta de staging con la nueva versión funcional validada.
   - **Caso Idempotente:** Si tanto el borrador como la historia en `05_historias/` ya tienen `status: Validado_Funcional` y el contenido en staging coincide exactamente (cero diferencias/diff), la historia se clasifica como **Omitida por Idempotencia**.
5. 📂 **Aislamiento en Staging:** Toda historia promovida reside en su subcarpeta dedicada `05_historias/_validadas_funcional/<codigo>/`, conteniendo exclusivamente:
   - `<codigo>-funcional.md`
   - `<codigo>-funcional.html`
   - Carpeta `assets/` (copia de imágenes y evidencias locales de la historia).

---

## 🔄 3. Algoritmo de Ejecución Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio Sincronización"]) --> Scope["1. Parsear Comando del Usuario<br>(Unitario, Rango, Lista o Lote)"]
    Scope --> ScanDrafts["2. Inspeccionar 04_borradores/<br>Extraer status YAML de cada -input.md"]
    ScanDrafts --> CheckDraftStatus{"¿status ==<br>'Validado_Funcional'?"}
    
    CheckDraftStatus -- NO --> SkipDraft["⚠️ Reportar: Borrador aún en Draft<br>(No apto para promover)"]
    CheckDraftStatus -- SÍ --> CheckSuite{"¿Existe suite en<br>05_historias/ID/?"}
    
    CheckSuite -- NO --> ErrorGen["❌ Reportar: Suite no generada.<br>Ejecutar generar-historia-usuario primero"]
    CheckSuite -- SÍ --> CheckDrift{"¿Requiere Sincronización?<br>(Comando explícito, status != Validado_Funcional<br>o diff de contenido contra staging)"}
    
    CheckDrift -- NO --> SkipIdempotent["⏩ Omitir por Idempotencia<br>(Ya sincronizado y sin cambios)"]
    CheckDrift -- SÍ --> UpdateStory["3. Actualizar status en 05_historias/ID/<br>status: Validado_Funcional<br>last_updated: fecha_actual"]
    
    UpdateStory --> ProvisionStaging["4. Aprovisionar Staging<br>05_historias/_validadas_funcional/ID/<br>(Limpiar y copiar -funcional.md, .html y assets/)"]
    ProvisionStaging --> UpdateMatrix["5. Actualizar matriz_dominio.csv<br>Estado documentación: Validado Funcional"]
    UpdateMatrix --> Report["6. Generar Tabla Resumen de Auditoría"]
    
    SkipDraft --> Report
    ErrorGen --> Report
    SkipIdempotent --> Report
    Report --> Fin(["🔴 Fin"])
```

### Paso 1: Parsear el Scope de Ejecución
1. Determinar los identificadores (`ID`) a evaluar:
   - Si el usuario indicó un código único (ej: `HU-SIT-001`): `scope = [HU-SIT-001]`.
   - Si indicó un rango (ej: `HU-SIT-001 a HU-SIT-005`): extraer el prefijo (`HU-SIT-`) y expandir los correlativos `001`, `002`, `003`, `004`, `005`.
   - Si indicó una lista (ej: `HU-SIT-001, HU-SIT-004`): tomar la lista explícita.
   - Si indicó `"revisado funcional"` (sin IDs): listar todos los subdirectorios en `04_borradores/` (excluyendo archivos ocultos o no carpetas).

### Paso 2: Evaluación del Borrador (`04_borradores/`)
Para cada `<ID>` en el scope:
1. Leer `04_borradores/<ID>/<ID>-input.md` usando `view_file`.
2. Parsear el Frontmatter YAML y extraer:
   - `status`: Verificar si es exactamente `Validado_Funcional`.
   - `domain`: Identificar el Bounded Context (`sites_inventory`, `fija`, `usuarios`, `mas_despliegue`, `pangeaco`, `ticketera`).
3. Si `status != Validado_Funcional`: Marcar como `[Bloqueado: Borrador en status Draft]` y no alterar la historia ni staging.

### Paso 3: Validación Cruzada y Detección de Cambios (Drift Detection)
Para cada `<ID>` con borrador en `Validado_Funcional`:
1. Verificar si existe la carpeta `05_historias/<ID>/`.
   - Si no existe: Marcar como `[Falta Generar Suite]`.
2. Si existe `05_historias/<ID>/`:
   - Leer el frontmatter de `05_historias/<ID>/<ID>.md` y `05_historias/<ID>/<ID>-funcional.md`.
   - Verificar si ya existe `05_historias/_validadas_funcional/<ID>/<ID>-funcional.md`.
   - **Evaluación de necesidad de sincronización / sobrescritura:**
     * **A) Invocación Explícita:** Si el usuario invocó específicamente ese ID o rango $\rightarrow$ **Sincronizar y sobreescribir obligatoriamente** (prioridad de orden humana).
     * **B) Invocación en Lote:** Sincronizar y sobrescribir si:
       - El status en `05_historias/<ID>/` aún es distinto de `Validado_Funcional` (ej: `Generated`, `DoR_Ready`, `Draft`), O
       - La carpeta de staging `05_historias/_validadas_funcional/<ID>/` aún no existe, O
       - El contenido de `05_historias/<ID>/<ID>-funcional.md` difiere del archivo en staging (se detectó re-generación con cambios).
     * **C) Idempotencia:** Si el status en `05_historias/` ya es `Validado_Funcional`, staging ya existe y el contenido de la especificación funcional es idéntico $\rightarrow$ Marcar como `[Omitido: Idempotente]`.

### Paso 4: Propagación de Estado en la Historia (`05_historias/<ID>/`)
Para las historias que requieren sincronización:
1. En `05_historias/<ID>/<ID>.md`:
   - Actualizar Frontmatter YAML: `status: Validado_Funcional`.
2. En `05_historias/<ID>/<ID>-funcional.md`:
   - Actualizar Frontmatter YAML: `status: Validado_Funcional`.
   - Actualizar campo `last_updated: <YYYY-MM-DD>` con la fecha actual.
3. En `05_historias/<ID>/<ID>-tecnica.md`:
   - Actualizar Frontmatter YAML: `status: Validado_Funcional`.
4. En el visor interactivo `05_historias/<ID>/<ID>-funcional.html`:
   - Actualizar el badge superior a:
     ```html
     <span class="inline-flex items-center px-2.5 py-1 rounded-md text-xs font-semibold bg-emerald-100 text-emerald-800">Validado Funcional</span>
     ```

### Paso 5: Aprovisionamiento y Sobrescritura en Staging (`05_historias/_validadas_funcional/`)
1. Comprobar si existe la carpeta principal `05_historias/_validadas_funcional/`; si no existe, crearla.
2. Comprobar si existe la subcarpeta específica `05_historias/_validadas_funcional/<ID>/`.
   - Si ya existía (casuística de re-validación/re-generación): vaciar o sobrescribir de forma limpia sus archivos.
3. Copiar atómicamente desde `05_historias/<ID>/` hacia `05_historias/_validadas_funcional/<ID>/`:
   - `<ID>-funcional.md`
   - `<ID>-funcional.html`
   - Subcarpeta `assets/` (si contiene imágenes o evidencias).

### Paso 6: Actualización de Matrices por Dominio (Anti-Conflictos Git)
1. Localizar la matriz dedicada del dominio: `02_contexto/matrices/matriz_<dominio>.csv`.
2. Ubicar la fila correspondiente al `ID` de la historia.
3. Actualizar la columna `Estado documentación` con el valor: `Validado Funcional`.
4. **Preservar estrictamente el orden de filas e índices** para cumplir con la Regla de Oro 9 de `AGENTS.md`.

### Paso 7: Reporte de Ejecución y Auditoría al Usuario
Presentar una tabla markdown clara con el balance de la operación:

```markdown
### 📋 Balance de Sincronización Funcional (Staging Integratel)

| ID Historia | Dominio | Estado Borrador | Acción Ejecutada | Detalle / Destino |
| :--- | :--- | :---: | :---: | :--- |
| `HU-SIT-001` | sites_inventory | `Validado_Funcional` | 🟢 **Promovido a Staging** | Primera validación. Copiado a `_validadas_funcional/HU-SIT-001/` |
| `HU-SIT-002` | sites_inventory | `Validado_Funcional` | 🔄 **Re-sincronizado (Chancado)** | Se detectó re-generación con cambios. Staging actualizado. |
| `HU-SIT-003` | sites_inventory | `Validado_Funcional` | ⏩ **Omitido (Idempotente)** | Staging ya sincronizado y sin diferencias de contenido. |
| `HU-SIT-004` | sites_inventory | `Draft` | ⚠️ **Bloqueado** | Borrador aún en Draft. Requiere validación del funcional. |
| `HU-SIT-005` | sites_inventory | `Validado_Funcional` | ❌ **Pendiente Generar** | Borrador validado pero suite no existe en `05_historias/`. |
```

---

## 📂 4. Estructura Resultante en el Repositorio

Tras la ejecución, el árbol de carpetas queda estructurado de la siguiente forma:

```text
05_historias/
├── _validadas_funcional/                      # CARPETA CENTRAL STAGING PARA INTEGRATEL
│   ├── HU-SIT-001/                            # Subcarpeta aislada por historia
│   │   ├── HU-SIT-001-funcional.md            # Especificación funcional validada
│   │   ├── HU-SIT-001-funcional.html          # Visor interactivo funcional
│   │   └── assets/                            # Evidencias visuales portables
│   └── HU-USR-005/
│       ├── HU-USR-005-funcional.md
│       ├── HU-USR-005-funcional.html
│       └── assets/
│
├── HU-SIT-001/                                # Suite original completa de la historia
│   ├── HU-SIT-001.md                          # (status: Validado_Funcional)
│   ├── HU-SIT-001-funcional.md                # (status: Validado_Funcional)
│   ├── HU-SIT-001-funcional.html
│   ├── HU-SIT-001-tecnica.md                  # (status: Validado_Funcional)
│   ├── HU-SIT-001-tecnica.html
│   └── assets/
└── ...
```

---

## 🛡️ 5. Manejo de Errores y Casos Límite

1. **Rango Inexistente o Parcial:** Si el usuario pide un rango `HU-SIT-001 a HU-SIT-010` y los borradores `008`, `009` y `010` no existen en `04_borradores/`, la skill procesa los existentes (`001` al `007`) y reporta claramente cuáles no fueron encontrados en el disco.
2. **Imágenes y Enlaces Relativos en Staging:** Al mantener la subcarpeta `<ID>/` y su carpeta `assets/` idéntica a la estructura de origen, todos los enlaces Markdown (`![Evidencia](assets/captura.png)`) funcionan inmediatamente sin enlaces rotos ni dependencias cruzadas.
3. **Revisión Posterior por Integratel:** Cuando el equipo de Integratel revise y dé el visto bueno final a la historia, el estado podrá evolucionar a `Aprobado_Integratel` o `DoR_Ready` según determine el Product Owner sin colisionar con esta skill.
