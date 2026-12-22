---
flow_id: "FL-FIJ-RT-VALCOTI"
name: "Flujo Oficial de Validar Cotización Red (VALIDAR COTIZACION)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "cotizacion"
application: "HubLean / Plan Obra 2.0"
version: "2.0.0"
status: "APROBADO"
permission_db_id: 115
permission_parent_id: 230
module_id: 2
route: "/valCoti"
legacy_controller: "cf_cotizacion/C_validar_cotizacion"
legacy_view: "vf_cotizacion/v_validar_cotizacion"
legacy_model: "mf_cotizacion/m_validar_cotizacion"
parent_epic: "HL-133"
related_flows:
  - "cotizacion-registro_cotizacion_red.md"
  - "cotizacion-consulta_cotizacion_red.md"
child_flows:
  - "validar_cotizacion_red/subflujo_01_consulta_filtrado_bandeja_validacion.md"
  - "validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md"
  - "validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md"
  - "validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md"
  - "validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md"
child_stories:
  - "HU-FIJ-042"
  - "HU-FIJ-304"
  - "HU-FIJ-305"
  - "HU-FIJ-306"
  - "HU-FIJ-307"
rbac:
  authorized_profiles:
    - id: 104
      name: "DESPLIEGUE_APAGADOS_GESTOR"
      role: "Gestor de Integratel (TDP - Despliegue Apagados)"
    - id: 110
      name: "DESPLIEGUE_REDES_GESTOR"
      role: "Gestor de Integratel (TDP - Despliegue Redes)"
    - id: 131
      name: "TERRITORIO_INGENIERIA_SISEGOS_GESTOR"
      role: "Gestor de Integratel (TDP - Sisegos)"
    - id: 129
      name: "TERRITORIO_INGENIERIA_VERTICAL_GESTOR"
      role: "Gestor de Integratel (TDP - Vertical)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor de Integratel (TDP - Territorio Ingeniería)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 124
      name: "TERRITORIO_PEX_GESTOR"
      role: "Gestor de Planta Externa (TDP)"
    - id: 150
      name: "TERRITORIO_PEX_CERTIFICADOR"
      role: "Certificador de Planta Externa (TDP)"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
      role: "Operaciones PEX / HFC (TDP)"
    - id: 114
      name: "OYM_CENTROLIMA_GESTOR"
      role: "Gestor O&M Centro Lima (TDP)"
    - id: 115
      name: "OYM_NORORIENTE_GESTOR"
      role: "Gestor O&M Nororiente (TDP)"
    - id: 121
      name: "OYM_JEFE"
      role: "Jefatura O&M (TDP)"
    - id: 146
      name: "PLANACCESOS_TRANSPORTE_GESTOR"
      role: "Gestor Planificación y Accesos (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Auditoría (TDP)"
    - id: 161
      name: "SEGOPE_SOD_ANALISTA"
      role: "Analista SoD y Seguridad Operativa (TDP)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-VAL-01"
  - "RN-VAL-02"
  - "RN-VAL-03"
  - "RN-VAL-04"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "validacion", "cotizacion_red"]
  child_stories:
    - "HU-FIJ-042"
    - "HU-FIJ-304"
    - "HU-FIJ-305"
    - "HU-FIJ-306"
    - "HU-FIJ-307"
legacy_trace:
  route: "/valCoti"
  controller: "C_validar_cotizacion"
  method: "index"
  permission_db_id: 115
  permission_parent_id: 230
  permission_name: "Validar Cotizacion RED"
  ajax_endpoints:
    - "/valCoti"
    - "/valCoti/evidencias"
    - "/validarCotizacion"
  tables_read: ["planobra", "planobra_cotizacion", "sap_detalle", "cuenta_opex_pep"]
  views: ["v_validar_cotizacion"]
last_updated: "2026-12-18"
---

# Validar Cotización Red — `VALIDAR COTIZACION` (`/valCoti`)

