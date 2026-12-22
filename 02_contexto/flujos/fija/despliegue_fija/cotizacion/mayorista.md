---
flow_id: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
name: "Flujo Oficial de Validar Cotización Mayorista (VALIDAR COTIZACIÓN MAYORISTA)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "cotizacion"
application: "HubLean / Plan Obra 2.0"
version: "2.0.0"
status: "APROBADO"
permission_db_id: 420
permission_parent_id: 230
module_id: 2
route: "/getValidarCotizacionPex"
legacy_controller: "cf_cotizacion_smart/C_validar_cotizacion_pex"
legacy_view: "vf_cotizacion_smart/v_validar_cotizacion_pex"
legacy_model: "mf_cotizacion_smart/m_validar_cotizacion_smart"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-043"
  - "HU-FIJ-308"
related_flows:
  - "cotizacion-validar_cotizacion_red.md"
  - "cotizacion-registro_cotizacion_red.md"
  - "cotizacion-consulta_cotizacion_red.md"
rbac:
  authorized_profiles:
    - id: 113
      name: "MAYORISTA_GESTOR"
      role: "Gestor de Integratel (TDP - Negocio Mayorista)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor de Integratel (TDP - Territorio Ingeniería)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
      role: "Operaciones PEX / HFC (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Auditoría (TDP)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "mayorista", "validacion"]
  child_stories:
    - "HU-FIJ-043"
    - "HU-FIJ-308"
legacy_trace:
  route: "/getValidarCotizacionPex"
  controller: "C_validar_cotizacion_pex"
  method: "index"
  permission_db_id: 420
  permission_parent_id: 230
  permission_name: "Validar Cotización Mayorista"
  tables_read: ["planobra", "planobra_cotizacion", "sap_detalle", "cuenta_opex_pep"]
  views: ["v_validar_cotizacion_pex"]
last_updated: "2026-12-18"
---

# Validar Cotización Mayorista — `VALIDAR COTIZACIÓN MAYORISTA` (`/getValidarCotizacionPex`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`  
> **Título Literal en Pantalla:** `VALIDAR COTIZACIÓN MAYORISTA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `despliegue_fija` / `cotizacion`  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Controlador Backend Legacy:** `controllers/cf_cotizacion_smart/C_validar_cotizacion_pex.php`  
> **Permiso Oficial RBAC:** `ID 420` — **Validar Cotización Mayorista** (Padre: `230` — *Cotización*, Módulo: `2` — Red Fija, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Ruta Oficial:** `/getValidarCotizacionPex` *(Acceso exclusivo de Gestor de Integratel TDP — sin acceso para EECC)*  
> **Flujos Relacionados del Ciclo:** [cotizacion-validar_cotizacion_red.md](cotizacion-validar_cotizacion_red.md) (*Validar Cotización Red* — `/valCoti`, base funcional heredada) | [cotizacion-registro_cotizacion_red.md](cotizacion-registro_cotizacion_red.md) (*Registrar Cotización* — `/reCoti`) | [cotizacion-consulta_cotizacion_red.md](cotizacion-consulta_cotizacion_red.md) (*Consulta Cotización Red* — `/bandejaCotizacionRed`)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-043`, `HU-FIJ-308`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-016](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-018](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-020](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales, herencia de `/valCoti` y estandarizaciones TO-BE)

---

## 1. Actor Exclusivo, Alcance Mayorista y Comparativa frente a `Validar Cotización Red` (`/valCoti`)

### 1.1 Actor Exclusivo, Objetivo y Regla de Ingreso Automático

El módulo **`VALIDAR COTIZACIÓN MAYORISTA`** (`/getValidarCotizacionPex`) es la bandeja de validación operada **exclusivamente por el Gestor de Integratel (TDP)** para auditar y dictaminar (devolver, rechazar o aprobar) las cotizaciones de obras del proyecto **`MAYORISTA`**.

* **Restricción de Acceso (Exclusivo TDP):** La Empresa Colaboradora (EECC) **no tiene acceso** a este módulo.
* **Objetivo:** Permitir al Gestor de Integratel (TDP) revisar el archivo de evidencia y los montos cotizados de todas las obras del proyecto **`MAYORISTA`** para devolverlas, rechazarlas o aprobarlas realizando la **asociación directa manual o por selección** de los datos presupuestales (**CAPEX** u **OPEX**) al momento de confirmar la aprobación.
* **Regla de Ingreso Automático:** **Todas** las obras pertenecientes al proyecto **`MAYORISTA`** enviadas desde **`REGISTRAR COTIZACIÓN`** (`/reCoti`) viajan automáticamente a esta bandeja, abarcando tanto subproyectos de tipo **CAPEX** como de tipo **OPEX**.
* **Herencia Funcional desde `Validar Cotización Red` (`/valCoti`):** Comparte la lógica base y las tres acciones de gestión (`Devolver cotización`, `Aprobar cotización`, `Rechazar cotización`) con [cotizacion-validar_cotizacion_red.md](cotizacion-validar_cotizacion_red.md).

