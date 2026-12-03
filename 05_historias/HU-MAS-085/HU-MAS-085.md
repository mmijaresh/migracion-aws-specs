---
id: "HU-MAS-085"
title: "Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
  - "HU-MAS-047"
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
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads / Apache POI Streaming)"
status: Validado_Funcional
priority: "High"
estimate_story_points: 8.00
effort_hours:
  frontend: 12.00
  qa: 2.00
  backend: 6.00
  total: 28.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-085: Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización del módulo de **Consola y Pre-validación Multicriterio de Carga Batch para Solicitudes de Orden de Compra Grupal (Bolsa Móvil)** (módulo legacy `SolicitudOcBolsa/atencionMasiva`, acción `/SolicitudOcBolsa/procesarFile`, permiso DB 452). Permite al analista de GETEC (Finanzas / Gestión Económica) seleccionar la modalidad de atención (Creación, Edición o Anulación), cargar en bloque un archivo Excel de liquidaciones emitidas por SAP ERP y pre-validar en tiempo real las reglas financieras críticas: márgenes de tolerancia de costo ($\le 1.00$ PEN / 5% en PEN y exención en USD según `RN-MAS-023`), estado de solicitudes pendientes, ausencia de quiebres (`flg_quiebre = 0`) y estricta unicidad global de la Orden de Compra (`RN-MAS-024`), visualizando en una grilla interactiva el diagnóstico fila por fila antes de cualquier persistencia definitiva (`RN-GLO-001`).

```mermaid
flowchart LR
    subgraph S1 ["1. Selección y Carga"]
        A["Selector Modalidad<br>cboTipoSolicitudAtencion (1, 2, 4)"] --> B["Carga Archivo Excel<br>fupArchivoExcelAtencion (.xlsx)"]
        B --> C["Pre-validación Batch<br>POST /atencion-masiva/pre-validar"]
    end
    subgraph S2 ["2. Motor de Validación POI"]
        C --> D["Valida 14 caracteres Solicitud<br>Estado PENDIENTE y flg_quiebre = 0"]
        D --> E["Valida Unicidad OC y Cesta<br>RN-MAS-024 (planobra_bolsa)"]
        E --> F["Valida Tolerancia Costo SAP<br>RN-MAS-023 (1 PEN / 5% o USD)"]
    end
    subgraph S3 ["3. Diagnóstico y Observabilidad"]
        F --> G["tblPrevisualizacionAtencion<br>Verde: APTO / Rojo: Observado"]
        G --> H["pnlResumenValidacionLote<br>Contador: 'X de Y registros listos'"]
        H --> I["Habilita Paso a HU-MAS-086<br>(Liquidación Transaccional)"]
    end
```

---

## 2. Especificación Funcional de Alto Nivel y Alcance

* **Como:** Analista GETEC (Finanzas / Gestión Económica).
* **Quiero:** Cargar en bloque un archivo Excel de liquidación SAP para solicitudes de compra en modalidad bolsa (grupal), seleccionando la tipología operativa (Creación, Edición o Anulación), pre-validando en tiempo real las reglas financieras de margen de tolerancia, estado de solicitudes, ausencia de quiebres y unicidad de la OC, y visualizando en una grilla interactiva el diagnóstico fila por fila.
* **Para:** Detectar de manera anticipada inconsistencias presupuestales, duplicidades de orden de compra o solicitudes no aptas antes de cualquier persistencia en base de datos, garantizando una ingesta masiva limpia y segura de fondos de inversión y gasto corriente.

### Matriz de Controles y Acciones UI (Estándar Canónico)

