---
id: "HU-FIJ-293"
title: "Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales (cancelPO)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-CANCELPO"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-028"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-080"
  - "RN-FIJ-081"
  - "RN-FIJ-VR-010"
  - "RN-FIJ-VR-012"
legacy_reference:
  route: "/cancelPO"
  permission_db_id: 149
  endpoint: "controllers/cf_liquidacion/C_bandeja_cancelacion_po.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-293`  
> **Flujo Origen:** `FL-FIJ-RT-CANCELPO`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-293` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales (`cancelPO`) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Cancelación PO (`/cancelPO`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la consola `/cancelPO`, filtrar por Subproyecto, EECC, Fase (con preselección automática del año en curso 2026) y Zonal, y visualizar la grilla interactiva de 13 columnas operativas TO-BE (depurando formalmente las columnas redundantes TIPO y ESTADO conforme a `RN-FIJ-080`) con todas las órdenes de materiales que fueron puestas en estado `Pre-cancelado` desde el Detalle del ItemPlan, examinando el Motivo, la Observación técnica detallada, el Usuario Solicitante, la Fecha de Registro (alta original de la PO) y el Valor Material acumulado, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar, fiscalizar y justificar técnicamente la procedencia de la anulación de materiales antes de autorizar su cancelación definitiva, garantizando una interfaz limpia y libre de columnas redundantes, y asegurando la correcta evaluación del impacto económico y antigüedad de la orden sin intervención de contratistas. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles activos con Permiso DB ID 149 (`Bandeja Cancelación PO`):
  * `TERRITORIO_PEX_GESTOR` (ID: 124 - Gestor Territorial)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150 - Certificador PEX)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151 - Operaciones HFC)
  * `DESPLIEGUE_SOPORTE` (ID: 106 - Soporte Despliegue)
  * `TI_SOPORTE` (ID: 149 - Soporte TI Central)
  * `ADMINISTRADOR` (ID: 4 - Gobierno Global)
* **Segregación de Funciones Estricta (SoD):** Bloqueo perimetral HTTP 403 Forbidden para usuarios de Empresas Colaboradoras (`SOD-FIJ-001`). Ningún perfil contratista (ej. `TERRITORIO_INGENIERIA_CONTRATAS` ID 127) tiene acceso ni visibilidad sobre esta bandeja.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po:cancel:read`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:jefatura` (restringe a zonales autorizadas para el gestor si aplica).
* **Comportamiento en Frontend (Angular 18+):** Enrutamiento regulado por `PermissionGuard` con directiva `*hasPermission="'fija:po:cancel:read'"`. Si no cuenta con el permiso, redirige a vista de error emitiendo `MSG-FIJ-602`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@GetMapping("/api/v1/fija/po/bandeja-cancelacion")` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:po:cancel:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando en el Detalle del ItemPlan se solicita anular una PO de materiales, dicha orden no transiciona directamente al estado "CANCELADO" para evitar desabastecimientos indebidos o fugas presupuestales. El sistema conmuta la PO al estado intermedio `Pre-cancelado` (`RN-FIJ-VR-010` / `RN-FIJ-081`) y la encola en esta bandeja para que un Gestor TDP evalúe los fundamentos técnicos y decida su anulación definitiva.
* **Paso previo en la operación:** Un gestor o supervisor solicitó la anulación de la PO de materiales en la Consola Detalle de Obra (`HU-FIJ-028`), ingresando obligatoriamente el Motivo y la Observación técnica.
* **Paso posterior en la operación:** El gestor audita los datos de la fila y acciona el botón de la columna ACCIÓN para ejecutar la aprobación definitiva de la cancelación (`HU-FIJ-294`).
* **Premisas de Estado y Filtro de Entrada:**
  * La orden debe pertenecer al recurso materiales (`TIPO = 'MAT'`).
  * La orden debe encontrarse en estado operativo `Pre-cancelado`.
  * La orden debe registrar obligatoriamente motivo, observación y usuario de pre-cancelación.
