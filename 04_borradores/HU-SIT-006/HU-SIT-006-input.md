---
id: HU-SIT-006
title: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-037
  - RN-SIT-038
  - RN-SIT-039
  - RN-SIT-040
  - RN-SIT-041
  - RN-SIT-042
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-17  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador o verificada en la evidencia técnica de pantalla y controlador legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-006`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001` a `HU-SIT-005`).*
- **Título de la Historia:** Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios  
  *(✅ Título formal homologado según alcance operativo).*
- **Epic:** Operaciones Masivas y Actualización en Lote de Códigos Únicos  
  *(✅ Módulo macro de administración y regularización masiva de inventario).*
- **Dominio:** `sites_inventory`  
  *(✅ Bounded context de gestión y control de inventario de infraestructura pasiva y activa).*
- **Bounded Context:** `gestion_codigos_unicos`  
  *(✅ Subdominio de gestión del catálogo maestro de códigos únicos e inventario de sitios).*
- **Sistema Origen (Legacy):** Sites Inventory.  
  *(✅ Identificado en el controlador backend y en las pantallas operativas).*
- **Módulo Funcional:** Códigos Únicos > Submódulo "IMPORTADOR MASIVO" - Capa de Lógica de Negocio y Reglas Semánticas sobre el Motor Base `HU-SIT-005`.  
  *(✅ Módulo verificado en la estructura de navegación y arquitectura de componentes).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Operaciones`, `Reubicador`, `Desmontador`, `Regulatorio`, `Implementador` o `Administrador` que cuente con las capacidades específicas del ciclo de vida (`Edit estado sitio`, `Edit operatividad sitio`, `Edit fecha baja sitio`, `Edit fecha trafico`, `Edit Codigo anterior`).  
  *(✅ Roles y capacidades oficiales catalogados en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Matriz de Roles y Permisos Requeridos (RBAC):**  
  * Para Estado y Operatividad: Rol `Operaciones`. *(✅ Confirmado).*  
  * Para Fecha de Baja: Rol `Desmontador` o permiso explícito `Edit fecha baja sitio`. *(✅ Confirmado).*  
  * Para Última Fecha de Tráfico: Rol `Regulatorio` o permiso explícito `Edit fecha trafico`. *(✅ Confirmado).*  
  * Para Código Anterior y Reubicado: Rol `Reubicador`. *(✅ Confirmado).*  
  * Para Fecha Master Plan: Rol `Implementador` (o `Implementador / Despliegue`). *(✅ Confirmado).*  
  * Para Nombre de Estación: Permiso explícito `Edit Nombre estacion`. *(✅ Confirmado).*  
  *(✅ [Dato Confirmado]: Se permite la asignación y combinación múltiple de roles para un mismo usuario mediante un selector de chips/etiquetas múltiples en el módulo de seguridad. Los privilegios son acumulativos mediante la agregación de roles y scopes en el token JWT/claims de sesión, permitiendo que un usuario opere múltiples casuísticas simultáneamente si cuenta con los roles correspondientes).*
- **Acción / Necesidad (Quiero):** Actualizar en bloque la situación operativa, fechas clave de ciclo de vida (baja, tráfico, master plan), correlación histórica de reubicaciones y nombres de estación de múltiples códigos únicos mediante la carga de archivos estructurados (Excel `.xlsx` o `.csv`), aplicando validaciones cruzadas de consistencia semántica antes de su persistencia.  
  *(✅ Enunciado operativo homologado).*
- **Valor / Beneficio (Para):** Garantizar la consistencia operativa y regulatoria del parque de sitios a nivel nacional, sincronizar estados reales de cese o reactivación de tráfico, aplicar reglas de infraestructura móvil sin recurrir a ediciones manuales propensas a error, y salvaguardar la integridad de la bitácora de auditoría histórica.  
  *(✅ Beneficio de calidad de datos, gobierno de inventario y eficiencia operativa confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El motor base de importación masiva (`HU-SIT-005`) implementó el asistente interactivo de tres pasos (Wizard) y las reglas transversales de carga y tolerancia a fallos. Sin embargo, la gestión del ciclo de vida de la red exige aplicar lógicas de negocio altamente especializadas para seis casuísticas críticas del selector "¿Qué vas a actualizar?":
  1. ("Estado y operatividad global"): Concilia la condición administrativa (Activo/Inactivo) con la disponibilidad operativa (Operativo/Inoperativo), asegurando que un sitio inactivo no curse servicio y exigiendo fecha de baja obligatoria.
  2. ("Fecha de baja de sitio"): Gobierna la asignación formal de baja y su cascada automática de apagado de estados, así como la reversión controlada de bajas mediante el blanqueo del campo, la cual queda reservada exclusivamente al nodo principal en familias de códigos similares.
  3. ("Última fecha de tráfico"): Permite la actualización masiva de la vigencia de tráfico de la red, resolviendo automáticamente duplicidades dentro del mismo lote al aplicar una desduplicación heurística que preserva la fecha más reciente.
  4. ("Código anterior y reubicado"): Establece la genealogía y trazabilidad de sitios reubicados, imponiendo estrictas validaciones anti-colisión, anti-autorreferencia y unicidad en columna para evitar bucles o inconsistencias topológicas.
  5. ("Fecha de master plan"): Permite registrar hitos futuros de planificación y despliegue admitiendo identificación dual del sitio (por Código Único o por Código de Seguimiento de Búsqueda y Saneamiento).
  6. ("Nombre de estación"): Normaliza de forma centralizada la denominación formal de los sitios garantizando unicidad en el inventario.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario autenticado accede a la plataforma Sites Inventory y valida que su perfil cuente con los roles o permisos correspondientes a la casuística deseada.
  2. Despliega en el menú lateral la opción **"CÓDIGO UNICOS"** y hace clic en **"IMPORTADOR MASIVO"**.
  3. En la pestaña del **Paso 1 ("Importar archivo")**, despliega el selector **"¿Qué vas a actualizar?"** y escoge una de las 6 casuísticas cubiertas por esta historia.
  4. Presiona **"DESCARGAR PLANTILLA BASE"** para obtener el archivo Excel preformateado con las columnas requeridas y, de ser necesario, **"DESCARGAR CATALOGOS"** para consultar los valores normalizados.
  5. Selecciona el archivo completado (`.xlsx` o `.csv`) y presiona el botón **"CONTINUAR"**.

- **Flujo Secuencial de las Casuísticas en el Wizard (✅ Entregado):**  
  - **Paso 1:** El sistema valida reactivamente que el usuario posea los permisos/roles RBAC correspondientes para cada casuística. Si no cuenta con el acceso o el rol correspondiente, el selector desplegable "¿Qué vas a actualizar?" **no muestra la opción** (denegación silenciosa por filtrado en frontend). Tras seleccionar una opción autorizada y cargar el archivo, se valida la extensión (.xlsx/.csv) y el contenido no vacío al presionar "CONTINUAR".
  - **Paso 2 ("Verificar y validar"):**  
    * El sistema presenta el mapeo de columnas.
    * Al presionar "VERIFICAR Y VALIDAR", el backend ejecuta las validaciones semánticas específicas de la casuística seleccionada (reglas `RN-SIT-037` a `RN-SIT-042`).
    * Se despliega la grilla de validación con badges `OK` o `ERROR`. En caso de fallo, la columna `Observación` expone el mensaje literal del catálogo oficial (ej: mensajes `MSG-SIT-ERR-019` a `MSG-SIT-ERR-031`).
    * El usuario puede exportar las observaciones en Excel para su subsanación.
  - **Paso 3 ("Confirmar e iniciar importación"):**  
    * Al presionar "CONFIRMAR Y COMENZAR IMPORTACIÓN", se abre el diálogo modal `MSG-SIT-CNF-002`.
    * Tras la confirmación, se procesan exclusivamente las filas con estado `OK`. Las filas con `ERROR` se omiten automáticamente (`RN-SIT-035`).
    * En base de datos se ejecutan las cascadas de estado y las transacciones aisladas por registro.
    * Cada registro exitoso inserta de forma atómica su log en la bitácora histórica (`RN-SIT-036`).

- **Paso posterior en la operación y trazabilidad (✅ Entregado):**  
  1. El gestor accede a la **Grilla Principal de Códigos Únicos** (`HU-SIT-001`) y busca los sitios actualizados:
     - Constata que los badges visuales de `Estado` (Activo / Inactivo) y `Operatividad` (Operativo / Inoperativo) reflejan la nueva situación.
     - Constata que el badge de `Tráfico` se recalcula dinámicamente según la nueva fecha de tráfico registrada (`RN-SIT-029`).
     - Constata que la columna `Estación` refleja el nuevo nombre modificado.
  2. El gestor accede a la **Ficha Técnica del Sitio** (`HU-SIT-002`):
     - En la pestaña **"Información Básica"** > fieldset **"Situación del Sitio"**, corrobora los campos actualizados: Estado Global, Operatividad Global, Fecha Baja Sitio, Última Fecha de Tráfico Registrado y Fecha Master Plan.
     - En el fieldset **"Códigos de Referencia"**, valida los campos Código Anterior y Código Reubicado.
  3. El gestor accede al **Visor de Log de Auditoría**:
     - Audita las entradas generadas con el identificador del usuario en sesión, fecha, hora, detalle de valores antiguos vs. nuevos y origen `"IMPORTACIÓN MASIVA"`.

- **Premisas de Estado Operativo (✅ Entregado):**  
  - Todo Código Único debe existir previamente en el inventario activo de Sites Inventory (`RN-SIT-032`).
  - Los códigos pertenecientes a Búsqueda y Saneamiento (`BYS`) aún no formalizados en Códigos Únicos se rechazan con `MSG-SIT-ERR-014`.
  - La importación masiva no permite crear nuevos códigos de sitio ni eliminarlos físicamente; opera estrictamente como motor de actualización en lote.
  - Un sitio administrativamente `Inactivo` exige obligatoriamente encontrarse `Inoperativo` (`RN-SIT-037`).
  - Asignar una fecha de baja apaga automáticamente el estado y la operatividad del sitio (`RN-SIT-039`).
  - Solo el código principal de una familia de códigos similares puede anular una fecha de baja (`RN-SIT-038`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Selector de Casuística en Paso 1 del Wizard y Matriz de Permisos (RBAC)

| Control en Pantalla | Tipo de Control | Valor / Opción Interna | Rol / Permiso RBAC Requerido | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| **Opción 1** | Elemento de lista desplegable | ("Estado y operatividad global") | Rol: `Operaciones` | ✅ Habilita descarga de plantilla base y catálogo de estados/inspección. |
| **Opción 2** | Elemento de lista desplegable | ("Fecha de baja de sitio") | Permiso: `Edit fecha baja sitio` | ✅ Habilita plantilla de asignación o reversión de fecha de baja. |
| **Opción 3** | Elemento de lista desplegable | ("Última fecha de tráfico") | Permiso: `Edit fecha trafico` | ✅ Habilita plantilla de actualización y reseteo de tráfico móvil. |
| **Opción 4** | Elemento de lista desplegable | ("Código anterior y reubicado") | Rol: `Reubicador` | ✅ Habilita plantilla de vinculación genealógica de reubicaciones. |
| **Opción 5** | Elemento de lista desplegable | ("Fecha de master plan") | Rol: `Despliegue` | ✅ Habilita plantilla de planificación prospectiva dual. |
| **Opción 6** | Elemento de lista desplegable | ("Nombre de estación") | Permiso: `Edit Nombre estacion` | ✅ Habilita plantilla de normalización masiva de nombres. |

---

### 3.2 Matriz de Columnas por Casuística en Archivos de Entrada (Plantillas)

#### A. Casuística: "Estado y operatividad global"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico (ej: `LI00001`) | **Sí** | Identificador unívoco del sitio. Sanitizado con regex unicode. Valida existencia en inventario y exclusión de BYS. | `RN-SIT-032` | `MSG-SIT-ERR-014` |
| `Estado Global` | Numérico categórico (`1` = Activo, `0` = Inactivo) | **Sí** | Define la situación administrativa del sitio. | `RN-SIT-037` | `MSG-SIT-ERR-015` |
| `Operatividad Global` | Numérico categórico (`1` = Operativo, `0` = Inoperativo) | **Sí** | Define la disponibilidad operativa. Si `Estado Global` = `0`, se fuerza a `0`. Si viene `1` con estado `0`, se rechaza. | `RN-SIT-037` | `MSG-SIT-ERR-022` |
| `fecha baja sitio` | Fecha (`d/m/Y`) o Vacío | **Condicional** | Si `Estado Global` = `0`, es obligatoria (`MSG-SIT-ERR-020`). Si `Estado Global` = `1`, debe venir vacía (`MSG-SIT-ERR-020`) y el sitio no debe tener fecha previa en sistema (`MSG-SIT-ERR-021`). | `RN-SIT-037` | `MSG-SIT-ERR-020` / `MSG-SIT-ERR-021` |
| `Tipo inspeccion` | Texto según catálogo | No | Tipo de inspección técnica efectuada. Debe coincidir exactamente con el catálogo oficial `type_inspection_catalog`. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Fecha inspeccion` | Fecha (`d/m/Y`) | No | Fecha en que se realizó la inspección. Validada entre `01/01/1990` y la fecha actual del sistema (no admite fechas futuras). | `RN-SIT-037` | `MSG-SIT-ERR-015` |