### 1.2 Diferencias Críticas: `VALIDAR COTIZACIÓN MAYORISTA` vs. `Validar Cotización Red` (`/valCoti`)

| Dimensión Funcional | `Validar Cotización Red` (`/valCoti`) | `VALIDAR COTIZACIÓN MAYORISTA` (`/getValidarCotizacionPex`) |
| :--- | :--- | :--- |
| **Alcance de Proyectos** | Proyectos generales de Red Fija (excepto Mayorista). | **Exclusivamente obras del proyecto `MAYORISTA`** (subproyectos tanto **CAPEX** como **OPEX**). |
| **Panel Superior de Filtros** | Cuenta con 4 filtros superiores (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto`) y botón `BUSCAR`. | **Sin panel superior de filtros.** La tarjeta principal carga directamente la grilla de pendientes `MAYORISTA` con los controles propios de la tabla. |
| **Columnas de la Grilla** | 14 columnas exactas. | **15 columnas exactas** (incorpora la columna **`DURACIÓN`** en la posición 6). |
| **Validación Presupuestal al Aprobar** | Ejecuta validación presupuestal automática a nivel de subproyecto y fase actual (PEP / línea OPEX) tras modal simple de confirmación irreversible. | **No ejecuta validación presupuestal automática a nivel de subproyecto.** Abre el modal **`APROBAR COTIZACIÓN`** exigiendo asociar directamente al `ITEMPLAN` los datos presupuestales: **`PEP 2` y `GRAFO`** (CAPEX) o **`LÍNEA OPEX`, `CECO`, `CUENTA` y `ÁREA FUNCIONAL`** (OPEX, manual o desde `LISTA DE COMBINATORIAS`). |
| **Devolución y Rechazo** | Modales obligatorios `Motivo de devolución` (rollback a `/reCoti`) y `Motivo de rechazo`. | **Hereda el mismo comportamiento base** de `/valCoti`. |

### 1.3 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT — 100% Integratel TDP)

Conforme al catálogo oficial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a `/getValidarCotizacionPex` exige el **Permiso DB `420` (`Validar Cotización Mayorista`, Padre `230`)**, asignado exclusivamente a **7 perfiles internos de Integratel (TDP)** (**0 perfiles EECC**):

| ID Perfil | Nombre Oficial del Perfil Técnico (SSOT) | Familia Funcional | Actor | Scope JWT Target | Atribuciones Exclusivas TDP |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Revisión de evidencias, Devolver, Rechazar y Aprobar asociando datos CAPEX (`PEP 2`/`GRAFO`) u OPEX (`LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL`). |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Validación técnica/presupuestal y dictamen de cotizaciones del proyecto `MAYORISTA`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Soporte operativo, auditoría de evidencias y asociación presupuestal en `MAYORISTA`. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Supervisión y dictamen resolutivo en obras del proyecto `MAYORISTA`. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Evaluación técnica y validación de cotizaciones mayoristas PEX/HFC. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_mayorista:write` | Soporte transversal de flujo y trazabilidad de aprobaciones mayoristas. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría técnica integral y soporte sobre `/getValidarCotizacionPex`. |

### 1.4 Matriz de Gobernanza RACI

| Actividad en `VALIDAR COTIZACIÓN MAYORISTA` | Gestor Integratel (TDP) | Empresa Colaboradora (EECC) | HubLean Core | Módulos Relacionados (`/reCoti`, `/bandejaCotizacionRed`, OC) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Carga directa de grilla `MAYORISTA` y revisión de `EVIDENCIA`** | **A / R** | Sin acceso | **R** (Carga pendientes `MAYORISTA` sin panel de filtros) | I |
| **2. Aprobar cotización CAPEX (`PEP 2` + `GRAFO`)** | **A / R** | I (Consulta en historial) | **R** (Asocia `PEP 2`/`GRAFO` al `ITEMPLAN`) | **I** (Actualiza historial y dispara solicitud OC por `MONTO MO`) |
| **3. Aprobar cotización OPEX (`LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL`)** | **A / R** | I (Consulta en historial) | **R** (Autocompleta desde `LISTA DE COMBINATORIAS` y asocia al `ITEMPLAN`) | **I** (Actualiza historial y dispara solicitud OC por `MONTO MO`) |
| **4. Devolver (rollback) o Rechazar cotización** | **A / R** | I (Recibe en `/reCoti` si devuelto) | **R** (Comportamiento heredado de `/valCoti`) | **I** (Retorna a `/reCoti` o actualiza historial en `/bandejaCotizacionRed`) |

---

## 2. Ausencia de Filtros Superiores y Estructura de la Grilla Principal (15 Columnas)

### 2.1 Comportamiento de Carga (Sin Panel Superior de Filtros)

* **Sin Panel Superior de Filtros:** A diferencia de `Validar Cotización Red` (`/valCoti`), esta vista **no presenta filtros superiores** (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto` ni botón `BUSCAR`).
* Al ingresar al módulo, la tarjeta principal **carga directamente la grilla** con todos los expedientes pendientes del proyecto **`MAYORISTA`**, disponiendo del filtrado dinámico mediante el buscador interno de la tabla.

### 2.2 Controles Utilitarios y Pie de Tabla

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de filtrado dinámico en tiempo real sobre las columnas visibles de la tabla.
* **Selector de Paginación Configurable:** Inicializado por defecto en **`15 Filas`**.
* **Botones Utilitarios de Cabecera:** **Imprimir**, **Pantalla Completa (Full Screen)** y **Descarga / Exportación**.
* **Pie de Tabla:** Contador de registros y paginación numérica.

### 2.3 Columnas Exactas de la Tabla Principal (15 Columnas — con Encabezados TO-BE `EVIDENCIA` y `ACCIONES`)

| N° | Cabecera AS-IS | Cabecera Normalizada TO-BE | Tipo / Ejemplo Real | Descripción Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | *(Sin encabezado)* | **`EVIDENCIA`** *(Requerimiento TO-BE)* | Botón de documento/evidencia | Permite abrir/descargar el archivo de cotización/evidencia cargado por la EECC. |
| **2** | **`ITEMPLAN`** | **`ITEMPLAN`** | Alfanumérico | Código identificador único de la obra. |
| **3** | **`MONTO MO`** | **`MONTO MO`** | Moneda / Decimal | Importe cotizado de Mano de Obra. |
| **4** | **`MONTO MAT`** | **`MONTO MAT`** | Moneda / Decimal | Importe cotizado de Materiales. |
| **5** | **`MONTO TOTAL`** | **`MONTO TOTAL`** | Moneda / Decimal | Sumatoria total cotizada (`MONTO MO` + `MONTO MAT`). |
| **6** | **`DURACIÓN`** | **`DURACIÓN`** | Numérico (`0.00` en registros observados) | Duración en días/valor asociado a la cotización de la obra (columna diferencial respecto a `/valCoti`). |
| **7** | **`PROYECTO`** | **`PROYECTO`** | Texto (`MAYORISTA`) | Proyecto macro asociado; en esta bandeja corresponde siempre a **`MAYORISTA`**. |
| **8** | **`SUBPROYECTO`** | **`SUBPROYECTO`** | Texto | Subproyecto técnico dentro de `MAYORISTA`; determina si la obra opera bajo flujo presupuestal **CAPEX** u **OPEX** en el modal de aprobación. |
| **9** | **`EECC`** | **`EECC`** | Texto (`LARI`, `TECHTRONIC`, `COMFICA`) | Razón social de la Empresa Colaboradora asignada. |
| **10** | **`JEFATURA`** | **`JEFATURA`** | Texto (`LIMA`, `PUNO`, `HUARAZ`, `HUANUCO`) | Jefatura territorial asignada. |
| **11** | **`REGION`** | **`REGION`** | Texto (`NOR ORIENTE`, `LIMA`, `SUR`) | Región territorial asignada. |
| **12** | **`ESTADO PLAN`** | **`ESTADO PLAN`** | Estado (`Pre Registro`) | Estado operativo actual del ItemPlan. |
| **13** | **`FECHA ENVIO`** | **`FECHA ENVIO`** | Fecha (`DD/MM/YYYY`) | Fecha en que la EECC envió la cotización a validación. |
| **14** | **`USUARIO ENVIO`** | **`USUARIO ENVIO`** | Texto | Usuario de la EECC que envió la cotización. |
| **15** | *(Sin encabezado)* | **`ACCIONES`** *(Requerimiento TO-BE)* | Grupo de 3 botones de gestión | **Devolver cotización** (heredado de `/valCoti`), **Aprobar cotización** (abre modal **`APROBAR COTIZACIÓN`** CAPEX/OPEX) y **Rechazar cotización** (heredado de `/valCoti`). |

---

## 3. Flujo del Botón de Aprobación — Modal `"APROBAR COTIZACIÓN"` (Diferencia Central)

Al accionar el botón de aprobación en la columna `ACCIONES`, el sistema despliega el modal **`APROBAR COTIZACIÓN`** (con control de cierre **`X`** y botón de confirmación **`Aceptar`**), cuya estructura interna se adapta automáticamente según el subproyecto `MAYORISTA` sea **CAPEX** u **OPEX**.

### 3.1 Escenario A — Subproyecto `MAYORISTA` Tipo **CAPEX**

* **Campos Superiores Editables (Ingreso Manual Obligatorio):**
  1. **`PEP 2`:** Campo de texto para digitar manualmente el código de Elemento PEP 2 (placeholder con formato `P-0000-...`).
  2. **`GRAFO`:** Campo de texto para digitar manualmente el código de Grafo SAP (placeholder numérico de ceros).
* **Sección Inferior — `"LISTA DE PEPS"`:**
  * **Controles propios de tabla:** Buscador **`"Buscar registros..."`**, selector **`"15 Filas"`**, botones de **Imprimir**, **Pantalla Completa** y **Descarga**.
  * **Columnas Exactas (5 Columnas):**

| N° | Columna Exacta (`LISTA DE PEPS`) | Descripción Funcional |
| :---: | :--- | :--- |
| **1** | **`ITEMPLAN`** | Código de obra asociado. |
| **2** | **`PEP2`** | Código de Elemento PEP 2 vinculado. |
| **3** | **`GRAFO`** | Código de Grafo SAP vinculado. |
| **4** | **`ÁREA`** | Área o imputación relacionada. |
| **5** | **`ACCIÓN`** | Control operativo de fila. |

  * **Estado Vacío Observado:** `"Ningún dato disponible en esta tabla"` / `"Mostrando 0 a 0 de un total de 0 registros"`.
* **Regla de Negocio CAPEX Mayorista:** El sistema **no valida automáticamente** la configuración presupuestal a nivel de subproyecto; el Gestor TDP debe ingresar manualmente la **`PEP 2`** y el **`GRAFO`** para asociarlos directamente al `ITEMPLAN` y confirmar mediante el botón **`Aceptar`**.

### 3.2 Escenario B — Subproyecto `MAYORISTA` Tipo **OPEX**

* **Campos Superiores (Ingreso Manual o Autocompletado desde Tabla):**
  1. **`LÍNEA OPEX`** (ej. `SIN LINEA`)
  2. **`CECO`**
  3. **`CUENTA`**
  4. **`ÁREA FUNCIONAL`**
* **Sección Inferior — `"LISTA DE COMBINATORIAS"`:**
  * **Controles propios de tabla:** Buscador **`"Buscar registros..."`**, selector **`"15 Filas"`**, botones de **Imprimir**, **Pantalla Completa** y **Descarga**.
  * **Pie de tabla:** Contador de registros (`Mostrando X a Y de Z registros`) y paginación numérica.
  * **Columnas Exactas (8 Columnas):**

| N° | Columna Exacta (`LISTA DE COMBINATORIAS`) | Descripción Funcional |
| :---: | :--- | :--- |
| **1** | **`CECO`** | Centro de Costo de la combinatoria OPEX. |
| **2** | **`CUENTA`** | Cuenta contable asociada. |
| **3** | **`ÁREA FUNCIONAL`** | Área funcional imputada. |
| **4** | **`MONTO`** | Importe presupuestal disponible en la combinatoria. |
| **5** | **`FASE`** | Fase presupuestal aplicable. |
| **6** | **`LÍNEA OPEX`** | Denominación de la línea OPEX. |
| **7** | **`ESTADO`** | Estado de vigencia de la combinatoria (ej. `ACTIVO`). |
| **8** | **`ACCIÓN`** | Selector excluyente tipo radio por fila para elegir la combinatoria. |

  * **Interacción de Autocompletado y Deselección:**
    - Al accionar el selector tipo radio de la columna `ACCIÓN` sobre una fila de `LISTA DE COMBINATORIAS`, el control cambia a **estado seleccionado (ícono de verificación)** y los 4 campos superiores (**`LÍNEA OPEX`**, **`CECO`**, **`CUENTA`** y **`ÁREA FUNCIONAL`**) se **autocompletan automáticamente** con los valores de esa fila.
    - Al desmarcar dicha combinatoria, los 4 campos superiores **vuelven a quedar vacíos**.
* **Regla de Negocio OPEX Mayorista:** El Gestor TDP puede digitar manualmente los 4 campos o seleccionarlos desde **`LISTA DE COMBINATORIAS`** para asociarlos directamente al `ITEMPLAN` y confirmar mediante el botón **`Aceptar`**.

> [!IMPORTANT]
> **Brecha AS-IS Corroborada vs. Requerimiento Mandatorio TO-BE en Devolución y Rechazo:**  
> En el AS-IS de `/getValidarCotizacionPex` (corroborado en pruebas reales), tanto **`Devolver`** (`"Esta seguro de Devolver la Cotizacion?"`, con etiqueta de botón errónea `"Si, rechazar!"`) como **`Rechazar`** (`"Esta seguro de Cancelar la Cotizacion?"`, botón `"Si, rechazar!"`) despliegan únicamente un diálogo de confirmación simple **sin campo de comentario**.  
> **Definición TO-BE:** Ambos flujos deben tener **el mismo comportamiento que `Validar Cotización Red` (`/valCoti`)**, incorporando obligatoriamente un **campo de comentario/motivo** tanto en la devolución (`Motivo de devolución`, botón **`Sí, devolver!`**) como en el rechazo (`Motivo de rechazo`, botón **`Sí, rechazar!`**) persistido en `Historial de acciones`.

---

## 4. Mejoras y Estandarizaciones Obligatorias del Modelo Objetivo (TO-BE)

| Brecha / Aspecto AS-IS | Requerimiento Obligatorio TO-BE |
| :--- | :--- |
| **Modales de Devolución y Rechazo sin comentario** (`"Esta seguro de Devolver/Cancelar la Cotizacion?"`, ambos con botón `"Si, rechazar!"`) | Homologar obligatoriamente con `Validar Cotización Red` (`/valCoti`): incorporar **campo de comentario/motivo obligatorio** (`Motivo de devolución` con botón **`Sí, devolver!`** y `Motivo de rechazo` con botón **`Sí, rechazar!`**), bloqueando confirmación vacía (`MSG-FIJ-845`) y registrando el motivo en `Historial de acciones`. |
| **Columnas 1 y 15 sin encabezado** | Incorporar explícitamente el encabezado **`EVIDENCIA`** en la Columna 1 y el encabezado **`ACCIONES`** en la Columna 15 de la grilla principal (en alineación directa con `Validar Cotización Red`). |
| **Mensajes finales de confirmación y éxito** | Estandarizar los mensajes posteriores tras aprobar (asociando `PEP 2`/`GRAFO` o combinatoria `OPEX`), devolver o rechazar para que muestren explícitamente el **código de `ITEMPLAN`** procesado y la **acción ejecutada**. |
| **Trazabilidad unificada entre bandejas** | Garantizar que **`FECHA ENVIO`** y **`USUARIO ENVIO`** exhibidos en esta bandeja coincidan exactamente con `Historial de acciones` y con los módulos de consulta (`Consulta Cotización Red`). |

---

## 5. Diagramas del Proceso (Mermaid Nativo)

### 5.1 Diagrama de Flujo Operativo de `VALIDAR COTIZACIÓN MAYORISTA` (CAPEX vs. OPEX)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Exclusivo Gestor TDP y Carga Directa sin Panel de Filtros"]
        Start(["🟢 Inicio: Gestor TDP accede a VALIDAR COTIZACIÓN MAYORISTA (/getValidarCotizacionPex)"]) --> Auth{"¿Sesión activa y Permiso DB 420 (TDP)?"}
        Auth -- "No (Incluye EECC)" --> Deny["🔴 Bloqueo de Acceso: MSG-FIJ-842"]
        Auth -- "Sí" --> AutoGrid["Carga directa de grilla de 15 columnas (Solo PROYECTO = MAYORISTA | incluye DURACIÓN | TO-BE: EVIDENCIA y ACCIONES | 15 Filas | Buscar registros)"]
        AutoGrid --> RevEvi["Revisar archivo adjunto en EVIDENCIA y montos MO / MAT / TOTAL"]
    end

    subgraph S2 ["2. Dictamen en Columna ACCIONES (Heredado de /valCoti + Modal APROBAR COTIZACIÓN)"]
        RevEvi --> Decision{"¿Acción seleccionada en ACCIONES?"}

        Decision -- "Devolver cotización" --> Dev["Flujo heredado de /valCoti: Motivo de devolución -> Rollback a REGISTRAR COTIZACIÓN (/reCoti)"]
        Dev --> EndDev(["🔴 Fin: Cotización Mayorista Devuelta a EECC"])

        Decision -- "Rechazar cotización" --> Rech["Flujo heredado de /valCoti: Motivo de rechazo -> Retiro de bandeja y registro en historial"]
        Rech --> EndRech(["🔴 Fin: Cotización Mayorista Rechazada"])

        Decision -- "Aprobar cotización" --> OpenModal["Abrir modal APROBAR COTIZACIÓN (sin validación automática por subproyecto)"]
        OpenModal --> SubType{"¿Tipo presupuestal del SUBPROYECTO MAYORISTA?"}

        SubType -- "CAPEX" --> CapexModal["Modal CAPEX: Ingreso manual de PEP 2 (P-0000-...) y GRAFO + sección inferior LISTA DE PEPS (5 columnas)"]
        CapexModal --> ConfirmCapex["Asociar PEP 2 y GRAFO al ITEMPLAN -> pulsar Aceptar"]

        SubType -- "OPEX" --> OpexModal["Modal OPEX: Campos LÍNEA OPEX, CECO, CUENTA, ÁREA FUNCIONAL + LISTA DE COMBINATORIAS (8 columnas)"]
        OpexModal --> SelectMode{"¿Ingreso manual o selección en LISTA DE COMBINATORIAS?"}
        SelectMode -- "Seleccionar fila (radio -> verificación)" --> AutoFill["Autocompleta LÍNEA OPEX, CECO, CUENTA y ÁREA FUNCIONAL (al desmarcar quedan vacíos)"]
        SelectMode -- "Ingreso manual" --> ManualFill["Gestor TDP digita los 4 datos OPEX directamente"]
        AutoFill --> ConfirmOpex["Asociar combinatoria OPEX al ITEMPLAN -> pulsar Aceptar"]
        ManualFill --> ConfirmOpex

        ConfirmCapex --> PostApr["Confirmación TO-BE con código ITEMPLAN, trazabilidad unificada y retiro de fila"]
        ConfirmOpex --> PostApr
        PostApr --> EndApr(["🔴 Fin: Cotización Mayorista Aprobada"])
    end
```

### 5.2 Diagrama de Secuencia E2E (Modal `APROBAR COTIZACIÓN` CAPEX y OPEX)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP - Exclusivo)
    participant UI as Consola VALIDAR COTIZACIÓN MAYORISTA (/getValidarCotizacionPex)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PlanObra / Cotización / PEPs / Combinatorias OPEX)

    Note over TDP,DB: 1. Ingreso y Carga Directa sin Filtros Superiores
    TDP->>UI: Accede a /getValidarCotizacionPex
    UI->>Core: GET pendientes de validación exclusivos de PROYECTO = MAYORISTA (Permiso DB 420)
    Core->>DB: Consulta 15 columnas (incluyendo DURACIÓN, FECHA ENVIO y USUARIO ENVIO)
    Core-->>UI: Renderiza grilla directa (TO-BE con encabezados EVIDENCIA y ACCIONES)
    TDP->>UI: Revisa evidencia adjunta y pulsa Aprobar cotización

    alt 2A. Subproyecto MAYORISTA tipo CAPEX
        UI->>Core: GET datos del modal APROBAR COTIZACIÓN (CAPEX) y LISTA DE PEPS
        Core->>DB: Consulta PEPs vinculadas al ItemPlan (5 columnas: ITEMPLAN, PEP2, GRAFO, ÁREA, ACCIÓN)
        Core-->>UI: Abre modal CAPEX (PEP 2, GRAFO y LISTA DE PEPS)
        TDP->>UI: Ingresa manualmente PEP 2 y GRAFO y pulsa Aceptar
        UI->>Core: POST aprobación asociando PEP 2 y GRAFO directamente al ITEMPLAN
        Core->>DB: Persiste asociación presupuestal, actualiza historial y retira fila
        Core-->>UI: Muestra confirmación (TO-BE con código ITEMPLAN)
    else 2B. Subproyecto MAYORISTA tipo OPEX
        UI->>Core: GET datos del modal APROBAR COTIZACIÓN (OPEX) y LISTA DE COMBINATORIAS
        Core->>DB: Consulta combinatorias OPEX activas (8 columnas: CECO, CUENTA, ÁREA FUNCIONAL, MONTO, FASE, LÍNEA OPEX, ESTADO, ACCIÓN)
        Core-->>UI: Abre modal OPEX con tabla LISTA DE COMBINATORIAS
        TDP->>UI: Selecciona fila mediante radio en ACCIÓN (cambia a verificación)
        UI-->>TDP: Autocompleta LÍNEA OPEX, CECO, CUENTA y ÁREA FUNCIONAL (si desmarca, limpia campos)
        TDP->>UI: Pulsa Aceptar
        UI->>Core: POST aprobación asociando combinatoria OPEX directamente al ITEMPLAN
        Core->>DB: Persiste asociación OPEX, actualiza historial y retira fila
        Core-->>UI: Muestra confirmación (TO-BE con código ITEMPLAN)
    end
```

---

## 6. Reglas de Negocio Vinculadas y Matriz de Mensajes (SSOT)

### 6.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control RBAC Exclusivo TDP):** Exige sesión activa y Permiso DB `420` (Padre `230`) asignado exclusivamente a los 7 perfiles internos de Integratel (TDP). Perfiles EECC quedan bloqueados.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Trazabilidad Unificada de `FECHA ENVIO`, `USUARIO ENVIO` y Dictámenes):** Garantiza coincidencia exacta de `FECHA ENVIO` y `USUARIO ENVIO` con `Historial de acciones` y con `Consulta Cotización Red`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Enrutamiento Automático Exclusivo de `MAYORISTA`):** Toda cotización enviada desde `/reCoti` cuyo proyecto sea `MAYORISTA` (CAPEX u OPEX) ingresa automáticamente a `/getValidarCotizacionPex` en estado `Pre Registro`.
* **[RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md) (Asociación Presupuestal Directa sin Validación Automática por Subproyecto):** A diferencia de `/valCoti`, en `VALIDAR COTIZACIÓN MAYORISTA` no se valida automáticamente presupuesto a nivel de subproyecto; la imputación se realiza directamente en el modal `APROBAR COTIZACIÓN` (`PEP 2`/`GRAFO` para CAPEX o `LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL` para OPEX).
* **[RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md) (Auditoría de Evidencia y Estandarización de Columnas TO-BE):** Expone la evidencia adjunta en la Columna 1 (`EVIDENCIA` TO-BE) y las acciones en la Columna 15 (`ACCIONES` TO-BE).
* **[RN-FIJ-016](../../../../../01_glosario/reglas_negocio/fija.md) (Autocompletado Bidireccional en `LISTA DE COMBINATORIAS` OPEX):** Marcar una combinatoria activa en `ACCIÓN` (verificación) puebla automáticamente `LÍNEA OPEX`, `CECO`, `CUENTA` y `ÁREA FUNCIONAL`; desmarcarla limpia los 4 campos.
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Homologación TO-BE de Devolución y Rechazo con Comentario Obligatorio):** Corrige la brecha AS-IS (diálogos simples sin campo de texto y botón erróneo `Si, rechazar!` en devolución) exigiendo en TO-BE comentario/motivo obligatorio tanto en Devolución (rollback hacia `/reCoti`, botón `Sí, devolver!`) como en Rechazo (botón `Sí, rechazar!`), igual que en `/valCoti`.
* **[RN-FIJ-018](../../../../../01_glosario/reglas_negocio/fija.md) (Integridad Económica):** `MONTO TOTAL` equivale exactamente a `MONTO MO` + `MONTO MAT`.
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Regla Transversal de Solicitud OC Heredada):** Al aprobar la cotización, cualquier generación de solicitud de creación de Orden de Compra considera exclusivamente `MONTO MO` (el componente `MAT` nunca se contabiliza en solicitudes de OC).
* **[RN-FIJ-020](../../../../../01_glosario/reglas_negocio/fija.md) (Estandarización de Confirmaciones TO-BE):** Todo mensaje final tras aprobar, devolver o rechazar debe incluir explícitamente el código `ITEMPLAN` procesado y la acción ejecutada.

### 6.2 Matriz SSOT de Mensajes y Excepciones Operativas

| Causa / Disparador | Código Formal SSOT | Condición de Control | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| Caducidad de sesión activa | `MSG-FIJ-841` | Sesión expirada | Redirige al login bloqueando operaciones. | `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."` |
| Perfil sin Permiso DB `420` o intento de EECC | `MSG-FIJ-842` | Acceso no autorizado (`403`) | Deniega el acceso a la consola mayorista. | `"Acceso denegado: Se requiere Permiso DB 420 (Validar Cotización Mayorista) exclusivo para Gestores de Integratel (TDP)."` |
| Sin registros en grilla o en `LISTA DE PEPS` | `MSG-FIJ-843` | `DATA_NOT_FOUND` | Muestra estado vacío en la tabla correspondiente. | `"Ningún dato disponible en esta tabla"` |
| Datos presupuestales incompletos al pulsar `Aceptar` | `MSG-FIJ-844` | `PEP 2`/`GRAFO` vacíos (CAPEX) o campos OPEX incompletos | Bloquea confirmación solicitando completar la imputación presupuestal. | `"Debe ingresar o seleccionar los datos presupuestales requeridos para aprobar la cotización."` |
| Motivo vacío en Devolución o Rechazo (heredado `/valCoti`) | `MSG-FIJ-845` | Campo de motivo vacío | Impide confirmar hasta ingresar sustento obligatorio. | `"Debe ingresar un motivo."` |
| Aprobación Mayorista completada (estandarización TO-BE) | `MSG-FIJ-846` | Asociación CAPEX/OPEX persistida | Confirma aprobación incluyendo código `ITEMPLAN` y retira la fila. | `"Operación Exitosa: Se aprobó la cotización del ItemPlan [ITEMPLAN] con los datos presupuestales asociados."` |
| Devolución / Rechazo completado (heredado `/valCoti` + TO-BE) | `MSG-FIJ-847` | Dictamen persistido | Confirma devolución (rollback a `/reCoti`) o rechazo indicando `ITEMPLAN`. | `"Operación Exitosa: Se registró la acción sobre el ItemPlan [ITEMPLAN]."` |

---

## 7. Desglose Operacional INVEST, Criterios Gherkin BDD y Control de Cambios

### 7.1 Catálogo de Capacidades Operativas Nucleares (`HU-FIJ-043`, `HU-FIJ-308`)

* **Capacidad 1 — Bandeja Directa de Validación `MAYORISTA` (Sin Panel de Filtros, 15 Columnas con `DURACIÓN`, `EVIDENCIA` y `ACCIONES`) [`HU-FIJ-043`]:** Acceso exclusivo TDP (Permiso DB `420`), carga automática de todas las obras del proyecto `MAYORISTA` (CAPEX y OPEX) sin filtros superiores, grilla de 15 columnas (incorporando `DURACIÓN` y encabezados TO-BE `EVIDENCIA` y `ACCIONES`), buscador `"Buscar registros..."`, paginador `15 Filas`, Imprimir, Pantalla Completa, Descarga y acciones heredadas de devolución/rechazo desde `/valCoti`.
* **Capacidad 2 — Aprobación Presupuestal Directa en Modal `"APROBAR COTIZACIÓN"` (Modo CAPEX `PEP 2`/`GRAFO` y Modo OPEX `LISTA DE COMBINATORIAS`) [`HU-FIJ-308`]:** Modal adaptable según el subproyecto `MAYORISTA`: (A) CAPEX con ingreso manual de `PEP 2` (`P-0000-...`) y `GRAFO` más tabla `LISTA DE PEPS` (5 columnas); (B) OPEX con campos `LÍNEA OPEX`, `CECO`, `CUENTA` y `ÁREA FUNCIONAL` y tabla `LISTA DE COMBINATORIAS` (8 columnas) con selección/deselección por radio y autocompletado automático, más confirmación `Aceptar` estandarizada con el código `ITEMPLAN`.

### 7.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Validación y Asociación Presupuestal en VALIDAR COTIZACIÓN MAYORISTA (/getValidarCotizacionPex)

  Escenario: Acceso exclusivo TDP y carga directa de grilla de 15 columnas sin panel superior de filtros
    Dado que un Gestor de Integratel (TDP) con Permiso DB 420 ingresa a "VALIDAR COTIZACIÓN MAYORISTA" (/getValidarCotizacionPex)
    Entonces la vista carga directamente la grilla de 15 columnas sin mostrar panel superior de filtros ni botón "BUSCAR"
    Y lista únicamente expedientes con "PROYECTO" igual a "MAYORISTA" incluyendo la columna "DURACIÓN" y los encabezados TO-BE "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 15)
    Y cualquier intento de acceso de un perfil EECC es bloqueado con HTTP 403.

  Escenario: Aprobación de obra MAYORISTA tipo CAPEX mediante ingreso manual de PEP 2 y GRAFO
    Dado que el Gestor TDP selecciona una obra de subproyecto MAYORISTA tipo CAPEX y acciona "Aprobar cotización"
    Entonces se abre el modal "APROBAR COTIZACIÓN" mostrando los campos editables "PEP 2" (placeholder "P-0000-...") y "GRAFO" junto con la tabla inferior "LISTA DE PEPS" de 5 columnas ("ITEMPLAN", "PEP2", "GRAFO", "ÁREA", "ACCIÓN")
    Cuando el Gestor TDP ingresa manualmente la "PEP 2" y el "GRAFO" y pulsa "Aceptar"
    Entonces el sistema asocia los datos CAPEX directamente al "ITEMPLAN" sin exigir validación automática previa por subproyecto
    Y muestra la confirmación estandarizada incluyendo el código "ITEMPLAN" (TO-BE).

  Escenario: Aprobación de obra MAYORISTA tipo OPEX con autocompletado desde LISTA DE COMBINATORIAS
    Dado que el Gestor TDP selecciona una obra de subproyecto MAYORISTA tipo OPEX y acciona "Aprobar cotización"
    Entonces se abre el modal "APROBAR COTIZACIÓN" con los campos "LÍNEA OPEX", "CECO", "CUENTA", "ÁREA FUNCIONAL" y la tabla "LISTA DE COMBINATORIAS" de 8 columnas
    Cuando el Gestor TDP marca una fila en la columna "ACCIÓN" de "LISTA DE COMBINATORIAS"
    Entonces el selector cambia a verificación y los 4 campos superiores se autocompletan automáticamente con los valores de esa combinatoria
    Cuando desmarca la misma fila
    Entonces los 4 campos superiores vuelven a quedar vacíos
    Cuando vuelve a seleccionar una combinatoria o ingresa los datos manualmente y pulsa "Aceptar"
    Entonces el sistema asocia la combinatoria OPEX al "ITEMPLAN" y muestra la confirmación estandarizada incluyendo el código "ITEMPLAN" (TO-BE).
```

### 7.3 Trazabilidad de Historias de Usuario Borrador (Sincronización `04_borradores/`)

| ID Historia | Capacidad Operativa Cubierta | Rol Principal | Estado | Borrador Relativo |
| :---: | :--- | :--- | :---: | :--- |
| **`HU-FIJ-043`** | Bandeja Directa Exclusiva TDP `MAYORISTA` (Sin Filtros, 15 Columnas con `DURACIÓN`, `EVIDENCIA` y `ACCIONES`) y Acciones Heredadas | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-043-input.md](../../../../../04_borradores/HU-FIJ-043/HU-FIJ-043-input.md) |
| **`HU-FIJ-308`** | Aprobación Presupuestal Directa en Modal `APROBAR COTIZACIÓN` (CAPEX `PEP 2`/`GRAFO` y OPEX `LISTA DE COMBINATORIAS`) | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-308-input.md](../../../../../04_borradores/HU-FIJ-308/HU-FIJ-308-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Validador CoE | Creación inicial del flujo `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`. |
| `2.0.0` | 2026-12-18 | Antigravity AI (Analista Docs-as-Code) | Reestructuración integral basada en pruebas reales, herencia de `Validar Cotización Red` (`/valCoti`) y estandarizaciones TO-BE: acceso exclusivo de Gestor TDP (7 perfiles SSOT del Permiso DB `420`, 0 perfiles EECC), alcance automático exclusivo para todas las obras de proyecto `MAYORISTA` (CAPEX y OPEX), ausencia de panel superior de filtros, grilla exacta de 15 columnas (incorporando `DURACIÓN` y encabezados TO-BE `EVIDENCIA` y `ACCIONES`), ausencia de validación presupuestal automática a nivel de subproyecto, especificación completa de los dos modos del modal `APROBAR COTIZACIÓN` (`PEP 2`/`GRAFO` + `LISTA DE PEPS` de 5 columnas para CAPEX; `LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL` + `LISTA DE COMBINATORIAS` de 8 columnas con autocompletado y limpieza bidireccional para OPEX), nota de alcance de pruebas y estandarización TO-BE de mensajes con código `ITEMPLAN` y trazabilidad unificada de `FECHA ENVIO` / `USUARIO ENVIO`. |
