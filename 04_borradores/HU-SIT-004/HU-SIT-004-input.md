---
id: HU-SIT-004
title: Edición y Actualización de Atributos de Código Único
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-003
applicable_business_rules:
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
  - RN-SIT-027
  - RN-SIT-028
  - RN-SIT-029
  - RN-SIT-030
  - RN-SIT-031
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-15  
> **Última Actualización:** 2026-09-24  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en la sesión técnica de grabación o especificada en los requerimientos.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o inconsistencias pendientes de precisión.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-004`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001`, `HU-SIT-002` y `HU-SIT-003`).*
- **Título de la Historia:** Edición y Actualización de Atributos de Código Único  
  *(✅ Título descriptivo formal validado contra el alcance técnico de la sesión de grabación).*
- **Sistema Origen (Legacy):** Sites Inventory / GESOSIS (`plandeobras.com`).  
  *(✅ Identificado en el flujo operativo y en la URL de prueba de desarrollo).*
- **Módulo Funcional:** Códigos Únicos y Detalle de Log (`/uniquecodes` y `/uniquecodes/logdetails/{codigo}`).  
  *(✅ Módulo verificado en navegación).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Administrador`, `Operaciones`, `Contratos`, `Regulatorio`, `Reubicador`, `Desmontador` o `Planning` que cuente con la capacidad oficial `"Editar Codigo Unico"` y permisos granulares de edición por sección según la asignación de perfil del sistema.  
  *(✅ [Dato Entregado / Resuelto]: Los perfiles y capacidades de negocio están formalmente catalogados en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Acción / Necesidad (Quiero):** Modificar la información técnica, física, de ubicación, situación operativa y componentes de un sitio existente en el inventario mediante un formulario interactivo con permisos granulares por sección/campo.  
  *(✅ Definido a partir del flujo de operación verificado).*
- **Valor / Beneficio (Para):** Mantener sincronizada la ficha técnica del sitio ante adendas contractuales, replanteos técnicos o ceses de operación (bajas), garantizando la integridad de los datos mediante permisos granulares y un registro inmutable de auditoría para prevenir alteraciones no autorizadas y sustentar auditorías operativas y regulatorias.  
  *(✅ Valor operativo y de control de riesgo confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la gestión diaria de infraestructura de telecomunicaciones, los sitios sufren modificaciones físicas, adendas de arrendamiento, reemplazo de soporte estructural, adición de tecnologías móviles o ceses definitivos de operación (bajas de sitio). La plataforma Sites Inventory requiere que los gestores autorizados actualicen estos atributos sobre el sitio existente sin recrearlo. Dado que una alteración no coordinada puede impactar operaciones de red o contratos de arrendamiento, la edición se encuentra estrictamente protegida por un esquema de permisos granulares (RBAC) y respaldada por una bitácora transaccional inmutable que registra los valores anteriores y nuevos de cada campo alterado.

- **Matriz de Permisos de Edición (RBAC) (✅ Entregado):**  
  Para acceder al formulario de edición y modificar campos específicos, el sistema evalúa la siguiente matriz de permisos en tiempo real (gobernada por [`RN-SIT-027`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-027-permisos-de-edición-granular-rn-sit-edit-001) y alineada con el catálogo [`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md)):

  | Nivel / Sección | Campo o Bloque | Permiso Requerido | Comportamiento sin el Permiso |
  | :--- | :--- | :--- | :--- |
  | **Listado / Menú** | Opción *"Editar Código"* | `Editar código único` | La opción no se muestra en el menú contextual de la fila en la grilla. |
  | **Campos Generales** | Situación sitio, fechas (tráfico), medio Tx, contratos, tipo de estación, etc. | `Editar código único` | Habilitados para edición según el estado operativo del sitio. |
  | **Campo Sensible / Baja** | **Fecha de baja de sitio** | `Edit fecha baja sitio` | Modo **Solo Lectura**. Permanece bloqueado/deshabilitado a menos que el usuario cuente con este permiso específico para gestionar el cese de operación. |
  | **Pestaña / Bloque** | **Pestaña Ubicación** (Departamento, Provincia, Distrito, Coordenadas, etc.) | `Editar leyenda de ubicación` | La pestaña completa se visualiza en modo **Solo Lectura** (campos deshabilitados). |
  | **Pestaña / Bloque** | **Pestaña Torre** (Tipo de torre, altura, fabricante, mimetizado, etc.) | `Editar leyenda de torre` | La pestaña completa se visualiza en modo **Solo Lectura** (campos deshabilitados). |
  | **Campo Sensible** | **Campo "Nombre de estación"** | `Editar nombre de estación` | Modo **Solo Lectura**. Permanece bloqueado aun teniendo los demás permisos, a menos que el rol tenga este permiso específico asignado. |

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma con credenciales vigentes.
  2. Accede al módulo **"Sites Inventory"** y navega a la grilla principal de Códigos Únicos (`/uniquecodes`).
  3. Localiza el sitio a modificar mediante los filtros o el buscador interactivo (ejemplo: sitio con código `PI00901`).
  4. Despliega el menú contextual de acciones de la fila y selecciona la opción **"Editar Código"** (habilitada al contar con el permiso `Editar código único`).

---

### Descripción Funcional Paso a Paso del Flujo

#### Fase 1: Consulta y Acceso al Formulario de Edición (✅ Entregado)
1. El usuario hace clic en **"Editar Código"**.
2. El sistema abre el modal/drawer de edición precargando de manera asíncrona todos los valores vigentes del sitio seleccionado.
3. El sistema evalúa los permisos del usuario en tiempo real:
   - Habilita el campo **Fecha de baja de sitio** únicamente si cuenta con el permiso específico `Edit fecha baja sitio`; de lo contrario, permanece en modo solo lectura.
   - Habilita el campo **Nombre de estación** únicamente si cuenta con `Editar nombre de estación` (sin botón interactivo para generar nombres).
   - Habilita los controles de la pestaña **Ubicación** si cuenta con `Editar leyenda de ubicación`; de lo contrario, la renderiza en modo solo lectura.
   - Habilita los controles de la pestaña **Torre** si cuenta con `Editar leyenda de torre`; de lo contrario, la renderiza en modo solo lectura.
   - Habilita los campos generales y componentes bajo el permiso base `Editar código único`.
   - Presenta los controles **Estado Global** y **Operatividad Global** como switch toggles interactivos editables (salvo que exista fecha de baja registrada).

