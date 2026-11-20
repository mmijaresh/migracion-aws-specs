---
id: "HU-MAS-055"
title: "Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "administrativo"
parent_flow: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-053"
  - "HU-MAS-054"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiOcCre"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_creacion_masivo"
target_architecture:
  frontend: "Angular 18+ (File Uploader / Batch Preview Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-055`  
> **Flujo Origen:** `FLUJO-MAS-ADM-SOL-MAS-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-055` (✅ Entregado)
* **Título de la Historia:** Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla estructurada de creación masiva, cargar un archivo Excel conteniendo una lista de Itemplans, auditar en una grilla de previsualización que las obras se encuentren en estado `PDT. OC` con cotizaciones de mano de obra aprobadas y cobertura presupuestal en sus grafos PEP 1 y PEP 2, y confirmar la generación masiva de solicitudes de creación de Orden de Compra (✅ Entregado)
* **Valor / Beneficio (Para):** Agilizar la emisión contractual por lotes de obras móviles CAPEX hacia la cola financiera de GETEC y SAP ERP, eliminando el registro manual individual obra por obra y garantizando el cumplimiento de las reglas de negocio presupuestales (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:creacion_masiva:write`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/solicitudes-oc-capex/creacion-masiva` protegida con `canActivate: [AuthGuard]`. Componente con selector de archivo drag-and-drop, validación de extensión (`.xlsx`), procesamiento reactivo y botón de confirmación bloqueado hasta completar la validación sin errores fatales.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-capex/creacion-masiva/procesar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:creacion_masiva:write')")`. Procesa el archivo con Apache POI Streaming, ejecuta validaciones transaccionales en batch y persiste registros en `solicitud_orden_compra` (`tipo_solicitud = 1`, `estado = 1: PENDIENTE`) con producto `5000045046` e imputación PEP 1/PEP 2.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos CAPEX de Más Despliegue, cuando las obras culminan la aprobación de su cotización técnica y económica, requieren la emisión de una Orden de Compra formal para que la EECC inicie labores. Esta sub-consola atiende la demanda de canalización masiva de expedientes aptos, agrupando cientos de obras en un único trámite hacia GETEC.
* **Paso previo en la operación:** Despacho desde el Hub de Gestión Masiva de Solicitudes OC CAPEX (`HU-MAS-054`).
* **Paso posterior en la operación:** Recepción y atención de las solicitudes generadas en la bandeja de atención masiva de GETEC (`/upMasiOcMen`) para vinculación de Cestas y OCs desde SAP.
* **Premisas de Estado:** Itemplans en estado `PDT. OC` (`idEstadoPlan = 24`), con PO de mano de obra aprobada, sin solicitudes de compra pendientes previas y con saldo en grafo PEP 1 / PEP 2.
* 🚫 **Fuera de Alcance:**
  * Asignación de números de OC o Cestas de SAP (labor ejecutada por GETEC).
  * Solicitudes de Edición de OC (atendidas en `HU-MAS-056`).
  * Solicitudes de Anulación de OC (atendidas en `HU-MAS-057`).
  * Obras bajo modalidad OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `btn`, `fup`, `tbl`, `bdg`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlCargaMasivaCreacionOc` | Panel Contenedor Principal | **Sí** | Agrupa los componentes de descarga de formato, carga de archivo y grilla previa. | Tarjeta amplia (`mat-card`) con distribución vertical por etapas operativas. | ✅ Entregado |
| `btnDescargarPlantillaCreacion` | Botón de Acción Secundaria | **Sí** | Descarga la plantilla oficial en formato Excel (`plantilla_creacion_oc_capex.xlsx`). Dispara `onClick`. | Genera descarga directa con una sola columna cabecera: `Itemplan`. | ✅ Entregado |
| `fupPlantillaCreacionOc` | Cargador de Archivos (Drag & Drop) | **Sí** | Permite arrastrar o examinar el archivo Excel a procesar. Dispara `change`, `drop`. | Valida extensión obligatoria (`.xlsx`) y tamaño máximo (10 MB). Muestra el nombre y tamaño del archivo cargado. | ✅ Entregado |
| `btnProcesarArchivoCreacion` | Botón de Acción Principal | **Sí** | Envía el archivo al backend para validación técnica y de negocio. Dispara `onClick`. | Se habilita solo cuando existe un archivo válido adjunto. Muestra spinner de procesamiento. | ✅ Entregado |
| `tblPrevisualizacionCreacionOc` | Grilla de Datos (MatTable) | **Sí** | Despliega los resultados de la validación fila por fila. Dispara `pageChange`, `sortChange`. | Presenta 9 columnas: Itemplan, Proyecto, Subproyecto, Costo Cotizado (S/), PEP 1, PEP 2, Estado Plan, Diagnóstico/Validación, Badge Estado. | ✅ Entregado |
| `bdgEstadoValidacionItemplan` | Badge de Estado en Fila | **Sí** | Refleja la aptitud de cada fila para la emisión de la solicitud. | Verde para `APTO` (cumple todas las reglas); Rojo para `NO APTO` (detalle en diagnóstico). | ✅ Entregado |
| `lblResumenLoteCreacion` | Etiqueta Informativa de Resumen | **Sí** | Muestra el balance general del lote: Total Obras, Total Aptas, Total Rechazadas, Monto Acumulado S/. | Se actualiza automáticamente tras la respuesta del parser. | ✅ Entregado |
| `btnConfirmarGeneracionCreacion` | Botón de Acción Transaccional | **Sí** | Dispara la apertura del modal de confirmación para persistir las solicitudes. Dispara `onClick`. | Habilitado solo si existe al menos una obra en estado `APTO`. | ✅ Entregado |
| `btnDescartarLoteCreacion` | Botón de Descarte | **No** | Limpia el archivo cargado y resetea la grilla de previsualización. Dispara `onClick`. | Retorna la vista al estado inicial sin alterar la base de datos. | ✅ Entregado |
| `mdlConfirmacionCreacion` | Diálogo Modal de Confirmación | **Sí** | Solicita confirmación explícita antes de persistir las solicitudes en base de datos. | Bloquea backdrop; despliega mensaje `MSG-MAS-CNF-055` con el conteo de obras a crear. | ✅ Entregado |
| `spnProcesandoLoteCreacion` | Indicador de Progreso | **No** | Se muestra durante el parsing del archivo y la persistencia transaccional. | Overlay modal con spinner y mensaje de espera. | ✅ Entregado |
| `tstResultadoCargaCreacion` | Notificación Toast | **No** | Provee feedback del resultado de la operación batch. | Toast de éxito (`MSG-MAS-SUC-055`) o error en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-001` | Condición de Itemplans para Emisión Masiva de OC | Solo pueden procesarse aquellos Itemplans que cuenten con su cotización de mano de obra formalmente aprobada y se encuentren en estado `PDT. OC` (`idEstadoPlan = 24`). | Validación de Estado / Bloqueante |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda solicitud generada debe imputarse a proyectos de inversión CAPEX con elementos `PEP 1` y `PEP 2` y producto estándar `5000045046` (`config_id_producto_capex`). | Clasificación Presupuestal |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal PEP 1 / PEP 2 | Valida concurrentemente que la suma de los costos cotizados de las obras no supere el saldo disponible en los elementos PEP asociados en SAP ERP. | Control Financiero Bloqueante |
| `RN-MAS-024` | Unicidad de Orden de Compra y Estado de Solicitud | Cada solicitud creada en lote se persiste en la entidad `solicitud_orden_compra` en estado `PENDIENTE` (`estado = 1`, `tipo_solicitud = 1`) y vinculada unívocamente al Itemplan. | Integridad Transaccional |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Prohíbe la emisión de solicitudes para obras registradas sin cotizar o con flujo de estados saltado. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión del scope `mas_despliegue:solicitud_oc_capex:creacion_masiva:write`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-055`  
  *Texto oficial:* `"Se generaron exitosamente {total} solicitudes de creación de OC en estado PENDIENTE."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-GMC-005`: `"El archivo cargado no cumple con el formato estructurado requerido."`
  * `MSG-MAS-ERR-055`: `"El archivo contiene Itemplans no válidos o que no se encuentran en estado PDT. OC con cotización aprobada."`
  * `MSG-MAS-PEP-003`: `"Saldo presupuestal insuficiente en los elementos PEP asociados para autorizar la emisión de OC."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-055`: `"¿Está seguro de generar las solicitudes de creación de OC para los {total_aptos} Itemplans válidos procesados?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarPlantillaCreacion` (Botón de Acción):**
  * *Función Operativa:* Proporciona al usuario la plantilla estándar Excel con cabecera bloqueada `Itemplan`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Descarga inmediata del archivo `.xlsx` sin recargar pantalla.
* **`fupPlantillaCreacionOc` (Cargador de Archivos):**
  * *Función Operativa:* Zona interactiva para soltar o seleccionar el archivo de Itemplans.
  * *Evento / Acción Disparadora:* `change`, `drop`.
  * *Validación y Reglas Asociadas:* Valida tipo MIME de hojas de cálculo y peso $\le 10$ MB.
  * *Feedback Visual:* Icono de Excel, nombre del archivo, tamaño en KB y botón de eliminación rápida.
* **`btnProcesarArchivoCreacion` (Botón de Acción):**
  * *Función Operativa:* Envía el binario al microservicio de parseo y validación de reglas de negocio.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Activa `spnProcesandoLoteCreacion` con texto "Validando Itemplans y disponibilidad presupuestal...".
* **`tblPrevisualizacionCreacionOc` (Grilla de Previsualización):**
  * *Función Operativa:* Presenta la auditoría fila por fila de cada Itemplan evaluado.
  * *Columnas:*
    1. *Itemplan:* Código identificador de la obra.
    2. *Proyecto:* Nombre del macroproyecto CAPEX.
    3. *Subproyecto:* Nombre del subproyecto móvil.
    4. *Costo Cotizado:* Monto en S/ aprobado de la cotización de MO.
    5. *PEP 1:* Código de elemento PEP nivel 1.
    6. *PEP 2:* Código de elemento PEP nivel 2.
    7. *Estado Actual:* Estado del plan (debe ser `PDT. OC`).
    8. *Diagnóstico:* Motivo de rechazo en caso de no aptitud (ej. "Obra sin cotización aprobada", "PEP sin saldo").
    9. *Estado:* Badge verde `APTO` o badge rojo `NO APTO`.
  * *Feedback Visual:* Filas con error resaltadas en fondo rojo suave; paginación interactiva.
* **`btnConfirmarGeneracionCreacion` (Botón de Acción):**
  * *Función Operativa:* Abre el modal de confirmación `mdlConfirmacionCreacion` para registrar formalmente las solicitudes en base de datos.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Permite registrar únicamente las filas marcadas como `APTO`. Si hay filas rechazadas, las excluye del lote informando al operador.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Wizard interactivo de 3 pasos: (1) Carga de Archivo, (2) Auditoría y Previsualización, (3) Confirmación y Persistencia.
* **Manejo de Estado Reactivo:** Store reactivo con Signals para almacenar el archivo, el array de resultados de validación `previewItems = signal<ItemplanValidationResult[]>([])` y métricas consolidadas (`totalAptos = computed(...)`).
* **Flujo de Interacción:**
  1. El gestor accede a `/solicitudes-oc-capex/creacion-masiva`.
  2. Descarga la plantilla estructurada si no la tiene, completa los Itemplans y sube el archivo a `fupPlantillaCreacionOc`.
  3. Pulsa `btnProcesarArchivoCreacion`. El backend valida en batch el estado `PDT. OC`, las cotizaciones aprobadas y el saldo PEP.
  4. La grilla despliega el diagnóstico detallado de cada obra.
  5. El gestor verifica el resumen (ej. 45 obras aptas de 50) y hace clic en `btnConfirmarGeneracionCreacion`.
  6. Se despliega el modal `mdlConfirmacionCreacion` informando que se crearán 45 solicitudes en estado `PENDIENTE`.
  7. Tras confirmar, el sistema persiste las solicitudes con producto `5000045046` y emite toast de éxito `MSG-MAS-SUC-055`, limpiando la vista.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-055 @smoke @happy_path
Escenario: Carga y generación masiva exitosa de solicitudes de Creación de OC CAPEX
  Dado que el gestor con rol "ROLE_GESTOR_MOVIL" y scope "mas_despliegue:solicitud_oc_capex:creacion_masiva:write" está autenticado
  Y dispone de un archivo Excel con 10 Itemplans en estado "PDT. OC" con cotización aprobada y saldo en PEP 1 y PEP 2
  Cuando carga el archivo en "fupPlantillaCreacionOc" y presiona "btnProcesarArchivoCreacion"
  Entonces el sistema valida el lote y despliega las 10 filas en "tblPrevisualizacionCreacionOc" con badge "APTO"
  Y al presionar "btnConfirmarGeneracionCreacion" y aceptar el modal "mdlConfirmacionCreacion"
  Entonces el sistema persiste 10 registros en "solicitud_orden_compra" con estado "PENDIENTE", tipo solicitud 1 y producto "5000045046"
  Y muestra el mensaje de éxito oficial "MSG-MAS-SUC-055"

@HU-MAS-055 @negative @validation
Escenario: Detección y clasificación de Itemplans no aptos en el archivo cargado
  Dado que el archivo Excel contiene 5 Itemplans en estado "PDT. OC" y 2 Itemplans en estado "REGISTRADO" (sin cotización aprobada)
  Cuando el gestor procesa el archivo
  Entonces la grilla marca 5 filas como "APTO" y 2 filas como "NO APTO" con diagnóstico "Estado inválido: se requiere PDT. OC"
  Y el resumen muestra "Aptos: 5 | Rechazados: 2"
  Y permite confirmar la generación exclusivamente para las 5 obras aptas

@HU-MAS-055 @negative @business_rule
Escenario: Bloqueo de creación por insuficiencia presupuestal en grafos PEP
  Dado que el costo acumulado de los Itemplans evaluados supera el saldo presupuestal disponible en el elemento PEP 1 asociado
  Cuando el sistema ejecuta la validación financiera según la regla "RN-MAS-022"
  Entonces marca las filas afectadas con diagnóstico "Saldo PEP insuficiente" y badge "NO APTO"
  Y bloquea la confirmación de dichas solicitudes mostrando la alerta "MSG-MAS-PEP-003"

@HU-MAS-055 @alternative @cancel
Escenario: Descarte del lote procesado sin persistir cambios en base de datos
  Dado que el gestor procesó un archivo y visualiza la grilla de previsualización
  Cuando presiona el botón "btnDescartarLoteCreacion"
  Entonces el sistema limpia el archivo cargado, resetea la grilla "tblPrevisualizacionCreacionOc"
  Y no realiza ninguna modificación en la entidad "solicitud_orden_compra"
```