* 🚫 **Fuera de Alcance:** La solicitud inicial de pre-cancelación desde el Detalle del ItemPlan (cubierta en `HU-FIJ-028`), la ejecución transaccional de la cancelación definitiva (cubierta en `HU-FIJ-294`) y las órdenes de mano de obra (`MO`).

### 2.1 Evidencias Visuales y Capturas del Sistema

![Filtros y Grilla Principal](assets/Filtros y Grilla principal.png)

* **Análisis de Evidencia Visual (`Filtros y Grilla principal.png`):**
  * La captura de pantalla del sistema legacy (AS-IS) exhibe en la parte superior el panel de filtros multicriterio (`Sub Proyecto`, `EECC`, `Fase` preseleccionada en `2026`, `Zonal`) y el botón principal `Buscar`.
  * La barra utilitaria de la grilla presenta el selector de paginación (`15 Registros` por defecto), botones de acción rápida (`Imprimir`, `Pantalla completa`, `Excel`, `CSV`) y el buscador dinámico en tiempo real (`Buscar:`).
  * La grilla legacy contiene 15 columnas: `ACCIÓN`, `PO`, `ITEMPLAN`, `MOTIVO`, `OBSERVACIÓN`, `USU.PRECAN.`, `FECHA DE REGISTRO`, `SUB PROY`, `ZONAL`, `EECC`, `FASE`, `ÁREA`, `TIPO`, `VALOR MAT.`, `ESTADO`.
  * **Hallazgo Operativo Clave (`RN-FIJ-080`):** En todos los registros listados, la columna `TIPO` muestra invariablemente `MAT` y la columna `ESTADO` muestra invariablemente `Pre-cancelado`. Esto ratifica que al estar encoladas únicamente órdenes de materiales en estado pre-cancelado, ambas columnas carecen de valor diferencial. Por lo tanto, en el diseño TO-BE se suprimen formalmente, reduciendo la grilla a 13 columnas operativas.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboSubProyecto` | Selector Desplegable (`Select2`) | No | Filtra por subproyecto técnico, dispara onChange | Despliega catálogo maestro de subproyectos de Planta Fija con autocompletado | ✅ Entregado |
| `cboEecc` | Selector Desplegable (`Select2`) | No | Filtra por Empresa Colaboradora, dispara onChange | Despliega catálogo de EECC activas (COBRA, DOMINION, LARI, etc.) | ✅ Entregado |
| `cboFase` | Selector Desplegable (`Select2`) | No | Filtra por fase anual, dispara onChange | **Preselecciona por defecto la fase actual (ej. `2026`)** | ✅ Entregado |
| `cboZonal` | Selector Desplegable (`Select2`) | No | Filtra por demarcación territorial, dispara onChange | Despliega catálogo de zonales técnicas | ✅ Entregado |
| `btnBuscar` | Botón de Acción Principal | Sí | Dispara consulta asíncrona, dispara onClick | Ejecuta petición GET con filtros aplicados y refresca `tblBandejaCancelacionPo` | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Buscador rápido en tiempo real, dispara onInput / debounce 300ms | Filtra dinámicamente sobre todas las columnas visibles en memoria cliente | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Cambia tamaño de página, dispara onChange | Opciones: 15 (defecto), 30, 45, Todo | ✅ Entregado |
| `btnPrint` | Botón de Acción | No | Genera vista de impresión, dispara onClick | Abre diálogo de impresión del navegador optimizado para auditoría | ✅ Entregado |
| `btnFullScreen` | Botón de Acción | No | Alterna pantalla completa, dispara onClick | Maximiza la tabla ocultando paneles superiores | ✅ Entregado |
| `btnExportExcel` | Botón de Acción | No | Exporta grilla a Excel, dispara onClick | Genera y descarga archivo `.xlsx` con las 13 columnas operativas TO-BE | ✅ Entregado |
| `btnExportCsv` | Botón de Acción | No | Exporta grilla a CSV, dispara onClick | Genera y descarga archivo `.csv` delimitado por comas con las 13 columnas operativas TO-BE | ✅ Entregado |
| `tblBandejaCancelacionPo` | Grilla DataTable | Sí | Despliega órdenes pre-canceladas, ordenamiento reactivo | Tabla interactiva de 13 columnas operativas TO-BE (15 en AS-IS) con sticky header y scroll horizontal | ✅ Entregado |
| `btnAccionCancelar` | Botón de Fila (Icono Circular Rojo con "X") | Sí | Abre modal de confirmación de cancelación, dispara onClick | Columna 1 (ACCIÓN): Captura `codigo_po` y emite evento hacia `HU-FIJ-294` | ✅ Entregado |
| `lblPo` | Etiqueta / Texto | Sí | Muestra código de PO (ej. `2026-101360387`) | Columna 2: Identificador correlativo de la orden | ✅ Entregado |
| `lblItemPlan` | Etiqueta / Texto | Sí | Muestra código de obra (13 car.) | Columna 3: Código unívoco del proyecto en PlanObra | ✅ Entregado |
| `lblMotivo` | Etiqueta / Texto | Sí | Causal seleccionada al pre-cancelar | Columna 4: Solo lectura (ej. `SIN NECESIDAD DE MATERIAL`, `CANCELADO`) | ✅ Entregado |
| `lblObservacion` | Etiqueta / Texto | Sí | Sustento o justificación técnica detallada | Columna 5: Comentario registrado durante la pre-cancelación | ✅ Entregado |
| `lblUsuPrecan` | Etiqueta / Texto | Sí | Nombre del usuario solicitante | Columna 6: Usuario que solicitó la baja en el Detalle del ItemPlan | ✅ Entregado |
| `lblFechaRegistro` | Etiqueta / Fecha y Hora | Sí | **Fecha/hora de alta original de la PO** | Columna 7: `RN-FIJ-VR-012` (Fecha de creación de la PO en su log histórico) | ✅ Entregado |
| `lblSubProy` | Etiqueta / Texto | Sí | Nombre del subproyecto | Columna 8: Solo lectura | ✅ Entregado |
| `lblZonal` | Etiqueta / Texto | Sí | Demarcación territorial | Columna 9: Solo lectura | ✅ Entregado |
| `lblEecc` | Etiqueta / Texto | Sí | Contratista asignada | Columna 10: Razón social de la EECC | ✅ Entregado |
| `lblFase` | Etiqueta / Numérico | Sí | Año operativo de la fase | Columna 11: Solo lectura (ej. `2026`) | ✅ Entregado |
| `lblArea` | Etiqueta / Texto | Sí | Código de especialidad | Columna 12: `MAT_FO`, `MAT_COAX`, etc. | ✅ Entregado |
| `lblValorMat` | Etiqueta / Moneda | Sí | Importe valorizado acumulado | Columna 13: Formato moneda (`S/ #,##0.00`) | ✅ Entregado |