#### B. Casuística: "Fecha de baja de sitio"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico | **Sí** | Código único del sitio en inventario activo. | `RN-SIT-032` | `MSG-SIT-ERR-014` |
| `fecha baja sitio` | Fecha (`d/m/Y`) o texto `'NULL'` | **Sí** | **Si es fecha válida:** En Capa Móvil exige requerimiento trunco o finalizado (`MSG-SIT-ERR-019`). Aplica cascada apagando estado y operatividad a `0` (`RN-SIT-039`).<br>**Si es `'NULL'` (Reversión):** Prohibido si el código fue reubicado (`MSG-SIT-ERR-024`). Si tiene códigos similares, solo se permite al código principal `parent=true` (`MSG-SIT-ERR-023`). Al cumplir, blanquea la fecha a nulo (`RN-SIT-038`). | `RN-SIT-038` / `RN-SIT-039` | `MSG-SIT-ERR-019`, `MSG-SIT-ERR-023`, `MSG-SIT-ERR-024` |

#### C. Casuística: "Última fecha de tráfico"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico | **Sí** | Valida existencia en inventario. | `RN-SIT-032` | `MSG-SIT-ERR-014` |
| `Última fecha tráfico` | Fecha (`d/m/Y`) o texto `'NULL'` | **Sí** | **Desduplicación automática:** Si el mismo código viene repetido en varias filas con fechas distintas, el algoritmo selecciona determinísticamente la fecha más reciente (`max(fecha)`). Si viene `'NULL'`, blanquea el campo. Procesa en bloques de 500 registros. | `RN-SIT-040` | `MSG-SIT-ERR-015` |

