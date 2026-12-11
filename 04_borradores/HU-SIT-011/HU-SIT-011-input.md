---
id: HU-SIT-011
title: Edición Individual de Código Único para Asociación de Reubicación de Sitio
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-072
  - RN-SIT-073
  - RN-SIT-074
  - RN-SIT-075
  - RN-SIT-076
  - RN-SIT-077
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-24  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada y validada en las especificaciones funcionales y operativas consolidadas.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o puntos que el analista funcional de negocio debe precisar con los usuarios finales.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-011`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras las historias `HU-SIT-001` a `HU-SIT-010`).*
- **Título de la Historia:** Edición Individual de Código Único para Asociación de Reubicación de Sitio  
  *(✅ Título formal alineado con la especificación de negocio y el subflujo de reubicación de infraestructura).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (GESOSIS / HubLean).  
  *(✅ Identificado en el ecosistema operativo de inventario y gestión de sitios móviles).*
- **Módulo Funcional:** Códigos Únicos — Subflujo: Edición y Reubicación de Código Único.  
  *(✅ Módulo y rutas web identificados en la navegación operativa).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Reubicador` o `Administrador` que cuente con las capacidades oficiales `Editar Codigo Unico` y `Editar Codigo Unico Anterior` (`Edit Codigo anterior` — `RN-SIT-077`).  
  *(✅ Roles y capacidades oficiales catalogados en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Acción / Necesidad (Quiero):** Marcar un código único receptor como una reubicación y vincularle mediante búsqueda sensitiva el código único del sitio anterior que está siendo reemplazado.  
  *(✅ Enunciado de usuario y necesidad operativa consolidada).*
- **Valor / Beneficio (Para):** Garantizar la trazabilidad del traslado/sustitución de la infraestructura, asegurando que el código original pase automáticamente a estado Inactivo e Inoperativo, y que ambos sitios mantengan referencia cruzada en sus fichas técnicas sin duplicidad de inventario.  
  *(✅ Beneficio de negocio, consistencia en auditoría y prevención de activos duplicados).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Cuando una estación o sitio celular debe ser reubicado (por vencimiento o disolución de contrato de arrendamiento inmobiliario, replanteo técnico de cobertura, contingencias físicas o cambio de punto de transmisión), se crea o gestiona un nuevo código único (sitio destino o receptor) que asume la operación técnica. Para no duplicar inventario activo ni perder el histórico técnico-contractual de la estación previa, el sistema debe permitir enlazar ambos códigos únicos desde el formulario de edición individual del código receptor, apagando operativamente el sitio de origen de forma automática y marcando la trazabilidad bidireccional de reubicación entre ambas fichas técnicas.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El gestor autenticado con rol `DESPLIEGUE_MOVIL_GESTOR` o `Reubicador` accede a la plataforma Sites Inventory.
  2. Ingresa al módulo **Códigos Únicos**.
  3. Mediante el buscador predictivo o los filtros dinámicos de la grilla principal, localiza el registro del nuevo código único receptor (por ejemplo: `UC00254`) que se encuentra en `Estado Global: Activo` y `Operatividad Global: Operativo`.
  4. En la columna de acciones de la fila, despliega el menú contextual de tres puntos (`...`) y selecciona la opción **"Editar Código"** / **"Editar código único"**.
  5. El sistema valida los permisos RBAC (`RN-SIT-077`) y abre el modal interactivo titulado **"EDITAR CÓDIGO ÚNICO"**.

- **Flujo de Interacción Paso a Paso (✅ Entregado):**  
  1. **Apertura de Modal:** El sistema despliega el modal interactivo `EDITAR CÓDIGO ÚNICO` estructurado con navegación por pestañas (`Resumen`, `Torre`, `Propietario`). Por defecto, se visualiza la pestaña `Resumen`.
  2. **Identificación de Controles:** En la sección `ESTACIÓN GENERAL`, el usuario identifica el toggle switch denominado **"Reubicación"** (que por defecto se encuentra apagado / `OFF`).
  3. **Habilitación de Reubicación (`RN-SIT-072`):** El usuario enciende el switch `Reubicación` (`ON`).
  4. **Despliegue Dinámico del Campo Condicional (`RN-SIT-072`):** Al pasar a `ON`, el sistema despliega de forma dinámica e inmediata el campo selector predictivo **"Código unico (Anterior)"**, el cual adquiere obligatoriedad estricta.
  5. **Búsqueda y Selección del Código Anterior (`RN-SIT-073`, `RN-SIT-074`):**
     - El usuario comienza a escribir caracteres en el selector (ej: `uc00253`).
     - El componente `react-select` ejecuta una búsqueda sensitiva (autocomplete con debounce) consultando el inventario de códigos disponibles.
     - El sistema filtra y excluye automáticamente al propio código en edición (`UC00254`) para prevenir autorreferencia circular (`RN-SIT-073`), así como a códigos ya vinculados como anteriores en reubicaciones previas (`RN-SIT-074`).
     - El usuario hace clic sobre el código anterior coincidente deseado (`UC00253`).
  6. **Disparo de Guardado:** El usuario pulsa el botón primario **"GUARDAR"** ubicado al pie del modal.
  7. **Diálogo de Confirmación (`RN-SIT-075`):** El sistema despliega el diálogo modal de advertencia `MSG-SIT-CNF-004` alertando que la acción cambiará automáticamente el estado del código anterior a Inactivo e Inoperativo. El usuario presiona "Confirmar".

- **Comportamiento Automático del Sistema y Efectos Posteriores (Post-condiciones) (✅ Entregado):**  
  Una vez confirmada la transacción, el backend ejecuta de forma atómica y bidireccional los siguientes impactos (`RN-SIT-075`):
  1. **En el Código Único Receptor / Editado (`UC00254`):**
     - Se consolida como el código vigente que absorbe la reubicación.
     - Mantiene su condición de `Estado Global: Activo` (indicador semáforo verde) y `Operatividad Global: Operativo`.
     - Persiste la referencia de que su código anterior es `UC00253` (`codigo_unico_anterior = 'UC00253'`).
  2. **En el Código Único Anterior Seleccionado (`UC00253`):**
     - Su **Estado Global** pasa automáticamente a **Inactivo** (el switch se apaga y el indicador visual/semáforo cambia a color rojo).
     - Su **Operatividad Global** pasa automáticamente a **Inoperativo** (switch de operatividad apagado).
     - En su formulario de edición individual y en su ficha de consulta (`HU-SIT-002`), en la sección `ESTACIÓN GENERAL` encima del switch `Reubicación` (que queda en `OFF` y deshabilitado), se renderiza el microtexto informativo fijo: **"Codigo único reubicado en: UC00254"** (`RN-SIT-076` / `MSG-SIT-INF-007`).
  3. **En la Grilla General de Inventario:**
     - La grilla DataTable actualiza de inmediato las columnas del sitio anterior (`UC00253`) mostrando `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`.
  4. **En Bitácora de Auditoría:**
     - Se genera un registro histórico inmutable que enlaza ambos códigos únicos, usuario autenticado, timestamp de la transacción y roles asociados.

- **Premisas de Estado Operativo y Restricciones:**
  - El código receptor debe encontrarse en estado `Activo` para poder formalizar la absorción de reubicación.
  - La transacción es estrictamente atómica: si ocurre un fallo al actualizar el código anterior, se realiza rollback completo de la transacción (`RN-SIT-075` / `MSG-SIT-ERR-067`).
  - ✅ **[Dato Resuelto / Confirmado]:** Se permite desasociar una reubicación previamente guardada apagando el switch interactivo "Reubicación" (`OFF`) en el código receptor. Al realizar esta acción, el sistema despliega el diálogo modal interactivo de confirmación y alerta `MSG-SIT-CNF-006`: *"El código único {codigo_anterior} ya no se encuentra reubicado en el código único {codigo_receptor}."*. Al confirmar y presionar "GUARDAR", la relación de reubicación se elimina atómicamente; sin embargo, el código anterior sustituido **permanece inalterado en su condición de `Estado Global: Inactivo` y `Operatividad Global: Inoperativo` (`RN-SIT-084`)**. El sistema no lo reactiva automáticamente; cualquier restitución a condición activa y operativa debe ser realizada de forma manual por un gestor autorizado desde el formulario de edición individual (`HU-SIT-004`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Grilla General de Códigos Únicos

| Elemento / Columna | Tipo de Control | ¿Obligatorio? | Comportamiento As-Is / Funcional | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Buscador General** | Input text con debounce | No | Permite filtrar por Código Único, Nombre de Estación o Departamento. | ✅ [Dato Entregado]. |
| **Columna Código Único** | Texto / Link | **Sí** | Muestra el identificador oficial (ej: `UC00254`, `UC00253`). Permite navegación a detalle. | ✅ [Dato Entregado]. |
| **Columna Nombre Estación** | Texto | **Sí** | Denominación corporativa estandarizada del sitio. | ✅ [Dato Entregado]. |
| **Columna Estado Global** | Badge / Semáforo | **Sí** | Verde para `Activo`, Rojo para `Inactivo`. Tras la reubicación, el sitio anterior pasa inmediatamente a Rojo (`Inactivo`). | ✅ [Dato Entregado]. |
| **Columna Operatividad Global** | Badge / Toggle indicador | **Sí** | Refleja `Operativo` o `Inoperativo`. Tras la reubicación, el sitio anterior pasa automáticamente a `Inoperativo`. | ✅ [Dato Entregado]. |
| **Columna Acciones** | Botón menú desplegable (`...`) | **Sí** | Contiene las opciones "Ver Detalle", "Editar Código" / "Editar código único". | ✅ [Dato Entregado]. |
| **Opción "Editar Código"** | Item de menú | **Sí** | Abre el modal interactivo "EDITAR CÓDIGO ÚNICO" cargando la información del sitio seleccionado. | ✅ [Dato Entregado]. |

---

### 3.2 Modal Interactivo "EDITAR CÓDIGO ÚNICO" (Pestaña Resumen)

#### Fieldset: ESTACIÓN GENERAL (Núcleo de la Funcionalidad)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Formulario | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Único** | Input text (Read-only) | **Sí** | Muestra el código del sitio en edición (ej: `UC00254`). No editable. | ✅ [Dato Entregado]. |
| **Nombre de Estación** | Input text / Solo lectura | **Sí** | Nombre técnico del emplazamiento en edición. | ✅ [Dato Entregado]. |
| **Estado Global** | Toggle Switch interactivo | **Sí** | Indica `Activo` (`ON`) o `Inactivo` (`OFF`). En el código receptor permanece `Activo`. En el anterior pasa a `Inactivo`. | ✅ [Dato Entregado]. |
| **Operatividad Global** | Toggle Switch interactivo | **Sí** | Indica `Operativo` (`ON`) o `Inoperativo` (`OFF`). En el receptor permanece `Operativo`. En el anterior pasa a `Inoperativo`. | ✅ [Dato Entregado]. |
| **Reubicación** | Toggle Switch interactivo (`OFF`/`ON`) | **Sí** | Por defecto en `OFF`. Al pasar a `ON`, despliega inmediatamente el campo selector `Código unico (Anterior)`. Al apagarlo (`OFF`) en un receptor con reubicación guardada, dispara el modal preventivo de alerta y confirmación `MSG-SIT-CNF-006`. Al persistir, elimina la asociación pero el código anterior permanece en `Inactivo` e `Inoperativo` (`RN-SIT-072`, `RN-SIT-084`). | ✅ [Dato Resuelto / Confirmado]. |
| **Microtexto de Trazabilidad Reubicación** | Label informativo contextual | No | Visible **únicamente en códigos que son origen de reubicación** (sitios anteriores). Se ubica exactamente sobre el switch `Reubicación` mostrando: `"Codigo único reubicado en: {CODIGO_RECEPTOR}"` (`RN-SIT-076` / `MSG-SIT-INF-007`). | ✅ [Dato Entregado]. |
| **Código unico (Anterior)** | Selector combobox (`react-select`) predictivo | **Condicional (Sí)** | **Condicional estricto:** Solo visible y obligatorio si `Reubicación = ON`. Permite tipeo sensitivo, sugerencias en tiempo real, selección de coincidencia y botón de borrado rápido ("x"). Aplica anti-autorreferencia (`RN-SIT-073`) y anti-colisión (`RN-SIT-074`). | ✅ [Dato Entregado]. |
| **Codigo único similar** | Toggle Switch interactivo | No | Control coexistente para agrupación de homónimos (`RN-SIT-063..071`). Independiente del flujo de reubicación. | ✅ [Dato Entregado]. |

#### Pestañas Complementarias del Modal

| Pestaña | Contenido General | Comportamiento en Reubicación | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Torre** | Atributos estructurales (Tipo de torre, altura, mimetizado). | Solo lectura o edición de atributos de torre del receptor; no interviene en la lógica de reubicación. | ✅ [Dato Entregado]. |
| **Propietario** | Titularidad de infraestructura, piso, servidumbre y contratos. | Permite consultar o gestionar propietarios del nuevo sitio receptor. | ✅ [Dato Entregado]. |

#### Botonera Inferior del Modal

| Control | Tipo de Control | ¿Obligatorio? | Comportamiento | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón CANCELAR** | Botón secundario | No | Cierra el modal sin guardar cambios. Si hubo modificaciones, muestra `MSG-SIT-CNF-001`. | ✅ [Dato Entregado]. |
| **Botón GUARDAR** | Botón primario (Submit) | **Sí** | Valida campos requeridos. Si `Reubicación = ON` y el selector está poblado, abre diálogo modal de confirmación `MSG-SIT-CNF-004`. | ✅ [Dato Entregado]. |

---

### 3.3 Fuera de Alcance para esta Historia de Usuario (Límites Funcionales)

> 🚫 **Fuera de Alcance para esta HU:**
> 1. Creación de nuevos códigos únicos desde cero (gestionado bajo `HU-SIT-003`).
> 2. Carga masiva por archivo Excel/CSV de reubicaciones (gestionado bajo `HU-SIT-006` con la casuística de Estado, Operatividad y Reubicación masiva `RN-SIT-041`).
> 3. Gestión y asignación de agrupaciones de Códigos Únicos Similares y Jerarquía Principal (gestionado bajo `HU-SIT-010`).
> 4. Trámite de Solicitud de Baja con Reubicación en el módulo de Baja de Sitios (gestionado bajo `FLUJO-SIT-BAJA-R`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Reglas catalogadas en `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-002`** | **Situación de un código único** | El Estado Global puede ser `Activo`/`Inactivo` y la Operatividad Global `Operativo`/`Inoperativo`. | ✅ [Dato Entregado]. |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación por Empresa** | El usuario debe poseer un rol habilitado con acceso al inventario de sitios. | ✅ [Dato Entregado]. |
| **`RN-SIT-027`** | **Control de Edición Granular de Atributos** | Gobierna la edición individual de atributos sobre el código único. | ✅ [Dato Entregado]. |
| **`RN-SIT-072`** | **Visibilidad y Condicionalidad del Selector de Código Único Anterior en Reubicación** | El selector `Código unico (Anterior)` solo es visible y obligatorio si el switch `Reubicación = ON`. Si el switch pasa a `OFF`, el campo se oculta y limpia. Si se intenta guardar en `ON` sin valor, bloquea con `MSG-SIT-ERR-064`. | ✅ [Dato Entregado]. |
| **`RN-SIT-073`** | **Búsqueda Sensitiva y Restricción Anti-Autorreferencia en Reubicación** | Búsqueda predictiva dinámica. Prohíbe terminantemente seleccionar como anterior al mismo código en edición. Bloquea con `MSG-SIT-ERR-065`. | ✅ [Dato Entregado]. |
| **`RN-SIT-074`** | **Exclusión de Códigos Previamente Reubicados como Sitios Anteriores (Anti-Colisión)** | Un código anterior no puede ser reutilizado como anterior de otra reubicación. El selector los filtra y el backend rechaza con `MSG-SIT-ERR-066`. | ✅ [Dato Entregado]. |
| **`RN-SIT-075`** | **Cascada Transaccional de Inactivación e Inoperatividad Automática del Sitio Anterior** | Al guardar en el receptor, el código anterior pasa atómicamente a `estado_global = 'INACTIVO'` y `operatividad_global = 'INOPERATIVO'`. Rollback con `MSG-SIT-ERR-067` si falla. Requiere confirmación con `MSG-SIT-CNF-004`. | ✅ [Dato Entregado]. |
| **`RN-SIT-076`** | **Trazabilidad Cruzada y Microtexto Informativo en Sitio Anterior** | En la ficha del sitio anterior, se muestra sobre el switch `Reubicación`: `"Codigo único reubicado en: {CODIGO_RECEPTOR}"` (`MSG-SIT-INF-007`). El switch queda en `OFF` y bloqueado. | ✅ [Dato Entregado]. |
| **`RN-SIT-077`** | **Control de Acceso y Permisos RBAC para Reubicación de Código Único** | Requiere rol `DESPLIEGUE_MOVIL_GESTOR` o `Reubicador`, y permisos `Editar Codigo Unico` y `Editar Codigo Unico Anterior`. Rechaza con `MSG-SIT-ERR-009` si no cuenta con los permisos. | ✅ [Dato Entregado]. |
| **`RN-SIT-084`** | **Desvinculación Explícita de Reubicación y Preservación de Estado Inactivo/Inoperativo en Sitio Anterior** | Si un código receptor preasociado desactiva el switch "Reubicación" (`OFF`), el sistema exige confirmación modal mediante `MSG-SIT-CNF-006` (*"El código único {codigo_anterior} ya no se encuentra reubicado en el código único {codigo_receptor}."*). Al confirmar y guardar, se desvinculan las referencias cruzadas pero el código anterior PERMANECE en estado Inactivo e Inoperativo (no se reactiva automáticamente; requiere reactivación manual explícita en `HU-SIT-004`). | ✅ [Dato Resuelto / Confirmado]: Validación funcional completada por el analista. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mensajes formalizados en `01_glosario/dominios/sites_inventory.md`)*

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-001`:  
    *Texto oficial:* `"El código unico se ha actualizado correctamente."`  
    *Contexto de Uso:* Notificación Toast tras persistir la desvinculación explícita de reubicación o la edición general de atributos del código único.
  - `MSG-SIT-SUC-005`:  
    *Texto oficial:* `"El código único {codigo_actual} ha sido actualizado correctamente y se ha registrado la reubicación del sitio {codigo_anterior}."`  
    *Contexto de Uso:* Notificación Toast tras persistir exitosamente la asociación de reubicación y la cascada de estados (`RN-SIT-075`).

- **Mensajes de Confirmación (Modal):**
  - `MSG-SIT-CNF-004`:  
    *Texto oficial:* `"¿Está seguro de asociar el código único {codigo_anterior} como sitio anterior reubicado? Esta acción cambiará automáticamente su estado a Inactivo e Inoperativo."`  
    *Contexto de Uso:* Diálogo modal emergente que se dispara al pulsar "GUARDAR" cuando la reubicación está habilitada (`RN-SIT-075`).
  - `MSG-SIT-CNF-006`:  
    *Texto oficial:* `"El código único {codigo_anterior} ya no se encuentra reubicado en el código único {codigo_receptor}."`  
    *Contexto de Uso:* Diálogo modal interactivo de alerta y confirmación disparado cuando un gestor autorizado desactiva el switch interactivo "Reubicación" (`OFF`) en un código receptor que ya tenía una reubicación previa registrada (`RN-SIT-084`).

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-064`: *"Debe seleccionar un código único anterior válido si la opción de reubicación está habilitada."* (`RN-SIT-072`).
  - `MSG-SIT-ERR-065`: *"El código único anterior seleccionado no puede ser igual al código único en edición."* (`RN-SIT-073`).
  - `MSG-SIT-ERR-066`: *"El código único anterior {codigo_anterior} ya se encuentra registrado como sitio anterior de otra reubicación en el sistema."* (`RN-SIT-074`).
  - `MSG-SIT-ERR-067`: *"No se pudo actualizar el estado del código anterior {codigo_anterior}. La operación fue revertida."* (`RN-SIT-075`).
  - `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para modificar este campo o sección del sitio."* (`RN-SIT-077`).

- **Mensaje Informativo de Trazabilidad:** `MSG-SIT-INF-007`  
  *Texto oficial:* `"Codigo único reubicado en: {codigo_receptor}"`  
  *Contexto de Uso:* Microtexto fijo situado directamente encima del switch inactivo de `Reubicación` en el formulario y ficha del código anterior (`RN-SIT-076`).

- **Definiciones Resueltas por el Analista Funcional:**
  - ✅ **[Dato Resuelto / Confirmado]:** Se confirmó la obligatoriedad de un diálogo modal preventivo de alerta y confirmación al desactivar el switch interactivo "Reubicación" (`OFF`) en un código receptor con reubicación preexistente: `MSG-SIT-CNF-006` (*"El código único {codigo_anterior} ya no se encuentra reubicado en el código único {codigo_receptor}."*). Al confirmar y pulsar "GUARDAR", el backend desvincula las referencias cruzadas pero el código anterior sustituido **permanece en estado Inactivo e Inoperativo (`RN-SIT-084`)**. No se reactiva de forma automática; para volver a cursar servicio o estar operativo, debe ser reactivado de forma manual por un gestor desde el formulario individual de dicho código (`HU-SIT-004`).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal de Edición del Código Receptor (`UC00254`)
- **Archivo local:** [`assets/codigo_unico_reubicado_1.png`](assets/codigo_unico_reubicado_1.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Vista del modal interactivo de edición del código receptor `UC00254`. Se observa la pestaña `Resumen`, sección `ESTACIÓN GENERAL`, con el switch `Reubicación` encendido en color azul, el campo `Código unico (Anterior)` poblado con el valor `UC00253`, y el estado actual del sitio en `Activo` (semáforo verde) y operatividad `Operativo`.
- **Comportamiento esperado en el nuevo sistema:** Mantener la disposición visual de switches y el selector reactivo en Angular.

### Referencia Visual 02: Detalle de Componente Funcional y Selector React-Select
- **Archivo local:** [`assets/codigo_unico_reubicado_2.png`](assets/codigo_unico_reubicado_2.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Acercamiento / Zoom en alta definición del componente funcional dentro del formulario. Muestra el switch `Reubicación` activo y el selector `react-select` con el código `UC00253` seleccionado, exhibiendo los controles de borrado rápido ("x") y la flecha desplegable de opciones.
- **Comportamiento esperado en el nuevo sistema:** Implementar componente de búsqueda sensitiva con soporte de teclado, debounce de 300 ms y limpieza inmediata.

### Referencia Visual 03: Modal de Edición/Detalle del Código Anterior Tras Guardado (`UC00253`)
- **Archivo local:** [`assets/codigo_unico_reubicado_3.png`](assets/codigo_unico_reubicado_3.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Vista del formulario de edición/detalle del código anterior `UC00253` tras haberse ejecutado la transacción de reubicación. Se evidencia el `Estado Global: Inactivo` (indicador semáforo en color rojo), `Operatividad Global: Inoperativo` (switch apagado), el switch `Reubicación` apagado y el microtexto `"Codigo único reubicado en: UC00254"`.
- **Comportamiento esperado en el nuevo sistema:** Garantizar la actualización inmediata de la UI sin requerir recarga forzada de la página.

### Referencia Visual 04: Detalle de Etiqueta Informativa de Trazabilidad
- **Archivo local:** [`assets/codigo_unico_reubicado_4.png`](assets/codigo_unico_reubicado_4.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Acercamiento / Zoom de la etiqueta de trazabilidad. Muestra con claridad la visualización de la etiqueta `"Codigo único reubicado en: UC00254"` situada exactamente sobre el switch inactivo de `Reubicación`.
- **Comportamiento esperado en el nuevo sistema:** Implementar microtexto accesible con enlace o badge que permita navegar opcionalmente a la ficha del código receptor.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH actual Sistema Actual (Legacy):** `/uniquecodes` y modal interactivo de edición.  
- **Jira / Requerimiento Origen:** `REQ-SIT-REUBICACION-001`.  
- **Flujo Oficial de Proceso:** [`02_contexto/flujos/sites_inventory/edicion_reubicacion_codigo_unico.md`](../../02_contexto/flujos/sites_inventory/edicion_reubicacion_codigo_unico.md) (`FLUJO-SIT-EDICION-REUBICACION`).  
- **Historias Relacionadas en Sites Inventory:**
  - [`HU-SIT-001`](../HU-SIT-001/HU-SIT-001-input.md): Consulta y Listado de Códigos Únicos (Grilla principal y menú de acciones).
  - [`HU-SIT-002`](../HU-SIT-002/HU-SIT-002-input.md): Consultar Detalle de Sitio (Ficha técnica con visualización de reubicación y trazabilidad cruzada).
  - [`HU-SIT-004`](../HU-SIT-004/HU-SIT-004-input.md): Edición y Actualización de Atributos de Código Único (Formulario base de edición individual).
  - [`HU-SIT-006`](../HU-SIT-006/HU-SIT-006-input.md): Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida (Validaciones de reubicación masiva `RN-SIT-041`).
  - [`HU-SIT-010`](../HU-SIT-010/HU-SIT-010-input.md): Gestión y Vinculación de Códigos Únicos Similares con Jerarquía Principal (Módulo vecino de agrupación en ESTACIÓN GENERAL).
- **Figma / Diseño UX To-Be:** *(⚠️ Pendiente de validación final por el equipo de diseño de interfaces / Design System)*.