#### Fase 2: Comportamiento Reactivo de Campos en Pantalla (✅ Entregado)

##### A. Regla Reactiva: Fecha de Baja $\rightarrow$ Estado Global y Operatividad
* Requiere que el usuario cuente con el permiso específico **`Edit fecha baja sitio`**.
* **Escenario 1 (Ingreso de Fecha de Baja):**
  - El sitio originalmente no tiene fecha de baja y sus switch toggles de **Estado Global** y **Operatividad Global** se encuentran editables.
  - Al ingresar o seleccionar por primera vez una fecha válida en el campo **Fecha de baja de sitio** (ejemplo: `10-09-2026`):
    - **Automáticamente** el toggle `Estado Global` cambia a **`Inactivo`**.
    - **Automáticamente** el toggle `Operatividad Global` cambia a **`Inoperativo`**.
    - Ambos switch toggles (Estado y Operatividad) **se deshabilitan y bloquean de inmediato** para impedir su manipulación manual, asumiendo la regla de negocio de que un sitio con fecha de baja no puede permanecer activo ni operativo ([`RN-SIT-028`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-028-baja-de-sitio-y-cierre-operativo-reactivo-rn-sit-edit-002)).
* **Escenario 2 (Eliminación de Fecha de Baja):**
  - Si el usuario borra o limpia el valor del campo **Fecha de baja de sitio**:
    - Los switch toggles **Estado Global** y **Operatividad Global** **se vuelven a habilitar** de inmediato.
    - El usuario recupera el control interactivo para modificarlos manualmente según el criterio que defina.

##### B. Regla Reactiva: Fecha de Tráfico $\rightarrow$ Badge Dinámico de Tráfico Móvil
* Al ingresar o actualizar la **Fecha última de tráfico registrado** (ejemplo: `08-09-2026`), el sistema evalúa dinámicamente la diferencia respecto a la fecha actual (`current_date - fecha_trafico`):
  - **Fecha <= 3 meses (90 días):** El sitio se considera con tráfico activo. El indicador visual (**Badge de tráfico**) se asocia al estado activo en color verde ("Con tráfico").
  - **Fecha > 3 meses (o vacía):** Se entiende que el sitio no registra tráfico reciente. El indicador visual (**Badge de tráfico**) se asocia a color gris / inactivo o rojo de alerta ("Sin tráfico") ([`RN-SIT-029`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-029-cálculo-de-vigencia-de-tráfico-móvil-y-badge-dinámico-rn-sit-edit-003)).
  - **Consolidación visual al guardar:** Para visualizar el cambio efectivo de estado y color en el indicador/badge (tanto en la cabecera del formulario como en la grilla principal), el usuario **debe guardar el formulario**; la persistencia exitosa consolida el cálculo determinístico y actualiza visualmente los badges.

#### Fase 3: Confirmación y Persistencia (✅ Entregado)
4. El usuario presiona el botón primario **"GUARDAR"**.
5. El sistema valida los datos obligatorios transversales del formulario según la regla [`RN-SIT-018`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-018-validación-integral-multi-pestaña-transversal-al-guardar). Si se modificó el nombre de estación, valida no colisión de unicidad ([`RN-SIT-006`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-006-identificación-unívoca-de-nombre-de-estación)).
6. **Modal de Confirmación de Guardado:**
   - El sistema interrumpe el flujo y despliega una ventana modal informativa de confirmación ([`RN-SIT-030`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-030-modal-informativo-de-guardado-satisfactorio-rn-sit-edit-004)), notificando:
     > *"Los datos han sido guardados satisfactoriamente."* (`MSG-SIT-SUC-002`)
   - El usuario pulsa el botón de confirmación ("Aceptar" o "Entendido").
7. El modal se cierra, los cambios se persisten atómicamente en la base de datos junto con su registro de auditoría y la grilla principal se recarga automáticamente.

#### Fase 4: Reflejo en la Grilla Principal (✅ Entregado)
8. En la grilla de Códigos Únicos (`/uniquecodes`), la fila correspondiente al sitio editado actualiza sus columnas de forma inmediata:
   - Columna **Estado global:** Muestra el badge `Inactivo` o `Activo` según corresponda.
   - Columna **Operatividad:** Muestra el badge `Inoperativo` u `Operativo` según corresponda.
   - Columna **Tráfico:** Muestra el badge con el color resultante del recálculo consolidado tras guardar.

#### Fase 5: Trazabilidad y Registro de Auditoría (Backend y Pantalla de Log) (✅ Entregado)
9. **Disparo Transaccional de Auditoría (Backend):**
   - Al guardar, el backend genera de forma atómica e inmutable un registro en la bitácora ([`RN-SIT-031`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-031-auditoría-transaccional-obligatoria-de-edición-rn-sit-edit-005)) conteniendo:
     - **Código del sitio:** `PI00901`
     - **Usuario:** Identificador y nombre del gestor autenticado.
     - **Fecha y hora:** Timestamp exacto de la persistencia.
     - **Columna "Valores Anteriores":** Captura el estado previo de los campos modificados (ej: `Estado del sitio: Activo`, `Operatividad del sitio: Activo`).
     - **Columna "Valores Nuevos":** Captura el nuevo valor asignado (ej: `Fecha de baja: 10-09-2026`, `Fecha última tráfico: 08-09-2026`, `Estado: Inactivo`, `Operatividad: Inoperativo`).
   - Si la inserción en la bitácora falla, toda la transacción se revierte (rollback) y se emite `MSG-SIT-ERR-013`.
10. **Visualización en Pantalla (Log Details):**
    - Desde la grilla principal, al desplegar el menú de acciones y seleccionar **"Ver Log de Código"**, el sistema navega a `/uniquecodes/logdetails/{codigo}`.
    - La grilla de auditoría lista los eventos en orden cronológico descendente, mostrando la comparación lado a lado de valores anteriores versus valores nuevos.