#### D. Casuística: "Código anterior y reubicado"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico | **Sí** | Código objetivo a vincular. Excluye estrictamente sitios con código de seguimiento BYS asociado (`MSG-SIT-ERR-014`). | `RN-SIT-041` | `MSG-SIT-ERR-014` |
| `Codigo Anterior` | Alfanumérico | No | Código anterior. Debe existir en inventario. No puede estar asociado previamente a otro código (`MSG-SIT-ERR-025`), no puede repetirse en la columna del archivo (`MSG-SIT-ERR-026`) y no puede ser igual al Código Único (`MSG-SIT-ERR-027`). | `RN-SIT-041` | `MSG-SIT-ERR-025`, `MSG-SIT-ERR-026`, `MSG-SIT-ERR-027` |
| `Codigo Reubicado` | Alfanumérico | No | Código reubicado. Debe existir en inventario. No puede estar asociado previamente como código reubicado (`MSG-SIT-ERR-028`), no puede repetirse en la columna del archivo (`MSG-SIT-ERR-029`) y no puede ser igual al Código Único (`MSG-SIT-ERR-030`). | `RN-SIT-041` | `MSG-SIT-ERR-028`, `MSG-SIT-ERR-029`, `MSG-SIT-ERR-030` |

#### E. Casuística: "Fecha de master plan"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico | **Sí** | **Identificación Dual:** Admite búsqueda por Código Único estándar de inventario O por Código de Seguimiento BYS. Si se busca por seguimiento y no existe, se rechaza con `MSG-SIT-ERR-031`. | `RN-SIT-042` | `MSG-SIT-ERR-014` / `MSG-SIT-ERR-031` |
| `fecha master plan` | Fecha (`d/m/Y`) o texto `'null'` | **Sí** | Fecha de planificación prospectiva. Admite fechas a partir de `01/01/1990` sin límite superior (permite fechas futuras). Si viene `'null'`, se blanquea el atributo en sistema. | `RN-SIT-042` | `MSG-SIT-ERR-015` |

