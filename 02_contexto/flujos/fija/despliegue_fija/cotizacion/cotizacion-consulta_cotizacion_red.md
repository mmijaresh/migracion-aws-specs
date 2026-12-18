---
flow_id: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
name: "Flujo Oficial de Bandeja Consulta Cotización de Red (BANDEJA CONSULTA COTIZACION DE RED)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "cotizacion"
application: "HubLean / Plan Obra 2.0"
version: "2.0.0"
status: "APROBADO"
permission_db_id: 432
permission_parent_id: 230
module_id: 2
route: "/bandejaCotizacionRed"
route_alias: "/getBandejaCotizacionRed"
legacy_controller: "cf_cotizacion/C_bandeja_consulta_cotizacion_red"
legacy_view: "vf_cotizacion/v_bandeja_consulta_cotizacion_red"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-039"
  - "HU-FIJ-299"
related_flows:
  - "cotizacion-registro_cotizacion_red.md"
  - "cotizacion-validar_cotizacion_red.md"
rbac:
  authorized_profiles:
    - id: 104
      name: "DESPLIEGUE_APAGADOS_GESTOR"
      role: "Gestor de Integratel (TDP - Despliegue Apagados)"
    - id: 131
      name: "TERRITORIO_INGENIERIA_SISEGOS_GESTOR"
      role: "Gestor de Integratel (TDP - Sisegos)"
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
    - id: 114
      name: "OYM_CENTROLIMA_GESTOR"
      role: "Gestor O&M Centro Lima (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Auditoría (TDP)"
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Empresa Colaboradora (EECC - Consulta y Seguimiento)"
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
  labels: ["fija", "cotizacion", "consulta", "cotizacion_red"]
  child_stories:
    - "HU-FIJ-039"
    - "HU-FIJ-299"
legacy_trace:
  route: "/bandejaCotizacionRed"
  route_alias: "/getBandejaCotizacionRed"
  controller: "C_bandeja_consulta_cotizacion_red"
  method: "index"
  permission_db_id: 432
  permission_parent_id: 230
  permission_name: "Consulta Cotizacion RED"
  tables_read: ["planobra", "cotizacion_red", "log_cotizacion_red"]
  views: ["v_bandeja_consulta_cotizacion_red"]
last_updated: "2026-12-18"
---

