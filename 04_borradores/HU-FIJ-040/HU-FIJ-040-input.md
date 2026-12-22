---
id: "HU-FIJ-040"
title: "Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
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
legacy_reference:
  route: "/reCoti"
  permission_db_id: 114
  endpoint: "controllers/cf_cotizacion/C_registrar_cotizacion.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-040`  
> **Flujo Origen:** `FL-FIJ-RT-RECOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-040` (✅ Entregado)
* **Título de la Historia:** Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Registro Cotización Red (`REGISTRAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `MAYORISTA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder sobre la misma ruta compartida de `REGISTRAR COTIZACION` bajo arquitectura de **vista dual dinámica (TDP vs. EECC)**, filtrar los expedientes en `Pre Registro` mediante los 4 filtros literales (`ItemPlan`, `EECC`, `Proyecto` y `SubProyecto`) accionando `Buscar`, visualizar las 16 columnas exactas adaptando dinámicamente la visibilidad de filas y de los controles en `ENVIAR`, `ACCIÓN` y `ENVIAR EECC` según el perfil autenticado y la etapa (1 a 4, incluyendo registros ya `APROBADO`), y operar el buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación en `Excel (.xlsx)` y `CSV (.csv)` (✅ Entregado)
* **Valor / Beneficio (Para):** Supervisar y gestionar sobre una única consola unificada la cartera de ItemPlan pendientes de cotización de red, respetando la segregación de custodia entre Integratel y la Empresa Colaboradora en cada etapa del flujo (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP — 14 perfiles):** `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `MAYORISTA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC — 1 perfil):** `TERRITORIO_INGENIERIA_CONTRATAS` (cualquier empresa colaboradora distinta a TDP).
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:registro_cotizacion_red:write` (o `fija:admin:soporte`) para TDP y `fija:eecc_registro_cotizacion_red:write` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (obligatorio cuando `custom:tipo_actor == "EECC"` para restringir la visibilidad únicamente a los ItemPlan de su contrata ya derivados por TDP).
* **Comportamiento en Frontend (Angular 18+):** Ruta única protegida por `PermissionGuard` y `*hasPermission="['fija:registro_cotizacion_red:write', 'fija:eecc_registro_cotizacion_red:write', 'fija:admin:soporte']"`. Renderiza exactamente las mismas 16 columnas para ambos roles, adaptando dinámicamente `ENVIAR`, `ACCIÓN` y `ENVIAR EECC` según `custom:tipo_actor` y etapa.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-red/registro` protegido con `@PreAuthorize`, aplicando el filtro dinámico de visibilidad: TDP ve Etapa 1 a Etapa 3 (desapareciendo al pasar a Etapa 4 hacia *Validar Cotización Red*); EECC ve únicamente Etapa 2 a Etapa 4 pertenecientes a su `custom:eecc_id` (nunca ve Etapa 1 no derivada). Retorna HTTP `401` (`MSG-GLO-001`) y HTTP `403` (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En `REGISTRAR COTIZACION`, tanto el Gestor de Integratel (TDP) como la Empresa Colaboradora (EECC) ingresan al mismo módulo y misma URL viendo exactamente las mismas 16 columnas, pero cada perfil percibe un comportamiento distinto por etapa:
  * **Etapa 1 (ItemPlan recién registrado en `Pre Registro`, `SIN EVIDENCIA`):** Visible solo para TDP (`ENVIAR` vacía, `ACCIÓN` con control de edición para cotización directa, `ENVIAR EECC` con botón de derivación). **No aparece en vista EECC**.
  * **Etapa 2 (Derivado a EECC):** TDP visualiza texto `EECC` en `ENVIAR` y `ACCIÓN` (sin botón de edición) y desaparece el botón de `ENVIAR EECC`; el ItemPlan aparece en vista EECC con botón de edición habilitado en `ACCIÓN` y todas las celdas de `ENVIAR EECC` vacías.
  * **Etapa 3 (`CON EVIDENCIA`):** Ambos roles visualizan `MONTO MO`, `MONTO MAT`, `TOTAL` y la evidencia cargada; la EECC ve habilitado el botón de envío en `ENVIAR`, mientras TDP solo consulta evidencia sin poder validar en este módulo.
  * **Etapa 4 (`PENDIENTE DE APROBACIÓN` / `APROBADO`):** En vista EECC desaparece la edición en `ACCIÓN`, `ENVIAR` muestra la evidencia adjunta y `SITUACIÓN.` cambia a `PENDIENTE DE APROBACIÓN`; en vista TDP el registro en `PENDIENTE DE APROBACIÓN` **desaparece de la grilla** al viajar hacia *Validar Cotización Red*, mientras que registros en `Pre Registro` con cotización **`APROBADO`** muestran el botón de evidencia en `ENVIAR`, `ACCIÓN` vacía, `HISTORIAL` disponible y `ENVIAR EECC` vacía. (✅ Entregado)
* **Paso previo en la operación:** Un ItemPlan nace en estado `Pre Registro` con `SITUACIÓN. = SIN EVIDENCIA`, pudiendo presentar `MONTO MO`, `MONTO MAT` y `TOTAL` inicialmente vacíos, en `0.00` o con un `MONTO MO` referencial/flash heredado del subproyecto (ej. `1,500.00`, `1,140.00`). (✅ Entregado)
* **Paso posterior en la operación:** Desde la grilla de 16 columnas, el usuario ejecuta el registro de cotización (`HU-FIJ-300`), la derivación a EECC (`HU-FIJ-301`, solo TDP), el envío formal a validación (`HU-FIJ-302`, solo EECC) o la auditoría en `"Historial de acciones"` (`HU-FIJ-303`). (✅ Entregado)
* **Premisas de Estado:** Solo ingresan obras en `ESTADO PLAN = Pre Registro`. La validación (aprobación, devolución o rechazo) nunca se realiza desde esta vista (`RN-FIJ-002`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * El modal de registro de cotización por partidas + Dropzone (`HU-FIJ-300`).
  * El modal de derivación `Enviar a EECC` (`HU-FIJ-301`), el envío formal a validación (`HU-FIJ-302`) y el modal `"Historial de acciones"` (`HU-FIJ-303`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Vista TDP — Filtros y Grilla | [Vista TDP - Filtros y grilla.png](assets/Vista%20TDP%20-%20Filtros%20y%20grilla.png) | Corrobora título `REGISTRAR COTIZACION`, 4 filtros (`ItemPlan`, `EECC`, `Proyecto`, `SubProyecto`), botón `Buscar`, buscador `"Buscar registros..."`, `15 Registros`, 3 utilitarios y columnas `ENVIAR` a `FECHA CREACIÓN.` (incluye filas Etapa 1 con montos vacíos y filas `APROBADO` con evidencia en `ENVIAR`, `ACCIÓN` vacía y montos `3,250.00` / `0.00` / `3,250.00`). |
| Vista TDP — Columnas Finales y `ENVIAR EECC` | [Vista TDP - Enviar EECC.png](assets/Vista%20TDP%20-%20Enviar%20EECC.png) | Corrobora el extremo derecho de las 16 columnas (`FECHA CREACIÓN.`, `SITUACIÓN.`, `HISTORIAL`, `ENVIAR EECC`), el formato de fecha As-Is `21st/August/2026`, la disponibilidad del botón de derivación en `ENVIAR EECC` únicamente en `SIN EVIDENCIA` (vacío en `APROBADO`) y el botón de historial en todas las filas. |
| Vista TDP — Registro Derivado a EECC | [Vista TDP - Enviado a la EECC.png](assets/Vista%20TDP%20-%20Enviado%20a%20la%20EECC.png) | Corrobora que tras derivar a la contrata (Etapa 2), en vista TDP tanto `ENVIAR` como `ACCIÓN` muestran el texto literal `EECC` (sin control de edición), con montos en `0.00` y `ESTADO PLAN = Pre Registro`. |
| Vista EECC — Filtros y Grilla | [Vista EECC - Filtros y grilla.png](assets/Vista%20EECC%20-%20Filtros%20y%20grilla.png) | Corrobora que la EECC (`TECHTRONIC`) visualiza exclusivamente sus expedientes derivados con `ENVIAR` vacía, edición habilitada en `ACCIÓN`, y `MONTO MO` vacío, en `0.00` o con monto referencial precargado (`1,500.00`, `1,140.00`). |
| Vista EECC — Columnas Finales (`ENVIAR EECC` vacía) | [Vista EECC - Enviar EECC.png](assets/Vista%20EECC%20-%20Enviar%20EECC.png) | Corrobora que la vista EECC mantiene la estructura de 16 columnas (incluido encabezado `ENVIAR EECC`) pero con todas las celdas de `ENVIAR EECC` completamente vacías y sin botón de derivación, manteniendo habilitado `HISTORIAL`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `spn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmFiltrosRegistroCotizacion` | Formulario Reactivo | Sí | Agrupa los 4 filtros superiores y dispara la búsqueda (`onSubmit`). | Mantiene estado de los filtros sin recargar la página. | ✅ Entregado |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ItemPlan`, placeholder `ItemPlan` (`onInput`). | Búsqueda puntual por código identificador del ItemPlan. | ✅ Entregado |
| `cboEecc` | Selector con Buscador | No | Filtro literal `EECC`, placeholder `Seleccionar EECC` (`onChange`). | Lista Empresas Colaboradoras. En vista EECC queda restringido a su propia empresa (`custom:eecc_id`). | ✅ Entregado |
| `cboProyecto` | Selector Desplegable | No | Filtro literal `Proyecto`, placeholder `Seleccionar Proyecto` (`onChange`). | Filtra por proyecto macro y acota el catálogo dependiente de `cboSubProyecto`. | ✅ Entregado |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SubProyecto`, placeholder `Seleccionar SubProyecto` (`onChange`). | Filtra por subproyecto técnico asociado. | ✅ Entregado |
| `btnBuscar` | Botón de Acción Principal | Sí | Rotulado **`"Buscar"`** (`onClick`). | Muestra `spnCargaGrilla`, ejecuta consulta dual según perfil y actualiza `tblRegistroCotizacionRed`. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en vivo (debounce 300 ms) sobre las 16 columnas visibles. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas visibles por página (`onChange`). | Inicializado en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. | ✅ Entregado |
| `btnImprimir` / `btnPantallaCompleta` / `btnExportExcel` / `btnExportCsv` | Botones Utilitarios | No | Vista de impresión, Full Screen y descarga en `Excel (.xlsx)` / `CSV (.csv)` (`onClick`). | Operan sobre el dataset filtrado activo respetando la visibilidad por rol. | ✅ Entregado |
| `tblRegistroCotizacionRed` | Grilla DataTable (16 Col.) | Sí | Despliega exactamente las 16 columnas literales con pie de conteo y paginación numérica. | Orden exacto (literales As-Is con punto en `FECHA CREACIÓN.` y `SITUACIÓN.`; normalizar sin punto en To-Be): `ENVIAR`, `ACCIÓN`, `ITEMPLAN`, `MONTO MO`, `MONTO MAT`, `TOTAL`, `PROYECTO`, `SUB PROYECTO`, `EECC`, `JEFATURA`, `REGION`, `ESTADO PLAN`, `FECHA CREACIÓN.`, `SITUACIÓN.`, `HISTORIAL`, `ENVIAR EECC`. | ✅ Entregado |
| `btnEnviarValidacion` / `lblEnviarEecc` / `btnVerAdjuntoEnviar` | Control Dinámico (Col. `ENVIAR`) | Condicional | Cambia según perfil y etapa (`onClick`). | **TDP:** vacío en Etapa 1; texto **`EECC`** desde Etapa 2; control de descarga de evidencia en registros `APROBADO`. **EECC:** vacío en Etapa 2; botón de envío a validación (`HU-FIJ-302`) en Etapa 3 (`CON EVIDENCIA`); archivo adjunto en Etapa 4 (`PENDIENTE DE APROBACIÓN`). | ✅ Entregado |
| `btnEditarCotizacion` / `lblAccionEecc` | Control Dinámico (Col. `ACCIÓN`) | Condicional | Acción de edición para abrir modal de cotización (`HU-FIJ-300`) (`onClick`). | **TDP:** edición habilitada en Etapa 1; cambia a texto **`EECC`** desde Etapa 2; vacío en `APROBADO`. **EECC:** edición habilitada en Etapas 2 y 3; desaparece en Etapa 4. | ✅ Entregado |
| `lblItemplan` / `lblMontoMo` / `lblMontoMat` / `lblTotal` | Celdas Solo Lectura | Sí | Columnas `ITEMPLAN` (`26-1094571650`, `26-1291952527`, `26-1111313275`), `MONTO MO`, `MONTO MAT`, `TOTAL`. | Formato con separador de miles `,` y 2 decimales `.` (ej. `3,250.00`, `0.00`). En `SIN EVIDENCIA` pueden mostrarse vacíos, en `0.00` o con monto referencial en `MONTO MO` (`1,500.00`, `1,140.00`); al cotizar cumple `TOTAL = MONTO MO + MONTO MAT`. | ✅ Entregado |
| `lblProyecto` / `lblSubProyecto` / `lblEecc` / `lblJefatura` / `lblRegion` / `lblEstadoPlan` / `lblFechaCreacion` | Celdas Solo Lectura | Sí | Metadatos operativos (`ORDINARIO - OPEX`, `OPEX DESPLIEGUE`, `DESPLIEGUE PEXT 2026`, `DOMINION`, `TECHTRONIC`, `COBRA`, `COMFICA`, `Pre Registro`). | En As-Is `FECHA CREACIÓN.` aparece en inglés con barras (ej. `21st/August/2026`, `17th/December/2026`); en To-Be normalizar a formato estándar español `dd/mm/aaaa`. | ✅ Entregado |
| `bdgSituacion` y `btnVerEvidenciaSituacion` | Badge + Acción Evidencia (Col. `SITUACIÓN.`) | Sí | Valores: `SIN EVIDENCIA`, `CON EVIDENCIA` (incluye acceso a evidencia cargada), `PENDIENTE DE APROBACIÓN`, `APROBADO`. | En `CON EVIDENCIA` y `APROBADO` ambos roles pueden consultar/descargar la evidencia. | ✅ Entregado |
| `btnVerHistorial` | Botón de Fila (Col. `HISTORIAL`) | Sí | Acción de consulta que abre el modal `"Historial de acciones"` (`HU-FIJ-303`) (`onClick`). | Disponible en todas las etapas para ambos roles. | ✅ Entregado |
| `btnEnviarEecc` | Botón de Fila (Col. `ENVIAR EECC`) | Condicional | Acción con tooltip **`Enviar a EECC`** (`onClick` → `HU-FIJ-301`). | **Exclusivo de Gestor TDP** únicamente en Etapa 1 (`SIN EVIDENCIA` no derivado). Vacío en `APROBADO` y tras derivar; en vista EECC la columna existe pero sus celdas permanecen siempre vacías. | ✅ Entregado |
| `spnCargaGrilla` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga y alertas de autorización o error. | Despliega `MSG-GLO-001`, `MSG-GLO-002` o `MSG-FIJ-097`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC y Arquitectura de Vista Dual | Misma ruta compartida para 14 perfiles TDP y perfil EECC (`TERRITORIO_INGENIERIA_CONTRATAS`), adaptando visibilidad y controles según `custom:tipo_actor` y `custom:eecc_id`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Auditoría y Consulta de Historial | Habilita acceso permanente al historial de movimientos desde la columna `HISTORIAL`. | Auditoría |
| `RN-FIJ-001` | Precondición `Pre Registro` y Reglas de Visibilidad por Etapa | Solo obras en `Pre Registro`. Etapa 1 invisible para EECC; Etapa 4 invisible para TDP al transferirse a *Validar Cotización Red*. | Negocio / Visibilidad |
| `RN-FIJ-002` | Prohibición de Validación en Consola de Registro | TDP puede visualizar `CON EVIDENCIA` y abrir el adjunto, pero no puede aprobar, devolver ni rechazar desde `REGISTRAR COTIZACIÓN`. | Seguridad / SoD |
| `RN-COT-01` | Inicialización de Importes y Situación | Todo expediente nuevo inicia en `SITUACIÓN. = SIN EVIDENCIA`, pudiendo presentar `MONTO MO`, `MONTO MAT` y `TOTAL` inicialmente vacíos, en `0.00` o con un `MONTO MO` referencial heredado del subproyecto; al cotizarse cumple `TOTAL = MONTO MO + MONTO MAT`. | Integridad |
| `RN-COT-02` | Exclusividad TDP de `ENVIAR EECC` y Etiqueta `EECC` | Solo TDP visualiza `btnEnviarEecc` antes de derivar; tras derivación, `ENVIAR` y `ACCIÓN` muestran texto `EECC` para TDP y el botón desaparece. | Seguridad / Transición |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-GLO-001`: `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."`
  * `MSG-GLO-002`: `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."`
* **Mensaje de Error Operativo:**
  * `MSG-FIJ-097`: `"Error Interno"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de vista dual (TDP y EECC).

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosRegistroCotizacion` y `frmFiltrosRegistroCotizacion` (4 Filtros + `BUSCAR`):**
  * *Función Operativa:* Permite localizar obras en `Pre Registro` por `txtItemplan`, `cboEecc`, `cboProyecto` y `cboSubProyecto` accionando `btnBuscar`.
  * *Evento / Acción Disparadora:* `onChange` en `cboProyecto` filtra `cboSubProyecto`; `onClick` en `btnBuscar` ejecuta la consulta dual.
  * *Validación y Reglas Asociadas:* Bloqueo de `cboEecc` a la empresa autenticada en sesiones EECC (`RN-GLO-001`).
  * *Feedback Visual al Usuario:* Spinner `spnCargaGrilla` durante la consulta y actualización de pie de registros.
* **`tblRegistroCotizacionRed` (Grilla de 16 Columnas con Renderizado Condicional Dual):**
  * *Función Operativa:* Presenta las mismas 16 columnas a ambos perfiles, conmutando dinámicamente los botones de `ENVIAR`, `ACCIÓN` y `ENVIAR EECC` conforme a las 4 etapas del proceso, e integrando `txtBuscarRegistros`, `cboPaginacion` (`15 Registros` por defecto, `30`, `45`, `Todo`), impresión, pantalla completa y exportación `.xlsx`/`.csv`.
  * *Evento / Acción Disparadora:* `onClick` en controles de fila (`btnEditarCotizacion`, `btnEnviarEecc`, `btnEnviarValidacion`, `btnVerEvidenciaSituacion`, `btnVerHistorial`) y controles utilitarios.
  * *Validación y Reglas Asociadas:* Garantiza que EECC nunca vea registros de Etapa 1 ni el botón `ENVIAR EECC`, y que TDP deje de ver registros de Etapa 4 al enviarse a *Validar Cotización Red*.
  * *Feedback Visual al Usuario:* Etiqueta literal `EECC` en celdas bloqueadas para TDP, badges en `SITUACIÓN.` y acceso documental en `CON EVIDENCIA` y `APROBADO`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Página titulada `REGISTRAR COTIZACION` (To-Be: `REGISTRAR COTIZACIÓN`) con tarjeta de 4 filtros + `Buscar` y grilla responsiva de 16 columnas con scroll horizontal, normalización de fecha a `dd/mm/aaaa` y barra utilitaria completa.
* **Manejo de Estado Reactivo:** Angular Signals derivadas del `custom:tipo_actor` del token para determinar los controles activos por fila y estado de carga, junto con `*hasPermission`.
* **Flujo de Interacción:** El operador filtra y consulta la grilla, identificando de inmediato qué expedientes están bajo su custodia y qué acción siguiente corresponde (`HU-FIJ-300`, `HU-FIJ-301`, `HU-FIJ-302` o `HU-FIJ-303`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-040 @smoke @happy_path
Escenario: Consulta de vista dual sobre la misma ruta mostrando 16 columnas y controles diferenciados por rol
  Dado que un Gestor TDP con scope "fija:registro_cotizacion_red:write" ingresa a "REGISTRAR COTIZACIÓN"
  Cuando aplica los filtros "txtItemplan", "cboEecc", "cboProyecto" o "cboSubProyecto" y pulsa "btnBuscar" ("Buscar")
  Entonces el sistema despliega "tblRegistroCotizacionRed" con exactamente 16 columnas y "cboPaginacion" en "15 Registros"
  Y en Etapa 1 ("SIN EVIDENCIA" sin derivar) muestra "ENVIAR" vacía, control de edición en "ACCIÓN" y botón "Enviar a EECC" en "ENVIAR EECC"
  Y en la vista de un usuario EECC dicho ItemPlan de Etapa 1 no aparece listado hasta ser derivado.

@HU-FIJ-040 @negative @validation
Escenario: Consulta con filtro ItemPlan inexistente y preservación de barra utilitaria
  Dado que el usuario ingresa un código inexistente en "txtItemplan" y pulsa "btnBuscar"
  Entonces la grilla se limpia mostrando 0 registros en el contador de pie
  Y mantiene operativos los 4 filtros superiores para una nueva consulta.

@HU-FIJ-040 @negative @business_rule
Escenario: Visibilidad post-derivación (Etapa 2), prohibición de validación TDP en Etapa 3 y retiro en Etapa 4
  Dado que un ItemPlan fue derivado a la EECC (Etapa 2)
  Entonces en vista TDP las columnas "ENVIAR" y "ACCIÓN" muestran texto "EECC" (sin control de edición) y desaparece el botón de "ENVIAR EECC"
  Y en vista EECC aparece el registro con edición habilitada en "ACCIÓN" y todas las celdas de "ENVIAR EECC" vacías
  Y cuando pasa a Etapa 4 ("PENDIENTE DE APROBACIÓN"), el registro desaparece de la grilla de vista TDP al viajar a "Validar Cotización Red".

@HU-FIJ-040 @alternative @cancel
Escenario: Limpieza del buscador rápido interno y cambio de paginación sin mutar expedientes
  Dado que el usuario filtró localmente la grilla con "txtBuscarRegistros"
  Cuando borra el texto ingresado o cambia "cboPaginacion" a "30" registros
  Entonces la tabla restaura inmediatamente el total de registros obtenidos sin ejecutar escrituras en servidor.
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] Evidencias visuales As-Is contrastadas y enlazadas de forma estrictamente relativa en la Sección 2.1; diseño funcional To-Be descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `spn`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-040` en estado `Draft`.