#### F. Casuística: "Nombre de estación"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Codigo Unico` | Alfanumérico | **Sí** | Código único del sitio en inventario activo. | `RN-SIT-032` | `MSG-SIT-ERR-014` |
| `nombre estacion` | Texto alfanumérico (máx. 150 caracteres) | **Sí** | Denominación unívoca de la estación. Se aplica trim de espacios y normalización de mayúsculas. Valida que no exista otra estación con el mismo nombre en inventario (`MSG-SIT-ERR-007`). | `RN-SIT-006` | `MSG-SIT-ERR-007` |

---

### 3.3 Controles de Validación en Paso 2 y Ejecución en Paso 3

| Control en Pantalla | Tipo de Control | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Notificación Toast Paso 2** | Mensaje flotante | Despliega *"Archivo procesado."* (`MSG-SIT-INF-005`). | ✅ Confirmado. |
| **Mapeo Dinámico de Columnas** | Selectores con botón de deselección rápida | Mapea las columnas del archivo según la casuística seleccionada. `Codigo Unico` permanece fijo y obligatorio. | ✅ Confirmado. |
| **Botón VERIFICAR Y VALIDAR** | Botón de acción primario | Dispara las validaciones semánticas específicas (`RN-SIT-037` a `RN-SIT-042`). | ✅ Confirmado. |
| **Badge Cantidad de Errores** | Badge semántico | Muestra *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`). | ✅ Confirmado. |
| **Grilla de Validación** | Tabla de resultados | Columnas: `Codigo Unico`, `Estado` (Badge `OK` / `ERROR`), `Observación` (Detalle explicativo del error oficial). | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 2)** | Botón secundario | Descarga informe Excel con las inconsistencias detectadas. | ✅ Confirmado. |
| **Botón CONFIRMAR Y COMENZAR IMPORTACIÓN** | Botón primario (Paso 3) | Despliega modal de confirmación `MSG-SIT-CNF-002` y ejecuta persistencia exclusiva de registros `OK`. | ✅ Confirmado. |
| **Grilla de Estado Final** | Tabla con badges actualizados | Registros procesados cambian a badge verde `ACTUALIZADO CORRECTAMENTE`. Registros con inconsistencia se mantienen en `ERROR`. | ✅ Confirmado. |
| **Toast de Culminación** | Mensaje flotante | Emite `MSG-SIT-SUC-003` informando el total de registros actualizados. | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 3)** | Botón secundario | Descarga el reporte final consolidado de importación. | ✅ Confirmado. |

---

### 3.4 Impacto y Controles en la Grilla Principal de Códigos Únicos (HU-SIT-001)

| Columna / Elemento en Grilla | Tipo de Control Visual | Comportamiento Posterior a la Importación Masiva |
| :--- | :--- | :--- |
| **Columna 'Código Único'** | Enlace / Texto | Permite ubicar el sitio procesado (ej: `LI07395`) y navegar a su ficha técnica. |
| **Columna 'Estación'** | Texto | Refleja el nuevo nombre importado tras la casuística. |
| **Badge 'Estado'** | Badge de estado | Muestra `Activo` (verde) o `Inactivo` (gris/rojo) según lo actualizado en `Estado Global` o `fecha baja sitio`. |
| **Badge 'Operatividad'** | Badge de operatividad | Muestra `Operativo` (verde) o `Inoperativo` (gris/rojo). Refleja la cascada de apagado automático si se asignó fecha de baja. |
| **Badge 'Tráfico Móvil'** | Badge reactivo | Conmuta a verde si la `Última fecha tráfico` importada se encuentra dentro de los últimos 90 días respecto a la fecha actual; conmuta a gris/rojo si supera los 90 días o fue reseteada a `'NULL'` (`RN-SIT-029`). |
| **Menú de Acciones por Fila** | Menú contextual | Permite acceder a "Ver Detalle", "Editar Código" y "Ver Log de Código". |

---

### 3.5 Impacto y Controles en la Ficha Técnica de Detalle (HU-SIT-002)

#### A. Pestaña "Información Básica" > Fieldset "Situación del Sitio"

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva |
| :--- | :--- | :--- |
| **Estado Global** | Selector / Badge | Muestra el estado actualizado (`Activo` o `Inactivo`). Si el sitio fue dado de baja, se presenta bloqueado en `Inactivo`. |
| **Operatividad Global** | Selector / Badge | Muestra la condición actualizada (`Operativo` o `Inoperativo`). Si está inactivo, permanece fijado en `Inoperativo`. |
| **Fecha de baja de sitio** | Campo de fecha | Refleja la fecha importada en formato legible (`DD/MM/YYYY`) o vacío si fue revertida mediante `'NULL'`. |
| **Última fecha de tráfico registrado** | Campo de fecha | Refleja la fecha máxima consolidada por la desduplicación de o vacío si fue blanqueada. |
| **Fecha de Master Plan** | Campo de fecha | Refleja la fecha de planificación prospectiva importada o vacío si fue blanqueada. |

#### B. Pestaña "Información Básica" > Fieldset "Códigos de Reubicación"

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva |
| :--- | :--- | :--- |
| **Código Anterior** | Texto / Enlace | Refleja el código único previo asignado. |
| **Código Reubicado** | Texto / Enlace | Refleja el código único reubicado resultante asignado. |

#### C. Pestaña "Información Básica" > Fieldset "Datos de la Estación"

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva |
| :--- | :--- | :--- |
| **Nombre de Estación** | Input de texto / Solo lectura | Muestra la nueva denominación oficial actualizada. |

#### D. Pantalla de Auditoría: "Ver Log de Código"

| Elemento de Auditoría | Tipo de Dato | Contenido Registrado por la Importación Masiva |
| :--- | :--- | :--- |
| **Fecha y Hora** | Timestamp | Momento exacto de la persistencia transaccional. |
| **Usuario Responsable** | Texto | Identificador y nombre del gestor autenticado que ejecutó la importación masiva. |
| **Acción / Origen** | Etiqueta de auditoría | Registra explícitamente el origen `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`). |
| **Atributos Modificados** | Lista comparativa | Muestra lado a lado el `Valor Anterior` y el `Valor Nuevo` de cada campo afectado (ej: Estado, Operatividad, Fecha Baja, etc.). |

---

### 3.6 Fuera de Alcance para esta Historia de Usuario

> 🚫 **Fuera de Alcance:**
> - Creación de nuevos Códigos Únicos de Sitio desde este importador (debe gestionarse mediante el formulario individual `HU-SIT-003` o el flujo de B&S).
> - Modificación masiva de atributos estructurales de torres, leyendas de ubicación o propietarios (cubiertos en `HU-SIT-005` y subsecuentes entregables específicos).
> - Eliminación física o depuración irreversible de registros de inventario en base de datos.
> - Anulación de bajas para códigos que no sean el nodo principal de una familia taxonómica de códigos similares (`RN-SIT-038`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-037`**| **Consistencia y Coherencia de Estado y Operatividad en Lote** | Un sitio inactivo fuerza operatividad inoperativa (`MSG-SIT-ERR-022`) y exige fecha de baja (`MSG-SIT-ERR-020`). Un sitio activo exige fecha de baja vacía en template (`MSG-SIT-ERR-020`) y en sistema (`MSG-SIT-ERR-021`). En Capa Móvil exige requerimiento trunco o finalizado (`MSG-SIT-ERR-019`). Fecha de inspección entre 1990 y fecha actual. | ✅ Validado formalmente. |
| **`RN-SIT-038`**| **Reversión Condicional de Baja y Códigos Similares** | La reversión de baja mediante `'NULL'` se prohíbe si el sitio fue reubicado (`MSG-SIT-ERR-024`). En familias de códigos similares, solo el código principal puede revertir la baja (`MSG-SIT-ERR-023`). | ✅ Validado formalmente. |
| **`RN-SIT-039`**| **Cascada Automática de Inactivación por Baja de Sitio** | La asignación de fecha de baja válida conmuta atómicamente el Estado Global a `Inactivo` (`0`) y la Operatividad a `Inoperativo` (`0`). En Capa Móvil exige requerimiento trunco o finalizado (`MSG-SIT-ERR-019`). | ✅ Validado formalmente. |
| **`RN-SIT-040`**| **Desduplicación Inteligente y Priorización Temporal de Tráfico** | Múltiples filas del mismo código en el archivo de tráfico se desduplican seleccionando automáticamente la fecha máxima (`max(fecha)`). Admite `'NULL'` para reseteo. Procesa en bloques de 500 filas. | ✅ Validado formalmente. |
| **`RN-SIT-041`**| **Restricción Anti-Colisión en Reubicaciones y Códigos Anteriores** | Excluye sitios nacidos de BYS (`MSG-SIT-ERR-014`). Prohíbe autorreferencia (`MSG-SIT-ERR-027` / `MSG-SIT-ERR-030`), duplicidad en columna (`MSG-SIT-ERR-026` / `MSG-SIT-ERR-029`) y reutilización de códigos anteriores/reubicados ya enlazados (`MSG-SIT-ERR-025` / `MSG-SIT-ERR-028`). | ✅ Validado formalmente. |
| **`RN-SIT-042`**| **Identificación Dual y Planificación Temporal de Master Plan** | Permite resolución por Código Único o por Código de Seguimiento BYS. Si el código de seguimiento no existe, rechaza con `MSG-SIT-ERR-031`. Admite fechas futuras $\ge$ `01/01/1990` y valor `'null'`. | ✅ Validado formalmente. |
| **`RN-SIT-005`** | **Control de Acceso y Segregación RBAC** | Valida que el usuario posea los roles y permisos específicos para cada una de las 6 casuísticas antes de procesar el archivo. | ✅ [Dato Confirmado]: Denegación silenciosa por filtrado dinámico en interfaz: Si el usuario no cuenta con el acceso/permiso en el rol correspondiente o el rol asignado, el selector desplegable del importador masivo directamente **no muestra la opción** correspondiente. A nivel de backend, si se intenta invocar la API directamente sin el rol/scope requerido, se responde con HTTP 403 Forbidden. Asimismo, se confirma la asignación y combinación múltiple de roles en sesión. |
| **`RN-SIT-006`** | **Identificación Unívoca de Nombre de Estación** | Toda estación actualizada en lote debe poseer nombre irrepetible en el inventario (`MSG-SIT-ERR-007`). | ✅ Validado formalmente. |
| **`RN-SIT-032`** | **Validación de Existencia de Código Único y Ámbito** | Todo código debe existir en inventario activo y no pertenecer a BYS (`MSG-SIT-ERR-014`). | ✅ Validado formalmente. |
| **`RN-SIT-033`** | **Validación Estricta contra Catálogos Maestros** | Valores de catálogo (tipo inspección, estados) deben coincidir exactamente con los maestros descargables (`MSG-SIT-ERR-015`). | ✅ Validado formalmente. |
| **`RN-SIT-034`** | **Obligatoriedad de Identificadores y Atributos Mandatorios** | El Código Único y campos obligatorios por casuística no pueden estar vacíos (`MSG-SIT-ERR-016`). | ✅ Validado formalmente. |
| **`RN-SIT-035`** | **Procesamiento Parcial Seguro y Tolerancia a Fallos** | Solo se persisten filas con estado previo `OK`. Filas con `ERROR` se omiten automáticamente sin abortar el lote. | ✅ Validado formalmente. |
| **`RN-SIT-036`** | **Auditoría Integral Obligatoria** | Todo cambio masivo persiste log histórico atómico etiquetado como `"IMPORTACIÓN MASIVA"`. Falla de auditoría aborta el registro (`MSG-SIT-ERR-013`). | ✅ Validado formalmente. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  * `MSG-SIT-SUC-003`: *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*
- **Mensaje de Confirmación (Modal Paso 3):**  
  * `MSG-SIT-CNF-002`: *"¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario."*