- **Paso posterior en la operación (✅ Entregado / ⚠️ Por definir):**  
  - Tras el guardado exitoso y refresco de grilla, el sitio queda disponible con sus atributos actualizados para consultas (`HU-SIT-002`) y operaciones de obras/mantenimiento.
  - ✅ **[Definido por Analista Funcional]:** No debe publicar eventos asíncronos en Apache Kafka hacia sistemas externos (SAP PM, Remedy/Ticketera, Gestor de Contratos). El impacto de la actualización de estados, bajas y cese operativo es de ámbito exclusivo interno para Sites Inventory (`ms-sites-inventory`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pantalla de Origen (Grilla Códigos Únicos - Menú Contextual de Fila)

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Flujo | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Menú de Fila ("...")** | Menú desplegable contextual | **Sí** | Despliega las acciones disponibles por fila de sitio. | ✅ [Dato Entregado] |
| **Opción "Editar Código"** | Ítem de Menú Contextual | **Sí** | Visible y activo únicamente si el usuario cuenta con el permiso `Editar código único` ([`RN-SIT-027`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-027-permisos-de-edición-granular-rn-sit-edit-001)). Al hacer clic, abre el modal de edición. | ✅ [Dato Entregado] |
| **Opción "Ver Detalle"** | Ítem de Menú Contextual | No | Navega a la vista de consulta de detalle en modo solo lectura (`HU-SIT-002`). | ✅ [Dato Entregado] |
| **Opción "Ver Log de Código"** | Ítem de Menú Contextual | No | Navega a la pantalla de auditoría `/uniquecodes/logdetails/{codigo}`. | ✅ [Dato Entregado] |
| **Columna "Estado Global"** | Badge de Estado | No | Refleja en tiempo real el valor persistido (`Activo` en verde / `Inactivo` en gris). | ✅ [Dato Entregado] |
| **Columna "Operatividad"** | Badge de Estado | No | Refleja en tiempo real el valor persistido (`Operativo` en verde / `Inoperativo` en rojo/gris). | ✅ [Dato Entregado] |

---

### 3.2 Modal / Drawer de Edición - Estructura General

El formulario de edición se presenta en una ventana modal o drawer interactivo con precarga asíncrona de datos maestros, manteniendo una estructura homologada con la creación de códigos únicos (`HU-SIT-003`):

1. **Header del Formulario:** Muestra el identificador del sitio (ej: `Editar Código Único: PI00901`) en modo solo lectura y el botón de cierre `✖`.
2. **PESTAÑA 1: GENERAL:**
   - **Sección Identificadores y Switches Toggles Operativos:** Incluye **ESTADO GLOBAL** y **OPERATIVIDAD GLOBAL** como switch toggles interactivos editables, además de los toggles de `Código único similar`, `Reubicación` y `Ran sharing`.
   - **Sección Campos Generales:** Datos técnicos y contractuales de la estación. **Nota:** No incluye la opción ni botón de "Generar nombre de estación".
   - **Sección Estación Móvil (Condicional):** Habilitada condicionalmente si el `Tipo de estación` es `EB`/`EBC` o `HBTS` ([`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación)).
   - **Sección Ubicación:** Coordenadas territoriales y geográficas (gobernada por el permiso `Editar leyenda de ubicación`).
3. **PESTAÑA 2: TORRE:** Atributos físicos y estructurales de la torre (gobernada por el permiso `Editar leyenda de torre`).
4. **PESTAÑA 3: PROPIETARIO:** Términos contractuales y componentes patrimoniales (Infraestructura, Piso, Servidumbre, Suministro Eléctrico y Espacio Adicional).
5. **Footer:** Botón secundario "CANCELAR" y botón primario "GUARDAR".

> 📝 **Regla General de Editabilidad:**  
> Todos los campos del formulario de edición son **editables** (según los permisos RBAC correspondientes), **EXCEPTO**:  
> 1. **Código Único:** Identificador inmutable del sitio (llave primaria).  
> 2. **Código Ubigeo:** Autocalculado por el sistema con código INEI de 10 dígitos. Bloqueado para edición manual.  
> 3. **Tipo de Zona:** Autocalculado por el sistema (`URBANA` / `RURAL`). Bloqueado para edición manual.  
> 4. **Badge Tráfico Móvil:** Componente visual de solo lectura calculado.

---

### 3.3 Matriz de Campos - PESTAÑA 1: GENERAL

#### A. Sección: Switches Toggles Operativos y de Clasificación

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **ESTADO GLOBAL** | Switch Toggle editable | **Sí** | Requiere `Editar código único`. Editable manualmente por defecto (`Activo` / `Inactivo`). Si existe `Fecha de baja de sitio`, conmuta automáticamente a `Inactivo` y se bloquea ([`RN-SIT-028`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-028-baja-de-sitio-y-cierre-operativo-reactivo-rn-sit-edit-002)). | ✅ [Dato Entregado] |
| **OPERATIVIDAD GLOBAL** | Switch Toggle editable | **Sí** | Requiere `Editar código único`. Editable manualmente por defecto (`Operativo` / `Inoperativo`). Si existe `Fecha de baja de sitio`, conmuta automáticamente a `Inoperativo` y se bloquea ([`RN-SIT-028`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-028-baja-de-sitio-y-cierre-operativo-reactivo-rn-sit-edit-002)). | ✅ [Dato Entregado] |
| **Código único similar** | Switch Toggle | No | Permite activar o desactivar la condición de réplica respecto a otro sitio existente. Editable. | ✅ [Dato Entregado] |
| **Reubicación** | Switch Toggle | No | Indica si la estación proviene de un proceso de reubicación física. Editable. | ✅ [Dato Entregado] |
| **Ran sharing** | Switch Toggle | No | Marca si el sitio comparte equipamiento de radio con otro operador móvil. Editable. | ✅ [Dato Entregado] |

#### B. Sección: Campos Generales de la Estación

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Único** | Input Texto / Solo Lectura | **Sí** | Identificador inmutable del sitio (ej: `PI00901`). Siempre deshabilitado para edición. | ✅ [Dato Entregado] |
| **Nombre de Estación** | Input de texto (Mayúsculas) | **Sí** | Requiere el permiso `Editar nombre de estación`. Si el usuario lo tiene, permite edición validando no duplicidad ([`RN-SIT-006`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-006-identificación-unívoca-de-nombre-de-estación)); si carece de él, permanece bloqueado en **Solo Lectura** ([`RN-SIT-027`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-027-permisos-de-edición-granular-rn-sit-edit-001)). **A diferencia de HU-SIT-003, no tiene la opción de "Generar nombre de estación".** | ✅ [Dato Entregado] |
| **Tipo de estación** | Dropdown Selector | **Sí** | Catálogo oficial de 9 valores: `EB` / `EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`. **Sí es posible recategorizar el tipo de estación en edición.** Condiciona la aplicabilidad de la sección Estación Móvil ([`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación)). | ✅ [Dato Entregado / Resuelto] |
| **Código del MTC** | Input Texto | No | Requiere `Editar código único`. Identificador regulatorio alfanumérico. Editable. | ✅ [Dato Entregado] |
| **Medio Tx** | Dropdown Selector | **Sí** | Requiere `Editar código único`. Catálogo: `FIBRA ÓPTICA`, `SATELITAL`, `MICROONDAS`, `SIN PLAN`. Editable. | ✅ [Dato Entregado] |
| **Fecha de baja de sitio** | Datepicker (`DD/MM/YYYY`) | No | **Requiere permiso específico `Edit fecha baja sitio`.** Si el usuario cuenta con el permiso, al ingresar o seleccionar una fecha válida, fuerza automáticamente `Estado = Inactivo` y `Operatividad = Inoperativo` y bloquea ambos switch toggles. Si carece de este permiso, permanece en **Solo Lectura** ([`RN-SIT-028`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-028-baja-de-sitio-y-cierre-operativo-reactivo-rn-sit-edit-002)). | ✅ [Dato Entregado] |
| **Tipo de Adquisición** | Dropdown Selector | **Sí** | Catálogo: `Propio`, `OIMR`. Editable bajo `Editar código único`. | ✅ [Dato Entregado] |
| **Propietario Servicio** | Dropdown Selector | **Sí** | Catálogo de empresas (ej: `INTEGRATEL PERU S.A.A.`, `TDP`). Editable bajo `Editar código único`. | ✅ [Dato Entregado] |
| **Fecha última tráfico registrado** | Datepicker (`DD/MM/YYYY`) | No | Requiere `Editar código único`. Fecha del último reporte de tráfico cursado en la estación. Editable. | ✅ [Dato Entregado] |
| **Badge Tráfico Móvil** | Indicador visual / Badge | No | Componente de solo lectura que reacciona a la fecha de tráfico (<= 3 meses: verde / activo; > 3 meses o vacío: gris/rojo inactivo). **Se debe guardar el formulario para visualizar el cambio de estado y color.** ([`RN-SIT-029`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-029-cálculo-de-vigencia-de-tráfico-móvil-y-badge-dinámico-rn-sit-edit-003)). | ✅ [Dato Entregado] |

#### C. Sección: Estación Móvil (Condicional según Tipo de Estación)

> ⚠️ **Requerimiento Condicional ([`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación)):** Esta sección únicamente aplica y es requerida cuando el campo `Tipo de estación` es seleccionado como **`EB`** (o **`EBC`**) o **`HBTS`**. Para cualquier otra tipología (`CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`), esta sección no aplica, se limpia y queda deshabilitada sin exigir datos al guardar.

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Estado de Requerimiento de Alta** | Dropdown Selector | **Condicional** | Habilitado y obligatorio únicamente si `Tipo de estación` es `EB`/`EBC` o `HBTS`. Catálogo oficial: `Por asignar`, `Asignado`, `En proceso B&S`, `Finalizado B&S`, `En proceso de implementación`, `Inicio de implementación`, `Finalizado implementación`, `Trunco en B&S`, `Trunco en Implementación`. Editable. Controla de forma reactiva la habilitación de fechas según [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta). | ✅ [Dato Entregado] |
| **Última Fecha de Tráfico registrado** | Datepicker (`DD/MM/YYYY`) | No | Habilitación reactiva regulada por [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta) cuando aplica `RN-SIT-024`. Editable. | ✅ [Dato Entregado] |
| **Fecha Inicial de Puesta en Servicio (P.E.S.)** | Datepicker (`DD/MM/YYYY`) | **Condicional** | Fecha formal de inicio de operaciones del sitio. Habilitación y obligatoriedad condicional reguladas por [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta). Editable. | ✅ [Dato Entregado] |
| **Fecha Trunco** | Datepicker (`DD/MM/YYYY`) | No | Fecha de desistimiento/trunco del requerimiento. Habilitación condicional para estados de trunco regulada por [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta). Editable. | ✅ [Dato Entregado] |

#### D. Sección: Ubicación

> 🛡️ **Gobernanza RBAC:** Toda la sección **Ubicación** requiere el permiso explícito **`Editar leyenda de ubicación`**. Si el usuario no cuenta con este permiso, todos los campos de esta sección se renderizan en modo **Solo Lectura** (deshabilitados), permitiendo únicamente la consulta visual ([`RN-SIT-027`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-027-permisos-de-edición-granular-rn-sit-edit-001)).

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Dirección (*)** | Input Texto | **Sí** | Dirección física completa del predio o estación. Editable. | ✅ [Dato Entregado] |
| **Latitud (*)** | Input Texto Numérico Decimal | **Sí** | Formato numérico decimal con separador punto (ej: `-12.046374`). No admite comas ([`RN-SIT-013`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-013-formato-decimal-de-coordenadas-geográficas)). Editable. | ✅ [Dato Entregado] |
| **Longitud (*)** | Input Texto Numérico Decimal | **Sí** | Formato numérico decimal con separador punto (ej: `-77.042793`). No admite comas ([`RN-SIT-013`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-013-formato-decimal-de-coordenadas-geográficas)). Editable. | ✅ [Dato Entregado] |
| **Departamento (*)** | Dropdown Selector | **Sí** | Catálogo oficial de 25 departamentos. Al alterarse, reinicia Provincia, Distrito y Centro Poblado ([`RN-SIT-014`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-014-cascada-jerárquica-geográfica)). Editable. | ✅ [Dato Entregado] |
| **Provincia (**)** | Dropdown Selector en cascada | **Sí** | Filtrado jerárquico según departamento seleccionado (196 provincias). Editable. | ✅ [Dato Entregado] |
| **Distrito (**)** | Dropdown Selector en cascada | **Sí** | Filtrado jerárquico según provincia seleccionada (1,874 distritos). Editable. | ✅ [Dato Entregado] |
| **Centro Poblado (**)** | Dropdown Selector con búsqueda integrada | **Sí** | Búsqueda y selección dependiente del distrito. Al seleccionarse, dispara el autocálculo de Ubigeo y Tipo de Zona ([`RN-SIT-015`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-015-autocálculo-territorial-de-ubigeo-y-tipo-de-zona)). Editable. | ✅ [Dato Entregado] |
| **Código Ubigeo (**)** | Input Texto / Solo Lectura | **Sí** | Autocálculo inmutable de 10 dígitos numéricos (ej: `2403010001`). **Bloqueado para edición manual (NO editable).** | ✅ [Dato Entregado] |
| **Tipo de Zona (**)** | Input Texto / Solo Lectura | **Sí** | Autocálculo categórico (`URBANA` o `RURAL`). **Bloqueado para edición manual (NO editable).** | ✅ [Dato Entregado] |
| **M.S.N.M (*)** | Input Numérico Entero | **Sí** | Metros sobre el nivel del mar donde se emplaza el sitio (ej: `10`, `3850`). Editable. | ✅ [Dato Entregado] |
| **¿Alrededor centro penitenciario?** | Switch Toggle | No | Flag informativo con tooltip explicativo sobre potencial inhibición de señal. Editable. | ✅ [Dato Entregado] |

---

### 3.4 Matriz de Campos - PESTAÑA 2: TORRE

> 🛡️ **Gobernanza RBAC:** Toda la pestaña **Torre** requiere el permiso explícito **`Editar leyenda de torre`**. Si el usuario carece de este permiso, todos los campos de esta pestaña se renderizan en modo **Solo Lectura** (deshabilitados) ([`RN-SIT-027`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-027-permisos-de-edición-granular-rn-sit-edit-001)).

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Ubicación de torre (*)** | Dropdown Selector | **Sí** | Opciones: `INDOOR`, `OUTDOOR`. Si es `INDOOR`, deshabilita Clasificación y Tipo de torre; si es `OUTDOOR`, los habilita ([`RN-SIT-025`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-025-comportamiento-reactivo-y-habilitación-de-clasificación-y-tipo-de-torre-según-ubicación-indoor--outdoor)). Editable. | ✅ [Dato Entregado] |
| **Clasificación de torre (**)** | Dropdown Selector Condicional | **Condicional** | Requerido si es `OUTDOOR`. Opciones: `GREENFIELD`, `ROOFTOP`, `MOVIL`. Si es `GREENFIELD`, deshabilita y limpia altura de edificio ([`RN-SIT-026`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-026-habilitación-condicional-obligatoriedad-y-formato-de-altura-de-edificio-y-altura-de-torre)). Editable. | ✅ [Dato Entregado] |
| **Tipo de torre (**)** | Dropdown Selector Condicional | **Condicional** | Requerido si es `OUTDOOR`. Catálogo de 10 tipologías estructurales (`Autosoportada`, `Mastil`, `Arriostrada`, `Poste`, `Monopolo`, `Ventada`, `Biposte`, `Fast Site`, `Monoposte`, `Templeteada (riendada)`). Editable. | ✅ [Dato Entregado] |
| **Altura de torre (m) (*)** | Input Numérico Decimal | **Sí** | Altura vertical en metros. Formato decimal con punto (ej: `30.00`). Editable. | ✅ [Dato Entregado] |
| **Altura de edificio (m) (**)** | Input Numérico Decimal | **Condicional** | Obligatorio si clasificación es `ROOFTOP` o `MOVIL`. Deshabilitado si es `GREENFIELD` o `INDOOR` ([`RN-SIT-026`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-026-habilitación-condicional-obligatoriedad-y-formato-de-altura-de-edificio-y-altura-de-torre)). Formato decimal con punto (ej: `12.50`). Editable. | ✅ [Dato Entregado] |
| **Mimetizado tipo (*)** | Dropdown Selector | **Sí** | Catálogo: `NO REQUIERE`, `2 A 5 METROS`, `5 A 10 METROS`, `MAS DE 10 METROS`, `PROVEEDOR DE INFRAESTRUCTURA PASIVA`. Condiciona el selector subordinado ([`RN-SIT-016`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-016-dependencia-y-bloqueo-de-mimetizado-de-torre)). Editable. | ✅ [Dato Entregado] |
| **Mimetizado (*)** | Dropdown Selector en cascada | **Sí** | Opciones dependientes de `Mimetizado tipo`. Si tipo es `NO REQUIERE`, se fija en `NO APLICA` ([`RN-SIT-016`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-016-dependencia-y-bloqueo-de-mimetizado-de-torre)). Editable. | ✅ [Dato Entregado] |
| **Fabricante de torre** | Input Texto / Selector | No | Nombre de la empresa fabricante o proveedora de la estructura. Editable. | ✅ [Dato Entregado] |

---

### 3.5 Matriz de Campos - PESTAÑA 3: PROPIETARIO

#### A. Sección: Términos Contractuales

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de instalación** | Checkboxes múltiples | No | Opciones seleccionables: `[ ] Instalación en Vía Pública`, `[ ] Instalación Equipos por Torrero`. Editable. | ✅ [Dato Entregado] |
| **Tipo de Gerencia** | Dropdown Selector | No | Catálogo oficial de 2 opciones: `B2B`, `B2C`. Editable. | ✅ [Dato Entregado] |

#### B. Sección: Propietario (Matriz por Componente)

##### 1. Componente: Infraestructura
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Dropdown Selector | **Sí** | Opciones: `Con renta`, `Sin renta`. Editable. | ✅ [Dato Entregado] |
| **Tipo de Adquisición** | Dropdown Selector | **Sí** | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. Editable. | ✅ [Dato Entregado] |
| **Clasificación tercero** | Dropdown Selector Condicional | Condicional | Se habilita y es obligatorio únicamente si `Tipo de Adquisición = Tercero` ([`RN-SIT-017`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-017-clasificación-obligatoria-de-terceros)). Opciones: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. Editable. | ✅ [Dato Entregado] |
| **Razón Social de la Empresa** | Dropdown Selector | **Sí** | Catálogo oficial de 30 empresas de telecomunicaciones / torreros homologados. Editable. | ✅ [Dato Entregado] |

##### 2. Componente: Piso
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Dropdown Selector | **Sí** | Opciones: `Con renta`, `Sin renta`. Editable. | ✅ [Dato Entregado] |
| **Tipo de Adquisición** | Dropdown Selector | **Sí** | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. Editable. | ✅ [Dato Entregado] |
| **Clasificación tercero** | Dropdown Selector Condicional | Condicional | Se activa únicamente si `Tipo de Adquisición = Tercero`. Opciones idénticas a componentes previos. Editable. | ✅ [Dato Entregado] |
| **Razón Social de la Empresa** | Dropdown Selector | **Sí** | Catálogo oficial de empresas y entidades prediales. Editable. | ✅ [Dato Entregado] |
| **Subarrendamiento** | Switch Toggle | No | Flag booleano que indica si el piso es objeto de contrato de subarriendo. Editable. | ✅ [Dato Entregado] |

##### 3. Componente: Servidumbre de Paso
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Adquisición** | Dropdown Selector | No | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. Editable. | ✅ [Dato Entregado] |
| **Clasificación tercero** | Dropdown Selector Condicional | Condicional | Se activa únicamente si `Tipo de Adquisición = Tercero`. Opciones idénticas a componentes previos. Editable. | ✅ [Dato Entregado] |

##### 4. Componente: Suministro Eléctrico
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Adquisición** | Dropdown Selector | No | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. Editable. | ✅ [Dato Entregado] |
| **Razón Social de la Empresa** | Dropdown Selector | No | Catálogo de empresas asociadas al suministro. Editable. | ✅ [Dato Entregado] |
| **Empresa suministro eléctrico** | Dropdown Selector | No | Catálogo oficial de 25 concesionarias eléctricas (`Consorcio Villacurí`, `Electro Dunas`, `Electro Oriente`, `Electro Pangoa`, `Electro Puno`, `Electro Sur Este`, `Electro Tocache`, `Electro Ucayali`, `Electrocentro`, `ENOSA`, `Hidrandina`, `ENSA`, `Electrosur`, `San Ramón`, `Chacas`, `Paramonga`, `Utcubamba`, `EGEPSA`, `Enel Distribución Perú`, `Chavimochic`, `Luz del Sur`, `Rioja`, `SEAL`, `Adinelsa`). Editable. | ✅ [Dato Entregado] |
| **N° de Suministro** | Input Texto | No | Número identificador de cliente / suministro ante la concesionaria. Editable. | ✅ [Dato Entregado] |
| **Tarifa** | Dropdown Selector | No | Catálogo de 11 tarifas reguladas (`BT5B`, `BT5`, `BT4`, `MT4`, `MT3`, `BT3`, `MT2`, `BT2`, `CL`, `BT5D`, `BT5A`). Editable. | ✅ [Dato Entregado] |
| **Local S.E.** | Input Texto | No | Identificación de la subestación eléctrica de enlace. Editable. | ✅ [Dato Entregado] |
| **Potencia Contratada** | Input Texto / Numérico | No | Valor de potencia eléctrica contratada en kW o kVA. Editable. | ✅ [Dato Entregado] |

##### 5. Componente: Espacio Adicional
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en Edición | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Dropdown Selector | No | Opciones: `Con renta`, `Sin renta` (único campo de esta sección). Editable. | ✅ [Dato Entregado] |

---

### 3.6 Acciones del Formulario y Modales

| Control / Elemento | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón "GUARDAR"** | Botón Primario (Submit) | **Sí** | Valida campos obligatorios transversales (`RN-SIT-018`), valida unicidad de nombre de estación (`RN-SIT-006`), persiste cambios, genera bitácora de auditoría (`RN-SIT-031`) y abre modal de confirmación (`RN-SIT-030`). | ✅ [Dato Entregado] |
| **Botón "CANCELAR" / ✖** | Botón Secundario | No | Si el usuario realizó modificaciones, despliega modal `MSG-SIT-CNF-001` consultando si desea salir sin guardar. Si no hay cambios, cierra el modal directamente. | ✅ [Dato Entregado] |
| **Modal Informativo de Guardado** | Ventana Emergente Modal | **Sí** | Interrumpe el flujo tras el guardado exitoso notificando: *"Los datos han sido guardados satisfactoriamente."* (`MSG-SIT-SUC-002`). Al presionar "Aceptar", cierra el diálogo y refresca la grilla. | ✅ [Dato Entregado] |

---

### 3.7 Pantalla de Trazabilidad y Detalle de Log (`/uniquecodes/logdetails/{codigo}`)

| Control en Pantalla | Tipo de Elemento | Comportamiento Funcional | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Encabezado de Log** | Bloque informativo | Muestra el Código Único (`PI00901`), Nombre de Estación y botón interactivo **"Volver a Códigos Únicos"**. | ✅ [Dato Entregado] |
| **Grilla de Auditoría** | Tabla interactiva | Lista los eventos en orden cronológico descendente (`ORDER BY timestamp DESC`). | ✅ [Dato Entregado] |
| **Columna "Fecha y Hora"** | Timestamp | Muestra fecha y hora exacta del guardado en formato `DD/MM/YYYY HH:mm:ss`. | ✅ [Dato Entregado] |
| **Columna "Usuario"** | Texto | Identificador y nombre del usuario que ejecutó la transacción (ej: `U12345 - Juan Perez`). | ✅ [Dato Entregado] |
| **Columna "Valores Anteriores"** | Texto multilínea | Detalle de los campos alterados antes de la edición (ej: `Estado del sitio: Activo`, `Operatividad: Activo`). | ✅ [Dato Entregado] |
| **Columna "Valores Nuevos"** | Texto multilínea | Detalle de los nuevos valores persistidos (ej: `Fecha baja: 10-09-2026`, `Estado: Inactivo`, `Operatividad: Inoperativo`). | ✅ [Dato Entregado] |

---

### 3.8 Fuera de Alcance para esta HU

> 🚫 **Exclusiones Explícitas:**  
> - **Creación inicial de Código Único:** El alta y primer registro del sitio se gestiona en la historia [`HU-SIT-003`](../HU-SIT-003/HU-SIT-003-input.md).
> - **Publicación de eventos asíncronos en Apache Kafka:** Los cambios de estado, bajas y ceses operativos no publican eventos en Kafka hacia sistemas externos (SAP PM, Remedy/Ticketera, Gestor de Contratos); su alcance es estrictamente interno de Sites Inventory (`ms-sites-inventory`).
> - **Eliminación física de Códigos Únicos:** La eliminación física (DELETE) de registros de sitios está prohibida por políticas de gobernanza; todo cese se tramita como cambio de estado a Inactivo mediante Fecha de Baja.
> - **Modificación o eliminación de registros de auditoría:** La bitácora en `/uniquecodes/logdetails/{codigo}` es de estricta solo lectura e inmutable (`APPEND-ONLY`).
> - **Expedientes de Búsqueda y Saneamiento (B&S):** La gestión documental de FVT, TSS, licencias municipales y contratos se tramita en el flujo especializado de B&S.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(La definición canónica de cada regla se gestiona centralizadamente en [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md))*

| Regla Canónica SSOT | Punto de Aplicación / Alcance en esta HU | Estado / Qué falta precisar |
| :--- | :--- | :--- |
| **[`RN-SIT-027`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-027-permisos-de-edición-granular-rn-sit-edit-001)** — Permisos de Edición Granular | Rige el esquema de 5 permisos: `Editar código único` (base/generales), `Edit fecha baja sitio` (campo Fecha de baja), `Editar leyenda de ubicación` (sección Ubicación), `Editar leyenda de torre` (pestaña Torre) y `Editar nombre de estación` (campo Nombre de Estación). | ✅ [Dato Entregado] Matriz en SSOT. |
| **[`RN-SIT-028`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-028-baja-de-sitio-y-cierre-operativo-reactivo-rn-sit-edit-002)** — Baja de Sitio y Cierre Operativo Reactivo | Al registrar `Fecha de baja de sitio`, fuerza automáticamente `Estado Global = Inactivo` y `Operatividad Global = Inoperativo` en sus switch toggles y los bloquea. Al limpiarse, los desbloquea. | ✅ [Dato Entregado] Casuística en SSOT. |
| **[`RN-SIT-029`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-029-cálculo-de-vigencia-de-tráfico-móvil-y-badge-dinámico-rn-sit-edit-003)** — Vigencia de Tráfico Móvil y Badge Dinámico | Evalúa ventana móvil de 90 días (<= 3 meses: Verde / Con tráfico; > 3 meses o vacía: Gris/Rojo / Sin tráfico). Se debe guardar el formulario para visualizar el cambio de estado y color. | ✅ [Dato Entregado] Cálculo en SSOT. |
| **[`RN-SIT-030`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-030-modal-informativo-de-guardado-satisfactorio-rn-sit-edit-004)** — Modal de Guardado Satisfactorio | Exige presentar el diálogo modal informativo con `MSG-SIT-SUC-002` tras la persistencia antes de refrescar la grilla. | ✅ [Dato Entregado] Modal en SSOT. |
| **[`RN-SIT-031`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-031-auditoría-transaccional-obligatoria-de-edición-rn-sit-edit-005)** — Auditoría Transaccional Obligatoria | Guarda atómicamente el par `(campo, valor_anterior, valor_nuevo)` asociado a usuario y timestamp. Falla en log genera rollback estricto. | ✅ [Dato Entregado] Transaccionalidad SSOT. |
| **[`RN-SIT-006`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-006-identificación-unívoca-de-nombre-de-estación)** — Identificación Unívoca de Nombre | Valida que el nombre de estación no colisione con otro sitio en caso de haberse modificado (emite `MSG-SIT-ERR-007`). | ✅ Validado. Unicidad backend. |
| **[`RN-SIT-013`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-013-formato-decimal-de-coordenadas-geográficas)** — Formato Decimal de Coordenadas | Valida formato decimal con punto (`.`) sobre `Latitud` y `Longitud` si la sección Ubicación es editada (emite `MSG-SIT-ERR-006`). | ✅ Validado. Sin comas. |
| **[`RN-SIT-014`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-014-cascada-jerárquica-geográfica)** — Cascada Jerárquica Geográfica | Si se modifica Departamento, se limpian y reinicializan Provincia, Distrito y Centro Poblado. | ✅ Validado. Cascada dependiente. |
| **[`RN-SIT-015`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-015-autocálculo-territorial-de-ubigeo-y-tipo-de-zona)** — Autocálculo de Ubigeo y Zona | Mantiene el recálculo automático de Ubigeo (10 dígitos) y Tipo de Zona al cambiar de Centro Poblado. Ambos campos no editables. | ✅ Validado. Integridad territorial. |
| **[`RN-SIT-016`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-016-dependencia-y-bloqueo-de-mimetizado-de-torre)** — Dependencia de Mimetizado | En pestaña Torre, filtra las opciones de `Mimetizado` según `Mimetizado tipo`. | ✅ Validado. Cascada estructural. |
| **[`RN-SIT-017`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-017-clasificación-obligatoria-de-terceros)** — Clasificación de Terceros | En pestaña Propietario, exige `Clasificación tercero` si `Tipo de Adquisición = Tercero`. | ✅ Validado. Condicional. |
| **[`RN-SIT-018`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-018-validación-integral-multi-pestaña-transversal-al-guardar)** — Validación Integral Multi-pestaña | Ejecuta validación síncrona de obligatoriedad al presionar "GUARDAR" sobre todas las secciones habilitadas (emite `MSG-SIT-ERR-005`). | ✅ Validado. Bloqueo integral. |
| **[`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta)** — Reactividad Capa Móvil | Regula la obligatoriedad condicional de la fecha P.E.S. y fecha trunco en la sección Estación Móvil. | ✅ Validado. Máquina de estados. |
| **[`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación)** — Condición de Estación Móvil | Aplica sección Estación Móvil únicamente si `Tipo de estación` es `EB`/`EBC` o `HBTS`. | ✅ Validado. Filtro tipológico. |
| **[`RN-SIT-025`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-025-comportamiento-reactivo-y-habilitación-de-clasificación-y-tipo-de-torre-según-ubicación-indoor--outdoor)** — Reactividad Indoor/Outdoor | Si es `INDOOR`, deshabilita Clasificación y Tipo de torre; si es `OUTDOOR`, los habilita. | ✅ Validado. Reactividad física. |
| **[`RN-SIT-026`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-026-habilitación-condicional-obligatoriedad-y-formato-de-altura-de-edificio-y-altura-de-torre)** — Altura de Edificio Condicional | Requerida y obligatoria solo si clasificación es `ROOFTOP` o `MOVIL`. Deshabilitada si es `GREENFIELD`. | ✅ Validado. Formato decimal. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Los textos canónicos se gestionan centralizadamente en [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md#3-catálogo-oficial-de-mensajes))*

### 5.1 Mensajes de Éxito
- **[`MSG-SIT-SUC-002`](../../01_glosario/dominios/sites_inventory.md#31-mensajes-de-éxito-msg-sit-suc)**:  
  *Texto oficial:* *"Los datos han sido guardados satisfactoriamente."*  
  *Contexto de uso:* Ventana modal informativa emergente tras presionar "GUARDAR" y completarse la persistencia transaccional del sitio y su auditoría ([`RN-SIT-030`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-030-modal-informativo-de-guardado-satisfactorio-rn-sit-edit-004)).

### 5.2 Mensajes de Error y Validación
- **[`MSG-SIT-ERR-005`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Texto oficial:* *"Existen campos obligatorios pendientes de completar. Por favor revise las pestañas del formulario."*  
  *Contexto de uso:* Banner de alerta si al presionar "GUARDAR" se detectan campos mandatorios vacíos en las secciones habilitadas.
- **[`MSG-SIT-ERR-006`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Texto oficial:* *"El formato de coordenadas es inválido. Use formato decimal con punto (.) ej. -12.345678."*  
  *Contexto de uso:* Desplegado al detectar formato no numérico o uso de comas en Latitud o Longitud.
- **[`MSG-SIT-ERR-007`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Texto oficial:* *"El nombre de estación o código único ya se encuentra registrado en el inventario."*  
  *Contexto de uso:* Error devuelto por el backend si el nuevo nombre de estación colisiona con un sitio registrado preexistente.
- **[`MSG-SIT-ERR-009`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Texto oficial:* *"No cuenta con los permisos requeridos para modificar este campo o sección del sitio."*  
  *Contexto de uso:* Rechazo de seguridad en frontend/backend si se envían alteraciones de atributos sin el permiso RBAC respectivo ([`RN-SIT-027`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-027-permisos-de-edición-granular-rn-sit-edit-001)).
- **[`MSG-SIT-ERR-013`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Texto oficial:* *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*  
  *Contexto de uso:* Excepción transaccional en backend ante falla en el almacenamiento de la bitácora (`RN-SIT-031`).

### 5.3 Mensajes de Confirmación Modal
- **[`MSG-SIT-CNF-001`](../../01_glosario/dominios/sites_inventory.md#33-mensajes-de-confirmación-modal-msg-sit-cnf)**:  
  *Texto oficial:* *"¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario."*  
  *Contexto de uso:* Modal de confirmación al presionar "CANCELAR" o la cruz `✖` si el usuario ha realizado modificaciones en cualquier campo.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Grilla de Códigos Únicos - Menú Contextual con opción "Editar Código"
* **Archivo local:** [`assets/HU-SIT-004-ref01-grilla-accion-editar.png`](assets/HU-SIT-004-ref01-grilla-accion-editar.png)  
  *(⚠️ Respaldar captura As-Is extraída de la sesión de grabación técnica en `04_borradores/HU-SIT-004/assets/`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en sesión técnica):**  
  Muestra la grilla general de Códigos Únicos con el menú de acciones de fila desplegado sobre el sitio `PI00901`, evidenciando la opción interactiva "Editar Código" junto a "Ver Detalle" y "Ver Log de Código".

### Referencia Visual 02: Modal de Edición de Código Único con Evaluación de Permisos RBAC
* **Archivo local:** [`assets/HU-SIT-004-ref02-formulario-edicion-permisos.png`](assets/HU-SIT-004-ref02-formulario-edicion-permisos.png)  
  *(⚠️ Respaldar captura As-Is extraída de la sesión de grabación técnica en `04_borradores/HU-SIT-004/assets/`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en sesión técnica):**  
  Muestra el formulario modal de edición con los datos precargados del sitio `PI00901`, evidenciando los switch toggles de Estado y Operatividad, los campos generales editables, el bloqueo condicional de Estado y Operatividad ante el ingreso de Fecha de Baja, y las pestañas Ubicación, Torre y Propietario en evaluación de permisos.

### Referencia Visual 03: Modal Informativo de Guardado Satisfactorio
* **Archivo local:** [`assets/HU-SIT-004-ref03-modal-guardado-satisfactorio.png`](assets/HU-SIT-004-ref03-modal-guardado-satisfactorio.png)  
  *(⚠️ Respaldar captura As-Is extraída de la sesión de grabación técnica en `04_borradores/HU-SIT-004/assets/`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en sesión técnica):**  
  Muestra la ventana emergente modal informativa con el mensaje *"Los datos han sido guardados satisfactoriamente."* y botón de aceptación "Aceptar".

### Referencia Visual 04: Pantalla de Trazabilidad y Detalle de Log (`/uniquecodes/logdetails/{codigo}`)
* **Archivo local:** [`assets/HU-SIT-004-ref04-log-details-auditoria.png`](assets/HU-SIT-004-ref04-log-details-auditoria.png)  
  *(⚠️ Respaldar captura As-Is extraída de la sesión de grabación técnica en `04_borradores/HU-SIT-004/assets/`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en sesión técnica):**  
  Muestra la pantalla de auditoría del sitio `PI00901` con la grilla de logs listando fecha/hora, usuario, y la comparación estructurada entre Valores Anteriores (Estado: Activo, Operatividad: Activo) y Valores Nuevos (Fecha baja: 10-09-2026, Estado: Inactivo, Operatividad: Inoperativo).

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Entorno Desarrollo):** `https://siteinventorydev.plandeobras.com/uniquecodes`  
- **URL Detalle de Log:** `https://siteinventorydev.plandeobras.com/uniquecodes/logdetails/{codigo}`  
- **Módulo Legacy:** Sites Inventory / GESOSIS — Códigos Únicos y Log Details  
- **Catálogo de Roles y Permisos:** [`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md)  
- **Jira / Ticket Origen:** ⚠️ REQ-SIT-004 / JIRA-PENDIENTE (Por precisar por el Product Owner)
- **Figma / UX To-Be:** `Pendiente de entrega por equipo de UX para arquetipo Angular 17+`  
- **Trazabilidad Funcional:** Pertenece al dominio `sites_inventory`, dependiente del listado base `HU-SIT-001` (donde se ubica la opción de menú contextual en la grilla), complementario a la vista de solo lectura `HU-SIT-002` y consecuente con la estructura de creación de sitios de `HU-SIT-003`.