> **Identificador del Flujo:** `FL-FIJ-RT-VALCOTI`  
> **Título Literal en Pantalla:** `VALIDAR COTIZACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `despliegue_fija` / `cotizacion`  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Controlador Backend Legacy:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso Oficial RBAC:** `ID 115` — **Validar Cotizacion RED** (Padre: `230` — *Cotización*, Módulo: `2` — Red Fija, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Ruta Oficial:** `/valCoti` *(Acceso exclusivo de Gestor de Integratel TDP — sin acceso para EECC)*  
> **Flujos Relacionados del Ciclo:** [cotizacion-registro_cotizacion_red.md](cotizacion-registro_cotizacion_red.md) (*Registrar Cotización* — `/reCoti`) | [cotizacion-consulta_cotizacion_red.md](cotizacion-consulta_cotizacion_red.md) (*Consulta Cotización Red* — `/bandejaCotizacionRed`)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-042`, `HU-FIJ-304`, `HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), `RN-VAL-01`, `RN-VAL-02`, `RN-VAL-03`, `RN-VAL-04`  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales con estandarizaciones TO-BE)

---

## 1. Actor Exclusivo, Objetivo y Gobernanza RBAC

### 1.1 Actor Exclusivo, Objetivo y Relación con Otros Módulos

El módulo **`VALIDAR COTIZACION`** (`/valCoti`) constituye la bandeja de control y dictamen resolutivo operada **exclusivamente por el Gestor de Integratel (TDP)**.

* **Restricción de Acceso (Exclusivo TDP):** La Empresa Colaboradora (EECC) **no tiene acceso** a este módulo ni puede ingresar a `/valCoti`.
* **Objetivo:** Permitir al Gestor de Integratel (TDP) revisar el archivo de cotización/evidencia y los montos remitidos por la EECC para decidir entre **Devolver**, **Rechazar** o **Aprobar** la cotización. En caso de aprobación, el sistema valida la disponibilidad presupuestal (**CAPEX** u **OPEX**) del subproyecto para la fase actual y dispara la generación automática de la solicitud de creación de Orden de Compra (OC) tomando **exclusivamente el monto de Mano de Obra (`MONTO MO`)**.
* **Relación con Otros Módulos del Ciclo:**
  * **Registrar Cotización ([cotizacion-registro_cotizacion_red.md](cotizacion-registro_cotizacion_red.md), `REGISTRAR COTIZACIÓN` — `/reCoti`):** Módulo origen desde el cual la EECC envía formalmente la cotización para revisión, viajando automáticamente hacia esta bandeja; asimismo, recibe el expediente de retorno cuando el Gestor TDP ejecuta una **devolución (rollback)**.
  * **Consulta Cotización Red ([cotizacion-consulta_cotizacion_red.md](cotizacion-consulta_cotizacion_red.md), `BANDEJA CONSULTA COTIZACION DE RED` — `/bandejaCotizacionRed`):** Módulo de seguimiento donde debe reflejarse el resultado de la acción ejecutada (`DEVUELTO`, `APROBADO` o `CANCELAR COTIZACION` / rechazado) dentro del modal `Historial de acciones`, manteniendo consistencia exacta con `USUARIO ENVIO` y `FECHA ENVIO`.
  * **Bandejas Administrativas de Presupuesto (CAPEX / OPEX):** Módulos donde se configuran las PEP con presupuesto (CAPEX) o las líneas OPEX vinculadas a nivel de subproyecto y fase actual, consultadas internamente por este módulo al confirmar la aprobación de una cotización.

### 1.2 Descomposición en Subflujos Especializados (INVEST)

| N° Subproceso / Modalidad | Endpoint Legacy | Documento Atómico Detallado | Historia Hija |
| :---: | :--- | :--- | :---: |
| **Subproceso 1: Búsqueda y Grilla (14 Columnas)** | `/valCoti` (`filtrarTabla`) | [subflujo_01_consulta_filtrado_bandeja_validacion.md](validar_cotizacion_red/subflujo_01_consulta_filtrado_bandeja_validacion.md) | `HU-FIJ-042` |
| **Subproceso 2: Auditoría de Evidencia Adjunta** | `/valCoti/evidencias` | [subflujo_02_auditoria_descarga_expediente_evidencias.md](validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md) | `HU-FIJ-304` |
| **Subproceso 3: Aprobación, Presupuesto CAPEX/OPEX y OC** | `/validarCotizacion` (`accion=1`) | [subflujo_03_aprobacion_cotizacion_emision_oc_sap.md](validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md) | `HU-FIJ-305` |
| **Subproceso 4: Devolución a EECC (Rollback)** | `/validarCotizacion` (`accion=3`) | [subflujo_04_devolucion_cotizacion_subsanacion_eecc.md](validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md) | `HU-FIJ-306` |
| **Subproceso 5: Rechazo de Cotización** | `/validarCotizacion` (`accion=2`) | [subflujo_05_rechazo_definitivo_cancelacion_obra.md](validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md) | `HU-FIJ-307` |

### 1.3 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT — 100% Integratel TDP)

Conforme al catálogo oficial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a `/valCoti` exige el **Permiso DB `115` (`Validar Cotizacion RED`, Padre `230`)**, asignado exclusivamente a perfiles internos de **Integratel (TDP)** (16 perfiles operativos TDP + 1 perfil de auditoría SoD; **0 perfiles EECC**):

| ID Perfil | Nombre Oficial del Perfil Técnico (SSOT) | Familia Funcional | Actor | Scope JWT Target | Atribuciones Exclusivas TDP |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Consulta, revisión de evidencia, Devolver, Aprobar (CAPEX/OPEX + OC) y Rechazar. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Validación técnica/presupuestal y dictamen resolutivo en obras de despliegue. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Revisión de sustentos y dictamen resolutivo en cotizaciones de red. |
| `129` | **`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Evaluación y dictamen de cotizaciones de infraestructura vertical. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Gestión territorial de aprobaciones, devoluciones y rechazos de cotizaciones. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Soporte operativo y verificación de disponibilidad PEP/OPEX en validación. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisión y dictamen resolutivo de cotizaciones en su jefatura. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Dictamen operativo sobre cotizaciones de Planta Externa. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Revisión documental de evidencias y validación económica MO/MAT. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Validación de cotizaciones de Planta Externa / HFC. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Dictamen de cotizaciones en jurisdicción O&M Centro Lima. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Dictamen de cotizaciones en jurisdicción O&M Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisión y aprobación presupuestal en O&M. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:validar_cotizacion_red:write` | Validación de cotizaciones en proyectos de planificación y transporte. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_red:write` | Soporte transversal de validación y seguimiento de presupuestos. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría integral y soporte técnico sobre `/valCoti`. |
| `161` | **`SEGOPE_SOD_ANALISTA`** | Soporte Operativo, RPA y SoD | Auditor TDP | `fija:sod_validar_cotizacion:audit` | Auditoría de segregación de funciones (SoD) sobre dictámenes de validación. |

### 1.4 Matriz de Gobernanza RACI