- **Mensajes de Error Específicos por Casuística (Backend Oficial):**  
  * `MSG-SIT-ERR-014`: *"No se pudo procesar ya que no existe o pertenece a BYS."*  
  * `MSG-SIT-ERR-019`: *"Estado global del sitio: revise el estado de requerimiento de alta(capa movil) la fecha de baja de sitio o reubicación"*  
  * `MSG-SIT-ERR-020`: *"Estado global del sitio: revise la fecha de baja de sitio en el template"*  
  * `MSG-SIT-ERR-021`: *"Estado global del sitio: revise la fecha de baja de sitio en el sistema"*  
  * `MSG-SIT-ERR-022`: *"Operatividad global del sitio: revise el estado y la operatividad del sitio"*  
  * `MSG-SIT-ERR-023`: *"El codigo unico tiene codigos unicos similares pero este codigo no es el codigo unico principal"*  
  * `MSG-SIT-ERR-024`: *"Revise si el codigo único ha sido reubicado"*  
  * `MSG-SIT-ERR-025`: *"Codigo unico anterior ya esta asociado a un codigo unico en el sistema "*  
  * `MSG-SIT-ERR-026`: *"Codigo unico anterior repetido en la columna"*  
  * `MSG-SIT-ERR-027`: *"Codigo unico es el mismo que el codigo unico anterior, porfavor corrija"*  
  * `MSG-SIT-ERR-028`: *"Codigo unico reubicado ya esta asociado a un codigo unico anterior en el sistema "*  
  * `MSG-SIT-ERR-029`: *"Codigo unico reubicado repetido en la columna"*  
  * `MSG-SIT-ERR-030`: *"Codigo unico es el mismo que el codigo unico reubicado, porfavor corrija"*  
  * `MSG-SIT-ERR-031`: *"Codigo seguimiento - No procesado ya que no existe el codigo de seguimiento"*  
  * `MSG-SIT-ERR-007`: *"El nombre de estación o código único ya se encuentra registrado en el inventario."*  
