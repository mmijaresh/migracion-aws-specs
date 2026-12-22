---
id: "HU-FIJ-040"
title: "Especificación Funcional: Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-02"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-040 — Especificación Funcional: Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `REGISTRAR COTIZACIÓN` (`/reCoti`)  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-040.md](HU-FIJ-040.md) | [HU-FIJ-040-tecnica.md](HU-FIJ-040-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizada en el módulo de cotización de red fija,
* **Quiero:** Acceder sobre la misma ruta compartida de `REGISTRAR COTIZACIÓN` bajo arquitectura de **vista dual dinámica (TDP vs. EECC)**, filtrar los expedientes en `Pre Registro` mediante los 4 filtros literales (`ItemPlan`, `EECC`, `Proyecto` y `SubProyecto`) accionando `Buscar`, visualizar las 16 columnas exactas adaptando dinámicamente la visibilidad de filas y de los controles en `ENVIAR`, `ACCIÓN` y `ENVIAR EECC` según el perfil autenticado y la etapa (1 a 4, incluyendo registros ya `APROBADO`), y operar el buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación en `Excel (.xlsx)` y `CSV (.csv)`,
* **Para:** Supervisar y gestionar sobre una única consola unificada la cartera de ItemPlan pendientes de cotización de red, respetando la segregación de custodia entre Integratel y la Empresa Colaboradora en cada etapa del flujo.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

El módulo `REGISTRAR COTIZACIÓN` centraliza la gestión de expedientes de obra de Red Fija en estado `Pre Registro` pendientes de valorización económica y sustento documental. Su principal particularidad funcional es la **arquitectura de vista dual sobre una única URL compartida**: tanto el Gestor de Integratel (TDP) como la Empresa Colaboradora (EECC) ingresan al mismo módulo y visualizan la misma estructura de **16 columnas**, pero el universo de registros visibles y las acciones habilitadas en `ENVIAR`, `ACCIÓN` y `ENVIAR EECC` se adaptan dinámicamente al rol autenticado y a la etapa de custodia de cada ItemPlan.

* **Comportamiento Funcional por Etapa (Corroborado en Pantalla Real):**
  * **Etapa 1 — ItemPlan recién registrado (`Pre Registro`, `SIN EVIDENCIA`, no derivado):** Visible **exclusivamente para Gestor TDP**. Muestra `ENVIAR` vacía, control de edición habilitado en `ACCIÓN` (cotización directa), y botón `Enviar a EECC` disponible en `ENVIAR EECC`. **No aparece listado en vista EECC**. Los importes `MONTO MO`, `MONTO MAT` y `TOTAL` pueden presentarse inicialmente vacíos, en `0.00` o con un `MONTO MO` referencial heredado del subproyecto (ej. `1,500.00`, `1,140.00`).
  * **Etapa 2 — Derivado a EECC:** Tras la derivación ejecutada por TDP (`HU-FIJ-301`), en **vista TDP** las columnas `ENVIAR` y `ACCIÓN` pasan a mostrar el texto literal **`EECC`** (sin control de edición) y desaparece el botón en `ENVIAR EECC`. En **vista EECC**, el ItemPlan aparece dentro de la cartera de su contrata con `ENVIAR` vacía, control de edición habilitado en `ACCIÓN`, `HISTORIAL` activo y todas las celdas de `ENVIAR EECC` vacías.
  * **Etapa 3 — Cotizado (`CON EVIDENCIA`):** Ambos perfiles visualizan `MONTO MO`, `MONTO MAT`, `TOTAL` (`TOTAL = MONTO MO + MONTO MAT`) y el acceso a la evidencia cargada. En **vista EECC** se mantiene la edición en `ACCIÓN` y se habilita el botón de envío formal en `ENVIAR` (`HU-FIJ-302`). En **vista TDP**, el gestor puede consultar y descargar la evidencia, pero **no puede validar** (aprobar, devolver ni rechazar) desde esta pantalla (`RN-FIJ-002`).
  * **Etapa 4 — Enviado a Validación (`PENDIENTE DE APROBACIÓN`) y Registros `APROBADO`:** Al remitir la EECC hacia *Validar Cotización Red*, en **vista EECC** desaparece la edición en `ACCIÓN`, la columna `ENVIAR` expone la evidencia adjunta y `SITUACIÓN.` cambia a `PENDIENTE DE APROBACIÓN`. En **vista TDP**, el registro en `PENDIENTE DE APROBACIÓN` **desaparece de la grilla** al trasladarse a *Validar Cotización Red*. Asimismo, los registros que permanecen en `Pre Registro` con cotización en situación **`APROBADO`** muestran el control de descarga de evidencia en `ENVIAR`, `ACCIÓN` vacía, importes consolidados (ej. `3,250.00` / `0.00` / `3,250.00`), `HISTORIAL` disponible y `ENVIAR EECC` vacía.
* **Dentro del Alcance:**
  * Acceso dual sobre una única ruta con segregación de filas y controles para 14 perfiles TDP y 1 perfil EECC (`TERRITORIO_INGENIERIA_CONTRATAS`).
  * Panel de 4 filtros superiores literales (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto`) con cascada Proyecto → SubProyecto y botón principal `Buscar`.
  * Grilla paginada de 16 columnas exactas con buscador rápido `"Buscar registros..."`, selector `"15 Registros"` (`30`, `45`, `Todo`), impresión, pantalla completa y exportación `.xlsx` / `.csv`.
  * Normalización To-Be de encabezados (`FECHA CREACIÓN`, `SITUACIÓN`) y formato de fecha estándar español (`dd/mm/aaaa`).
* **Fuera del Alcance:**
  * El modal de registro de cotización obligatoria por partidas y carga de archivo en Dropzone (`HU-FIJ-300`).
  * El modal de confirmación de derivación `Enviar a EECC` (`HU-FIJ-301`), el envío formal a validación TDP (`HU-FIJ-302`) y el modal `"Historial de acciones"` (`HU-FIJ-303`).
  * El dictamen de aprobación, devolución o rechazo de cotizaciones (pertenece exclusivamente a *Validar Cotización Red*, `HU-FIJ-042`).

### 2.2 Matriz de Controles de Cabecera y Utilidades

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `frmFiltrosRegistroCotizacion` | Formulario Reactivo | Sí | Agrupa los 4 filtros superiores y dispara la búsqueda (`onSubmit`). | Mantiene el estado activo de filtros sin recargar la página. |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ItemPlan`, placeholder `ItemPlan` (`onInput`). | Búsqueda puntual por código identificador del ItemPlan (ej. `26-1094571650`). |
| `cboEecc` | Selector con Buscador | No | Filtro literal `EECC`, placeholder `Seleccionar EECC` (`onChange`). | Lista Empresas Colaboradoras de Planta Fija. En sesiones EECC queda restringido exclusivamente a su propia empresa (`RN-GLO-001`). |
| `cboProyecto` | Selector Desplegable | No | Filtro literal `Proyecto`, placeholder `Seleccionar Proyecto` (`onChange`). | Filtra por proyecto macro y acota dinámicamente el catálogo dependiente de `cboSubProyecto`. |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SubProyecto`, placeholder `Seleccionar SubProyecto` (`onChange`). | Filtra por subproyecto técnico asociado al proyecto seleccionado. |
| `btnBuscar` | Botón de Acción Principal | Sí | Rotulado `"Buscar"` (`onClick`). | Activa `spnCargaGrilla`, bloquea clics duplicados, ejecuta la consulta dual según perfil y actualiza `tblRegistroCotizacionRed`. |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en vivo (debounce 300 ms) sobre las 16 columnas visibles sin mutar datos en servidor. |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas visibles por página (`onChange`). | Inicializado en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. |
| `btnImprimir` | Botón Utilitario | No | Vista de impresión limpia (`onClick`). | Imprime el conjunto filtrado activo excluyendo menús laterales y controles de navegación. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Expande el contenedor de las 16 columnas para revisión cómoda de cartera. |
| `btnExportExcel` / `btnExportCsv` | Botones Utilitarios | No | Descarga de reporte en `Excel (.xlsx)` y `CSV (.csv)` (`onClick`). | Exporta el dataset filtrado activo en UTF-8 respetando estrictamente la visibilidad dual por rol. |
| `spnCargaGrilla` / `tstNotificacionAlerta` | Spinner y Notificación | No | Feedback de carga y alertas de sesión, autorización o error. | Despliega `MSG-GLO-001`, `MSG-GLO-002` o `MSG-FIJ-097`. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblRegistroCotizacionRed` — 16 Columnas Exactas)

| N° | Cabecera Oficial | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento Dual (TDP vs. EECC) |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ENVIAR`** | `btnEnviarValidacion` / `lblEnviarEecc` / `btnVerAdjuntoEnviar` | Control dinámico por rol y etapa | **Vista TDP:** vacía en Etapa 1; muestra texto literal **`EECC`** desde Etapa 2; control de descarga de evidencia en registros `APROBADO`. **Vista EECC:** vacía en Etapa 2; habilita control de envío formal a validación (`HU-FIJ-302`) en Etapa 3 (`CON EVIDENCIA`); muestra control de evidencia adjunta en Etapa 4 (`PENDIENTE DE APROBACIÓN`). |
| **2** | **`ACCIÓN`** | `btnEditarCotizacion` / `lblAccionEecc` | Control dinámico por rol y etapa | **Vista TDP:** control de edición habilitado en Etapa 1 (`HU-FIJ-300`); cambia a texto literal **`EECC`** (sin edición) desde Etapa 2; vacía en registros `APROBADO`. **Vista EECC:** control de edición habilitado en Etapas 2 y 3; desaparece en Etapa 4. |
| **3** | **`ITEMPLAN`** | `lblItemplan` | Alfanumérico | Ej. `26-1094571650`, `26-1291952527`, `26-1111313275`, `20-4311100023`. Código único de la obra. |
| **4** | **`MONTO MO`** | `lblMontoMo` | Numérico / Moneda (`#,##0.00`) | Importe de Mano de Obra. En `SIN EVIDENCIA` puede mostrarse vacío, en `0.00` o con monto referencial heredado (`1,500.00`, `1,140.00`); al cotizar exhibe valor consolidado (ej. `3,250.00`). |
| **5** | **`MONTO MAT`** | `lblMontoMat` | Numérico / Moneda (`#,##0.00`) | Importe de Materiales. Vacío o `0.00` inicial; valorizado al registrar cotización. |
| **6** | **`TOTAL`** | `lblTotal` | Numérico / Moneda (`#,##0.00`) | Sumatoria total (`TOTAL = MONTO MO + MONTO MAT`, ej. `3,250.00`, `0.00`). |
| **7** | **`PROYECTO`** | `lblProyecto` | Texto | Ej. `ORDINARIO - OPEX`, `OPEX DESPLIEGUE`, `EMERGENCIA ROBO - OPEX`, `DESPLIEGUE PEXT 2026`, `PROYECTOS VARIOS`, `CABLEADO DE EDIFICIOS (CV)`. |
| **8** | **`SUB PROYECTO`** | `lblSubProyecto` | Texto | Ej. `CAMARA DESOLDADA OPEX`, `APAGADO HFC - 26`, `CAMARA SIN TAPA OPEX`, `PROYECTO FITEL`, `LI07386_COMANDANTE_ESPINAR`, `CORTE EN RED DE FTTH`. |
| **9** | **`EECC`** | `lblEecc` | Texto | Razón social de la contrata asignada (`DOMINION`, `COMFICA`, `COBRA`, `TECHTRONIC`). |
| **10** | **`JEFATURA`** | `lblJefatura` | Texto | Ej. `LIMA`, `ICA`, `CHICLAYO`, `PIURA`. |
| **11** | **`REGION`** | `lblRegion` | Texto | Ej. `LIMA`, `NOR CENTRO`, `NOR ORIENTE`. |
| **12** | **`ESTADO PLAN`** | `lblEstadoPlan` | Texto de Estado | Siempre `Pre Registro` (`RN-FIJ-001`). |
| **13** | **`FECHA CREACIÓN.`** *(To-Be: `FECHA CREACIÓN`)* | `lblFechaCreacion` | Fecha | En As-Is formato en inglés con barras (ej. `21st/August/2026`, `17th/December/2026`, `28th/August/2020`); en To-Be normalizar a formato estándar español `dd/mm/aaaa`. |
| **14** | **`SITUACIÓN.`** *(To-Be: `SITUACIÓN`)* | `bdgSituacion` / `btnVerEvidenciaSituacion` | Estado + acceso documental | Valores: `SIN EVIDENCIA`, `CON EVIDENCIA` (incluye acceso de descarga/consulta del archivo adjunto), `PENDIENTE DE APROBACIÓN` y `APROBADO`. |
| **15** | **`HISTORIAL`** | `btnVerHistorial` | Acción de consulta | Abre el modal `"Historial de acciones"` (`HU-FIJ-303`). Disponible en todas las etapas para ambos perfiles (`RN-GLO-002`). |
| **16** | **`ENVIAR EECC`** | `btnEnviarEecc` | Acción condicional (Solo TDP) | Tooltip **`Enviar a EECC`** (`HU-FIJ-301`). Disponible **exclusivamente para Gestor TDP** en Etapa 1 (`SIN EVIDENCIA` no derivado). Vacía tras derivar y en `APROBADO`; en vista EECC la columna existe en cabecera pero todas sus celdas permanecen siempre vacías (`RN-COT-02`). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Vista Dual: 14 Perfiles TDP y 1 Perfil EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `REGISTRAR COTIZACIÓN` (Permiso DB `114`), los **15 perfiles autorizados** son:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Vista Dinámica | Scope JWT Target | Responsabilidad y Atribuciones en la Consola |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:registro_cotizacion_red:write` | Consulta multicontrata, cotización directa en Etapa 1, derivación `Enviar a EECC`, descarga de evidencias, historial y exportación. |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Consulta nacional en `Pre Registro`, cotización directa, derivación a EECC e inspección de historial. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Derivación territorial a EECC, seguimiento de carga `CON EVIDENCIA` y consulta de historial. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Soporte operativo en `Pre Registro`, derivación a EECC y revisión de historial de movimientos. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión de cartera, control de derivaciones, consulta de evidencias y exportación. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión de obras PEX en `Pre Registro`, derivación a contrata y seguimiento de carga de evidencias. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Revisión de importes cotizados, consulta de evidencias cargadas y auditoría de historial. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión de cotizaciones PEX/HFC, derivación a EECC y monitoreo operativo. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Consulta y derivación a EECC de cotizaciones en jurisdicción O&M Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión O&M, derivación a EECC y exportación de cartera de cotizaciones. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:registro_cotizacion_red:write` | Cotización directa o derivación a EECC en obras de planificación y transporte. |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión y derivación de cotizaciones de red para proyectos mayoristas. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:registro_cotizacion_red:write` | Soporte transversal de flujo, verificación de estados y auditoría de cotizaciones. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría integral de estados, revisión de trazabilidad y soporte técnico de plataforma. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_registro_cotizacion_red:write` | **Actor Contratista:** Consulta exclusivamente los ItemPlan de su propia empresa ya derivados (Etapas 2 a 4), accede a edición (`HU-FIJ-300`), envío a validación (`HU-FIJ-302`), historial (`HU-FIJ-303`) y exportación de su cartera. Sin acceso a Etapa 1 ni botón `ENVIAR EECC`. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Custodia Exclusiva por Etapa (`RN-COT-02` y `RN-FIJ-001`):** En Etapa 1 (no derivado), solo el Gestor TDP visualiza y opera el expediente (edición directa o derivación `Enviar a EECC`). Al derivarse (Etapa 2), la custodia operativa se transfiere a la EECC: TDP pierde la edición (visualiza texto `EECC` en `ENVIAR` y `ACCIÓN`) y la EECC adquiere el control de edición y envío.
* **Prohibición de Validación en Consola de Registro (`RN-FIJ-002`):** Aunque el Gestor TDP puede visualizar importes y descargar la evidencia en Etapa 3 (`CON EVIDENCIA`), el sistema impide aprobar, devolver o rechazar desde `REGISTRAR COTIZACIÓN`; dicho dictamen corresponde estrictamente al módulo *Validar Cotización Red* (`HU-FIJ-042`).
* **Aislamiento de Cartera por Contrata (`RN-GLO-001`):** Todo usuario EECC visualiza únicamente expedientes asociados a su propia razón social y nunca visualiza ItemPlan de otras contratistas ni expedientes en Etapa 1 pendientes de derivación.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC y Arquitectura de Vista Dual | Misma ruta compartida para los 14 perfiles TDP y el perfil EECC (`TERRITORIO_INGENIERIA_CONTRATAS`), adaptando visibilidad de filas y controles según el actor y restringiendo a EECC únicamente a su empresa. | Seguridad / Bloqueante |
| `RN-GLO-002` | Auditoría y Consulta de Historial | Habilita acceso permanente al historial cronológico de movimientos (`HU-FIJ-303`) desde la columna `HISTORIAL` en todas las etapas para ambos perfiles. | Auditoría |
| `RN-FIJ-001` | Precondición `Pre Registro` y Reglas de Visibilidad por Etapa | Solo ingresan obras en `ESTADO PLAN = Pre Registro`. Etapa 1 invisible para EECC; Etapa 4 (`PENDIENTE DE APROBACIÓN`) invisible para TDP al transferirse a *Validar Cotización Red*, manteniéndose consultable para EECC; registros `APROBADO` en `Pre Registro` permiten consulta documental e historial sin edición ni derivación. | Negocio / Visibilidad |
| `RN-FIJ-002` | Prohibición de Validación en Consola de Registro | El Gestor TDP puede visualizar `CON EVIDENCIA` y descargar el archivo adjunto, pero no puede aprobar, devolver ni rechazar desde `REGISTRAR COTIZACIÓN`. | Seguridad / SoD |
| `RN-COT-01` | Inicialización de Importes y Situación | Todo expediente nuevo inicia en `SITUACIÓN. = SIN EVIDENCIA`, pudiendo presentar `MONTO MO`, `MONTO MAT` y `TOTAL` inicialmente vacíos, en `0.00` o con un `MONTO MO` referencial heredado del subproyecto (`1,500.00`, `1,140.00`); al cotizarse cumple `TOTAL = MONTO MO + MONTO MAT`. | Integridad |
| `RN-COT-02` | Exclusividad TDP de `ENVIAR EECC` y Etiqueta `EECC` | Solo TDP visualiza `btnEnviarEecc` antes de derivar; tras derivación, `ENVIAR` y `ACCIÓN` muestran texto literal `EECC` para TDP y el botón desaparece; en vista EECC las celdas de `ENVIAR EECC` permanecen siempre vacías. | Seguridad / Transición |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-GLO-001` | Seguridad | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` | Expiración de sesión al navegar o accionar `Buscar`. |
| `MSG-GLO-002` | Seguridad | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` | Intento de acceso sin privilegios autorizados o consulta cruzada de otra EECC. |
| `MSG-FIJ-097` | Error Operativo | `"Error Interno"` | Falla no controlada durante la consulta de cartera, descarga de evidencia o exportación. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Compartido y Validación de Vista Dual"]
        A(["🟢 Inicio: Usuario accede a REGISTRAR COTIZACIÓN"]) --> B{"¿Sesión activa y perfil autorizado?"}
        B -- "No (Sesión expirada)" --> C1["🔴 Redirección: MSG-GLO-001"]
        B -- "No (Sin permiso)" --> C2["🔴 Bloqueo de Acceso: MSG-GLO-002"]
        B -- "Sí" --> D{"¿Tipo de actor autenticado?"}
        D -- "Gestor TDP (14 perfiles)" --> E["Habilitar 4 filtros nacionales (ItemPlan, EECC, Proyecto, SubProyecto)"]
        D -- "EECC (Contratas)" --> F["Fijar cboEecc a su propia empresa y habilitar filtros restantes"]
    end

    subgraph S2 ["2. Filtrado Multicriterio y Consulta de 16 Columnas"]
        E --> G["Seleccionar criterios (Proyecto acota SubProyecto) y pulsar Buscar"]
        F --> G
        G --> H{"¿Existen expedientes en Pre Registro visibles para el perfil?"}
        H -- "No" --> I["Limpiar grilla mostrando 0 registros y conservar filtros operativos"]
        H -- "Sí" --> J["Renderizar 16 columnas (15 Registros + Buscar registros + Imprimir / Full Screen / Excel / CSV)"]
    end

    subgraph S3 ["3. Renderizado Condicional por Rol y Etapa (1 a 4)"]
        J --> K{"¿Perfil y etapa del ItemPlan?"}
        K -- "TDP - Etapa 1 (SIN EVIDENCIA)" --> L["ENVIAR vacía | ACCIÓN editar (HU-FIJ-300) | ENVIAR EECC habilitado (HU-FIJ-301)"]
        K -- "TDP - Etapa 2 o 3 (Derivado / CON EVIDENCIA)" --> M["ENVIAR y ACCIÓN muestran texto EECC | Sin ENVIAR EECC | Consulta evidencia sin validar"]
        K -- "TDP - Etapa 4 (PENDIENTE APROBACIÓN)" --> N["Registro oculto en vista TDP (viaja a Validar Cotización Red)"]
        K -- "TDP - APROBADO en Pre Registro" --> O["ENVIAR con evidencia | ACCIÓN y ENVIAR EECC vacías | HISTORIAL activo"]
        K -- "EECC - Etapa 2 (Derivado)" --> P["ENVIAR vacía | ACCIÓN editar (HU-FIJ-300) | ENVIAR EECC vacía"]
        K -- "EECC - Etapa 3 (CON EVIDENCIA)" --> Q["ENVIAR habilita envío (HU-FIJ-302) | ACCIÓN editar | Evidencia consultable"]
        K -- "EECC - Etapa 4 (PENDIENTE APROBACIÓN)" --> R["ENVIAR muestra evidencia | Sin edición en ACCIÓN | HISTORIAL activo (HU-FIJ-303)"]
        L --> Z(["🔴 Fin: Cartera lista para gestión o exportación"])
        M --> Z
        N --> Z
        O --> Z
        P --> Z
        Q --> Z
        R --> Z
    end

    I --> G
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial y Panel de Filtros:** Página titulada `REGISTRAR COTIZACIÓN` con tarjeta superior que agrupa los 4 filtros (`txtItemplan`, `cboEecc`, `cboProyecto`, `cboSubProyecto`) y el botón principal `btnBuscar` (`Buscar`). En sesiones EECC, `cboEecc` queda bloqueado a su empresa; al cambiar `cboProyecto`, se actualiza en cascada `cboSubProyecto`.
* **Estado Cargando:** Al accionar `btnBuscar`, se muestra `spnCargaGrilla` y se bloquean envíos duplicados mientras se recupera la cartera filtrada bajo reglas de vista dual.
* **Estado con Resultados:** Renderiza la barra utilitaria (`txtBuscarRegistros`, `cboPaginacion` en `15 Registros` con opciones `30`, `45`, `Todo`, `btnImprimir`, `btnPantallaCompleta`, `btnExportExcel`, `btnExportCsv`) y la grilla `tblRegistroCotizacionRed` con scroll horizontal ordenado en sus 16 columnas exactas, normalizando las fechas al formato estándar español `dd/mm/aaaa` y encabezados sin punto final (`FECHA CREACIÓN`, `SITUACIÓN`).
* **Estado Sin Resultados:** Limpia el cuerpo de la tabla mostrando `0` en el contador de pie y preserva intactos los 4 filtros superiores y controles utilitarios para reformular la búsqueda.
* **Estado Sesión Expirada / Acceso Denegado / Error:** Emite `MSG-GLO-001`, `MSG-GLO-002` o `MSG-FIJ-097` vía `tstNotificacionAlerta` sin exponer datos de otras contratas ni detalles internos.

---

## 7. Escenarios Operativos de Referencia

1. **Supervisión de Cartera Etapa 1 y Registros `APROBADO` por Gestor TDP:** Un Gestor TDP consulta `REGISTRAR COTIZACIÓN`, identifica expedientes recién registrados como `26-1094571650` (`ORDINARIO - OPEX`, `DOMINION`, `SIN EVIDENCIA`) con control de edición en `ACCIÓN` y derivación disponible en `ENVIAR EECC`, mientras que expedientes ya aprobados en `Pre Registro` como `26-1291952527` (`3,250.00` / `0.00` / `3,250.00`, `APROBADO`) presentan acceso documental en `ENVIAR` y `HISTORIAL` habilitado sin edición ni derivación.
2. **Seguimiento Post-Derivación (Etapa 2) por Gestor TDP:** Para expedientes derivados a la contratista (ej. `20-4311100023` en `PROYECTOS VARIOS` / `PROYECTO FITEL` / `COBRA`), la vista TDP bloquea la edición exhibiendo el texto literal `EECC` tanto en `ENVIAR` como en `ACCIÓN` y ocultando el control de `ENVIAR EECC`.
3. **Gestión de Cartera Derivada por Empresa Colaboradora (EECC):** Un operador de `TECHTRONIC` accede a la misma ruta, visualiza únicamente sus expedientes derivados (como `26-1111313275` con montos vacíos, `26-1152338812` con `MONTO MO` referencial `1,500.00` o `26-1346795626` con `0.00`), edita en `ACCIÓN` (`HU-FIJ-300`), verifica que `ENVIAR EECC` permanece vacía y exporta su cartera a `Excel (.xlsx)` o `CSV (.csv)`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-040 @cotizacion @registro_cotizacion_red
Característica: Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización
  Como Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizada
  Quiero consultar, filtrar y exportar expedientes en Pre Registro bajo vista dual dinámica
  Para gestionar la cartera de cotización de red respetando la segregación de custodia en cada etapa

  @smoke @happy_path
  Escenario: Consulta de vista dual sobre la misma ruta mostrando 16 columnas y controles diferenciados por rol
    Dado que un Gestor TDP con scope "fija:registro_cotizacion_red:write" ingresa a "REGISTRAR COTIZACIÓN"
    Cuando aplica los filtros "txtItemplan", "cboEecc", "cboProyecto" o "cboSubProyecto" y pulsa "btnBuscar" ("Buscar")
    Entonces el sistema despliega "tblRegistroCotizacionRed" con exactamente 16 columnas y "cboPaginacion" en "15 Registros"
    Y en Etapa 1 ("SIN EVIDENCIA" sin derivar) muestra "ENVIAR" vacía, control de edición en "ACCIÓN" y botón "Enviar a EECC" en "ENVIAR EECC"
    Y en la vista de un usuario EECC dicho ItemPlan de Etapa 1 no aparece listado hasta ser derivado.

  @negative @validation
  Escenario: Consulta con filtro ItemPlan inexistente y preservación de barra utilitaria
    Dado que el usuario ingresa un código inexistente en "txtItemplan" y pulsa "btnBuscar"
    Entonces la grilla se limpia mostrando 0 registros en el contador de pie
    Y mantiene operativos los 4 filtros superiores para una nueva consulta.

  @negative @business_rule
  Escenario: Visibilidad post-derivación (Etapa 2), prohibición de validación TDP en Etapa 3 y retiro en Etapa 4
    Dado que un ItemPlan fue derivado a la EECC (Etapa 2)
    Entonces en vista TDP las columnas "ENVIAR" y "ACCIÓN" muestran texto "EECC" (sin control de edición) y desaparece el botón de "ENVIAR EECC"
    Y en vista EECC aparece el registro con edición habilitada en "ACCIÓN" y todas las celdas de "ENVIAR EECC" vacías
    Y en Etapa 3 ("CON EVIDENCIA") el Gestor TDP puede consultar la evidencia sin contar con acciones de aprobación, devolución ni rechazo
    Y cuando pasa a Etapa 4 ("PENDIENTE DE APROBACIÓN"), el registro desaparece de la grilla de vista TDP al viajar a "Validar Cotización Red".

  @negative @security
  Escenario: Bloqueo de acceso por sesión caducada o perfil sin privilegios autorizados
    Dado que un usuario intenta ingresar a "REGISTRAR COTIZACIÓN" sin los scopes autorizados
    Cuando solicita la carga de la consola o ejecuta una consulta
    Entonces el sistema bloquea la operación con HTTP 403 Forbidden y despliega "MSG-GLO-002"
    Y si su sesión ha caducado, rechaza con HTTP 401 Unauthorized mostrando "MSG-GLO-001".

  @alternative @cancel
  Escenario: Limpieza del buscador rápido interno y cambio de paginación sin mutar expedientes
    Dado que el usuario filtró localmente la grilla con "txtBuscarRegistros"
    Cuando borra el texto ingresado o cambia "cboPaginacion" a "30" registros
    Entonces la tabla restaura inmediatamente el total de registros obtenidos sin ejecutar escrituras en servidor.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Vista TDP — 4 Filtros Superiores y Grilla Principal (Etapa 1 y Registros `APROBADO`)
![Vista TDP - Filtros y grilla](assets/Vista%20TDP%20-%20Filtros%20y%20grilla.png)

### 9.2 Vista TDP — Columnas Finales (`FECHA CREACIÓN.`, `SITUACIÓN.`, `HISTORIAL`, `ENVIAR EECC`)
![Vista TDP - Enviar EECC](assets/Vista%20TDP%20-%20Enviar%20EECC.png)

### 9.3 Vista TDP — Registros Derivados a EECC (Etapa 2: Texto `EECC` en `ENVIAR` y `ACCIÓN`)
![Vista TDP - Enviado a la EECC](assets/Vista%20TDP%20-%20Enviado%20a%20la%20EECC.png)

### 9.4 Vista EECC — 4 Filtros y Grilla Acotada a Contrata (`TECHTRONIC`)
![Vista EECC - Filtros y grilla](assets/Vista%20EECC%20-%20Filtros%20y%20grilla.png)

### 9.5 Vista EECC — Columnas Finales (`ENVIAR EECC` Completamente Vacía)
![Vista EECC - Enviar EECC](assets/Vista%20EECC%20-%20Enviar%20EECC.png)

* **Hallazgos Corroborados en las 5 Capturas:**
  * Título literal `REGISTRAR COTIZACION` (To-Be: `REGISTRAR COTIZACIÓN`), 4 filtros superiores (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto`), botón `Buscar`, buscador `"Buscar registros..."`, selector `"15 Registros"` y controles utilitarios de impresión, pantalla completa y descarga.
  * Estructura idéntica de 16 columnas para ambos perfiles (`ENVIAR`, `ACCIÓN`, `ITEMPLAN`, `MONTO MO`, `MONTO MAT`, `TOTAL`, `PROYECTO`, `SUB PROYECTO`, `EECC`, `JEFATURA`, `REGION`, `ESTADO PLAN`, `FECHA CREACIÓN.`, `SITUACIÓN.`, `HISTORIAL`, `ENVIAR EECC`).
  * Comportamiento dual corroborado: en vista TDP Etapa 1 se habilitan edición y `ENVIAR EECC`; en Etapa 2 tanto `ENVIAR` como `ACCIÓN` muestran texto `EECC`; en registros `APROBADO` en `Pre Registro` se habilita acceso documental en `ENVIAR` y `HISTORIAL` quedando vacías `ACCIÓN` y `ENVIAR EECC`. En vista EECC solo se listan expedientes derivados de su propia empresa (`TECHTRONIC`), con edición en `ACCIÓN`, soporte para montos vacíos, `0.00` o `MONTO MO` referencial (`1,500.00`, `1,140.00`), y todas las celdas de `ENVIAR EECC` vacías.
  * Normalización To-Be requerida: cabeceras `FECHA CREACIÓN` y `SITUACIÓN` sin punto final y conversión de fechas As-Is (`21st/August/2026`, `17th/December/2026`) al estándar español `dd/mm/aaaa`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC).