| Actividad en `VALIDAR COTIZACION` | Gestor Integratel (TDP) | Empresa Colaboradora (EECC) | HubLean Core | Bandejas Presupuesto (CAPEX/OPEX) y Solicitud OC |
| :--- | :---: | :---: | :---: | :---: |
| **1. Búsqueda (4 filtros) y revisión de `EVIDENCIA`** | **A / R** | Sin acceso | **R** (Renderiza grilla y entrega archivo) | - |
| **2. Devolver cotización (Rollback a `/reCoti`)** | **A / R** | I (Recibe en `/reCoti` para subsanar) | **R** (Registra motivo y estado `DEVUELTO`) | - |
| **3. Rechazar cotización** | **A / R** | I (Consulta en historial) | **R** (Registra motivo, retira fila y actualiza historial) | - |
| **4. Aprobar cotización con validación CAPEX/OPEX** | **A / R** | I (Consulta en historial) | **R** (Valida saldo PEP/OPEX y retira fila) | **C / R** (Valida presupuesto y genera Solicitud Creación OC solo por `MONTO MO`) |

---

## 2. Filtros Superiores y Estructura de la Grilla Principal (`VALIDAR COTIZACION`)

### 2.1 Filtros Superiores de Búsqueda (4 Filtros Literales + Botón `"BUSCAR"`)