- **Mensajes de Error Generales del Motor Masivo:**  
  * `MSG-SIT-ERR-013`: *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*  
  * `MSG-SIT-ERR-015`: *"{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}."*  
  * `MSG-SIT-ERR-016`: *"{nombre_columna} - Este campo es obligatorio."*  
  * `MSG-SIT-ERR-017`: *"Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv)."*  
  * `MSG-SIT-ERR-018`: *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*  
- **Mensajes Informativos y Badges:**  
  * `MSG-SIT-INF-005`: *"Archivo procesado."*  
  * `MSG-SIT-INF-006`: *"Tabla de resultados: Cantidad de errores: {total_errores}."*  

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Paso 1 - Selector de Entidades y Carga de Archivo
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la interfaz inicial del importador masivo con el selector desplegable "¿Qué vas a actualizar?" desplegado, evidenciando las opciones de ciclo de vida (`change-situation-site`, `fecha-baja-sitio`, `last-trafic-date`, `uniquecode-before`, `fecha-master-plan`, `edit-nombre-estacion`), los botones de descarga de catálogos y plantilla base, el uploader de archivo y el botón "CONTINUAR".  
* **Comportamiento esperado en el nuevo sistema:** Implementar selector reactivo con control de permisos RBAC dinámico en Angular 17+, deshabilitando opciones no autorizadas según los scopes del token del usuario en sesión.

