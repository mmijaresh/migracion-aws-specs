---
id: "HU-FIJ-042"
title: "Especificación Funcional: Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-04"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-042 — Especificación Funcional: Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `VALIDAR COTIZACION`  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-042.md](HU-FIJ-042.md) | [HU-FIJ-042-tecnica.md](HU-FIJ-042-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil autorizado para validación de cotizaciones de Red Fija (incluyendo perfiles de gestión operativa, soporte TI y auditoría de segregación de funciones SoD),
* **Quiero:** Acceder de forma exclusiva como usuario TDP a la consola `VALIDAR COTIZACION` con carga inicial automática de cotizaciones pendientes, aplicar los 4 filtros superiores literales (`ItemPlan`, `EECC`, `Proyecto` y `SubProyecto` en cascada dependiente) accionando `Buscar`, revisar la grilla de 14 columnas estandarizada en TO-BE con los encabezados explícitos **`EVIDENCIA`** (Columna 1) y **`ACCIONES`** (Columna 14) junto con `USUARIO ENVIO` y `FECHA ENVIO` exactos de la EECC remitente, y utilizar el buscador rápido `"Buscar registros..."`, selector de paginación (`15 Registros`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries` / `Ningún dato disponible en esta tabla`, impresión, pantalla completa y exportación en `Excel (.xlsx)` y `CSV (.csv)`,
* **Para:** Centralizar, priorizar y auditar con segregación estricta de funciones (bloqueando todo acceso de Empresas Colaboradoras) la cartera de cotizaciones de Red Fija pendientes de dictamen técnico-presupuestal, asegurando trazabilidad íntegra del remitente y la fecha de envío.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Una vez que la Empresa Colaboradora (EECC) remite formalmente una cotización desde la bandeja `REGISTRAR COTIZACION` (`HU-FIJ-302`), el expediente abandona la cola de registro pendiente y queda disponible automáticamente en la bandeja `VALIDAR COTIZACION` para revisión del Gestor de Integratel (TDP). En esta vista únicamente ingresan obras de Red Fija en estado `Pre Registro` que cuentan con propuesta económica enviada y pendiente de dictamen (los proyectos `MAYORISTA` siguen su bandeja dedicada `VALIDAR COTIZACIÓN MAYORISTA`).

* **Comportamiento Funcional Corroborado y Estandarizaciones TO-BE:**
  * **Carga inicial automática:** Al ingresar a `VALIDAR COTIZACION`, el sistema presenta inmediatamente los 4 filtros superiores y despliega de forma predeterminada la grilla con las cotizaciones pendientes de validación, sin requerir que el operador pulse `Buscar` previamente.
  * **Cascada `Proyecto` → `SubProyecto`:** La selección de un valor en `Proyecto` actualiza dinámicamente el listado de opciones disponibles en `SubProyecto`, limitándolo únicamente a los subproyectos vinculados al proyecto elegido.
  * **Normalización de encabezados TO-BE (`RN-VAL-04`):** En el comportamiento actual (As-Is) las Columnas 1 y 14 no muestran título de cabecera y las columnas 12 y 13 terminan en punto (`FECHA ENVIO.` y `USUARIO ENVIO.`). En el modelo objetivo TO-BE se asignan explícitamente los encabezados **`EVIDENCIA`** (Columna 1) y **`ACCIONES`** (Columna 14), y se normalizan `FECHA ENVIO` y `USUARIO ENVIO` sin punto final.
  * **Trazabilidad exacta de autoría EECC (`RN-GLO-002`):** `USUARIO ENVIO` (ej. `cgutierrez3`, `BMESA3`) y `FECHA ENVIO` (`DD/MM/YYYY`, ej. `06/01/2026`, `05/01/2026`, `07/01/2026`) muestran la autoría exacta del usuario de la Empresa Colaboradora que remitió la cotización, conservando plena coherencia con `Historial de acciones` y con `Consulta Cotización Red`.
  * **Consistencia aritmética de importes:** `MONTO TOTAL` equivale siempre a `MONTO MO` + `MONTO MAT`, formateados con separador de miles coma (`,`) y dos decimales separados por punto (`.`), por ejemplo `1,006.87` + `56.40` = `1,063.27` o `21,969.59` + `0.00` = `21,969.59`.
* **Dentro del Alcance:**
  * Control de acceso exclusivo para Gestores de Integratel (TDP) con bloqueo inmediato de cualquier usuario EECC.
  * Formulario superior de 4 filtros literales con dependencia en cascada `Proyecto` → `SubProyecto` y botón ejecutor `Buscar`.
  * Carga inicial automática y refresco reactivo de la grilla de 14 columnas exactas con encabezados TO-BE `EVIDENCIA` y `ACCIONES`.
  * Barra utilitaria completa: buscador rápido `"Buscar registros..."`, selector de paginación (`15 Registros` por defecto, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries`, texto de estado vacío `Ningún dato disponible en esta tabla`, impresión, pantalla completa y exportación en `Excel (.xlsx)` y `CSV (.csv)`.
  * Exposición de puntos de entrada por fila hacia la descarga de evidencia (`HU-FIJ-304`) y los 3 dictámenes excluyentes (`HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`), condicionados a permisos de escritura para perfiles de auditoría SoD.
* **Fuera del Alcance:**
  * La apertura o descarga del archivo adjunto de cotización accionado desde la Columna 1 (`HU-FIJ-304`).
  * La ejecución de los dictámenes de Aprobación con control presupuestal CAPEX/OPEX y solicitud de Orden de Compra (`HU-FIJ-305`), Devolución como rollback a EECC (`HU-FIJ-306`) y Rechazo de cotización (`HU-FIJ-307`).
  * La gestión de cotizaciones de proyectos `MAYORISTA` (atendida en `VALIDAR COTIZACIÓN MAYORISTA`).

### 2.2 Matriz de Controles de Cabecera y Utilidades

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `frmFiltrosValidarCotizacion` | Formulario Reactivo | Sí | Agrupa los 4 filtros superiores y dispara la consulta (`onSubmit`). | Conserva los filtros seleccionados entre consultas sin recargar la página completa. |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ItemPlan`, placeholder `ItemPlan` (`onInput`). | Permite búsqueda directa por código de obra (coincidencia exacta o parcial). |
| `cboEecc` | Selector Desplegable | No | Filtro literal `EECC`, placeholder `Seleccionar EECC` (`onChange`). | Despliega las Empresas Colaboradoras remitentes activas (`DOMINION`, `TECHTRONIC`, `LARI`, `COMFICA`, etc.). |
| `cboProyecto` | Selector Desplegable | No | Filtro literal `Proyecto`, placeholder `Seleccionar Proyecto` (`onChange`). | Lista los macroproyectos generales de Red Fija (excluyendo `MAYORISTA`) y dispara la recarga dependiente de `cboSubProyecto`. |
| `cboSubProyecto` | Selector Dependiente | No | Filtro literal `SubProyecto`, placeholder `Seleccionar SubProyecto` (`onChange`). | **Dependiente de `cboProyecto`:** al elegir un proyecto, carga únicamente sus subproyectos asociados; al limpiar `cboProyecto`, reinicia su selección. |
| `btnBuscar` | Botón de Acción Principal | Sí | Rotulado `"Buscar"` (`onClick`). | Activa `spnCargaGrilla`, bloquea clics duplicados y actualiza `tblValidarCotizacionRed` aplicando los 4 criterios vigentes. |
| `txtBuscarRegistros` | Input de Búsqueda | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico instantáneo (debounce 300 ms) sobre las columnas visibles de la tabla actual. |
| `cboPaginacion` | Selector de Paginación | Sí | Configura cantidad de filas por página (`onChange`). | Inicializado en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. |
| `btnImprimir` | Botón Utilitario | No | Vista de impresión de la grilla (`onClick`). | Genera vista imprimible del conjunto filtrado activo excluyendo controles de navegación y botones de acción. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Expande el área de visualización de las 14 columnas para lectura y auditoría extendida. |
| `btnExportExcel` / `btnExportCsv` | Botones Utilitarios | No | Exportación en `Excel (.xlsx)` y `CSV (.csv)` (`onClick`). | Descarga el universo filtrado activo en codificación UTF-8 excluyendo los controles interactivos de acción. |
| `spnCargaGrilla` / `tstNotificacionAlerta` | Indicador de Carga y Alerta | No | Retroalimentación de carga y avisos de seguridad (`MSG-FIJ-841`, `MSG-FIJ-842`). | Se muestra durante las consultas iniciales, en cascada y al presionar `Buscar`. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblValidarCotizacionRed` — 14 Columnas Exactas)

| N° | Cabecera AS-IS | Cabecera Normalizada TO-BE | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | *(Sin encabezado)* | **`EVIDENCIA`** | `btnVerEvidencia` | Acción de descarga / apertura | Control por fila que abre o descarga el archivo de sustento remitido por la EECC (continúa en `HU-FIJ-304`). |
| **2** | **`ITEM PLAN`** | **`ITEM PLAN`** | `lblItemplan` | Texto alfanumérico | Ej. `25-1112420249`, `25-1365196657`, `25-1384212582`. Código único de obra en Red Fija. |
| **3** | **`MONTO MO`** | **`MONTO MO`** | `lblMontoMo` | Numérico / Moneda (2 dec.) | Ej. `1,006.87`, `16,460.18`, `21,969.59`. Importe cotizado de Mano de Obra con separador de miles `,` y decimal `.`. |
| **4** | **`MONTO MAT`** | **`MONTO MAT`** | `lblMontoMat` | Numérico / Moneda (2 dec.) | Ej. `56.40`, `840.00`, `0.00`. Importe cotizado de Materiales (admite `0.00`). |
| **5** | **`MONTO TOTAL`** | **`MONTO TOTAL`** | `lblMontoTotal` | Numérico / Moneda (2 dec.) | Ej. `1,063.27`, `17,300.18`, `21,969.59`. Sumatoria exacta `MONTO MO + MONTO MAT`. |
| **6** | **`PROYECTO`** | **`PROYECTO`** | `lblProyecto` | Texto solo lectura | Ej. `PLAN MONETIZACION 2025`. Denominación del macroproyecto. |
| **7** | **`SUB PROYECTO`** | **`SUB PROYECTO`** | `lblSubProyecto` | Texto solo lectura | Ej. `MONETIZACION - PRECOMPACTACION`, `MONETIZACION - COMPACTACION`. Subproyecto técnico. |
| **8** | **`EECC`** | **`EECC`** | `lblEecc` | Texto solo lectura | Ej. `DOMINION`, `TECHTRONIC`, `LARI`, `COMFICA`. Empresa Colaboradora remitente. |
| **9** | **`JEFATURA`** | **`JEFATURA`** | `lblJefatura` | Texto solo lectura | Ej. `LIMA`. Jefatura territorial asignada a la obra. |
| **10** | **`REGION`** | **`REGION`** | `lblRegion` | Texto solo lectura | Ej. `LIMA`. Región territorial correspondiente. |
| **11** | **`ESTADO PLAN`** | **`ESTADO PLAN`** | `lblEstadoPlan` | Texto de estado | Ej. `Pre Registro`. Estado operativo actual del ItemPlan en la bandeja. |
| **12** | **`FECHA ENVIO.`** | **`FECHA ENVIO`** | `lblFechaEnvio` | Fecha (`DD/MM/YYYY`) | Ej. `06/01/2026`, `05/01/2026`, `07/01/2026`. Fecha exacta en que la EECC envió la cotización (`RN-GLO-002`). |
| **13** | **`USUARIO ENVIO.`** | **`USUARIO ENVIO`** | `lblUsuarioEnvio` | Texto de trazabilidad | Ej. `cgutierrez3`, `BMESA3`. Identificador exacto del usuario EECC remitente, consistente con `Historial de acciones` y `Consulta Cotización Red`. |
| **14** | *(Sin encabezado)* | **`ACCIONES`** | `btnDevolverCotizacion`, `btnAceptarCotizacion`, `btnRechazarCotizacion` | Grupo de 3 botones de gestión | Dispara respectivamente Devolver (`HU-FIJ-306`), Aceptar (`HU-FIJ-305`) y Rechazar (`HU-FIJ-307`). Se ocultan para perfiles de solo auditoría SoD sin permiso de escritura. |

* **Pie de Grilla:** Muestra el contador dinámico `Showing X to Y of Z entries`, controles de paginación numérica y el aviso literal **`Ningún dato disponible en esta tabla`** cuando no existen registros coincidentes.

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 17 Perfiles SSOT, 0 Perfiles EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `VALIDAR COTIZACION`, el acceso se concede **exclusivamente a 17 perfiles internos de Integratel (TDP)** (15 perfiles de gestión/soporte operativo, 1 perfil de soporte TI y 1 perfil de auditoría SoD):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Consulta, filtrado en cascada, exportación, acceso a `EVIDENCIA` y habilitación de los 3 dictámenes en `ACCIONES`. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Revisión de cartera de cotizaciones de despliegue, exportación y acceso a dictámenes resolutivos. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Consulta de cotizaciones de red remitidas por EECC, revisión documental y emisión de dictámenes. |
| `129` | **`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Evaluación y gestión de cartera de cotizaciones de infraestructura vertical. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Gestión territorial de cotizaciones pendientes, auditoría de remitente EECC y acceso a `ACCIONES`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Soporte operativo sobre la bandeja de validación y verificación de expedientes pendientes. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisión de cartera pendiente en su jefatura y habilitación de dictámenes. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Consulta y seguimiento operativo de cotizaciones de Planta Externa pendientes de validación. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Auditoría económica de importes `MONTO MO`, `MONTO MAT` y `MONTO TOTAL` y control documental. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Revisión y validación de cotizaciones de operaciones PEX / HFC. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Consulta y dictamen de cotizaciones en jurisdicción O&M Centro Lima. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Consulta y dictamen de cotizaciones en jurisdicción O&M Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisión de cotizaciones O&M y control de dictámenes en bandeja. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:validar_cotizacion_red:write` | Revisión de cotizaciones en proyectos de planificación, accesos y transporte. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_red:write` | Soporte transversal de cartera pendiente y exportación de reportes de control. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría técnica transversal, verificación de trazabilidad y soporte integral del módulo. |
| `161` | **`SEGOPE_SOD_ANALISTA`** | Soporte Operativo, RPA y SoD | Auditor SoD (TDP) | `fija:sod_validar_cotizacion:audit` | **Solo lectura y auditoría:** visualiza los filtros, las 14 columnas, `USUARIO ENVIO` / `FECHA ENVIO` y exporta, **sin controles mutacionales** en `ACCIONES`. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusión Mandatoria de Empresas Colaboradoras (`RN-GLO-001`):** Ningún usuario de Empresa Colaboradora (EECC) puede acceder al módulo `VALIDAR COTIZACION` ni consultar sus servicios. La EECC formula y envía cotizaciones exclusivamente desde `REGISTRAR COTIZACION` (`HU-FIJ-302`) y realiza seguimiento de dictámenes desde `Consulta Cotización Red`.
* **Separación entre Operación Resolutiva y Auditoría SoD:** Los 15 perfiles operativos TDP y `TI_SOPORTE` visualizan los 3 controles en la columna `ACCIONES` para ejecutar dictámenes (`HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`). El perfil `SEGOPE_SOD_ANALISTA` accede estrictamente en modo auditoría/consulta sin botones mutacionales en `ACCIONES`.
* **Inmutabilidad de Remitente EECC (`RN-GLO-002`):** Ningún usuario TDP puede alterar `USUARIO ENVIO` ni `FECHA ENVIO` en esta bandeja; ambos valores reflejan de manera fiel a la persona de la EECC que despachó la cotización.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica y Comportamiento | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Exige sesión vigente, actor de tipo `TDP` y scope autorizado (`fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit`). Rechaza inmediatamente todo intento de acceso de un usuario EECC con `MSG-FIJ-842`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad de `USUARIO ENVIO` y `FECHA ENVIO` | Muestra exactamente el usuario de la EECC que envió la cotización y la fecha de envío en formato `DD/MM/YYYY`, garantizando coincidencia exacta con `Historial de acciones` y `Consulta Cotización Red`. | Auditoría |
| `RN-FIJ-001` | Cartera en `Pre Registro` Pendiente de Validación | Despliega únicamente obras de Red Fija (no mayoristas) en estado `Pre Registro` cuya cotización fue enviada desde `REGISTRAR COTIZACION` y está pendiente de dictamen. Al ejecutarse devolución, aprobación o rechazo, la fila desaparece inmediatamente de esta bandeja. | Negocio |
| `RN-VAL-04` | Estandarización TO-BE de Encabezados `EVIDENCIA` y `ACCIONES` | Incorpora explícitamente los títulos **`EVIDENCIA`** (Columna 1) y **`ACCIONES`** (Columna 14) en la grilla de 14 columnas y normaliza `FECHA ENVIO` y `USUARIO ENVIO` sin punto final. | Usabilidad / TO-BE |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-841` | Seguridad | `"Su sesión ha expirado, ingrese nuevamente!!"` | Expiración de sesión al abrir la pantalla, cambiar `Proyecto` o accionar `Buscar`. |
| `MSG-FIJ-842` | Seguridad | `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."` | Intento de ingreso o consulta por un usuario EECC o un perfil TDP sin permiso asignado. |
| *(Texto de estado vacío)* | Informativo | `"Ningún dato disponible en esta tabla"` | Ausencia de cotizaciones pendientes o combinación de filtros sin coincidencias. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Exclusivo TDP y Carga Inicial Automática"]
        A(["🟢 Inicio: Usuario accede a VALIDAR COTIZACION"]) --> B{"¿Sesión activa?"}
        B -- "No" --> B1["🔴 Redirigir a login: MSG-FIJ-841"]
        B -- "Sí" --> C{"¿Es Gestor Integratel TDP con permiso autorizado?"}
        C -- "No (Incluye EECC)" --> C1["🔴 Bloqueo de Acceso: MSG-FIJ-842"]
        C -- "Sí" --> D["Cargar filtros superiores y ejecutar carga inicial automática de pendientes en Pre Registro"]
    end

    subgraph S2 ["2. Filtrado en Cascada y Grilla de 14 Columnas TO-BE"]
        D --> E{"¿Existen cotizaciones pendientes?"}
        E -- "No" --> E1["Mostrar en tabla: Ningún dato disponible en esta tabla (0 registros)"]
        E -- "Sí" --> F["Desplegar Grilla de 14 Columnas (TO-BE: EVIDENCIA y ACCIONES | 15 Registros | Buscar registros | Imprimir / Full Screen / Excel / CSV)"]
        F --> G{"¿Usuario aplica filtros superiores?"}
        G -- "Selecciona Proyecto" --> H["Actualizar dinámicamente cboSubProyecto en cascada"]
        H --> I["Pulsar botón principal Buscar (btnBuscar)"]
        G -- "Ingresa ItemPlan / EECC / SubProyecto" --> I
        I --> E
    end

    subgraph S3 ["3. Auditoría, Utilitarios y Puntos de Continuación"]
        F --> J{"¿Acción elegida por el Gestor TDP?"}
        J -- "Buscador rápido / Paginar / Imprimir / Exportar" --> K["Filtrar localmente o exportar Excel (.xlsx) / CSV (.csv) sin mutar estados"]
        K --> F
        J -- "Columna 1: EVIDENCIA" --> L(["🔴 Fin: Descarga y revisión de evidencia (HU-FIJ-304)"])
        J -- "Columna 14: ACCIONES (Solo perfiles con permiso de escritura)" --> M(["🔴 Fin: Dictamen Aprobar (HU-FIJ-305) / Devolver (HU-FIJ-306) / Rechazar (HU-FIJ-307)"])
    end

    B1 --> Z(["🔴 Fin: Sesión Expirada"])
    C1 --> Y(["🔴 Fin: Acceso Denegado"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial de Ingreso:** Muestra el título `VALIDAR COTIZACION`, el panel superior `pnlFiltrosValidarCotizacion` con los 4 criterios (`txtItemplan`, `cboEecc`, `cboProyecto`, `cboSubProyecto`) y el botón `btnBuscar` (`Buscar`), cargando automáticamente la bandeja de cotizaciones pendientes paginada en `15 Registros`.
* **Estado Cargando (Inicial, Cascada o Búsqueda):** Al cargar inicialmente, al actualizar `cboSubProyecto` tras seleccionar `cboProyecto` o al accionar `btnBuscar`, se despliega `spnCargaGrilla` y se inhiben envíos repetitivos hasta recibir respuesta.
* **Estado con Resultados:** Presenta la barra utilitaria superior (`txtBuscarRegistros` con placeholder `"Buscar registros..."`, `cboPaginacion` en `15 Registros`, `btnImprimir`, `btnPantallaCompleta`, `btnExportExcel`, `btnExportCsv`), la tabla responsiva `tblValidarCotizacionRed` de 14 columnas con scroll horizontal controlado y cabeceras visibles `EVIDENCIA` (Columna 1) y `ACCIONES` (Columna 14), y el pie `Showing X to Y of Z entries`. Para perfiles de auditoría SoD sin permiso de escritura, las celdas de `ACCIONES` omiten los 3 botones mutacionales.
* **Estado Sin Resultados:** Despliega la fila informativa `"Ningún dato disponible en esta tabla"` con el contador de pie en cero, preservando los filtros elegidos para ajuste inmediato.
* **Estado Sesión Expirada o Acceso Denegado:** Interrumpe la vista y muestra `tstNotificacionAlerta` con `MSG-FIJ-841` o `MSG-FIJ-842`.

---

## 7. Escenarios Operativos de Referencia

1. **Priorización Diaria por Carga Inicial y Cascada de Proyecto:** Un Gestor TDP (`DESPLIEGUE_REDES_GESTOR`) ingresa a `VALIDAR COTIZACION`, visualiza inmediatamente los expedientes pendientes (ej. `25-1112420249` de `DOMINION` con `MONTO MO = 1,006.87`, `MONTO MAT = 56.40`, `MONTO TOTAL = 1,063.27`, enviado el `06/01/2026` por `cgutierrez3`), selecciona `Proyecto = PLAN MONETIZACION 2025`, verifica que `SubProyecto` muestra únicamente sus subproyectos (ej. `MONETIZACION - PRECOMPACTACION`, `MONETIZACION - COMPACTACION`) y pulsa `Buscar`.
2. **Auditoría de Cartera y Exportación por Analista SoD:** Un `SEGOPE_SOD_ANALISTA` ingresa al módulo, filtra por `EECC = DOMINION`, verifica que `USUARIO ENVIO` (`cgutierrez3`) y `FECHA ENVIO` (`06/01/2026`) coincidan con los registros históricos, comprueba que los botones de dictamen en `ACCIONES` no están habilitados para su perfil y exporta la vista filtrada a `Excel (.xlsx)` y `CSV (.csv)`.
3. **Intento de Ingreso por Usuario de Contratista (EECC):** Un operador perteneciente a una Empresa Colaboradora intenta abrir la vista `VALIDAR COTIZACION`; el sistema bloquea de inmediato la operación presentando `MSG-FIJ-842`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-042 @cotizacion @validar_cotizacion_red
Característica: Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red
  Como Gestor de Integratel (TDP) autorizado
  Quiero consultar y filtrar con cascada Proyecto -> SubProyecto la bandeja VALIDAR COTIZACION
  Para priorizar y auditar con segregación estricta de funciones las cotizaciones de Red Fija pendientes de dictamen

  @smoke @happy_path
  Escenario: Carga inicial automática, cascada Proyecto -> SubProyecto y grilla de 14 columnas con encabezados TO-BE
    Dado que un Gestor de Integratel (TDP) con scope "fija:validar_cotizacion_red:write" accede a "VALIDAR COTIZACION"
    Entonces "tblValidarCotizacionRed" carga automáticamente las cotizaciones pendientes en "Pre Registro" paginadas en "15 Registros"
    Cuando selecciona un proyecto en "cboProyecto"
    Entonces "cboSubProyecto" lista dinámicamente únicamente los subproyectos asociados a ese proyecto
    Cuando pulsa "btnBuscar" ("Buscar")
    Entonces "tblValidarCotizacionRed" despliega 14 columnas incluyendo "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 14) paginadas en "15 Registros"
    Y muestra "USUARIO ENVIO" (EECC) y "FECHA ENVIO" exactos junto con los controles de impresión, Full Screen, Excel y CSV.

  @happy_path @sod
  Escenario: Acceso de perfil Auditor SoD sin controles mutacionales en la columna ACCIONES
    Dado que un usuario TDP con perfil "SEGOPE_SOD_ANALISTA" y scope "fija:sod_validar_cotizacion:audit" accede a "VALIDAR COTIZACION"
    Entonces visualiza los 4 filtros, las 14 columnas y las utilidades de búsqueda y exportación
    Y los controles de dictamen en "ACCIONES" permanecen ocultos por carecer de permiso de escritura.

  @negative @validation
  Escenario: Visualización de estado vacío cuando los filtros no arrojan coincidencias
    Dado que el Gestor TDP ingresa un código inexistente en "txtItemplan" y pulsa "btnBuscar"
    Entonces la grilla despliega el texto "Ningún dato disponible en esta tabla" y el pie en 0 registros.

  @negative @business_rule
  Escenario: Bloqueo absoluto de acceso para usuarios de Empresa Colaboradora (EECC)
    Dado que un usuario autenticado posee "custom:tipo_actor" igual a "EECC"
    Cuando intenta ingresar a "VALIDAR COTIZACION" o invocar el servicio de consulta
    Entonces el sistema deniega el acceso con HTTP 403 Forbidden y muestra "MSG-FIJ-842".

  @alternative @cancel
  Escenario: Limpieza del buscador rápido interno restaurando los registros pendientes
    Dado que el Gestor TDP filtró visualmente la tabla escribiendo en "txtBuscarRegistros"
    Cuando borra el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
    Entonces la tabla restaura inmediatamente todos los expedientes pendientes sin alterar su estado.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Pantalla Principal: 4 Filtros Superiores, Botón `Buscar` y Grilla de 14 Columnas
![Filtros y grilla principal - VALIDAR COTIZACION](assets/Filtros%20y%20grilla%20principal.png)

* **Hallazgos Corroborados en la Captura Real:**
  * Título literal `VALIDAR COTIZACION`, 4 filtros superiores (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto`) con sus placeholders (`ItemPlan`, `Seleccionar EECC`, `Seleccionar Proyecto`, `Seleccionar SubProyecto`) y botón principal `Buscar`.
  * Carga inicial automática de registros pendientes en `Pre Registro`, buscador rápido `"Buscar registros..."`, selector `15 Registros` y 3 controles utilitarios (Imprimir, Pantalla Completa, Descarga `.xlsx` / `.csv`).
  * Grilla exacta de 14 columnas confirmando en As-Is la ausencia de encabezados en Columna 1 y Columna 14 (estandarizados en TO-BE como **`EVIDENCIA`** y **`ACCIONES`**), el punto final en `FECHA ENVIO.` y `USUARIO ENVIO.` (normalizados sin punto en TO-BE), el formateo monetario con `,` y 2 decimales `.` (ej. `1,006.87` + `56.40` = `1,063.27`; `21,969.59` + `0.00` = `21,969.59`), el usuario EECC exacto (`cgutierrez3`), fechas en `DD/MM/YYYY` (`06/01/2026`, `05/01/2026`, `07/01/2026`), el botón de evidencia en Columna 1 y los 3 botones de dictamen por fila en Columna 14.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC) y `HU-FIJ-302` (Envío formal de cotización desde `REGISTRAR COTIZACION` hacia `VALIDAR COTIZACION` con propagación de autoría EECC).
* **Historias Downstream (Continuación Operativa):** `HU-FIJ-304` (Descarga y revisión de evidencia desde Columna 1), `HU-FIJ-305` (Aprobación irreversible con control presupuestal CAPEX/OPEX y solicitud de OC solo por `MONTO MO`), `HU-FIJ-306` (Devolución como rollback a `REGISTRAR COTIZACION`), `HU-FIJ-307` (Rechazo con motivo obligatorio).
* **Flujo Origen y Relacionados:** [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md), [cotizacion-registro_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md) y [cotizacion-consulta_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso exclusivo TDP (17 perfiles SSOT) con exclusión mandatoria EECC y restricción SoD de `SEGOPE_SOD_ANALISTA` documentados.
- [x] Carga inicial automática, 4 filtros con cascada `Proyecto` → `SubProyecto`, grilla de 14 columnas y estandarización TO-BE (`EVIDENCIA` y `ACCIONES`) corroborados contra evidencia visual real.
- [x] Frontera funcional respetada: vocabulario estrictamente de negocio y componentes de interfaz, sin detalles técnicos de persistencia, código ni estética visual.
- [x] Portabilidad Docs-as-Code garantizada: cero rutas absolutas; evidencia visual vinculada con ruta 100% relativa (`assets/Filtros%20y%20grilla%20principal.png`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-042` basada en `HU-FIJ-042-input.md`, flujo `FL-FIJ-RT-VALCOTI` y evidencia visual corroborada (`Filtros y grilla principal.png`). |