| N° | Nombre Literal del Filtro | Tipo de Control UI | Placeholder / Opciones Exactas | Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ItemPlan`** | Campo de texto libre | Placeholder: `ItemPlan` | Búsqueda directa por código identificador del ItemPlan. |
| **2** | **`EECC`** | Menú desplegable (`select`) | Placeholder: `Seleccionar EECC` | Filtra por Empresa Colaboradora remitente. |
| **3** | **`Proyecto`** | Menú desplegable (`select`) | Placeholder: `Seleccionar Proyecto` | Filtra por proyecto macro y dispara la carga dependiente de `SubProyecto`. |
| **4** | **`SubProyecto`** | Menú desplegable dependiente (`select`) | Placeholder: `Seleccionar SubProyecto` | **Dependiente del `Proyecto` elegido:** lista dinámicamente los subproyectos asociados al proyecto seleccionado. |
| **-** | **`BUSCAR`** | Botón de acción principal (ícono de lupa) | Disparador de búsqueda | Ejecuta la consulta aplicando los filtros seleccionados y refresca la grilla principal. |

### 2.2 Controles Utilitarios y Pie de Tabla

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de filtrado dinámico en tiempo real sobre las columnas visibles de la tabla.
* **Selector de Paginación Configurable:** Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**.
* **Botones Utilitarios de Cabecera:**
  * **Imprimir pantalla:** Abre la vista de impresión del navegador.
  * **Full Screen (Pantalla Completa):** Expande el área de la grilla para lectura ampliada.
  * **Descarga / Exportación:** Exporta la grilla filtrada en formatos **`Excel (.xlsx)`** y **`CSV (.csv)`**.
* **Pie de Tabla:** Contador de registros (`Showing X to Y of Z entries`), mensaje vacío literal **`Ningún dato disponible en esta tabla`** cuando no existen coincidencias y controles de paginación numérica.

### 2.3 Columnas Exactas de la Tabla Principal (14 Columnas — con Encabezados TO-BE `EVIDENCIA` y `ACCIONES`)

| N° | Cabecera AS-IS | Cabecera Normalizada TO-BE | Tipo / Ejemplo Real | Descripción Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | *(Sin encabezado)* | **`EVIDENCIA`** *(Requerimiento TO-BE)* | Botón de archivo/evidencia | Permite abrir/descargar el archivo de cotización/evidencia remitido por la EECC para revisión del Gestor TDP. |
| **2** | **`ITEM PLAN`** | **`ITEM PLAN`** | Alfanumérico | Código identificador único de la obra. |
| **3** | **`MONTO MO`** | **`MONTO MO`** | Moneda / Decimal | Importe cotizado de Mano de Obra (base exclusiva de la Solicitud de Creación de OC al aprobar). |
| **4** | **`MONTO MAT`** | **`MONTO MAT`** | Moneda / Decimal | Importe cotizado de Materiales (no se contabiliza en solicitudes de OC). |
| **5** | **`MONTO TOTAL`** | **`MONTO TOTAL`** | Moneda / Decimal | Sumatoria total cotizada (`MONTO MO` + `MONTO MAT`). |
| **6** | **`PROYECTO`** | **`PROYECTO`** | Texto (`PLAN MONETIZACION 2023`, `CUENTA AJENA`, `EMERGENCIAS LIMA`) | Proyecto macro asociado al ItemPlan. |
| **7** | **`SUB PROYECTO`** | **`SUB PROYECTO`** | Texto (`MONETIZACION - COMPACTACION`, `REUBICACION DE POSTE`) | Subproyecto técnico asociado. |
| **8** | **`EECC`** | **`EECC`** | Texto (`DOMINION`, `TECHTRONIC`, `LARI`, `COMFICA`) | Razón social de la Empresa Colaboradora asignada. |
| **9** | **`JEFATURA`** | **`JEFATURA`** | Texto (`LIMA`) | Jefatura territorial asignada. |
| **10** | **`REGION`** | **`REGION`** | Texto (`LIMA`) | Región territorial asignada. |
| **11** | **`ESTADO PLAN`** | **`ESTADO PLAN`** | Estado (`Pre Registro`) | Estado operativo actual del ItemPlan. |
| **12** | **`FECHA ENVIO`** | **`FECHA ENVIO`** | Fecha (`DD/MM/YYYY`, ej. `18/12/2026`) | Fecha en que la EECC envió la cotización a validación. |
| **13** | **`USUARIO ENVIO`** | **`USUARIO ENVIO`** | Texto (ej. `BMESA3`) | Usuario de la Empresa Colaboradora (EECC) que realizó el envío. **Integridad SSOT:** estos valores (`USUARIO ENVIO` y `FECHA ENVIO`) deben coincidir exactamente con `Historial de acciones` y propagarse a `Consulta Cotización Red`. |
| **14** | *(Sin encabezado)* | **`ACCIONES`** *(Requerimiento TO-BE)* | Grupo de 3 botones de gestión | Agrupa los 3 dictámenes excluyentes por fila: **Devolver cotización**, **Aceptar cotización** (verificación) y **Rechazar cotización**. |

---

## 3. Acciones Operativas y Modales Literales (Columna `ACCIONES`)

### 3.1 Acción A — Devolver Cotización (Rollback a `REGISTRAR COTIZACIÓN`)

* **Comportamiento Operativo:** Opera como un **rollback** que retorna la cotización a la bandeja de la Empresa Colaboradora (`REGISTRAR COTIZACIÓN` — `/reCoti`) para que la EECC subsane observaciones y vuelva a cotizar/enviar.
* **Modal de Confirmación y Motivo:**
  * **Título literal:** **`Motivo de devolución`**
  * **Subtítulo literal:** **`Ingrese el motivo de la devolución para continuar`**
  * **Campo obligatorio:** Área de texto editable para digitar el motivo de la devolución.
  * **Controles:** Botón **`Sí, devolver!`** y botón **`Cancel`**.
* **Indicador Intermedio de Procesamiento:** Pantalla de espera **`ESPERE POR FAVOR...`**
* **Modal de Éxito Posterior (ícono de verificación):**
  * **Título literal:** **`Operación Exitosa`**
  * **Mensaje AS-IS:** **`Se actualizó correctamente!`** *(TO-BE: incluir código `ITEM PLAN` y acción de devolución; ver Sección 5).*
  * **Control:** Botón **`OK`**.
* **Efecto y Trazabilidad:** El registro sale de `VALIDAR COTIZACION`, retorna a la bandeja de la EECC y queda asentado en `Historial de acciones` de `Consulta Cotización Red` con estado **`DEVUELTO`** y el motivo ingresado.

### 3.2 Acción B — Rechazar Cotización

* **Modal de Confirmación y Motivo:**
  * **Título literal:** **`Motivo de rechazo`**
  * **Subtítulo literal:** **`Ingrese el motivo del rechazo para continuar`**
  * **Campo obligatorio:** Área de texto editable para digitar el motivo del rechazo.
  * **Controles:** Botón **`Sí, rechazar!`** y botón **`Cancel`**.
* **Modal de Éxito Posterior (ícono de verificación):**
  * **Título literal:** **`Operación Exitosa`**
  * **Mensaje AS-IS:** **`Se actualizó correctamente!`** *(TO-BE: incluir código `ITEM PLAN` y acción de rechazo; ver Sección 5).*
  * **Control:** Botón **`OK`**.
* **Efecto y Trazabilidad:** El registro se retira de `VALIDAR COTIZACION` y queda reflejado como rechazado (`CANCELAR COTIZACION` / `RECHAZO DE COTIZACION`) en el historial de `Consulta Cotización Red` junto con el motivo registrado.

### 3.3 Acción C — Aceptar Cotización (Aprobación Irreversible + Validación Presupuestal CAPEX/OPEX)

* **Modal de Advertencia y Confirmación (ícono de advertencia):**
  * **Título literal:** **`¿Está seguro de aprobar la Cotización?`**
  * **Subtítulo literal:** **`Recuerde que una vez aceptada la cotización no se podrá revertir`**
  * **Controles:** Botón **`Sí, aceptar!`** y botón **`Cancel`**.
* **Validación Interna de Presupuesto al confirmar `Sí, aceptar!` (Fase Actual):**

| Modalidad Presupuestal | Atributos Validados por el Sistema para la Fase Actual | Validación de Saldo / Disponibilidad |
| :--- | :--- | :--- |
| **Flujo CAPEX** | Asociación a nivel de **`proyecto`**, **`subproyecto`** y **`fase actual`** con una **`PEP`**, las **estaciones** habilitadas para tomar presupuesto y el **tipo** (`MO` — Mano de Obra o `MAT` — Material). | Verifica contra el módulo administrativo de presupuestos que la **`PEP`** exista configurada y cuente con **saldo disponible** suficiente. |
| **Flujo OPEX** | Vinculación a nivel de **`proyecto`**, **`subproyecto`**, **`CECO`** (Centro de Costo), **`cuenta`**, **`área funcional`** y **`línea OPEX`**, junto con la **`fase`**, la **`estación`** (ej. fibra óptica, coaxial, multipar) y el **`tipo`** (`MO` o `MAT`). | Verifica configuración activa y disponibilidad presupuestal en la **línea OPEX** vinculada para la fase actual. |

* **Escenarios de Bloqueo / Error de Presupuesto:**
  * **Sin PEP configurada:** Bloquea la aprobación y muestra el modal de advertencia (ícono de advertencia):
    - **Título literal:** **`No se pudo aprobar la cotización!`**
    - **Mensaje literal:** **`No se encuentra una pep configurada, verifique!`**
    - **Control:** Botón **`OK`**.
  * **PEP configurada sin saldo disponible:** Bloquea la aprobación e informa al operador que la PEP no cuenta con presupuesto disponible (`"No tiene presupuesto, verificar."`).
* **Escenario Exitoso:**
  * Al superar la validación presupuestal, muestra el modal de éxito (ícono de verificación):
    - **Título literal:** **`Operación Exitosa`**
    - **Mensaje AS-IS:** **`Se actualizó correctamente!`** *(TO-BE: incluir código `ITEM PLAN`, aprobación y confirmación de solicitud de creación de OC generada).*
    - **Control:** Botón **`OK`**.
  * El ItemPlan aprobado **desaparece inmediatamente de la grilla** de `VALIDAR COTIZACION` y dispara la solicitud de creación de OC (ver Sección 4).

---

## 4. Regla de Negocio Crítica Post-Aprobación (Solicitud de Creación de Orden de Compra — OC)

> [!IMPORTANT]
> **Regla Transversal de Órdenes de Compra (Exclusividad de Mano de Obra — `MONTO MO`):**  
> Al aprobarse la cotización de un ItemPlan, el sistema **genera automáticamente una solicitud de creación de Orden de Compra (OC)** tomando **exclusivamente el monto cotizado de Mano de Obra (`MONTO MO`)**.  
> El componente de **Material (`MAT`) nunca se contabiliza** en las solicitudes de creación, anulación, certificación ni edición de órdenes de compra (OC).

| Ejemplo Operativo | `MONTO MO` Cotizado | `MONTO MAT` Cotizado | `MONTO TOTAL` Cotizado | Importe de la Solicitud de Creación de OC Generada |
| :---: | :---: | :---: | :---: | :---: |
| **Caso 1** | `100.00` | `2,000.00` | `2,100.00` | **`100.00`** *(Solo `MONTO MO`)* |
| **Caso 2** | `200.00` | `3,000.00` | `3,200.00` | **`200.00`** *(Solo `MONTO MO`)* |
| **Caso 3** | `300.00` | `4,000.00` | `4,300.00` | **`300.00`** *(Solo `MONTO MO`)* |

---

## 5. Mejoras y Estandarizaciones Obligatorias del Modelo Objetivo (TO-BE)

| Brecha / Aspecto AS-IS | Requerimiento Obligatorio TO-BE |
| :--- | :--- |
| **Columnas 1 y 14 sin encabezado** | Incorporar explícitamente el encabezado **`EVIDENCIA`** en la Columna 1 y el encabezado **`ACCIONES`** en la Columna 14 de la grilla principal. |
| **Mensajes de éxito genéricos en las 3 acciones** (`Operación Exitosa / Se actualizó correctamente!`) | Estandarizar cada confirmación final para indicar explícitamente el **código del `ITEM PLAN`** procesado y la **acción ejecutada**: devolución, rechazo o aprobación (confirmando además la generación de la solicitud de creación de OC cuando se apruebe). |
| **Desfase histórico hacia `Consulta Cotización Red`** | Garantizar que **`USUARIO ENVIO`** (usuario EECC, ej. `BMESA3`) y **`FECHA ENVIO`** (`DD/MM/YYYY`), ya correctos en esta bandeja, coincidan exactamente con `Historial de acciones` y se propaguen íntegramente a `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red`. |

---

## 6. Diagramas del Proceso (Mermaid Nativo)

### 6.1 Diagrama de Flujo Operativo de Validación, Control Presupuestal CAPEX/OPEX y Emisión de OC

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Exclusivo Gestor TDP y Revisión de Cartera (/valCoti)"]
        Start(["🟢 Inicio: Gestor TDP accede a VALIDAR COTIZACION (/valCoti)"]) --> Auth{"¿Sesión activa y Permiso DB 115 (TDP)?"}
        Auth -- "No (Incluye EECC)" --> Deny["🔴 Bloqueo de Acceso: MSG-FIJ-842"]
        Auth -- "Sí" --> Filters["Aplicar hasta 4 filtros: ItemPlan, EECC, Proyecto -> SubProyecto dependiente -> pulsar BUSCAR"]
        Filters --> HasData{"¿Existen registros?"}
        HasData -- "No" --> Empty["Mostrar en pie: Ningún dato disponible en esta tabla"]
        HasData -- "Sí" --> Grid["Desplegar Grilla de 14 Columnas (TO-BE: EVIDENCIA y ACCIONES | 15 Registros | Buscar registros | Imprimir / Full Screen / Excel / CSV)"]
        Grid --> RevEvi["Revisar archivo adjunto en EVIDENCIA y montos MO / MAT / TOTAL"]
    end

    subgraph S2 ["2. Dictamen Resolutivo del Gestor TDP (Columna ACCIONES)"]
        RevEvi --> Decision{"¿Decisión en columna ACCIONES?"}

        Decision -- "Devolver cotización" --> ModDev["Modal: Motivo de devolución (obligatorio) -> Sí, devolver! -> ESPERE POR FAVOR..."]
        ModDev --> ResDev["Operación Exitosa (TO-BE con ItemPlan) -> Rollback a REGISTRAR COTIZACIÓN (/reCoti) y log DEVUELTO"]
        ResDev --> EndDev(["🔴 Fin: Cotización Devuelta a EECC para Subsanación"])

        Decision -- "Rechazar cotización" --> ModRech["Modal: Motivo de rechazo (obligatorio) -> Sí, rechazar!"]
        ModRech --> ResRech["Operación Exitosa (TO-BE con ItemPlan) -> Retira fila y registra rechazo en Historial"]
        ResRech --> EndRech(["🔴 Fin: Cotización Rechazada"])

        Decision -- "Aceptar cotización" --> ModApr{"Modal: ¿Está seguro de aprobar la Cotización? (Irreversible) -> Sí, aceptar!"}
        ModApr -- "Cancel" --> Grid
        ModApr -- "Sí, aceptar!" --> BudgetType{"¿Modalidad Presupuestal del Subproyecto (Fase Actual)?"}

        BudgetType -- "CAPEX" --> ValCapex{"¿Existe PEP configurada (proyecto, subproyecto, fase, estaciones, MO/MAT)?"}
        ValCapex -- "No" --> ErrNoPep["Modal: No se pudo aprobar la cotización! — No se encuentra una pep configurada, verifique!"]
        ErrNoPep --> Grid
        ValCapex -- "Sí" --> ValSaldoCapex{"¿PEP tiene saldo disponible?"}
        ValSaldoCapex -- "No" --> ErrSaldo["Modal bloqueo: PEP sin presupuesto disponible (MSG-FIJ-846)"]
        ErrSaldo --> Grid

        BudgetType -- "OPEX" --> ValOpex{"¿Línea OPEX válida y con presupuesto (CECO, cuenta, área funcional, línea OPEX, fase, estación, MO/MAT)?"}
        ValOpex -- "No" --> ErrSaldo

        ValSaldoCapex -- "Sí" --> GenOC["Generar Solicitud de Creación de OC EXCLUSIVAMENTE por MONTO MO (MAT = excluido)"]
        ValOpex -- "Sí" --> GenOC
        GenOC --> OkApr["Operación Exitosa (TO-BE con ItemPlan + confirmación OC) -> ItemPlan desaparece de la grilla"]
        OkApr --> EndApr(["🔴 Fin: Cotización Aprobada y Solicitud OC Generada"])
    end
```

