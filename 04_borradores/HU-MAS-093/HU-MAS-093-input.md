---
id: "HU-MAS-093"
title: "Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-092"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandejaQuiebre"
  permission_db_id: 453
  endpoint: "ItemplanBolsa/getDetalleIpHijosByIpBolsa"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Data Tables / Reactive Sum Calculations / Status Badges)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-093`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-093` (✅ Entregado)
* **Título de la Historia:** Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Gestor Móvil Telefónica (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir una ventana modal interactiva desde la bandeja de quiebres para auditar la estructura completa de obras hijas subordinadas al Itemplan Grupal retenido, visualizando la causa del quiebre, los elementos PEP (en CAPEX), las combinatorias CECO/Cuenta/Línea OPEX (en OPEX) y la sumatoria total consolidada de mano de obra. (✅ Entregado)
* **Valor / Beneficio (Para):** Determinar la causa raíz del déficit de fondos a nivel granular (obra por obra), corroborando si el quiebre se debe a agotamiento de cupo en un PEP específico o falta de presupuesto OPEX, permitiendo a GETEC gestionar ampliaciones de saldo puntuales antes de liberar la bolsa. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_SUPERVISOR_FINANZAS` (Permiso Legacy DB ID `453`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:dominio == "mas_despliegue"`, `custom:permiso_quiebres_oc == "true"`.
* **Comportamiento en Frontend (Angular 18+):**
  * El botón de inspección `btnVerHijosFila` en la grilla se habilita condicionalmente mediante directiva `*hasPermission="'mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read'"`.
  * La apertura del diálogo `MatDialog` (`mdlDetalleHijosQuiebre`) se bloquea y presenta notificación de error si el usuario no cuenta con el scope requerido.
* **Comportamiento en Backend (Spring Boot 3):**
  * Endpoint `GET /api/v1/solicitudes-oc-bolsa/{itemplanBolsa}/hijos` protegido con:
    `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read')")`.
  * Retorno de HTTP `403 Forbidden` ante solicitudes no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una solicitud de bolsa puede agrupar decenas o cientos de obras de despliegue móvil o planta interna. Cuando se deriva a quiebre, el analista financiero necesita saber exactamente qué obras individuales y qué componentes contables generan el exceso de costo frente al presupuesto disponible en SAP ERP. Esta inspección provee la visibilidad técnica y económica requerida para emitir un dictamen fundamentado. (✅ Entregado)
* **Paso previo en la operación:** El analista financiero consultó la Bandeja de Quiebres Grupales (`HU-MAS-092`), identificó una solicitud retenida con motivo de quiebre (ej. *Sin Saldo PEP*) y pulsó el botón "Ver Hijos" (`btnVerHijosFila`). (✅ Entregado)
* **Paso posterior en la operación:** Tras verificar los montos y gestionar los fondos necesarios con Finanzas, el analista procede a ejecutar la liberación transaccional del quiebre (`HU-MAS-094`). (✅ Entregado)
* **Premisas de Estado:**
  * La solicitud debe existir y su código de Itemplan Grupal debe ser válido (`MSG-MAS-OCG-006`). (✅ Entregado)
  * La solicitud debe tener al menos una obra hija vinculada en la estructura jerárquica de la bolsa. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La edición de montos o desvinculación unitaria de obras hijas desde este modal de solo lectura.
  * La ejecución transaccional de liberación del quiebre (gobernada por `HU-MAS-094`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención canónica de prefijos Java/.NET (`mdl`, `lbl`, `tbl`, `btn`, `pnl`, `bdg`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlDetalleHijosQuiebre` | Diálogo Modal Emergente (`MatDialog`) | **Sí** | Contenedor principal que se despliega sobre la bandeja de quiebres al pulsar "Ver Hijos". | Modal con ancho del 85% de la pantalla, backdrop modal bloqueante y foco inicial accesible. | ✅ Entregado |
| `lblTituloModalHijos` | Etiqueta de Encabezado (`h2`) | **Sí** | Despliega el título indicando el código de Itemplan Grupal y la solicitud bajo auditoría. | Texto reactivo: `"Desglose de Obras Hijas - Bolsa: [itemplan_bolsa]"`. | ✅ Entregado |
| `pnlResumenQuiebre` | Tarjeta Resumen (`mat-card`) | **Sí** | Expone en la cabecera del modal el Motivo de Quiebre, Comentario Justificativo y Fecha. | Diseño visual destacado con fondo ámbar suave y bordes redondeados. | ✅ Entregado |
| `lblResumenMotivo` | Texto Resaltado | **Sí** | Muestra la causal tipificada de quiebre registrada para la bolsa. | Texto en negrita indicando la causal (ej. *Falta de Presupuesto PEP*). | ✅ Entregado |
| `lblResumenComentario` | Texto Informativo | No | Muestra el comentario explicativo ingresado por el usuario al derivar a quiebre. | Tipografía legible con estilo cursivo para distinguir la justificación textual. | ✅ Entregado |
| `tblDetalleHijosQuiebre` | Grilla de Datos (`mat-table`) | **Sí** | Despliega el desglose individual de cada una de las obras hijas que componen la bolsa. | Columnas con sorting interactivo, scroll vertical virtualizado para lotes grandes. | ✅ Entregado |
| `tblColHijoItemplan` | Celda Texto en Grilla | **Sí** | Muestra el código correlativo unívoco de la obra hija (`itemplan`). | Tipografía monospace con botón de copia rápida al portapapeles. | ✅ Entregado |
| `tblColHijoPep2` | Celda Texto en Grilla | No | Muestra el código del elemento PEP 2 imputado (aplica en bolsas CAPEX). | Texto alfanumérico. Si es bolsa OPEX, renderiza guion `-`. | ✅ Entregado |
| `tblColHijoCeco` | Celda Texto en Grilla | No | Muestra el Centro de Costos CECO imputado (aplica en bolsas OPEX). | Código alfanumérico de 10 caracteres. Si es CAPEX, renderiza `-`. | ✅ Entregado |
| `tblColHijoCuenta` | Celda Texto en Grilla | No | Muestra la Cuenta contable de gasto (aplica en bolsas OPEX). | Código numérico contable. | ✅ Entregado |
| `tblColHijoAreaFuncional` | Celda Texto en Grilla | No | Muestra el Área Funcional presupuestaria (aplica en bolsas OPEX). | Código de área funcional. | ✅ Entregado |
| `tblColHijoLineaOpex` | Celda Texto en Grilla | No | Muestra la Línea OPEX vinculada al subproyecto y contrata. | Nombre formal de la línea OPEX. | ✅ Entregado |
| `tblColHijoMontoMo` | Celda Numérica Moneda | **Sí** | Costo cotizado de Mano de Obra para la obra hija individual. | Formateado a moneda Soles con 3 decimales (`es-PE`, pipe `currency`). | ✅ Entregado |
| `bdgColHijoEstado` | Badge de Estado (`mat-chip`) | **Sí** | Estado de la obra individual (`EN APROBACIÓN`, `CANCELADO`, etc.). | Si la obra está cancelada (`idEstadoPlan == 6`), la celda se resalta en fondo rojizo suave. | ✅ Entregado |
| `pnlTotalesBolsa` | Panel de Pie de Tabla (`tfoot`) | **Sí** | Agrupa los consolidados económicos calculados reactivamente en el cliente. | Fila fija al pie de la grilla que no se pierde durante el scroll. | ✅ Entregado |
| `lblTotalMontoMo` | Texto Numérico Destacado | **Sí** | Muestra la sumatoria total del costo de MO de todas las obras hijas activas. | Excluye automáticamente del cálculo las obras canceladas (`idEstadoPlan == 6`). | ✅ Entregado |
| `lblCantidadObras` | Texto Contador en Pie | **Sí** | Muestra la cantidad total de obras activas vs canceladas en la bolsa. | Formato: `Total: X obras activas (Y canceladas)`. | ✅ Entregado |
| `btnCerrarModalHijos` | Botón de Acción (`mat-stroked-button`) | **Sí** | Cierra la ventana modal y devuelve el foco a la bandeja de quiebres en `(click)`. | Descarte limpio sin mutación de estado. Accesible mediante tecla `Escape`. | ✅ Entregado |
| `spnCargaDetalleHijos` | Spinner de Progreso (`mat-progress-spinner`) | No | Rueda de progreso durante la consulta asíncrona de obras hijas. | Centrado en el cuerpo del modal durante la invocación HTTP. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La grilla debe condicionar el despliegue de columnas: si la bolsa es CAPEX muestra obligatoriamente PEP 2; si es OPEX muestra CECO, Cuenta, Área Funcional y Línea OPEX. | Estructura Dinámica |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las obras individuales listadas deben mantener integridad relacional con el Itemplan contenedor a través de `planobra_bolsa_x_solicitud_oc`. | Integridad Relacional |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco | El total consolidado de MO en `lblTotalMontoMo` debe calcularse con exactitud matemática excluyendo obras canceladas, sirviendo de base para comparar contra los techos presupuestales. | Algorítmico / Financiero |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Auditoría Inmutable | Las obras hijas reflejan su estado operativo real y su visualización no altera su ciclo de vida. | Integridad de Estado |
| `RN-GLO-002` | Autenticación y Rol Activo RBAC/JWT | La consulta requiere token de seguridad válido con scope `mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read`. | Seguridad / RBAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-003`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal."`
  * `MSG-MAS-OCG-006`: `"Itemplan Grupal inválido."`
  * `MSG-MAS-OCG-010`: `"Hubo un error al traer la información del Ip Grupal."`
* **Mensaje Informativo de Cero Hijos:**
  * `MSG-MAS-OCG-015`: `"El Itemplan Grupal no cuenta con obras hijas vinculadas activas."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`). A continuación se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlDetalleHijosQuiebre` (Ventana Modal `MatDialog`):**
  * *Función Operativa:* Proveer un entorno aislado y focalizado para la auditoría técnica y económica de las obras individuales que causaron el quiebre.
  * *Evento / Acción Disparadora:* Invocado mediante `dialog.open(DetalleHijosModalComponent, { data: { itemplanBolsa } })` al pulsar el botón `btnVerHijosFila` en `HU-MAS-092`.
  * *Feedback Visual:* Animación de entrada suave tipo fade-in/zoom con oscurecimiento del fondo (`backdrop`).
* **`pnlResumenQuiebre` (Tarjeta de Diagnóstico):**
  * *Función Operativa:* Recordar inmediatamente al analista por qué esta bolsa específica fue retenida (motivo, comentario y fecha) sin necesidad de consultar otra pantalla.
  * *Comportamiento:* Presenta tipografía destacada con fondo ámbar suave y bordes redondeados.
* **`tblDetalleHijosQuiebre` (Tabla Detallada `mat-table`):**
  * *Función Operativa:* Presentar la descomposición financiera individual de cada obra.
  * *Comportamiento Reactivo:* Aplica estilos condicionales: si una obra hija se encuentra en estado cancelado (`idEstadoPlan == 6`), se resalta con clase CSS `.row-cancelada` (fondo rosado suave, texto tachado en el monto y badge gris) para advertir que su costo no computa en la sumatoria.
* **`lblTotalMontoMo` (Cálculo Reactivo en Pie de Tabla):**
  * *Función Operativa:* Mostrar el monto exacto acumulado de Mano de Obra en Soles.
  * *Comportamiento Reactivo:* Computado mediante Signal reactiva `totalMontoMo = computed(() => hijos().filter(h => h.idEstadoPlan !== 6).reduce((acc, curr) => acc + curr.montoMo, 0))`. Se recalcula instantáneamente ante cualquier cambio en el dataset.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal responsivo estructurado en tres secciones: encabezado con título y tarjeta de diagnóstico `pnlResumenQuiebre`; cuerpo central scrolleable con tabla de datos `tblDetalleHijosQuiebre`; y pie de diálogo fijo con sumatorias `pnlTotalesBolsa` y botón de cierre `btnCerrarModalHijos`.
* **Manejo de Estado Reactivo:** Componente standalone de Angular 18+ gestionado mediante Signals (`hijos = signal<ObraHija[]>([])`, `isLoading = signal(true)`). Inyecta `MatDialogRef` para control de ciclo de vida del modal.
* **Flujo de Interacción:** El analista pulsa "Ver Hijos" en la fila de la bandeja, el modal se abre y carga de forma asíncrona el desglose. El usuario revisa los elementos contables, constata el costo total consolidado en el pie de tabla, analiza la causa raíz del déficit y cierra el diálogo pulsando "Cerrar" o tecla `Escape` para retornar a la bandeja.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-093 @smoke @happy_path
Escenario: Desglose y cálculo reactivo exitoso de obras hijas en bolsa en quiebre
  Dado que el Analista de GETEC tiene en pantalla una solicitud en quiebre con Itemplan Grupal "IP-BOLSA-2026-001"
  Cuando hace clic en el botón "Ver Hijos" ("btnVerHijosFila")
  Entonces el sistema abre el modal emergente "mdlDetalleHijosQuiebre"
  Y despliega en la cabecera el Motivo de Quiebre y Comentario Justificativo
  Y lista en "tblDetalleHijosQuiebre" las obras hijas con sus imputaciones contables (PEP2 o CECO/Cuenta/Línea OPEX) y costos unitarios de MO
  Y calcula reactivamente en "lblTotalMontoMo" la sumatoria exacta del costo de Mano de Obra excluyendo obras en estado CANCELADO

@HU-MAS-093 @negative @validation
Escenario: Bloqueo de apertura por código de Itemplan Grupal nulo o inválido
  Dado que la fila seleccionada carece de un código de Itemplan Grupal válido
  Cuando se dispara el evento de apertura de detalle de hijos
  Entonces el sistema cancela la invocación al backend
  Y muestra la notificación de error catalogada "MSG-MAS-OCG-006" ("Itemplan Grupal inválido.")
  Y mantiene cerrada la ventana modal

@HU-MAS-093 @alternative @empty_children
Escenario: Itemplan Grupal sin obras hijas activas asociadas
  Dado que una solicitud de bolsa en quiebre no posee obras hijas en base de datos
  Cuando el analista abre el modal de detalle de hijos
  Entonces el sistema despliega el modal mostrando la fila vacía con el mensaje "MSG-MAS-OCG-015"
  Y fija el total acumulado en "lblTotalMontoMo" en "S/ 0.000"

@HU-MAS-093 @alternative @close_modal
Escenario: Cierre de modal y preservación del contexto de la bandeja
  Dado que el analista ha concluido la inspección de obras hijas en el modal
  Cuando presiona el botón "Cerrar" ("btnCerrarModalHijos") o presiona la tecla "Escape"
  Entonces el sistema destruye el diálogo modal sin emitir mutaciones
  Y restituye el foco interactivo a la fila correspondiente en la Bandeja de Quiebres
```
