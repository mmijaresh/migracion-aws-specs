---
id: "HU-MAS-085"
title: "Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/atencionMasiva"
  permission_db_id: 452
  endpoint: "/SolicitudOcBolsa/procesarFile"
target_architecture:
  frontend: "Angular 18+ (Material File Upload / Reactive Validation Grid / Dynamic Mode Switcher)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-085`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-085` (✅ Entregado)
* **Título de la Historia:** Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas / Gestión Económica) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Cargar en bloque un archivo Excel de liquidación SAP para solicitudes de compra en modalidad bolsa (grupal), seleccionando la tipología operativa (Creación, Edición o Anulación), pre-validando en tiempo real las reglas financieras de margen de tolerancia, estado de solicitudes, ausencia de quiebres y unicidad de la OC, y visualizando en una grilla interactiva el diagnóstico fila por fila (✅ Entregado)
* **Valor / Beneficio (Para):** Detectar de manera anticipada inconsistencias presupuestales, duplicidades de orden de compra o solicitudes no aptas antes de cualquier persistencia en base de datos, garantizando una ingesta masiva limpia y segura de fondos de inversión y gasto corriente (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Carga y Pre-validación Batch:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:import` (equivalente a permiso DB `452` bajo módulo padre `451`).
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Pantalla de ingesta batch reactiva. El selector de modalidad (`cboTipoSolicitudAtencion`) determina dinámicamente las columnas requeridas. Zona drag-and-drop (`fupArchivoExcelAtencion`) con filtro MIME estricto (`.xlsx`, `.xls`). Grilla paginada con renderizado condicional de filas (verde para conformes, rojo para rechazadas).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/pre-validar` (POST multipart) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:import')")`. Valida formato, longitud de 14 caracteres de código de solicitud, estado PENDIENTE, `flg_quiebre = 0`, unicidad intra-archivo y global de OC (`RN-MAS-024`), y margen de tolerancia 0.05 / 1 PEN (`RN-MAS-023`). Responde en JSON estructurado `{ totalFilas, validosCount, rechazadosCount, detalleFilas: [...] }`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En Más Despliegue, las bolsas de compra grupal consolidan múltiples obras hijas. Cuando SAP ERP emite la liquidación masiva de compras (Cesta, Orden de Compra y Costo SAP), GETEC procesa estas liquidaciones por lote mediante hojas de cálculo. Esta historia gobierna la fase de ingesta y validación previa no destructiva.
* **Paso previo en la operación:** Generación de solicitudes de bolsa en estado `PENDIENTE` desde la bandeja de órdenes de compra grupal y tramitación de compras en SAP ERP.
* **Paso posterior en la operación:** Liquidación transaccional batch (`HU-MAS-086`) y despacho automático Fast-Track de obras hijas (`HU-MAS-087`).
* **Premisas de Estado:** Solicitudes en `solicitud_oc_bolsa` en estado 1 (`PENDIENTE`), `flg_quiebre = 0`, y bolsas en `planobra_bolsa` en estado coherente con la modalidad (`PDT_OC` para Creación, `PDT_EDICION` para Edición, `CANCELADO` para Anulación).
* 🚫 **Fuera de Alcance:**
  * Persistencia definitiva de las órdenes de compra en base de datos (atendido en `HU-MAS-086`).
  * Despacho y promoción de obras hijas a `EN OBRA` (atendido en `HU-MAS-087`).
  * Atención unitaria individual de solicitudes de compra.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`, `fup`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlAtencionMasivaGrupal` | Panel Contenedor | **Sí** | Agrupa los controles de selección de tipo, carga de archivo y resultados. | Tarjeta con elevación y layout estructurado en 2 fases. | ✅ Entregado |
| `cboTipoSolicitudAtencion` | Selector Dropdown | **Sí** | Define la modalidad de atención batch. Dispara `selectionChange`. | Opciones: `1: Creación OC`, `2: Edición OC`, `4: Anulación OC`. Obligatorio (`MSG-MAS-OCG-004`). | ✅ Entregado |
| `fupArchivoExcelAtencion` | Control de Carga Multipart | **Sí** | Zona drag-and-drop o explorador para seleccionar el archivo. Dispara `change`, `drop`. | Valida extensiones `.xlsx` y `.xls`, y tamaño máximo (15 MB). Rechazo si no es Excel (`MSG-MAS-OCG-016`). | ✅ Entregado |
| `lblNombreArchivoExcel` | Etiqueta Informativa | **No** | Despliega el nombre y tamaño del archivo seleccionado. | Muestra badge con icono de Excel y botón para remover archivo. | ✅ Entregado |
| `btnProcesarArchivoExcel` | Botón de Acción Principal | **Sí** | Transmite el archivo al backend para su pre-validación. Dispara `onClick`. | Activa micro-spinner de carga y bloquea controles durante el análisis. | ✅ Entregado |
| `pnlResumenValidacionLote` | Panel de Métricas / Chips | **No** | Despliega los contadores de la pre-validación. | Muestra contadores: Total Leídos, Registros Válidos (verde), Rechazados (rojo). | ✅ Entregado |
| `lblTituloCargaContador` | Etiqueta de Resumen | **No** | Mensaje sintético de carga: `Se muestran la cantidad registros a cargar (X de Y)`. | Formato textual destacado en negrita. | ✅ Entregado |
| `lblTotalRegistrosProcesados`| Etiqueta Numérica | **No** | Conteo total de filas analizadas en la hoja. | Conteo total devuelto por el backend. | ✅ Entregado |
| `lblRegistrosValidos` | Etiqueta Numérica | **No** | Cantidad de filas que superaron todas las reglas de negocio. | Destacado en color verde. Habilita el avance hacia `HU-MAS-086`. | ✅ Entregado |
| `lblRegistrosRechazados` | Etiqueta Numérica | **No** | Cantidad de filas con inconsistencias detectadas. | Destacado en color rojo. | ✅ Entregado |
| `tblPrevisualizacionAtencion`| Grilla de Datos (MatTable) | **Sí** | Despliega el diagnóstico pormenorizado fila por fila (`#tabla_total`). | Grilla paginada (10, 25, 50, 100) con fondos condicionales (verde/rojo). | ✅ Entregado |
| `lblFilaItemNumero` | Etiqueta en Fila | **Sí** | Posición ordinal física en la hoja de cálculo. | Número secuencial (ej. Fila #2). | ✅ Entregado |
| `lblCodigoSolicitudBolsa` | Etiqueta en Fila | **Sí** | Código unívoco de la solicitud de bolsa (14 caracteres). | Tipografía monospace. Marca error si no tiene 14 caracteres (`MSG-MAS-OCG-017`). | ✅ Entregado |
| `lblItemplanGrupal` | Etiqueta en Fila | **Sí** | Código del Itemplan contenedor de la bolsa. | Código alfanumérico asociado. | ✅ Entregado |
| `lblCestaSap` | Etiqueta en Fila | **Sí** | Número de Cesta emitida por SAP. | Requerida en Creación (`tipoSol = 1`). | ✅ Entregado |
| `lblOrdenCompraSap` | Etiqueta en Fila | **Sí** | Número de Orden de Compra emitida por SAP. | Requerida y unívoca en Creación (`RN-MAS-024`). | ✅ Entregado |
| `lblCostoSolicitudWeb` | Etiqueta Numérica en Fila | **Sí** | Monto acumulado cotizado en el sistema web. | Formato moneda PEN/USD con 2 decimales. | ✅ Entregado |
| `lblCostoSapLiquidado` | Etiqueta Numérica en Fila | **Sí** | Monto liquidado formalmente en SAP ERP. | Formato moneda. Control de tolerancia $\le 1$ PEN / 5% (`RN-MAS-023`). | ✅ Entregado |
| `lblObservacionValidacionBadge`| Badge de Observación en Fila| **Sí** | Diagnóstico visual de la fila. | Badge verde `APTO PARA ATENCIÓN` o rojo con motivo exacto del fallo. | ✅ Entregado |
| `spnProcesandoArchivo` | Indicador de Progreso | **No** | Spinner durante la pre-validación multipart. | Superpuesto sobre la zona de carga para evitar doble envío. | ✅ Entregado |
| `tstNotificacionAtencion` | Notificación Toast | **No** | Feedback visual informativo tras operaciones exitosas o fallidas. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El lote puede contener bolsas de capital o de gasto operativo; la pre-validación verifica que las solicitudes no registren incompatibilidades presupuestarias. | Validación de Clasificación |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Toda solicitud evaluada debe pertenecer unívocamente a una bolsa grupal activa en `solicitud_oc_bolsa`. | Integridad Jerárquica |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La Orden de Compra de la bolsa ampara el financiamiento global del grupo de obras. | Gobernanza Presupuestal |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | La bolsa no puede ser procesada si el contrato marco asociado está inactivo o vencido. | Gobernanza Contractual |
| `RN-MAS-023` | Tolerancia de Costos y Exención de Moneda Extranjera | En contratos en soles (`PEN`), el Costo SAP no debe discrepar en más de 1.00 PEN o 5% respecto al costo web cotizado. En contratos `USD` se exime la tolerancia. | Control Financiero Bloqueante |
| `RN-MAS-024` | Unicidad de Orden de Compra y Control de Quiebres | La Orden de Compra ingresada debe ser estrictamente unívoca en el archivo y en la entidad `planobra_bolsa`, y la solicitud debe tener `flg_quiebre = 0`. | Unicidad y Control de Riesgo |
| `RN-GLO-001` | Auditoría Inmutable | Cada evento de pre-validación y carga genera traza de auditoría con usuario y timestamp. | Trazabilidad y Telemetría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:atencion_masiva:import` (Permiso DB 452). | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-004`: `"Tipo de Solicitud inválido."`
  * `MSG-MAS-OCG-014`: `"No se encontró el tipo de solicitud."`
  * `MSG-MAS-OCG-015`: `"Debe seleccionar un archivo para procesar data."`
  * `MSG-MAS-OCG-016`: `"Sólo puede subir archivos de tipo excel (.xls , .xlsx)."`
  * `MSG-MAS-OCG-017`: `"CÓDIGO DE SOLICITUD INVÁLIDO."`
  * `MSG-MAS-OCG-018`: `"NO SE ENCONTRÓ UNA SOLICITUD VÁLIDA."`
  * `MSG-MAS-OCG-019`: `"LA SOLICITUD NO ESTA PENDIENTE."`
  * `MSG-MAS-OCG-020`: `"ITEMPLAN GRUPAL EN QUIEBRE."`
  * `MSG-MAS-OCG-021`: `"ESTADO DE ITEMPLAN GRUPAL INVÁLIDO."`
  * `MSG-MAS-OCG-022`: `"CESTA OBLIGATORIA." / "ORDEN DE COMPRA OBLIGATORIA."`
  * `MSG-MAS-OCG-023`: `"ORDEN COMPRA REPETIDA EN ARCHIVO."`
  * `MSG-MAS-OCG-024`: `"ORDEN COMPRA YA EXISTE EN UN ITEMPLAN GRUPAL."`
  * `MSG-MAS-OCG-025`: `"COSTO SAP INVÁLIDO." / "COSTO SAP FUERA DE MARGEN."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`cboTipoSolicitudAtencion` (Selector de Modalidad):**
  * *Función Operativa:* Permite alternar entre Creación (1), Edición (2) y Anulación (4).
  * *Comportamiento:* Al conmutar, adapta las cabeceras esperadas del archivo Excel e invalida cualquier archivo cargado previamente para obligar a una pre-validación limpia.
* **`fupArchivoExcelAtencion` (Ingesta Multipart):**
  * *Función Operativa:* Acepta archivos binarios `.xlsx` y `.xls`. Verifica el tipo MIME en cliente antes de la transmisión.
* **`btnProcesarArchivoExcel` (Disparo de Análisis):**
  * *Función Operativa:* Envía el binario y el parámetro de modalidad al backend.
  * *Comportamiento:* Muestra `spnProcesandoArchivo` y puebla la grilla `tblPrevisualizacionAtencion` con el diagnóstico fila por fila.
* **`tblPrevisualizacionAtencion` (Grilla de Diagnóstico):**
  * *Función Operativa:* Presenta en 8 columnas el resultado de la evaluación:
    - Filas conformes: Fondo verde claro y badge `APTO PARA ATENCIÓN`.
    - Filas con error: Fondo rosado claro, texto rojo y mensaje literal del motivo de rechazo (ej: `MSG-MAS-OCG-024`, `MSG-MAS-OCG-025`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera con migas de pan (`Inicio > Administrativo > Orden de Compra Grupal > Atención Masiva`), selector superior de modalidad, zona drag-and-drop de archivos, panel de métricas con chips de conteo y grilla paginada.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`registrosValidos = signal<FilaAtencionDTO[]>([])`, `resumenCarga = signal<ResumenCargaDTO | null>(null)`).
* **Flujo de Interacción:**
  1. El analista accede a `/solicitudes-oc-grupal/atencion-masiva`.
  2. Selecciona la modalidad (ej. "Creación OC").
  3. Adjunta la plantilla Excel con las liquidaciones de SAP y pulsa "Procesar Archivo".
  4. El backend valida el archivo y responde con la clasificación de filas.
  5. La interfaz renderiza la grilla y actualiza el contador `lblTituloCargaContador` (`Se muestran la cantidad registros a cargar (X de Y)`).
  6. Si existen registros válidos, el sistema habilita el botón de atención masiva (`HU-MAS-086`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-085 @smoke @happy_path @upload
Escenario: Pre-validación exitosa de lote de Creación de OC Grupal 100% válido
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" está autenticado
  Y selecciona la modalidad "Creación OC" en "cboTipoSolicitudAtencion"
  Cuando adjunta un archivo Excel con 25 solicitudes pendientes y sin quiebres
  Y todos los números de OC son unívocos y los costos SAP concuerdan con el margen del 5%
  Y pulsa el botón "btnProcesarArchivoExcel"
  Entonces el sistema procesa el archivo y despliega la grilla "tblPrevisualizacionAtencion"
  Y todas las filas se muestran con badge verde "APTO PARA ATENCIÓN"
  Y el contador "lblTituloCargaContador" indica "Se muestran la cantidad registros a cargar (25 de 25)"

@HU-MAS-085 @negative @tolerance_cost
Escenario: Detección y rechazo de fila con Costo SAP fuera del margen de tolerancia (PEN)
  Dado que el archivo Excel contiene una solicitud en soles con costo web de 10,000.00 PEN
  Y el costo SAP ingresado es de 12,000.00 PEN (discrepancia mayor a 1.00 PEN y al 5%)
  Cuando el analista pulsa "btnProcesarArchivoExcel"
  Entonces el sistema marca dicha fila en color rojo con el mensaje "MSG-MAS-OCG-025"
  Y excluye el registro del lote válido para atención masiva

@HU-MAS-085 @negative @duplicate_oc
Escenario: Detección de Orden de Compra duplicada en base de datos
  Dado que el archivo Excel contiene el número de OC "4500987654"
  Y dicho número de OC ya se encuentra registrado y activo en la entidad "planobra_bolsa"
  Cuando se procesa el archivo
  Entonces el sistema detecta la colisión mediante "RN-MAS-024"
  Y marca la fila observada con el mensaje "MSG-MAS-OCG-024" ("ORDEN COMPRA YA EXISTE EN UN ITEMPLAN GRUPAL.")
  Y mantiene la fila como no apta para atención

@HU-MAS-085 @negative @quiebre_active
Escenario: Detección de solicitud retenida en quiebre presupuestal
  Dado que una de las solicitudes ingresadas en el archivo tiene "flg_quiebre = 1" en base de datos
  Cuando el sistema ejecuta el análisis
  Entonces la fila se resalta en rojo con el comentario "MSG-MAS-OCG-020" ("ITEMPLAN GRUPAL EN QUIEBRE.")
  Y no permite su procesamiento hasta que sea regularizada en la bandeja de quiebres

@HU-MAS-085 @negative @invalid_file
Escenario: Bloqueo de archivo con formato no válido
  Dado que el operador intenta procesar un archivo con extensión ".pdf" o ".csv"
  Cuando lo adjunta en "fupArchivoExcelAtencion"
  Entonces el sistema rechaza la carga de inmediato con la alerta "MSG-MAS-OCG-016"
  Y el botón "btnProcesarArchivoExcel" permanece inhabilitado
```