# Bandeja Consulta Cotización de Red — `BANDEJA CONSULTA COTIZACION DE RED` (`/bandejaCotizacionRed`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJACOTIZACIONRED`  
> **Título Literal en Pantalla:** `BANDEJA CONSULTA COTIZACION DE RED`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio / Bounded Context:** `despliegue_fija` / `cotizacion`  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Controlador Backend Legacy:** `controllers/cf_cotizacion/C_bandeja_consulta_cotizacion_red.php`  
> **Permiso Oficial RBAC:** `ID 432` — **Consulta Cotizacion RED** (Padre: `230` — *Cotización*, Módulo: `2` — Red Fija, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Ruta Oficial / Alias Funcional:** `/bandejaCotizacionRed` *(referenciada funcionalmente como `/getBandejaCotizacionRed`)*  
> **Flujos Relacionados del Ciclo:** [cotizacion-registro_cotizacion_red.md](cotizacion-registro_cotizacion_red.md) (*Registro Cotización Red*) | [cotizacion-validar_cotizacion_red.md](cotizacion-validar_cotizacion_red.md) (*Validar Cotización Red*)  
> **Naturaleza del Módulo:** Bandeja **exclusivamente de consulta, seguimiento y trazabilidad (Solo Lectura)**  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-039`, `HU-FIJ-299`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-016](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-018](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-020](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales con correcciones obligatorias TO-BE)

---

## 1. Actores, Alcance y Gobernanza RBAC (Acceso Dual)

### 1.1 Actores, Naturaleza del Módulo y Relación con el Ciclo de Cotización de Red

La consola **`BANDEJA CONSULTA COTIZACION DE RED`** (`/bandejaCotizacionRed` / `/getBandejaCotizacionRed`) es una bandeja **exclusivamente de consulta, seguimiento y trazabilidad** para las cotizaciones de red de Planta Fija. Permite visualizar el estado de cotización de los ItemPlan, revisar los montos cotizados (`MONTO MO`, `MONTO MAT`, `MONTO TOTAL`), abrir la evidencia o archivo de cotización cargado por la Empresa Colaboradora (EECC) y auditar el historial cronológico completo de movimientos (`Historial de acciones`).

* **Restricción Operativa (Solo Lectura):** No permite cotizar, enviar a validación, aprobar, devolver ni rechazar/cancelar cotizaciones desde esta vista.
* **Roles con Acceso Dual:**
  1. **Empresa Colaboradora (EECC):** Consulta, seguimiento y trazabilidad sobre las cotizaciones de ItemPlan asignadas a su propia contrata (`eeccSession`), incluyendo la revisión de sus archivos adjuntos y observaciones de devolución o rechazo registradas por el Gestor TDP.
  2. **Gestor de Integratel (TDP):** Consulta transversal sobre toda la cartera de cotizaciones de red de Planta Fija para seguimiento operativo, auditoría de montos MO/MAT, inspección de evidencias documentales y control de tiempos mediante el historial cronológico.
* **Relación con Otros Módulos del Flujo:**
  * **Módulo Previo — Registro Cotización Red ([cotizacion-registro_cotizacion_red.md](cotizacion-registro_cotizacion_red.md)):** Donde el Gestor TDP deriva el ItemPlan a la EECC para que lo cotice y donde la EECC registra los montos, carga la evidencia y envía formalmente la cotización.
  * **Módulo Posterior — Validar Cotización Red ([cotizacion-validar_cotizacion_red.md](cotizacion-validar_cotizacion_red.md)):** Donde el Gestor de Integratel (TDP) revisa la cotización enviada por la EECC y decide **Aprobar**, **Devolver** (rollback) o **Cancelar / Rechazar**.

### 1.2 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo oficial [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso al módulo exige el **Permiso DB `432` (`Consulta Cotizacion RED`, Padre `230`)**, asignado a **9 perfiles TDP oficiales** más el acceso dual validado funcionalmente para la **Empresa Colaboradora (EECC)** en modo estrictamente de solo lectura acotado a su propia empresa:

| ID Perfil | Nombre Oficial del Perfil Técnico (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Atribuciones (Solo Lectura) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue y Apagados | Gestor TDP | `fija:consulta_cotizacion_red:read` | Consulta transversal de cotizaciones de red, inspección de evidencias, historial y exportación. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Seguimiento de cotizaciones de red, auditoría de montos MO/MAT y trazabilidad de estados. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Supervisión territorial de cotizaciones derivadas a EECC y auditoría de `Historial de acciones`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Soporte operativo, verificación de archivos de sustento y auditoría de devoluciones/rechazos. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Control ejecutivo de cartera cotizada, montos totales y tiempos de atención por EECC. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Consulta de presupuestos cotizados de Planta Externa / HFC y estado operativo del ItemPlan. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:consulta_cotizacion_red:read` | Consulta y trazabilidad de cotizaciones de red en jurisdicción de operación y mantenimiento. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_cotizacion_red:read` | Soporte transversal de flujo, validación de estados y exportación `Excel` / `CSV`. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría técnica integral y verificación de bitácoras de cotización de red. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_cotizacion_red:read` | Consulta, inspección de evidencias, `Historial de acciones` y exportación acotada exclusivamente a su propia EECC (`eeccSession`). *(Alineado por acceso dual validado funcionalmente).* |

### 1.3 Matriz de Gobernanza RACI

| Actividad en el Módulo | Gestor Integratel (TDP) | Empresa Colaboradora (EECC) | HubLean Core | Módulos Relacionados (Registro / Validar Cotización Red) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Carga inicial por rango de fechas y filtrado (7 filtros)** | **A / R** | **R** (Solo su EECC) | **R** (Consulta y filtra) | I |
| **2. Selección dinámica en cascada `PROYECTO` → `SUBPROYECTO`** | **R** | **R** | **R** (Puebla subproyectos) | I |
| **3. Apertura de evidencia / archivo de cotización** | **R** | **R** | **R** (Entrega binario/S3) | I (Cargado en *Registro Cotización Red*) |
| **4. Auditoría de modal `"Historial de acciones"` (4 columnas)** | **A / R** | **R** | **R** (Bitácora descendente) | I (Eventos originados en Registro y Validar) |
| **5. Exportación `Excel (.xlsx)` / `CSV (.csv)` e Impresión** | **R** | **R** | **R** (Genera reporte) | I |

---

## 2. Objetivo, Carga Inicial y Ciclo Completo de Estados (`SITUACIÓN`)

### 2.1 Objetivo y Comportamiento de Carga Inicial Predeterminada

* **Objetivo:** Dar visibilidad y trazabilidad completa al ciclo de cotización de red de Planta Fija desde que el ItemPlan es derivado a la Empresa Colaboradora (EECC) hasta su aprobación, devolución o rechazo final.
* **Carga Inicial Predeterminada:** Al ingresar al módulo, el sistema **carga automáticamente la grilla completa** con los registros comprendidos dentro del rango de fechas preestablecido en `FECHA INICIO` y `FECHA FIN`, **sin requerir pulsar previamente el botón `CONSULTAR`**.

### 2.2 Ciclo Completo de los 6 Estados de Cotización (`SITUACIÓN`)

El filtro y la columna **`SITUACIÓN`** reflejan exactamente **6 estados operativos** que trazan la evolución completa de la cotización entre *Registro Cotización Red* y *Validar Cotización Red*:

| N° | Estado Exacto (`SITUACIÓN`) | Actor que Origina la Transición | Evento en `"Historial de acciones"` | Comportamiento de Montos, Usuario/Fecha y Acciones en Grilla |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`PDT. COTIZAR`** | Gestor TDP (en *Registro Cotización Red*) | `ENVIO DE COTIZACION` — Comentario: `"Se cambio de cotizacion a EECC"` | El Gestor TDP envió el ItemPlan a la EECC para cotizar. Los montos suelen figurar en `0.00` o con un monto flash/referencial heredado del subproyecto. `USUARIO COTIZACION` y `FECHA COTIZACION` permanecen vacías. En `ACCIONES` **solo** se muestra el botón de `"Historial de acciones"` (no aparece ícono de archivo de evidencia). |
| **2** | **`COTIZADO`** | Empresa Colaboradora — EECC (en *Registro Cotización Red*) | `ACTUALIZACION DE MONTO` — Comentario ej.: `"Actualización de monto MO/MAT y duración"` | La EECC ya registró los montos de Mano de Obra y Material (ingresándolos manualmente en campos numéricos que validan valores mayores a cero, o jalándolos automáticamente al cargar las partidas en el ItemPlan) y cargó el archivo de cotización/evidencia, **pero aún no ha enviado la cotización al Gestor TDP para validación**. El archivo cargado ya puede abrirse desde `ACCIONES`, pero el registro **todavía no aparece en *Validar Cotización Red***. |
| **3** | **`PDT. VALIDAR`** | Empresa Colaboradora — EECC (en *Registro Cotización Red*) | `ENVIO DE COTIZACION` — Comentario: `"Se envio la cotizacion para revision"` | La EECC envió formalmente la cotización al Gestor TDP para su revisión. El registro viaja al módulo *Validar Cotización Red*. En TO-BE, este evento registra y actualiza `USUARIO COTIZACION` (usuario EECC) y `FECHA COTIZACION`. En `ACCIONES` se habilitan evidencia e historial. |
| **4** | **`APROBADO`** | Gestor TDP (en *Validar Cotización Red*) | `APROBACIÓN DE COTIZACIÓN` | El Gestor de Integratel (TDP) aprobó formalmente la cotización presentada por la EECC. En `ACCIONES` se mantienen disponibles la evidencia adjunta y el historial. |
| **5** | **`DEVUELTO`** | Gestor TDP (en *Validar Cotización Red*) | `DEVOLUCION DE COTIZACION` + comentario del motivo ingresado por el Gestor TDP | Funciona como un **rollback** ejecutado por el Gestor TDP para que la EECC subsane observaciones y vuelva a realizar y enviar la cotización. En `ACCIONES` se mantienen visibles la evidencia y el historial con el motivo de devolución. |
| **6** | **`CANCELAR COTIZACION`** | Gestor TDP (en *Validar Cotización Red*) | `RECHAZO DE COTIZACION` + comentario/motivo del rechazo ingresado por el Gestor TDP | El Gestor TDP rechazó definitivamente la cotización. En `ACCIONES` permanecen consultables la evidencia y el historial con el sustento del rechazo. |

> [!IMPORTANT]
> **Distinción Crítica del Flujo: `COTIZADO` vs. `PDT. VALIDAR`**  
> Un registro en estado **`COTIZADO`** significa que la EECC registró montos (MO/MAT mayores a cero o desde partidas) y subió su archivo de evidencia, pero **permanece retenido del lado de la EECC sin haberse enviado al Gestor TDP** (por lo tanto, aún no figura en *Validar Cotización Red*). Solo cuando la EECC ejecuta el envío formal el registro pasa a **`PDT. VALIDAR`** con el evento `"Se envio la cotizacion para revision"` y se incorpora a la bandeja de validación del gestor.

---

## 3. Filtros Superiores y Estructura de la Grilla Principal (`BANDEJA CONSULTA COTIZACION DE RED`)

### 3.1 Filtros Superiores de Búsqueda (7 Filtros Literales + Botón `"CONSULTAR"`)

| N° | Nombre Literal del Filtro | Tipo de Control UI | Placeholder / Opciones Exactas | Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`SITUACIÓN`** | Menú desplegable con buscador interno (`select2`) | Placeholder: `Seleccionar Tipo`. **6 opciones exactas:** `PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION` | Acota la búsqueda al estado operativo actual dentro del ciclo de cotización de red. |
| **2** | **`ITEMPLAN`** | Campo de texto libre | Placeholder: `ITEMPLAN` | Búsqueda directa por código identificador del ItemPlan. |
| **3** | **`EMPRESA COLABORADORA`** | Menú desplegable con buscador interno (`select2`) | Placeholder: `TODAS` (lista las Empresas Colaboradoras de Planta Fija) | Filtra por Empresa Colaboradora asignada. Para usuarios EECC permanece restringido a su propia empresa (`eeccSession`). |
| **4** | **`PROYECTO`** | Menú desplegable con buscador interno (`select2`) | Placeholder: `Seleccionar Proyecto` (lista todos los proyectos de Planta Fija) | Filtra por proyecto macro y dispara la carga dependiente en cascada del selector `SUBPROYECTO`. |
| **5** | **`SUBPROYECTO`** | Menú desplegable dependiente (`select2`) | Placeholder: `Seleccionar SubProyecto` | **Dependiente de `PROYECTO`:** filtra dinámicamente los subproyectos correspondientes al proyecto seleccionado. |
| **6** | **`FECHA INICIO`** | Selector de fecha | Formato `dd/mm/aaaa` (precargado por defecto, ej. `01/01/2026`) | Límite inferior del rango temporal de consulta utilizado también en la carga inicial automática. |
| **7** | **`FECHA FIN`** | Selector de fecha | Formato `dd/mm/aaaa` (precargado por defecto con la fecha de consulta) | Límite superior del rango temporal (no puede ser menor que `FECHA INICIO` ni fecha futura). |
| **-** | **`CONSULTAR`** | Botón de acción principal | Disparador de consulta | Ejecuta la consulta aplicando los filtros seleccionados y refresca la grilla principal. |

### 3.2 Controles Utilitarios y Pie de Tabla

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de filtrado dinámico en tiempo real sobre las columnas visibles de la grilla.
* **Selector de Paginación Configurable:** Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**.
* **Botones Utilitarios de Cabecera:**
  * **Imprimir:** Abre la vista de impresión del navegador sobre la grilla filtrada.
  * **Pantalla Completa (Full Screen):** Expande el área de la grilla para lectura ampliada.
  * **Exportación / Descarga:** Genera y descarga el conjunto de registros filtrados en formatos **`Excel (.xlsx)`** y **`CSV (.csv)`**.
* **Pie de Tabla:** Muestra el contador de registros (`Showing X to Y of Z entries`) y controles de paginación numérica.

### 3.3 Columnas Exactas de la Tabla Principal (15 Columnas)

| N° | Cabecera Literal Exacta | Tipo / Formato | Descripción Funcional |
| :---: | :--- | :--- | :--- |
| **1** | **`ACCIONES`** | Grupo de botones de solo lectura | Agrupa los botones interactivos de consulta por fila: apertura de evidencia de cotización (a partir de `COTIZADO`) y modal `"Historial de acciones"` (en todos los estados). Ver Sección 4. |
| **2** | **`SITUACIÓN`** | Estado | Estado actual del flujo de cotización (`PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`). |
| **3** | **`ITEMPLAN`** | Alfanumérico | Código identificador único del ItemPlan. |
| **4** | **`MONTO MO`** | Moneda / Decimal | Importe cotizado de Mano de Obra (`0.00` o monto referencial/flash en `PDT. COTIZAR`). |
| **5** | **`MONTO MAT`** | Moneda / Decimal | Importe cotizado de Materiales (`0.00` o monto referencial/flash en `PDT. COTIZAR`). |
| **6** | **`MONTO TOTAL`** | Moneda / Decimal | Sumatoria total cotizada (`MONTO MO` + `MONTO MAT`). |
| **7** | **`PROYECTO`** | Texto | Proyecto macro asociado al ItemPlan. |
| **8** | **`SUBPROYECTO`** | Texto | Subproyecto técnico asociado al ItemPlan. |
| **9** | **`EECC`** | Texto | Razón social de la Empresa Colaboradora asignada. |
| **10** | **`JEFATURA`** | Texto | Jefatura territorial asignada. |
| **11** | **`REGION`** | Texto | Región territorial asignada. |
| **12** | **`ESTADO PLAN`** | Estado | Estado operativo actual del ItemPlan (ej. `PRE REGISTRO`, `CANCELADO`, `CERTIFICADO`, `EN OBRA`, `TERMINADO`). |
| **13** | **`FECHA CREACIÓN`** | Fecha (`dd/mm/aaaa`) | Fecha de creación del registro de cotización. |
| **14** | **`USUARIO COTIZACION`** | Texto (Nombre completo) | Usuario de la EECC que registró/envió formalmente la cotización. **Sujeto a corrección obligatoria TO-BE (ver Sección 5).** Vacío en `PDT. COTIZAR`. |
| **15** | **`FECHA COTIZACION`** | Fecha (`dd/mm/aaaa`) | Fecha de envío formal de la cotización por la EECC. Vacío en `PDT. COTIZAR`. |

---

## 4. Acciones Operativas por Fila (Columna `ACCIONES`)

### 4.1 Acción A — Apertura de Evidencia / Archivo de Cotización (Botón de Archivo/Documento)

* **Regla de Visibilidad por Estado:**
  * **Visible:** En los estados en los que la EECC ya cargó un archivo de sustento/cotización: **`COTIZADO`**, **`PDT. VALIDAR`**, **`APROBADO`**, **`DEVUELTO`** y **`CANCELAR COTIZACION`**.
  * **Oculto:** **No aparece en `PDT. COTIZAR`** dado que la EECC aún no ha registrado ni adjuntado evidencia de cotización.
* **Comportamiento Funcional:** Al accionar el botón, el sistema abre o descarga el archivo adjunto de cotización/sustento cargado por la EECC (por ejemplo, detalle de partidas o evidencia en formato imagen/PDF).

> [!WARNING]
> **Incidencia Registrada en Ambiente de Pruebas (Dev — HTTP `404`):**  
> Durante las pruebas funcionales en el entorno de desarrollo sobre registros en estado **`COTIZADO`**, al intentar abrir el archivo adjunto bajo la ruta legacy `/uploads/cotizacion/[ITEMPLAN]/[ARCHIVO]` el servidor devolvió **`404 PAGINA NO ENCONTRADA!`**.  
> **Requerimiento Técnico TO-BE:** Verificar la consistencia de persistencia y migración de adjuntos hacia el repositorio documental oficial en la nube (Amazon S3 con entrega mediante URL prefirmada o streaming controlado), validando la existencia física del binario antes de entregarlo y emitiendo una notificación funcional controlada (`MSG-FIJ-078`) en lugar de una página `404` sin manejo en caso de archivo ausente.

### 4.2 Acción B — Modal `"Historial de acciones"` (Botón de Documento/Log — 4 Columnas Exactas)

* **Regla de Visibilidad:** Disponible en **todos los estados** de la bandeja (incluido **`PDT. COTIZAR`**).
* **Título del Modal:** **`Historial de acciones`** (con control de cierre **`X`**).
* **Ordenamiento Visual:** Orden cronológico **descendente**, mostrando el **movimiento más reciente en la parte superior** de la tabla.
* **Columnas Exactas del Modal (4 Columnas):**

| N° | Columna Exacta del Modal | Formato / Tipo | Descripción y Ejemplos Reales |
| :---: | :--- | :--- | :--- |
| **1** | **`FECHA`** | Fecha y hora (`dd/mm/aaaa hh:mm:ss`) | Marca temporal exacta en que se ejecutó el movimiento. |
| **2** | **`USUARIO`** | Texto (Nombre completo) | Nombre completo del usuario que ejecutó la acción (sea Gestor TDP o usuario de la EECC). |
| **3** | **`ACCIÓN`** | Catálogo de eventos | Tipo de movimiento registrado: `ENVIO DE COTIZACION`, `ACTUALIZACION DE MONTO`, `DEVOLUCION DE COTIZACION`, `APROBACIÓN DE COTIZACIÓN`, `RECHAZO DE COTIZACION`. |
| **4** | **`COMENTARIO`** | Texto descriptivo | Detalle o sustento del movimiento (ej. `"Se cambio de cotizacion a EECC"`, `"Se envio la cotizacion para revision"`, `"Actualización de monto MO/MAT y duración"`, o el motivo de devolución/rechazo ingresado por el Gestor TDP). |

---

## 5. Incidencia Crítica AS-IS vs. Corrección Obligatoria TO-BE (`USUARIO COTIZACION`)

> [!CAUTION]
> **Defecto Funcional Confirmado en AS-IS (Inconsistencia de Atribución de Autoría):**  
> En el sistema actual (**AS-IS**), para registros que ya pasaron por derivación a EECC, devolución o reenvío (por ejemplo en estado **`PDT. VALIDAR`**), la columna **`USUARIO COTIZACION`** recupera un valor erróneo y muestra al **Gestor de Integratel (TDP)** que derivó el ItemPlan a la EECC o ejecutó una devolución previa (ej. `ZANACLETO`), en lugar del **usuario de la Empresa Colaboradora (EECC)** que realizó y envió efectivamente la cotización (ej. `BRIGITTE ANELY SOTO MEZA`).

| Dimensión | Comportamiento Erróneo Actual (AS-IS) | Regla Mandatoria del Modelo Objetivo (TO-BE) |
| :--- | :--- | :--- |
| **Valor Exhibido en `USUARIO COTIZACION`** | Muestra al Gestor TDP que derivó a EECC o devolvió el registro (ej. `ZANACLETO`). | Debe capturar y mostrar **exclusivamente al usuario de la Empresa Colaboradora (EECC)** que realiza y envía formalmente la cotización para validación (ej. `BRIGITTE ANELY SOTO MEZA`). |
| **Momento de Captura y Actualización** | Se contamina al ejecutar acciones del Gestor TDP (derivación inicial o devolución). | El registro de **`USUARIO COTIZACION`** (junto con **`FECHA COTIZACION`**) debe dispararse y actualizarse **exactamente en el momento en que la EECC ejecuta el envío formal de la cotización hacia el Gestor TDP** (transición hacia `PDT. VALIDAR`). |
| **Comportamiento en Rollback (`DEVUELTO`) y Reenvíos** | Una devolución del Gestor TDP sobrescribe o desalinea la autoría al reenviar. | Al ocurrir un rollback (`DEVUELTO`) y un posterior reenvío por la EECC, `USUARIO COTIZACION` y `FECHA COTIZACION` deben reflejar siempre al **usuario EECC del último envío efectivo**, nunca al Gestor TDP que devolvió o derivó el expediente. |
| **Estado Inicial (`PDT. COTIZAR`)** | Permanece vacío hasta interacción. | Permanece vacío en `PDT. COTIZAR` (y mientras no exista envío formal de cotización por parte de la EECC). |

---

## 6. Diagramas del Proceso (Mermaid Nativo)

### 6.1 Diagrama de Flujo Operativo, Ciclo de 6 Estados y Reglas de Acciones

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Dual (EECC / Gestor TDP) y Carga Inicial Automática"]
        Start(["🟢 Inicio: Usuario accede a /bandejaCotizacionRed"]) --> Auth{"¿Sesión activa y Permiso DB 432?"}
        Auth -- "No" --> Deny["🔴 Bloqueo de Acceso: MSG-FIJ-002"]
        Auth -- "Sí" --> Scope{"¿Usuario pertenece a EECC?"}
        Scope -- "Sí" --> LockEECC["Aislar consulta exclusivamente a EECC en sesión"]
        Scope -- "No (Gestor TDP)" --> AllScope["Habilitar consulta transversal sobre todas las EECC"]
        LockEECC --> AutoLoad["Carga automática inicial con rango FECHA INICIO y FECHA FIN por defecto"]
        AllScope --> AutoLoad
        AutoLoad --> Grid["Desplegar Grilla de 15 Columnas (15 Registros | Buscar registros | Imprimir / Full Screen / Excel / CSV)"]
    end

    subgraph S2 ["2. Filtrado Multicriterio (7 Filtros con Cascada PROYECTO -> SUBPROYECTO)"]
        Grid --> OptFilter{"¿Desea refinar búsqueda?"}
        OptFilter -- "Sí" --> Filters["Aplicar filtros: SITUACIÓN (6), ITEMPLAN, EMPRESA COLABORADORA, PROYECTO -> SUBPROYECTO, FECHA INICIO / FIN"]
        Filters --> ValDates{"¿FECHA INICIO <= FECHA FIN y no futuras?"}
        ValDates -- "No" --> ErrDate["Mostrar alerta de fechas inválidas: MSG-FIJ-065 / MSG-FIJ-066"]
        ErrDate --> Filters
        ValDates -- "Sí" --> Consultar["Accionar botón CONSULTAR"]
        Consultar --> HasData{"¿Existen registros coincidentes?"}
        HasData -- "No" --> Empty["Mostrar aviso sin resultados: MSG-FIJ-077"]
        HasData -- "Sí" --> Grid
    end

    subgraph S3 ["3. Acciones por Fila según SITUACIÓN (Solo Lectura + Corrección TO-BE)"]
        OptFilter -- "Inspeccionar Fila" --> RowAct{"¿Acción elegida en columna ACCIONES?"}
        RowAct -- "Historial de acciones (Todos los estados)" --> ModalHist["Abrir modal Historial de acciones (4 columnas: FECHA, USUARIO, ACCIÓN, COMENTARIO en orden descendente)"]
        ModalHist --> Grid
        RowAct -- "Evidencia / Archivo (Solo si SITUACIÓN != PDT. COTIZAR)" --> CheckFile{"¿Existe archivo en repositorio (S3)?"}
        CheckFile -- "Sí" --> OpenFile["Abrir / descargar evidencia adjunta de cotización"]
        CheckFile -- "No (Remediación 404 dev)" --> ErrFile["Mostrar notificación controlada de archivo no disponible: MSG-FIJ-078"]
        OpenFile --> Grid
        ErrFile --> Grid
    end
```

### 6.2 Diagrama de Secuencia E2E (Carga Inicial, Cascada, Corrección TO-BE y Auditoría)

```mermaid
sequenceDiagram
    autonumber
    actor User as Empresa Colaboradora (EECC) / Gestor TDP
    participant UI as Consola BANDEJA CONSULTA COTIZACION DE RED
    participant Core as HubLean Core Backend
    participant DB as Repositorio Transaccional y Bitácora
    participant Storage as Repositorio Documental (S3)

    Note over User,DB: 1. Ingreso y Carga Inicial Automática sin pulsar CONSULTAR
    User->>UI: Ingresa a /bandejaCotizacionRed (/getBandejaCotizacionRed)
    UI->>Core: GET carga inicial con FECHA INICIO y FECHA FIN por defecto (Permiso DB 432 + ABAC EECC)
    Core->>DB: Consulta 15 columnas resolviendo USUARIO COTIZACION = último usuario EECC que envió a validación (TO-BE)
    DB-->>Core: Dataset paginado (15 registros por defecto)
    Core-->>UI: Renderiza grilla (ocultando ícono de evidencia en filas PDT. COTIZAR)

    opt 2. Selección en Cascada y Filtrado con CONSULTAR
        User->>UI: Selecciona PROYECTO
        UI->>Core: GET subproyectos dependientes del PROYECTO seleccionado
        Core-->>UI: Puebla desplegable SUBPROYECTO
        User->>UI: Completa filtros (SITUACIÓN, ITEMPLAN, EMPRESA COLABORADORA, SUBPROYECTO, Fechas) y pulsa CONSULTAR
        UI->>Core: GET cotizaciones de red filtradas
        Core->>DB: Ejecuta consulta con filtros activos y alcance EECC
        DB-->>Core: Retorna registros actualizados
        Core-->>UI: Refresca grilla y pie Showing X to Y of Z entries
    end

    opt 3. Apertura de Modal Historial de acciones (Todos los estados)
        User->>UI: Pulsa botón de historial en columna ACCIONES
        UI->>Core: GET historial cronológico de acciones del ItemPlan
        Core->>DB: Consulta eventos ordenados de más reciente a más antiguo
        DB-->>Core: Retorna FECHA, USUARIO, ACCIÓN y COMENTARIO
        Core-->>UI: Despliega modal Historial de acciones (cierre X)
    end

    opt 4. Apertura de Evidencia de Cotización (COTIZADO en adelante)
        User->>UI: Pulsa botón de evidencia en columna ACCIONES
        UI->>Core: GET evidencia adjunta del ItemPlan
        Core->>Storage: Valida existencia del binario (remediación error 404 dev) y genera URL prefirmada
        Storage-->>Core: Entrega archivo o código FILE_NOT_FOUND
        Core-->>UI: Abre documento de evidencia o notifica MSG-FIJ-078
    end

    opt 5. Exportación Excel (.xlsx) / CSV (.csv) o Impresión
        User->>UI: Acciona botón Excel, CSV o Imprimir
        UI->>Core: Solicita dataset filtrado activo
        Core-->>UI: Descarga archivo .xlsx / .csv o abre vista de impresión
    end
```

---

## 7. Reglas de Negocio Vinculadas y Matriz de Mensajes (SSOT)

### 7.1 Reglas de Negocio Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control de Acceso RBAC por Módulo):** El acceso exige sesión autenticada y asignación del Permiso DB `432` (Padre `230`) para perfiles TDP y perfil EECC habilitado (`127`).
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Auditoría Cronológica Inmutable):** El modal `"Historial de acciones"` expone de forma inmutable y en orden descendente (más reciente primero) todos los eventos ejecutados por Gestores TDP y usuarios EECC (`ENVIO DE COTIZACION`, `ACTUALIZACION DE MONTO`, `DEVOLUCION DE COTIZACION`, `APROBACIÓN DE COTIZACIÓN`, `RECHAZO DE COTIZACION`).
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Invariante de Estados de Cotización y `ESTADO PLAN`):** La bandeja distingue con precisión el estado del flujo de cotización (`SITUACIÓN`: 6 estados exactos) respecto del estado operativo general del ItemPlan (`ESTADO PLAN`: `PRE REGISTRO`, `CANCELADO`, `CERTIFICADO`, `EN OBRA`, `TERMINADO`), diferenciando `COTIZADO` (aún no enviado al Gestor TDP) de `PDT. VALIDAR` (enviado formalmente a *Validar Cotización Red*).
* **[RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md) (Registro de Montos MO/MAT):** En `PDT. COTIZAR` los montos pueden reflejar `0.00` o el monto flash/referencial heredado del subproyecto; al pasar a `COTIZADO` muestran los importes registrados por la EECC (validados mayores a cero o calculados desde partidas del ItemPlan).
* **[RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md) (Disponibilidad de Evidencia Documental por Estado):** El botón de evidencia en `ACCIONES` se renderiza exclusivamente a partir del estado `COTIZADO` (así como en `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION`), manteniéndose oculto en `PDT. COTIZAR`. En TO-BE se garantiza la disponibilidad del archivo evitando respuestas `404` sin manejo.
* **[RN-FIJ-016](../../../../../01_glosario/reglas_negocio/fija.md) (Trazabilidad de Rollback y Rechazos):** El estado `DEVUELTO` opera como rollback para subsanación y reenvío por la EECC, mientras `CANCELAR COTIZACION` refleja el rechazo definitivo del Gestor TDP; en ambos casos el motivo se audita en `COMENTARIO` del modal `"Historial de acciones"`.
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Naturaleza Estrictamente de Consulta y Solo Lectura):** La bandeja no permite cotizar, aprobar, devolver ni cancelar cotizaciones; toda mutación corresponde a *Registro Cotización Red* o *Validar Cotización Red*.
* **[RN-FIJ-018](../../../../../01_glosario/reglas_negocio/fija.md) (Aislamiento por Empresa Colaboradora y Atribución Exacta de `USUARIO COTIZACION` TO-BE):** Los usuarios EECC consultan únicamente expedientes de su propia contrata (`eeccSession`). Asimismo, en el modelo TO-BE, **`USUARIO COTIZACION`** y **`FECHA COTIZACION`** deben registrar y mostrar **exclusivamente al usuario EECC** que envió formalmente la cotización a validación (incluyendo reenvíos tras `DEVUELTO`), corrigiendo el bug AS-IS que mostraba al Gestor TDP.
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Integridad de Totales Presupuestales):** La columna `MONTO TOTAL` debe corresponder exactamente a la sumatoria de `MONTO MO` + `MONTO MAT`.
* **[RN-FIJ-020](../../../../../01_glosario/reglas_negocio/fija.md) (Integridad de Filtros en Cascada y Carga Inicial):** Al ingresar al módulo se realiza carga automática sobre el rango predeterminado (`FECHA INICIO` y `FECHA FIN`); al seleccionar un `PROYECTO`, el desplegable `SUBPROYECTO` filtra dinámicamente sus subproyectos dependientes.

### 7.2 Matriz SSOT de Mensajes y Excepciones Operativas

| Causa / Disparador | Código Formal SSOT | Condición de Control | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| Caducidad o pérdida de sesión | `MSG-FIJ-001` | Sesión expirada | Redirige a la pantalla de autenticación. | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| Perfil sin Permiso DB `432` o intento cruzado EECC | `MSG-FIJ-002` | Acceso denegado (`403`) | Bloquea vista o consulta manteniendo seguridad RBAC/ABAC. | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| Fechas futuras prohibidas | `MSG-FIJ-065` | `FECHA INICIO` o `FECHA FIN` > fecha actual | Impide consulta o ajusta fecha emitiendo advertencia. | `"No se permiten fechas futuras."` |
| Rango cronológico inválido | `MSG-FIJ-066` | `FECHA INICIO` > `FECHA FIN` | Bloquea la ejecución de `CONSULTAR` y alerta al usuario. | `"La fecha inicio no puede ser mayor a la fecha fin."` |
| Consulta completada con éxito | `MSG-FIJ-068` | Dataset recuperado correctamente | Renderiza las 15 columnas y actualiza contador de pie de grilla. | `"Consulta de cotizaciones de Red Fija completada con éxito."` |
| Fallo al cargar cascada `SUBPROYECTO` | `MSG-FIJ-070` | Error al resolver subproyectos del `PROYECTO` elegido | Notifica incidencia y deja el selector `SUBPROYECTO` en placeholder. | `"No se pudo obtener los subproyectos."` |
| Fallo al recuperar `"Historial de acciones"` | `MSG-FIJ-076` | Error de comunicación al consultar bitácora modal | Muestra notificación manteniendo la grilla principal activa. | `"No se pudo obtener el historial."` |
| Consulta sin resultados coincidentes | `MSG-FIJ-077` | `DATA_NOT_FOUND` | Limpia la grilla y despliega estado vacío informativo. | `"No se encontraron cotizaciones de red que coincidan con los filtros seleccionados."` |
| Archivo de evidencia no disponible (remediación 404 dev) | `MSG-FIJ-078` | `FILE_NOT_FOUND` en repositorio documental | Evita página `404` sin manejo y notifica ausencia del archivo adjunto. | `"El archivo de evidencia de cotización no se encuentra disponible en el servidor."` |

---

## 8. Desglose Operacional INVEST, Criterios Gherkin BDD y Control de Cambios

### 8.1 Catálogo de Capacidades Operativas Nucleares (`HU-FIJ-039`, `HU-FIJ-299`)

#### Capacidad 1: Consulta con Carga Inicial Predeterminada, 7 Filtros (Cascada `PROYECTO` → `SUBPROYECTO`), Grilla de 15 Columnas, Corrección `USUARIO COTIZACION` y Exportación [`HU-FIJ-039`]
* **Propósito Operativo:** Permitir a EECC (acotada a su contrata) y Gestores TDP acceder a `BANDEJA CONSULTA COTIZACION DE RED` con carga automática inicial por rango de fechas (`FECHA INICIO`, `FECHA FIN`), aplicar los 7 filtros literales (`SITUACIÓN` [6 opciones exactas], `ITEMPLAN`, `EMPRESA COLABORADORA`, `PROYECTO`, `SUBPROYECTO` dependiente, `FECHA INICIO`, `FECHA FIN`) mediante el botón `CONSULTAR`, visualizar las 15 columnas exactas garantizando en TO-BE que `USUARIO COTIZACION` y `FECHA COTIZACION` muestren exclusivamente al usuario EECC que envió la cotización (incluso tras devoluciones), utilizar el buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries`, Imprimir, Pantalla Completa y exportar en `Excel (.xlsx)` y `CSV (.csv)`.

#### Capacidad 2: Apertura de Evidencia Adjunta por Estado (con Remediación 404/S3) y Modal `"Historial de acciones"` (4 Columnas) [`HU-FIJ-299`]
* **Propósito Operativo:** Permitir abrir desde `ACCIONES` el archivo de evidencia cargado por la EECC únicamente en estados a partir de `COTIZADO` (`COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`) asegurando disponibilidad en repositorio documental sin errores `404` no controlados, y abrir en todos los estados (incluido `PDT. COTIZAR`) el modal `"Historial de acciones"` con sus 4 columnas exactas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`) ordenadas del movimiento más reciente al más antiguo y control de cierre `X`.

### 8.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Consulta y Trazabilidad en BANDEJA CONSULTA COTIZACION DE RED (/bandejaCotizacionRed)

  Escenario: Carga inicial automática y filtrado multicriterio con cascada PROYECTO -> SUBPROYECTO
    Dado que un usuario EECC o Gestor TDP con Permiso DB 432 ingresa a "BANDEJA CONSULTA COTIZACION DE RED"
    Entonces el sistema carga automáticamente la grilla de 15 columnas para el rango "FECHA INICIO" y "FECHA FIN" preestablecido sin pulsar "CONSULTAR"
    Cuando el usuario selecciona un valor en "PROYECTO"
    Entonces el desplegable "SUBPROYECTO" filtra dinámicamente únicamente los subproyectos de ese proyecto
    Cuando selecciona "PDT. VALIDAR" en "SITUACIÓN" y pulsa "CONSULTAR"
    Entonces el sistema actualiza la grilla paginada en "15 Registros" por defecto con los controles "Buscar registros...", Imprimir, Pantalla Completa, "Excel (.xlsx)" y "CSV (.csv)".

  Escenario: Visibilidad condicional de acciones en PDT. COTIZAR frente a COTIZADO y apertura de Historial de acciones
    Dado que la grilla muestra un ItemPlan en situación "PDT. COTIZAR" y otro en situación "COTIZADO"
    Entonces en la fila "PDT. COTIZAR" la columna "ACCIONES" muestra únicamente el botón de "Historial de acciones" y las columnas "USUARIO COTIZACION" y "FECHA COTIZACION" aparecen vacías
    Y en la fila "COTIZADO" la columna "ACCIONES" muestra tanto el botón de archivo de evidencia como el botón de "Historial de acciones"
    Cuando el usuario abre "Historial de acciones"
    Entonces se despliega el modal con las 4 columnas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO") ordenadas con el movimiento más reciente en la parte superior y botón de cierre "X".

  Escenario: Corrección TO-BE de USUARIO COTIZACION tras envío y reenvío posterior a devolución
    Dado que un Gestor TDP derivó un ItemPlan a la EECC y posteriormente ejecutó una devolución ("DEVUELTO")
    Cuando un usuario de la EECC vuelve a registrar y enviar formalmente la cotización hacia validación ("PDT. VALIDAR")
    Entonces en "BANDEJA CONSULTA COTIZACION DE RED" la columna "USUARIO COTIZACION" muestra exclusivamente el nombre del usuario de la EECC que ejecutó el envío y nunca el del Gestor TDP
    Y la columna "FECHA COTIZACION" refleja la fecha de dicho envío formal.

  Escenario: Manejo controlado ante archivo de evidencia no disponible (remediación 404 dev)
    Dado que el usuario acciona el botón de evidencia sobre un registro en estado "COTIZADO" cuyo archivo no existe en el repositorio
    Cuando el sistema verifica el archivo en el servidor documental
    Entonces muestra la notificación controlada "El archivo de evidencia de cotización no se encuentra disponible en el servidor." sin exponer una página 404 sin manejo.
```

### 8.3 Trazabilidad de Historias de Usuario Borrador (Sincronización `04_borradores/`)

| ID Historia | Capacidad Operativa Cubierta | Rol Principal | Estado | Borrador Relativo |
| :---: | :--- | :--- | :---: | :--- |
| **`HU-FIJ-039`** | Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección `USUARIO COTIZACION` y Exportación | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-039-input.md](../../../../../04_borradores/HU-FIJ-039/HU-FIJ-039-input.md) |
| **`HU-FIJ-299`** | Apertura de Evidencia Adjunta por Estado (Remediación 404/S3) y Modal `Historial de acciones` (4 Columnas) | Gestor TDP / EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) | `Draft` | [HU-FIJ-299-input.md](../../../../../04_borradores/HU-FIJ-299/HU-FIJ-299-input.md) |

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del flujo `FL-FIJ-RT-BANDEJACOTIZACIONRED` (`/bandejaCotizacionRed`). |
| `2.0.0` | 2026-12-18 | Antigravity AI (Analista Docs-as-Code) | Reestructuración integral basada en pruebas reales y correcciones TO-BE: acceso dual EECC (`127`) y Gestor TDP (9 perfiles SSOT del Permiso DB `432`), carga inicial predeterminada por rango de fechas, ciclo completo de 6 estados (`PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` como rollback y `CANCELAR COTIZACION`) con distinción explícita entre `COTIZADO` y `PDT. VALIDAR`, 7 filtros literales con cascada `PROYECTO` → `SUBPROYECTO`, 15 columnas exactas, controles utilitarios y pie `Showing X to Y of Z entries`, acciones de evidencia (con alerta de incidencia `404` en dev y remediación S3) y modal `"Historial de acciones"` de 4 columnas en orden descendente, y corrección obligatoria TO-BE del campo `USUARIO COTIZACION`. |