> [!NOTE]
> **Depuración de Columnas Redundantes TO-BE (`RN-FIJ-080`):** En el sistema legacy (AS-IS) existían las columnas `lblTipo` (`TIPO = 'MAT'`) y `bdgEstado` (`ESTADO = 'Pre-cancelado'`). Ambas quedan suprimidas en el diseño objetivo TO-BE debido a que el 100% de las órdenes listadas en este módulo pertenecen a materiales y se encuentran en estado pre-cancelado por condición de encolamiento (`RN-FIJ-VR-010`). Omitir estas dos columnas reduce el ancho total de la grilla de 15 a 13 columnas operativas, optimizando la legibilidad y rendimiento sin perder información de negocio.

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional Obligatoria | Los códigos de PO, ItemPlan y montos son inmutables durante la consulta. | Integridad |
| `RN-GLO-002` | Autenticación y Perfil Activo | Acceso exclusivo a usuarios con Permiso DB 149. Bloqueo total a EECC. | Seguridad / SoD |
| `RN-FIJ-001` | Inmutabilidad de Estados Liquidados | Las órdenes pre-canceladas pertenecen a obras en curso; no liquidadas. | Consistencia |
| `RN-FIJ-080` | Depuración de Columnas Redundantes TIPO y ESTADO en Bandeja Cancelación PO | En la grilla principal y reportes exportables de cancelPO se eliminan las columnas TIPO (MAT) y ESTADO (Pre-cancelado), reduciendo la grilla a 13 columnas operativas al ser valores 100% invariantes. | Optimización UI / Racionalización |
| `RN-FIJ-081` | Encolamiento Exclusivo de PO de Materiales en Pre-cancelado | Toda solicitud de anulación de PO de materiales emitida desde el Detalle del ItemPlan transiciona a Pre-cancelado y se encola en cancelPO con motivo y observación obligatorios para aprobación TDP. | Regla de Negocio / Máquina de Estados |
| `RN-FIJ-VR-010` | Encolamiento de PO Materiales en Pre-cancelado | Solo se visualizan órdenes de materiales (`TIPO = 'MAT'`) en estado `Pre-cancelado`. | Filtro / Negocio |
| `RN-FIJ-VR-012` | Definición Semántica de Fecha de Registro | La columna `FECHA DE REGISTRO` refleja la fecha de alta original de la PO en su log histórico. | Auditoría / Semántica |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Seguridad:**  
  * `MSG-FIJ-602`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Cancelación PO."`