### Referencia Visual 02: Paso 2 - Mapeo Dinámico de Columnas y Grilla de Validación
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 2 mostrando los selectores de columnas con botón de deselección rápida (`x`), el botón "VERIFICAR Y VALIDAR", el botón "EXPORTAR", el badge rojo "Tabla de resultados: Cantidad de errores: [N]" y la grilla con filas en estado `OK` y `ERROR` exponiendo observaciones literales de negocio (ej: discrepancias de catálogo, códigos no autorizados o inconsistencias de estado).  
* **Comportamiento esperado en el nuevo sistema:** Grilla reactiva con soporte para filtrado en memoria por estado (Todos, Solo OK, Solo Errores) y tooltip explicativo para observaciones largas, manteniendo paginación virtual para archivos voluminosos.

### Referencia Visual 03: Paso 3 - Confirmación, Procesamiento Parcial y Persistencia
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 3 tras presionar "CONFIRMAR Y COMENZAR IMPORTACIÓN", evidenciando la persistencia exclusiva de registros conformes con badge verde `ACTUALIZADO CORRECTAMENTE`, la exclusión segura de filas erróneas y la disponibilidad del botón "EXPORTAR" para descargar el acta de ejecución.  
* **Comportamiento esperado en el nuevo sistema:** Barra de progreso porcentual para cargas masivas superiores a 500 filas, notificación toast al concluir y emisión asíncrona de evento Kafka para la sincronización con microservicios consumidores.