### 6.2 Diagrama de Secuencia E2E (Validación Presupuestal CAPEX/OPEX y Emisión de OC por `MONTO MO`)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP - Exclusivo)
    participant UI as Consola VALIDAR COTIZACION (/valCoti)
    participant Core as HubLean Core Backend
    participant Budget as Módulo Presupuesto (CAPEX PEP / OPEX)
    participant OC as Módulo Solicitudes OC
    participant DB as Base de Datos y Bitácora

    Note over TDP,DB: 1. Consulta (Cascada Proyecto -> SubProyecto) y Revisión de Evidencia
    TDP->>UI: Accede a /valCoti, selecciona Proyecto -> SubProyecto y pulsa BUSCAR
    UI->>Core: GET cotizaciones enviadas a validación (Permiso DB 115 - TDP)
    Core->>DB: Recupera 14 columnas incluyendo USUARIO ENVIO (EECC) y FECHA ENVIO
    Core-->>UI: Renderiza grilla (TO-BE con encabezados EVIDENCIA y ACCIONES)
    TDP->>UI: Abre archivo adjunto en columna EVIDENCIA

    alt 2A. Devolver Cotización (Rollback)
        TDP->>UI: Pulsa Devolver -> ingresa Motivo de devolución -> confirma "Sí, devolver!"
        UI->>TDP: Muestra pantalla "ESPERE POR FAVOR..."
        UI->>Core: POST /validarCotizacion (Devolver + motivo)
        Core->>DB: Retorna ItemPlan a /reCoti y registra DEVUELTO en Historial de acciones
        Core-->>UI: Muestra "Operación Exitosa" (TO-BE con código ItemPlan) y retira fila
    else 2B. Rechazar Cotización
        TDP->>UI: Pulsa Rechazar -> ingresa Motivo de rechazo -> confirma "Sí, rechazar!"
        UI->>Core: POST /validarCotizacion (Rechazar + motivo)
        Core->>DB: Registra rechazo en Historial de acciones y retira de bandeja activa
        Core-->>UI: Muestra "Operación Exitosa" (TO-BE con código ItemPlan) y retira fila
    else 2C. Aceptar Cotización (CAPEX/OPEX + Solicitud OC solo por MONTO MO)
        TDP->>UI: Pulsa Aceptar -> confirma "¿Está seguro de aprobar la Cotización?" ("Sí, aceptar!")
        UI->>Core: POST /validarCotizacion (Aprobar)
        Core->>Budget: Valida CAPEX (PEP + saldo + fase + estaciones + MO/MAT) u OPEX (CECO, cuenta, área funcional, línea OPEX, fase, estación, MO/MAT)
        alt Sin PEP configurada o sin saldo
            Budget-->>Core: Rechazo presupuestal (sin PEP o sin saldo)
            Core-->>UI: Muestra "No se pudo aprobar la cotización!" ("No se encuentra una pep configurada, verifique!" o sin presupuesto)
        else Presupuesto Conforme
            Budget-->>Core: Presupuesto validado
            Core->>OC: Genera Solicitud de Creación de OC exclusivamente por MONTO MO (nunca incluye MAT)
            Core->>DB: Registra APROBADO en Historial y conserva USUARIO ENVIO / FECHA ENVIO
            Core-->>UI: Muestra "Operación Exitosa" (TO-BE con ItemPlan y solicitud OC) y retira ItemPlan de la grilla
        end
    end
