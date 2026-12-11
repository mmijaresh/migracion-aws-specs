---
id: "HU-MAS-057"
title: "Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel"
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
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiCreOcAnul"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_anulacion_masivo"
target_architecture:
  frontend: "Angular 18+ (File Uploader / Cancellation Batch Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-057`  
> **Flujo Origen:** `FLUJO-MAS-ADM-SOL-MAS-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-057` (✅ Entregado)
* **Título de la Historia:** Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla estructurada de 2 columnas (`Itemplan`, `Motivo de Anulación`), subir un archivo Excel con solicitudes de desestimación de compra, auditar en una grilla previa que las obras cuenten con órdenes de compra activas susceptibles de baja y justificación obligatoria, y confirmar la generación masiva de solicitudes de Anulación de OC (✅ Entregado)
* **Valor / Beneficio (Para):** Canalizar formalmente ante GETEC y SAP la anulación de posiciones presupuestales no ejecutadas o desestimadas administrativamente, liberando saldos comprometidos en los grafos PEP para su reasignación a otras obras de inversión prioritarias (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:anulacion_masiva:write`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/solicitudes-oc-capex/anulacion-masiva` protegida con `AuthGuard`. Formulario de carga de archivo con validación de obligatoriedad de la columna motivo (mínimo 10 caracteres) y grilla previa con estado de auditoría.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-capex/anulacion-masiva/procesar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:anulacion_masiva:write')")`. Valida que las obras no se encuentren en estado `CERTIFICADO` o canceladas previamente, persistiendo en `solicitud_orden_compra` con `tipo_solicitud = 4` y estado `PENDIENTE`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando un proyecto de despliegue móvil se cancela por desestimación técnica, inviabilidad municipal o replanteo de red, las órdenes de compra emitidas en SAP que no registraron avance físico deben ser anuladas para no retener presupuesto de inversión ocioso. Esta sub-consola atiende la emisión masiva de solicitudes de anulación con sustento administrativo auditado.
* **Paso previo en la operación:** Despacho desde el Hub de Gestión Masiva de Solicitudes OC CAPEX (`HU-MAS-054`).
* **Paso posterior en la operación:** Atención y cierre de anulación por GETEC en SAP ERP, y liberación de compromiso de gasto en el elemento PEP asociado.
* **Premisas de Estado:** Obras con Orden de Compra registrada y no certificada, sin liquidación definitiva en curso.
* 🚫 **Fuera de Alcance:**
  * Anulación física de la orden en SAP (ejecutada por analista GETEC).
  * Solicitudes de creación inicial (`HU-MAS-055`).
  * Solicitudes de adenda de edición (`HU-MAS-056`).
  * Anulaciones de órdenes OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `btn`, `fup`, `tbl`, `bdg`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlCargaMasivaAnulacionOc` | Panel Contenedor Principal | **Sí** | Agrupa los componentes de descarga de plantilla, selector de archivo y previsualización. | Tarjeta amplia (`mat-card`) estructurada por pasos operativos. | ✅ Entregado |
| `btnDescargarPlantillaAnulacion` | Botón de Acción Secundaria | **Sí** | Descarga la plantilla estructurada Excel (`plantilla_anulacion_oc_capex.xlsx`). Dispara `onClick`. | Genera archivo `.xlsx` con 2 columnas: `Itemplan` y `Motivo de Anulación`. | ✅ Entregado |
| `fupPlantillaAnulacionOc` | Cargador de Archivos (Drag & Drop) | **Sí** | Permite soltar o adjuntar el archivo Excel de anulaciones. Dispara `change`, `drop`. | Valida formato `.xlsx` y tamaño máximo (10 MB). | ✅ Entregado |
| `btnProcesarArchivoAnulacion` | Botón de Acción Principal | **Sí** | Envía el archivo para la validación de estados y motivos de anulación. Dispara `onClick`. | Habilitado solo con archivo adjunto; activa spinner de análisis. | ✅ Entregado |
| `tblPrevisualizacionAnulacionOc` | Grilla de Datos (MatTable) | **Sí** | Despliega los resultados de la validación fila por fila. Dispara `pageChange`, `sortChange`. | Presenta 9 columnas: Itemplan, Proyecto, Subproyecto, Orden Compra, Monto OC (S/), Motivo Anulación, Estado Plan, Diagnóstico, Badge Estado. | ✅ Entregado |
| `lblMotivoAnulacionFila` | Etiqueta en Fila | **Sí** | Muestra el texto justificativo de la anulación reportado en el Excel. | Recorte con elipsis y tooltip completo al pasar el cursor; valida longitud $\ge 10$ caracteres. | ✅ Entregado |
| `bdgEstadoValidacionAnulacion` | Badge de Estado en Fila | **Sí** | Indica la viabilidad técnica para generar la solicitud de anulación. | Verde para `APTO`; Rojo para `NO APTO` (detalle en diagnóstico). | ✅ Entregado |
| `lblResumenLoteAnulacion` | Etiqueta Informativa de Resumen | **Sí** | Muestra el resumen consolidado: Total Obras, Total Aptas, Total Rechazadas, Monto a Liberar S/. | Se actualiza en tiempo real al finalizar el análisis. | ✅ Entregado |
| `btnConfirmarGeneracionAnulacion` | Botón de Acción Transaccional | **Sí** | Abre el diálogo modal para persistir las solicitudes de anulación. Dispara `onClick`. | Habilitado solo si existe al menos una obra en estado `APTO`. | ✅ Entregado |
| `btnDescartarLoteAnulacion` | Botón de Descarte | **No** | Restablece la interfaz y descarta el archivo cargado. Dispara `onClick`. | Limpia archivo y grilla sin impacto en la base de datos. | ✅ Entregado |
| `mdlConfirmacionAnulacion` | Diálogo Modal de Confirmación | **Sí** | Solicita confirmación explícita antes de persistir las solicitudes de anulación. | Muestra el recuento de obras a anular y el monto financiero a liberar en PEP. | ✅ Entregado |
| `spnProcesandoLoteAnulacion` | Indicador de Progreso | **No** | Visualiza el estado de procesamiento del lote de anulaciones. | Overlay modal con spinner de carga. | ✅ Entregado |
| `tstResultadoCargaAnulacion` | Notificación Toast | **No** | Emite notificaciones emergentes de resultado. | Toast informativo de éxito (`MSG-MAS-SUC-057`) o advertencia. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Las solicitudes de anulación procesadas corresponden a proyectos de inversión CAPEX vinculados a elementos `PEP 1` y `PEP 2`. La anulación gestiona el descompromiso contable de fondos. | Clasificación Presupuestal |
| `RN-MAS-024` | Unicidad de Orden de Compra y Estado de Solicitud | Toda anulación aprobada en lote se persiste en `solicitud_orden_compra` con `tipo_solicitud = 4` en estado inicial `PENDIENTE` (`estado = 1`), preservando la trazabilidad de auditoría. | Integridad Transaccional |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Se prohíbe generar solicitudes de anulación directa para obras en estado `CERTIFICADO` o que no cuenten con una orden de compra activa previa. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:solicitud_oc_capex:anulacion_masiva:write`. | Control de Acceso y Seguridad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-057`  
  *Texto oficial:* `"Se generaron exitosamente {total} solicitudes de anulación de OC en estado PENDIENTE."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-GMC-005`: `"El archivo cargado no cumple con el formato estructurado requerido."`
  * `MSG-MAS-ERR-057`: `"El archivo contiene Itemplans no válidos o filas sin motivo de anulación justificado."`
  * `MSG-MAS-ERR-058`: `"La obra {itemplan} se encuentra en estado CERTIFICADO y no admite anulación masiva directa."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-057`: `"¿Está seguro de generar las solicitudes de anulación de OC para las {total_aptas} obras válidas procesadas?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarPlantillaAnulacion` (Botón de Acción):**
  * *Función Operativa:* Provee la plantilla Excel estándar con columnas `Itemplan` y `Motivo de Anulación`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Descarga inmediata del archivo `.xlsx`.
* **`fupPlantillaAnulacionOc` (Cargador de Archivos):**
  * *Función Operativa:* Área para arrastrar o seleccionar el archivo de solicitudes de baja.
  * *Evento / Acción Disparadora:* `change`, `drop`.
  * *Validación y Reglas Asociadas:* Valida tipo MIME, extensión `.xlsx` y no duplicidad de filas.
  * *Feedback Visual:* Visualización del archivo cargado con opción de remoción rápida.
* **`tblPrevisualizacionAnulacionOc` (Grilla de Previsualización):**
  * *Función Operativa:* Audita fila por fila la factibilidad de la anulación y el motivo declarado.
  * *Columnas:*
    1. *Itemplan:* Código identificador de la obra.
    2. *Proyecto / Subproyecto:* Jerarquía de la obra móvil.
    3. *Orden Compra:* Número de OC registrada a anular.
    4. *Monto OC (S/):* Importe financiero que será liberado.
    5. *Motivo Anulación:* Justificación administrativa ingresada por el gestor.
    6. *Estado Plan:* Estado operativo actual del Itemplan.
    7. *Diagnóstico:* Motivo de rechazo si aplica (ej. "Obra sin OC asignada", "Motivo demasiado breve", "Obra certificada").
    8. *Estado:* Badge verde `APTO` o badge rojo `NO APTO`.
  * *Feedback Visual:* Resaltado semántico por estado y paginador integrado.
* **`btnConfirmarGeneracionAnulacion` (Botón de Acción):**
  * *Función Operativa:* Abre el modal `mdlConfirmacionAnulacion` para enviar las solicitudes de tipo 4.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Permite procesar lotes mixtos, excluyendo automáticamente las filas rechazadas.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diseño reactivo de 3 fases: Selección de Plantilla / Carga, Previsualización y Auditoría de Motivos, y Confirmación Transaccional con Resumen de Liberación.
* **Manejo de Estado Reactivo:** Gestión de estado con Signals para cómputo de métricas en caliente (`montoLiberarTotal = computed(...)`) y validación de formulario.
* **Flujo de Interacción:**
  1. El gestor accede a `/solicitudes-oc-capex/anulacion-masiva`.
  2. Descarga la plantilla, ingresa los Itemplans y describe el motivo de baja.
  3. Carga el archivo en `fupPlantillaAnulacionOc` y pulsa `btnProcesarArchivoAnulacion`.
  4. El backend valida que las obras no estén certificadas y que el motivo cuente con al menos 10 caracteres.
  5. La grilla muestra las obras aptas y el monto de dinero que se liberará al concretarse la anulación en SAP.
  6. El gestor presiona `btnConfirmarGeneracionAnulacion`.
  7. Se abre el diálogo modal `mdlConfirmacionAnulacion` detallando el monto total y cantidad de obras. Al confirmar, se crean las solicitudes de tipo 4 en estado `PENDIENTE` y se muestra el toast de éxito `MSG-MAS-SUC-057`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-057 @smoke @happy_path
Escenario: Carga y generación masiva exitosa de solicitudes de Anulación de OC CAPEX
  Dado que el gestor con rol "ROLE_GESTOR_MOVIL" y scope "mas_despliegue:solicitud_oc_capex:anulacion_masiva:write" está autenticado
  Y dispone de un archivo Excel con 3 Itemplans con OC activa y motivos válidos (>= 10 caracteres)
  Cuando sube el archivo a "fupPlantillaAnulacionOc" y presiona "btnProcesarArchivoAnulacion"
  Entonces el sistema valida el lote y despliega las 3 filas en "tblPrevisualizacionAnulacionOc" con badge "APTO"
  Y al hacer clic en "btnConfirmarGeneracionAnulacion" y aceptar el modal "mdlConfirmacionAnulacion"
  Entonces se persisten 3 registros en "solicitud_orden_compra" con tipo de solicitud 4 (Anulación) en estado "PENDIENTE"
  Y muestra el mensaje de confirmación oficial "MSG-MAS-SUC-057"

@HU-MAS-057 @negative @validation
Escenario: Rechazo de fila por motivo de anulación vacío o insuficiente
  Dado que una fila del archivo Excel presenta un motivo de anulación en blanco o con menos de 10 caracteres
  Cuando el sistema ejecuta el procesamiento del archivo
  Entonces clasifica dicha fila con badge "NO APTO" y diagnóstico "Motivo de anulación obligatorio (mínimo 10 caracteres)"
  Y bloquea la confirmación de dicha fila emitiendo la alerta "MSG-MAS-ERR-057"

@HU-MAS-057 @negative @business_rule
Escenario: Bloqueo de anulación para obra en estado CERTIFICADO
  Dado que una fila del archivo corresponde a un Itemplan que ya transicionó a estado "CERTIFICADO"
  Cuando el sistema valida el estado según la regla "RN-GLO-001"
  Entonces marca la fila con badge "NO APTO" y diagnóstico "Obra ya certificada: no admite anulación masiva"
  Y muestra la alerta oficial "MSG-MAS-ERR-058"

@HU-MAS-057 @alternative @cancel
Escenario: Descarte del lote de anulaciones sin persistir cambios
  Dado que el usuario procesó el archivo y visualiza la grilla de previsualización
  Cuando hace clic en el botón "btnDescartarLoteAnulacion"
  Entonces el sistema resetea la pantalla y no persiste ninguna solicitud de anulación
```
