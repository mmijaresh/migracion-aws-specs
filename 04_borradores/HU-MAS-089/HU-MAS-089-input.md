---
id: "HU-MAS-089"
title: "Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-088"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  endpoint: "ItemplanBolsa/getDetalleIpHijosByIpBolsa"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Hierarchical Sub-Table / Client-side Accumulators)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-089`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-089` (✅ Entregado)
* **Título de la Historia:** Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir un diálogo modal interactivo desde cualquier fila de la bandeja de solicitudes grupales para auditar partida por partida la composición de todas las obras hijas vinculadas a la bolsa, visualizando su imputación contable (PEP 2 en CAPEX o CECO/Cuenta en OPEX) y calculando en tiempo real la sumatoria de costos con alerta visual para obras canceladas (✅ Entregado)
* **Valor / Beneficio (Para):** Verificar con exactitud matemática y contable la consistencia del techo presupuestal consolidado antes de la atención en SAP ERP, garantizando que ninguna obra cancelada distorsione la liquidación de la orden de compra grupal (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Auditoría y Consulta de Hijos:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:detalle_hijos:read`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Diálogo modal `mdlDetalleHijosBolsa` cargado asíncronamente mediante llamada REST. Grilla reactiva con acumulador en cliente para la fila de totales (`tfoot`), excluyendo automáticamente las obras con `idEstadoPlan == 6` y aplicando resaltado en fondo rojizo a las canceladas.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-grupal/{itemplanBolsa}/hijos` (GET) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:detalle_hijos:read')")`. Valida la existencia del Itemplan contenedor (`MSG-MAS-OCG-006`). Retorna el array de obras hijas con sus campos de imputación financiera y costo de mano de obra (`monto_mo`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La bolsa de compras actúa como una figura contenedora que agrupa $N$ obras hijas. Para auditar una solicitud grupal, finanzas o el gestor de despliegue requiere ver el detalle fino de qué proyectos individuales integran el importe cotizado.
* **Paso previo en la operación:** Consulta de la solicitud grupal en la bandeja principal (`HU-MAS-088`).
* **Paso posterior en la operación:** Verificación de trazabilidad (`HU-MAS-090`), envío a quiebre ante inconsistencias (`HU-MAS-091`) o confirmación de atención batch (`HU-MAS-086`).
* **Premisas de Estado:** La bolsa debe existir en `planobra_bolsa` y poseer obras hijas asociadas.
* 🚫 **Fuera de Alcance:**
  * Adición o remoción de obras hijas desde este modal (atendido en gestión de Itemplan Grupal).
  * Modificación de montos o partidas cotizadas.
  * Solicitudes de obras individuales no agrupadas.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlDetalleHijosBolsa` | Diálogo Modal (MatDialog) | **Sí** | Contenedor modal para el desglose jerárquico de obras hijas. | Bloquea fondo (backdrop estático); cierre mediante Cancelar o Escape. | ✅ Entregado |
| `lblTituloModalHijos` | Etiqueta de Encabezado | **Sí** | Título contextual: "Detalle de Obras Hijas - Bolsa {itemplanBolsa}". | Muestra el código de la bolsa y la cantidad total de obras asociadas. | ✅ Entregado |
| `tblDetalleHijos` | Grilla de Datos (MatTable) | **Sí** | Despliega fila por fila las obras hijas subordinadas (`#table-hijos`). | Grilla con ordenamiento por columnas y estilos condicionales. | ✅ Entregado |
| `lblFilaHijoCorrelativo` | Etiqueta en Fila | **Sí** | Número secuencial ascendente en la grilla. | Contador correlativo (1, 2, 3...). | ✅ Entregado |
| `lblItemplanHijoIndividual` | Etiqueta en Fila | **Sí** | Código unívoco del Itemplan hijo individual. | Tipografía monospace destacada (ej: `26-0110900015`). | ✅ Entregado |
| `lblPep2Hijo` | Etiqueta en Fila | **No** | Elemento PEP nivel 2 asignado para imputación contable. | Visible y obligatorio en régimen presupuestal CAPEX (`RN-MAS-010`). | ✅ Entregado |
| `lblCecoHijo` | Etiqueta en Fila | **No** | Centro de Costos financiero imputado. | Visible y obligatorio en régimen presupuestal OPEX (`RN-MAS-010`). | ✅ Entregado |
| `lblCuentaHijo` | Etiqueta en Fila | **No** | Cuenta mayor contable imputada. | Visible en régimen OPEX. | ✅ Entregado |
| `lblAreaFuncionalHijo` | Etiqueta en Fila | **No** | Área funcional asignada a la línea de gasto. | Visible en régimen OPEX. | ✅ Entregado |
| `lblLineaOpexHijo` | Etiqueta en Fila | **No** | Denominación descriptiva de la línea de gasto operativo. | Visible en régimen OPEX. | ✅ Entregado |
| `lblMontoMoHijo` | Etiqueta Numérica en Fila | **Sí** | Costo cotizado de Mano de Obra de la obra individual. | Formato moneda con 3 decimales (`es-PE`). | ✅ Entregado |
| `lblMontoTotalConsolidadoFooter`| Etiqueta Numérica en Footer| **Sí** | Sumatoria acumulada de costos en el pie de tabla (`tfoot`). | Fondo amarillo destacado. Excluye automáticamente obras canceladas. | ✅ Entregado |
| `pnlAdvertenciaObrasCanceladas`| Resaltado de Fila / Alerta | **No** | Advertencia visual ante presencia de obras canceladas (`idEstadoPlan == 6`). | Fondo rojizo claro en la fila cancelada con tooltip explicativo. | ✅ Entregado |
| `btnCerrarModalHijos` | Botón de Cierre | **No** | Cierra la ventana modal y retorna el foco a la grilla principal. Dispara `onClick`. | Botón estándar en la esquina superior derecha y en el pie del modal. | ✅ Entregado |
| `spnCargandoHijos` | Indicador de Progreso | **No** | Informa la recuperación asíncrona de las obras hijas. | Spinner centrado en el cuerpo del modal mientras consulta. | ✅ Entregado |
| `tstNotificacionDetalleHijos` | Notificación Toast | **No** | Alerta visual en caso de fallo al recuperar los registros. | Toast rojo temporal ante excepciones de red o base de datos. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Si la bolsa es CAPEX, el modal expone el PEP 2 de cada hijo; si es OPEX, expone CECO, Cuenta, Área Funcional y Línea OPEX. | Presentación Condicional de Atributos |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las obras desplegadas deben pertenecer a la relación maestro-detalle subordinada al Itemplan contenedor activo. | Integridad Estructural |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La sumatoria consolidada del pie de tabla concuerda con el techo financiero de la orden de compra global. | Control Presupuestario |
| `RN-MAS-020` | Transición de Estado Condicional de Itemplan Bolsa | Permite auditar que las obras hijas cuenten con su cotización registrada y aprobada. | Trazabilidad Operativa |
| `RN-MAS-021` | Fast-Track de Obras Hijas en Aprobación | El modal identifica las obras en estado `EN APROBACIÓN` que serán beneficiadas por la promoción automática al liquidarse la bolsa. | Gobernanza de Despacho |
| `RN-GLO-001` | Auditoría Inmutable | Los datos expuestos reflejan los timestamps y costos registrados sin alteración. | Integridad de Datos |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:detalle_hijos:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-006`: `"Itemplan Grupal inválido."`
  * `MSG-MAS-OCG-010`: `"Hubo un error al traer la información del Ip Grupal."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlDetalleHijosBolsa` (Modal de Desglose Jerárquico):**
  * *Función Operativa:* Se despliega al pulsar el botón "Ver Hijos" (`.btn-ver`) de una fila en la bandeja principal.
  * *Comportamiento:* Carga asíncronamente el detalle invocando al backend con el `itemplan_bolsa` de la fila.
* **`tblDetalleHijos` (Tabla de Partidas Individuales):**
  * *Función Operativa:* Presenta las obras hijas con sus columnas condicionales según el tipo de presupuesto de la bolsa.
  * *Resaltado de Cancelados:* Si alguna obra hija posee estado cancelado (`idEstadoPlan == 6`), se renderiza con fondo rojizo (`#ffcece`) y etiqueta visual `CANCELADO`.
* **`lblMontoTotalConsolidadoFooter` (Sumatoria Inteligente en Cliente):**
  * *Comportamiento:* La directiva de pie de tabla computa:
    $$\text{Total Consolidado} = \sum_{\text{hijos con } idEstadoPlan \ne 6} \text{monto\_mo}$$
    garantizando que las obras canceladas no inflen el total activo de la bolsa.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal Material con cabecera fija, cuerpo con scroll vertical y pie de tabla destacado con elevación.
* **Manejo de Estado Reactivo:** Store reactivo local que almacena la lista de hijos (`hijos = signal<ObraHijaDetalleDTO[]>([])`) y Signal computado para la sumatoria (`totalMonto = computed(...)`).
* **Flujo de Interacción:**
  1. En la bandeja principal (`HU-MAS-088`), el operador pulsa el botón icono "Ver Hijos".
  2. Se abre `mdlDetalleHijosBolsa` mostrando el micro-spinner de carga.
  3. El backend devuelve la lista de obras hijas y su imputación contable.
  4. La grilla se puebla y el pie de tabla calcula instantáneamente la sumatoria total.
  5. El operador audita la información y cierra el modal mediante el botón o la tecla Escape.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-089 @smoke @happy_path @modal
Escenario: Despliegue exitoso del detalle de obras hijas de una bolsa activa
  Dado que el gestor visualiza la solicitud de bolsa para el Itemplan "26-0110900001" en la grilla principal
  Cuando pulsa el botón "Ver Hijos" (.btn-ver)
  Entonces el sistema abre el diálogo modal "mdlDetalleHijosBolsa"
  Y consulta al backend el desglose de obras hijas
  Y despliega la tabla "tblDetalleHijos" con todas las obras vinculadas
  Y muestra el pie de tabla "lblMontoTotalConsolidadoFooter" con la sumatoria consolidada de Mano de Obra

@HU-MAS-089 @happy_path @capex_view
Escenario: Visualización de columnas de imputación estructural para bolsa CAPEX
  Dado que la bolsa consultada corresponde a régimen presupuestal "CAPEX"
  Cuando se despliega el modal de detalle de hijos
  Entonces la tabla muestra visible la columna "PEP2" con el código de elemento WBS asignado
  Y oculta las columnas contables específicas de gasto corriente (CECO, Cuenta, Área Funcional)

@HU-MAS-089 @happy_path @opex_view
Escenario: Visualización de columnas de imputación contable para bolsa OPEX
  Dado que la bolsa consultada corresponde a régimen presupuestal "OPEX"
  Cuando se despliega el modal de detalle de hijos
  Entonces la tabla muestra visibles las columnas "CECO", "CUENTA", "ÁREA FUNCIONAL" y "LÍNEA OPEX"
  Y oculta la columna PEP 2

@HU-MAS-089 @happy_path @canceled_subworks
Escenario: Exclusión de obras hijas canceladas en el cálculo del total consolidado
  Dado que la bolsa contiene 5 obras hijas, de las cuales 1 se encuentra en estado "CANCELADO" (idEstadoPlan = 6) con costo de 2,000.00 PEN
  Y las 4 obras restantes suman 8,000.00 PEN
  Cuando el sistema renderiza el modal de detalle de hijos
  Entonces la fila de la obra cancelada se resalta con fondo rojizo de advertencia
  Y el pie de tabla calcula el monto consolidado total en exactamente "8,000.00 PEN", excluyendo la obra cancelada

@HU-MAS-089 @negative @not_found
Escenario: Error al consultar un identificador de Itemplan Grupal no existente
  Dado que se invoca la acción con un identificador de Itemplan vacío o inexistente
  Cuando se envía la petición al backend
  Entonces el sistema responde con error de validación "MSG-MAS-OCG-006" ("Itemplan Grupal inválido.")
  Y no abre la ventana modal de detalle
```