* **Mensaje de Sesión Caducada:**  
  * `MSG-FIJ-601`: `"Su sesión ha expirado, ingrese nuevamente."`
* **Mensaje Informativo de Búsqueda sin Resultados:**  
  * `MSG-FIJ-603`: `"No se encontraron registros coincidentes con los filtros aplicados."`
* **Mensaje de Exportación:**  
  * `MSG-FIJ-610`: `"Generando archivo de exportación con [CANTIDAD] registros coincidentes."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosCancelacion` (Panel Superior de Filtros):**
  * *Función Operativa:* Permite delimitar la búsqueda por Subproyecto, EECC, Fase y Zonal.
  * *Comportamiento Reactivo:* En la carga inicial, `cboFase` se inicializa automáticamente con el año actual (`2026`).
* **`txtBuscarRegistros` (Buscador Rápido Dinámico):**
  * *Función Operativa:* Filtra en memoria cliente en tiempo real sobre cualquiera de las 13 columnas operativas TO-BE con `debounceTime(300)`.
* **`tblBandejaCancelacionPo` (Grilla Principal Optimizada de 13 Columnas TO-BE):**
  * *Función Operativa:* Despliega la totalidad de atributos de auditoría de las órdenes pre-canceladas en 13 columnas operativas: (1) `ACCIÓN`, (2) `PO`, (3) `ITEMPLAN`, (4) `MOTIVO`, (5) `OBSERVACIÓN`, (6) `USU. PRECAN.`, (7) `FECHA DE REGISTRO`, (8) `SUB PROY`, (9) `ZONAL`, (10) `EECC`, (11) `FASE`, (12) `ÁREA`, (13) `VALOR MAT.`.
  * *Depuración de Columnas Redundantes (`RN-FIJ-080`):* Se eliminan formalmente las columnas `TIPO` (siempre fija en `MAT`) y `ESTADO` (siempre fija en `Pre-cancelado`) presentes en el AS-IS, dado que no aportan discriminación funcional en una bandeja donde el universo total de datos cumple idéntica condición.
  * *Distinción Semántica de Fecha (`lblFechaRegistro`):* Refleja con precisión la fecha en que la PO fue creada originalmente en su historial (`RN-FIJ-VR-012`), permitiendo evaluar la antigüedad real de la orden frente a la fecha de la solicitud de pre-cancelación.