```

---

## 7. Reglas de Negocio Vinculadas y Matriz de Mensajes (SSOT)

### 7.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control RBAC Exclusivo TDP):** El acceso exige Permiso DB `115` (Padre `230`) reservado exclusivamente a perfiles internos de Integratel (TDP). Toda solicitud desde perfiles EECC es rechazada.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Auditoría e Integridad de Trazabilidad):** Cada dictamen (Devolver, Rechazar, Aprobar) registra fecha, Gestor TDP y motivo en `Historial de acciones` de `Consulta Cotización Red`, preservando intactos `USUARIO ENVIO` (usuario EECC) y `FECHA ENVIO`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Origen desde `/reCoti` y Salida Inmediata tras Dictamen):** Ingresan únicamente cotizaciones en `Pre Registro` remitidas formalmente por la EECC; tras ejecutarse cualquiera de los 3 dictámenes exitosos, el ItemPlan desaparece inmediatamente de la grilla de `VALIDAR COTIZACION`.
* **[RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md) (Validación Presupuestal Obligatoria CAPEX/OPEX en Fase Actual):** Ninguna aprobación puede completarse sin validar configuración y saldo disponible en CAPEX (`proyecto`, `subproyecto`, `fase actual`, `PEP`, `estaciones`, `tipo MO/MAT`) u OPEX (`proyecto`, `subproyecto`, `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación`, `tipo MO/MAT`).
* **`RN-VAL-01` (Devolución como Rollback a EECC):** Exige motivo obligatorio; al confirmar `Sí, devolver!` devuelve el expediente a `REGISTRAR COTIZACIÓN` (`/reCoti`) y registra estado `DEVUELTO` en `Historial de acciones`.
* **`RN-VAL-02` (Aprobación Irreversible y Solicitud de Creación de OC Exclusivamente por `MONTO MO`):** Confirmada la advertencia irreversible (`Sí, aceptar!`) y validado el presupuesto, genera automáticamente la solicitud de creación de OC **únicamente por `MONTO MO`**. El componente **`MAT` nunca se contabiliza** en creación, anulación, certificación ni edición de OC.
* **`RN-VAL-03` (Rechazo con Motivo Obligatorio):** Exige justificación obligatoria en `Motivo de rechazo`; al confirmar `Sí, rechazar!` retira el expediente de la bandeja y lo registra como rechazado en el historial de consultas.
* **`RN-VAL-04` (Revisión Previa de Evidencia y Estandarización de Columnas TO-BE):** Expone la evidencia remitida por la EECC en la Columna 1 (`EVIDENCIA` TO-BE) y las acciones en la Columna 14 (`ACCIONES` TO-BE), garantizando descarga/apertura antes de dictaminar.

### 7.2 Matriz SSOT de Mensajes y Excepciones Operativas

| Causa / Disparador | Código Formal SSOT | Condición de Control | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| Caducidad de sesión activa | `MSG-FIJ-841` | Sesión expirada | Redirige a la pantalla de login. | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| Acceso de perfil no autorizado o EECC | `MSG-FIJ-842` | Sin Permiso DB `115` | Bloquea vista o acción con HTTP `403`. | `"Acceso denegado: Se requiere Permiso DB 115 (Validar Cotizacion RED) exclusivo para Gestores de Integratel (TDP)."` |
| Mano de Obra en cero al aprobar | `MSG-FIJ-843` | `MONTO MO <= 0` | Bloquea aprobación y generación de OC. | `"El monto de la Mano de Obra no puede Ser 0."` |
| Solicitud de OC duplicada | `MSG-FIJ-844` | Ya existe solicitud de creación de OC | Impide emisión duplicada de OC. | `"El ItemPlan ya cuenta con una solicitud de creación de OC."` |
| Motivo vacío en Devolución o Rechazo | `MSG-FIJ-845` | Campo de texto vacío al confirmar | Bloquea envío hasta registrar motivo. | `"Debe ingresar un motivo."` |
| PEP sin presupuesto disponible | `MSG-FIJ-846` | Saldo insuficiente en PEP / línea OPEX | Bloquea aprobación preservando fila en grilla. | `"No tiene presupuesto, verificar."` |
| Subproyecto sin PEP configurada | `MSG-FIJ-847` | Ausencia de PEP configurada en fase actual | Muestra modal de advertencia con botón `OK` y bloquea aprobación. | `"No se pudo aprobar la cotización! — No se encuentra una pep configurada, verifique!"` |
| Dictamen completado (estandarización TO-BE) | `MSG-FIJ-848` | Devolución, rechazo o aprobación exitosa | Muestra modal `Operación Exitosa` (`OK`) y retira fila de grilla. | AS-IS: `"Se actualizó correctamente!"` *(TO-BE: incluye código `ITEM PLAN`, acción ejecutada y confirmación de solicitud OC cuando se aprueba)* |

---

## 8. Desglose Operacional INVEST, Criterios Gherkin BDD y Control de Cambios

### 8.1 Catálogo de Capacidades Operativas Nucleares (`HU-FIJ-042`, `HU-FIJ-304` a `HU-FIJ-307`)

* **Capacidad 1 — Consulta Exclusiva TDP (4 Filtros en Cascada + Grilla de 14 Columnas con `EVIDENCIA` y `ACCIONES`) [`HU-FIJ-042`]:** Acceso exclusivo para perfiles TDP (Permiso DB `115`), filtros `ItemPlan`, `EECC`, `Proyecto` → `SubProyecto` dependiente y botón `BUSCAR`, grilla de 14 columnas (incluyendo encabezados TO-BE `EVIDENCIA` y `ACCIONES`, `USUARIO ENVIO` y `FECHA ENVIO` exactos), buscador `"Buscar registros..."`, paginador (`15`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries` / `Ningún dato disponible en esta tabla`, Imprimir, Full Screen y exportación `Excel`/`CSV`.
* **Capacidad 2 — Revisión y Descarga de Evidencia Remitida por EECC [`HU-FIJ-304`]:** Apertura del archivo adjunto de cotización desde la Columna 1 (`EVIDENCIA`) para auditar montos `MO`/`MAT` antes del dictamen.
* **Capacidad 3 — Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por `MONTO MO` [`HU-FIJ-305`]:** Modal irreversible (`Sí, aceptar!`), validación CAPEX (`PEP` + saldo + fase + estaciones + `MO/MAT`) y OPEX (`CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación`, `MO/MAT`), bloqueo ante PEP faltante (`No se encuentra una pep configurada, verifique!`) o sin saldo, generación automática de solicitud de creación de OC **únicamente por `MONTO MO`** (excluyendo `MAT`), mensaje TO-BE con `ITEM PLAN` y retiro inmediato de la grilla.
* **Capacidad 4 — Devolución como Rollback a `REGISTRAR COTIZACIÓN` [`HU-FIJ-306`]:** Modal `Motivo de devolución` obligatorio (`Sí, devolver!`), pantalla `ESPERE POR FAVOR...`, confirmación TO-BE con `ITEM PLAN`, retorno a `/reCoti` para subsanación de la EECC y trazabilidad `DEVUELTO` en `Consulta Cotización Red`.
* **Capacidad 5 — Rechazo de Cotización con Motivo Obligatorio [`HU-FIJ-307`]:** Modal `Motivo de rechazo` obligatorio (`Sí, rechazar!`), confirmación TO-BE con `ITEM PLAN`, retiro de la grilla y registro del rechazo en el historial de `Consulta Cotización Red`.