* **Historias Relacionadas del Ciclo:** `HU-FIJ-300` (Registro de Cotización Obligatoria por Partidas y Carga Dropzone), `HU-FIJ-301` (Derivación Manual a EECC — Solo TDP), `HU-FIJ-302` (Envío Formal a Validar Cotización Red — Solo EECC), `HU-FIJ-303` (Modal `"Historial de acciones"` de 4 Columnas), `HU-FIJ-042` (*Validar Cotización Red* `/valCoti`) y `HU-FIJ-039` (*Consulta Cotización Red* `/bandejaCotizacionRed`).
* **Flujo Origen y Flujos Relacionados:** [cotizacion-registro_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md), [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md) y [cotizacion-consulta_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Arquitectura de vista dual sobre ruta compartida (14 perfiles TDP + 1 perfil EECC `TERRITORIO_INGENIERIA_CONTRATAS`) documentada con matriz SoD.
- [x] 4 filtros literales con cascada Proyecto → SubProyecto y 16 columnas exactas corroboradas contra las 5 evidencias visuales reales.
- [x] Frontera funcional respetada: exclusivamente vocabulario de negocio y controles funcionales neutros, sin detalles de persistencia ni estética visual.
- [x] Cero rutas absolutas; las 5 evidencias visuales y documentos de trazabilidad están enlazados de forma 100% relativa (`assets/` y `../../`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-040` basada en `HU-FIJ-040-input.md`, flujo `FL-FIJ-RT-RECOTI` y las 5 evidencias visuales corroboradas. |