* **`btnAccionCancelar` (Botón Interactivo de Fila):**
  * *Función Operativa:* Icono circular rojo con "X". Al pulsarse, no cancela directamente, sino que captura el `codigo_po` y dispara la apertura del modal de confirmación (`HU-FIJ-294`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Layout:** Encabezado con título del módulo, panel de filtros en card estilizado con Tailwind CSS, barra de herramientas utilitarias alineada a la derecha y grilla con scroll horizontal y paginación reactiva.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-293 @smoke @happy_path
Escenario: Consulta exitosa de órdenes pre-canceladas con fase actual 2026 preseleccionada y 13 columnas operativas
  Dado que un Gestor de Integratel con Permiso DB 149 y scope "fija:po:cancel:read" accede a "/cancelPO"
  Cuando la página finaliza su inicialización
  Entonces el selector "cboFase" preselecciona de forma automática el año en curso "2026"
  Y cuando el gestor presiona el botón "btnBuscar"
  Entonces el sistema despliega la grilla "tblBandejaCancelacionPo" con 13 columnas operativas TO-BE
  Y la tabla incluye exclusivamente órdenes de materiales en estado "Pre-cancelado"
  Y presenta la paginación configurada en 15 registros por defecto.

@HU-FIJ-293 @ui_optimization @depuracion_columnas
Escenario: Depuración formal de columnas redundantes TIPO y ESTADO en la grilla TO-BE
  Dado que el gestor visualiza los resultados de búsqueda en la grilla "tblBandejaCancelacionPo"
  Cuando inspecciona la cabecera de la tabla
  Entonces constata que la grilla consta de 13 columnas operativas: ACCIÓN, PO, ITEMPLAN, MOTIVO, OBSERVACIÓN, USU. PRECAN., FECHA DE REGISTRO, SUB PROY, ZONAL, EECC, FASE, ÁREA y VALOR MAT.
  Y constata que las columnas "TIPO" y "ESTADO" han sido omitidas de la interfaz conforme a la regla "RN-FIJ-080".

@HU-FIJ-293 @filtering @multicriterio
Escenario: Filtrado por Subproyecto y búsqueda reactiva dinámica
  Dado que el gestor se encuentra en la bandeja "/cancelPO" con órdenes cargadas
  Cuando selecciona el subproyecto "FTTH BARRANCA" en "cboSubProyecto" y hace clic en "btnBuscar"
  Entonces la grilla se actualiza mostrando solo las órdenes de dicho subproyecto
  Cuando el gestor escribe "SIN NECESIDAD" en "txtBuscarRegistros"
  Entonces la tabla filtra en caliente en el cliente mostrando únicamente las órdenes con dicho motivo sin recargar la página.

@HU-FIJ-293 @auditoria @fecha_registro_original
Escenario: Verificación de la fecha de alta original en FECHA DE REGISTRO
  Dado que una PO de materiales fue creada originalmente el "2026-01-15 10:30:00" y pre-cancelada el "2026-02-14 18:45:00"
  Cuando el gestor audita la fila correspondiente en la grilla "/cancelPO"
  Entonces la columna "lblFechaRegistro" muestra de manera inequívoca "2026-01-15 10:30:00"
  Constatando la antigüedad real de la orden conforme a la regla "RN-FIJ-VR-012".

@HU-FIJ-293 @negative @security_sod
Escenario: Bloqueo perimetral a usuarios de Empresas Colaboradoras (EECC)
  Dado que un usuario con rol de contrata (ej. "TERRITORIO_INGENIERIA_CONTRATAS") intenta ingresar a "/cancelPO"
  Cuando el sistema evalúa sus permisos
  Entonces el API Gateway detecta la ausencia del scope "fija:po:cancel:read"
  Y retorna código HTTP 403 Forbidden
  Y el frontend despliega el mensaje de seguridad "MSG-FIJ-602" bloqueando la consola.
```