### 8.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Validación Presupuestal y Dictamen en VALIDAR COTIZACION (/valCoti)

  Escenario: Acceso exclusivo TDP, cascada Proyecto -> SubProyecto y encabezados TO-BE
    Dado que un Gestor de Integratel (TDP) con Permiso DB 115 accede a "VALIDAR COTIZACION" (/valCoti)
    Cuando selecciona un "Proyecto"
    Entonces el desplegable "SubProyecto" filtra dinámicamente los subproyectos asociados a ese proyecto
    Cuando pulsa "BUSCAR"
    Entonces la grilla despliega las 14 columnas incluyendo los encabezados TO-BE "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 14)
    Y muestra en "USUARIO ENVIO" y "FECHA ENVIO" los datos exactos de la EECC remitente
    Y cualquier intento de acceso de un perfil EECC es bloqueado con HTTP 403.

  Escenario: Devolución de cotización como rollback a REGISTRAR COTIZACIÓN
    Dado que el Gestor TDP revisa un ItemPlan pendiente en "/valCoti"
    Cuando acciona "Devolver cotización", ingresa el motivo en "Motivo de devolución" y pulsa "Sí, devolver!"
    Entonces el sistema muestra "ESPERE POR FAVOR...", confirma "Operación Exitosa" indicando el código de ItemPlan (TO-BE)
    Y retorna el ItemPlan a "REGISTRAR COTIZACIÓN" (/reCoti) para subsanación de la EECC registrando "DEVUELTO" en "Historial de acciones".

  Escenario: Bloqueo de aprobación por ausencia de PEP configurada en fase actual
    Dado que el Gestor TDP acciona "Aceptar cotización" sobre un ItemPlan CAPEX cuyo subproyecto no tiene PEP configurada para la fase actual
    Cuando confirma "Sí, aceptar!" en el modal "¿Está seguro de aprobar la Cotización?"
    Entonces el sistema bloquea la aprobación y despliega "No se pudo aprobar la cotización!" con el mensaje "No se encuentra una pep configurada, verifique!".

  Escenario: Aprobación exitosa con presupuesto CAPEX/OPEX y Solicitud de Creación de OC exclusivamente por MONTO MO
    Dado que el ItemPlan tiene "MONTO MO" igual a 200.00 y "MONTO MAT" igual a 3,000.00 con presupuesto CAPEX u OPEX disponible en la fase actual
    Cuando el Gestor TDP confirma "Sí, aceptar!" en el modal irreversible de aprobación
    Entonces el sistema genera la solicitud de creación de Orden de Compra (OC) exclusivamente por 200.00 (excluyendo por completo el componente MAT)
    Y muestra la confirmación "Operación Exitosa" con el código de ItemPlan y la solicitud OC generada (TO-BE)
    Y retira inmediatamente el ItemPlan de la grilla de "VALIDAR COTIZACION".