| Identificador Control | Tipo de Control UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento Reactivo y Validación (Angular 18+) |
|---|---|:---:|---|---|
| `pnlAtencionMasivaGrupal` | Panel Contenedor | Sí | Contenedor principal de la consola de atención masiva. | Layout con elevación y flujo visual secuencial en 2 fases. |
| `cboTipoSolicitudAtencion` | Selector Dropdown | Sí | Define la modalidad de atención batch. Dispara `selectionChange`. | Opciones: `1: Creación OC`, `2: Edición OC`, `4: Anulación OC` (`MSG-MAS-OCG-004`). |
| `fupArchivoExcelAtencion` | Control Carga Archivo | Sí | Zona drag-and-drop y explorador de archivos. Dispara `change`/`drop`. | Valida extensiones `.xlsx`/`.xls` y tamaño hasta 15 MB. Alerta `MSG-MAS-OCG-016`. |
| `lblNombreArchivoExcel` | Etiqueta Informativa | No | Exhibe el nombre y tamaño del archivo adjunto. | Badge con icono de Excel y acción para remover archivo. |
| `btnProcesarArchivoExcel` | Botón Acción Principal | Sí | Dispara el análisis y pre-validación del archivo. Dispara `onClick`. | Activa micro-spinner de progreso; bloquea inputs durante el análisis. |
| `pnlResumenValidacionLote` | Panel de Métricas / KPI | No | Despliega contadores analíticos del lote analizado. | Chips dinámicos: Total leídos, Registros Válidos (verde), Rechazados (rojo). |
| `lblTituloCargaContador` | Etiqueta de Resumen | No | Sintetiza el avance: *"Se muestran la cantidad registros a cargar (X de Y)"*. | Tipografía destacada en negrita en cabecera de grilla. |
| `tblPrevisualizacionAtencion`| Grilla de Datos | Sí | Grilla de diagnóstico detallado fila por fila. | Grilla paginada con fondos condicionales: verde (apto) o rosado/rojo (rechazado). |
| `lblObservacionValidacionBadge`| Badge en Fila | Sí | Distintivo visual del estado de validación. | `APTO PARA ATENCIÓN` (verde) o motivo de rechazo en rojo. |
| `btnContinuarLiquidacion` | Botón Acción Siguiente | Sí | Enruta hacia la liquidación transaccional (`HU-MAS-086`). | Deshabilitado si existen 0 registros válidos en la pre-validación. |
| `spnProcesandoArchivo` | Indicador Progreso | No | Visualiza estado de procesamiento batch sincrónico/asincrónico. | Spinner de alta visibilidad durante el análisis en servidor. |
| `tstNotificacionAtencion` | Notificación Toast | No | Mensaje flotante de resultado o advertencia operativa. | Notificación temporal en esquina superior derecha. |

---

## 3. Criterios de Aceptación (Gherkin BDD)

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
```

---

## 4. Arquitectura de Integración y Servicios To-Be

* **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084).
* **Contratos REST:**
  * `POST /api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/pre-validar`: Consume multipart/form-data (`file`, `tipoSolicitud`), ejecuta parseo streaming SAX con Apache POI, valida reglas financieras y de unicidad, y devuelve diagnóstico estructurado en JSON.
* **Seguridad y Autorización:**
  * Scope: `mas_despliegue:solicitud_oc_grupal:atencion_masiva:import` (Permiso DB 452).
  * Roles RBAC: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Persistencia y Entidad BD:** Lecturas no bloqueantes sobre `certificacion_compras.solicitud_oc_bolsa` y `planobra_bolsa` en Amazon Aurora PostgreSQL con índices de unicidad sobre `orden_compra`.

---

## 5. Matriz de Trazabilidad y Dependencias

| Código Requerimiento | Descripción | Tipo | Estado | Dependencia |
|---|---|:---:|:---:|---|
| `HU-MAS-043` | Bandeja de Órdenes de Compra CAPEX y Solicitudes | Prerrequisito | Formalizada | Origen de las solicitudes de bolsa creadas. |
| `HU-MAS-047` | Gestión de Órdenes de Compra y Bolsas Móviles | Prerrequisito | Formalizada | Define la estructura de bolsas grupales. |
| `HU-MAS-085` | Consola y Pre-validación Multicriterio de Carga Batch vía Excel | Actual | **Generated** | Ingesta y pre-validación no destructiva. |
| `HU-MAS-086` | Liquidación Transaccional Batch de Solicitudes y Conciliación SAP | Sucesora | Draft | Persistencia transaccional de las filas aprobadas. |
| `HU-MAS-087` | Despacho y Activación Masiva Fast-Track de Obras Hijas | Sucesora | Draft | Promoción de obras hijas a estado EN OBRA. |