### Referencia Visual 04: Asignación Múltiple de Roles de Usuario (Combinación RBAC)
* **Archivo local:** [`assets/asignacion_multiple_roles_usuario.png`](assets/asignacion_multiple_roles_usuario.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is / Configuración de Seguridad]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la interfaz reactiva de gestión de identidades donde se asignan roles de forma múltiple mediante componentes tipo chip/multi-select (`Administrador`, `Operaciones`, `Desmontador`, `Regulatorio`, `Reubicador`, `Despliegue`, `Nombre estacion`, `Tipo estacion`, etc.), confirmando que los privilegios en Sites Inventory son combinables y acumulativos para el usuario.  
* **Comportamiento esperado en el nuevo sistema:** Implementar componente de multi-selección de roles en Angular 17+ alineado con el token OAuth2/JWT emitido por `ms-usuarios-iam`, soportando la coexistencia de múltiples roles y scopes granulares.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** `/uniquecodes/import-masive`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md) (`FLUJO-SIT-IMPORTACION-MASIVA`).  
- **Historia Base de Infraestructura:** [`04_borradores/HU-SIT-005/HU-SIT-005-input.md`](../HU-SIT-005/HU-SIT-005-input.md) (Motor de Importación y Actualización Masiva en 3 Pasos).  
- **Catálogo de Reglas del Dominio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-037` a `RN-SIT-042`, `RN-SIT-032` a `RN-SIT-036`, `RN-SIT-005`, `RN-SIT-006`).  
- **Catálogo Oficial de Mensajes:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (`MSG-SIT-SUC-003`, `MSG-SIT-CNF-002`, `MSG-SIT-ERR-014`, `MSG-SIT-ERR-019` a `MSG-SIT-ERR-031`, `MSG-SIT-INF-005` a `MSG-SIT-INF-006`).  
- **Bounded Context / Microservicio Target:** `sites_inventory_bulk_operations` (`ms-sites-inventory`).  
- **Jira / Requerimiento Origen:** `JIRA-SITES-1106` *(⚠️ Código provisional asignado, pendiente de confirmación formal por el Product Owner).*  
- **Figma / Wireframes To-Be:** *(⚠️ [FALTA AGREGAR POR EL FUNCIONAL]: Wireframes detallados To-Be en Angular 17+ pendientes de consolidación por el equipo de diseño).*  