```

### 8.3 Trazabilidad de Historias de Usuario Borrador (Sincronización `04_borradores/`)

| ID Historia | Capacidad Operativa Cubierta | Rol Principal | Estado | Borrador Relativo |
| :---: | :--- | :--- | :---: | :--- |
| **`HU-FIJ-042`** | Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas (`EVIDENCIA` / `ACCIONES`) | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-042-input.md](../../../../../04_borradores/HU-FIJ-042/HU-FIJ-042-input.md) |
| **`HU-FIJ-304`** | Revisión y Descarga de Evidencia Adjunta Remitida por EECC | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-304-input.md](../../../../../04_borradores/HU-FIJ-304/HU-FIJ-304-input.md) |
| **`HU-FIJ-305`** | Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud OC Exclusivamente por `MONTO MO` | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-305-input.md](../../../../../04_borradores/HU-FIJ-305/HU-FIJ-305-input.md) |
| **`HU-FIJ-306`** | Devolución como Rollback a `REGISTRAR COTIZACIÓN` con Motivo Obligatorio | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-306-input.md](../../../../../04_borradores/HU-FIJ-306/HU-FIJ-306-input.md) |
| **`HU-FIJ-307`** | Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada | Gestor de Integratel (TDP — Exclusivo) | `Draft` | [HU-FIJ-307-input.md](../../../../../04_borradores/HU-FIJ-307/HU-FIJ-307-input.md) |

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del flujo `FL-FIJ-RT-VALCOTI` (`/valCoti`) y sus 5 subflujos atómicos. |
| `2.0.0` | 2026-12-18 | Antigravity AI (Analista Docs-as-Code) | Reestructuración integral basada en pruebas reales y estandarizaciones TO-BE: rol exclusivo de Gestor de Integratel TDP (17 perfiles SSOT del Permiso DB `115`, 0 perfiles EECC), 4 filtros literales con cascada `Proyecto` → `SubProyecto` + botón `BUSCAR`, grilla de 14 columnas exactas con propuesta de encabezados TO-BE `EVIDENCIA` y `ACCIONES`, controles utilitarios y pie `Ningún dato disponible en esta tabla`, 3 modales operativos literales (devolución como rollback con `ESPERE POR FAVOR...`, rechazo y aprobación irreversible), validación presupuestal detallada CAPEX (`PEP`, saldo, fase, estaciones, `MO/MAT` + bloqueo `No se encuentra una pep configurada, verifique!`) y OPEX (`CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación`, `MO/MAT`), regla transversal de generación de Solicitud de Creación de OC exclusivamente por `MONTO MO` (excluyendo `MAT`), estandarización TO-BE de mensajes de éxito con código `ITEM PLAN` y consistencia exacta de `USUARIO ENVIO` y `FECHA ENVIO`. |
