---
id: "HU-MAS-056"
title: "Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel"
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
  - "RN-MAS-006"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiCreOcEdi"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_edicion_masivo"
target_architecture:
  frontend: "Angular 18+ (File Uploader / Adendas Preview Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-056`  
> **Flujo Origen:** `FLUJO-MAS-ADM-SOL-MAS-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-056` (✅ Entregado)
* **Título de la Historia:** Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla estructurada de 2 columnas (`Itemplan`, `Costo Solicitud`), subir un archivo Excel conteniendo adendas presupuestales de obras CAPEX liquidadas, auditar en una grilla de previsualización que las obras registren variación de costo válida (`flg_solicitud_edic = 1`) con respaldo presupuestal en sus grafos PEP, y confirmar la generación masiva de solicitudes de Edición de OC (✅ Entregado)
* **Valor / Beneficio (Para):** Regularizar oportunamente ante SAP ERP las ampliaciones económicas derivadas de partidas adicionales ejecutadas en campo, permitiendo que las órdenes de compra reflejen el valor real liquidado antes de proceder a la firma de actas de certificación (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:edicion_masiva:write`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/solicitudes-oc-capex/edicion-masiva` protegida por `AuthGuard`. Formulario de carga de archivo con parseo en cliente de formato numérico de dos decimales para la columna `Costo Solicitud`. Grilla reactiva con cálculo en tiempo real de la variación diferencial ($\Delta = \text{Costo Solicitado} - \text{Costo Inicial OC}$).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-capex/edicion-masiva/procesar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:edicion_masiva:write')")`. Valida que las obras se encuentren en estados terminales (`PRE-LIQUIDADO` / `TERMINADO`), que la variación cuente con cobertura en `sap_detalle` (PEP 1 / PEP 2) y persiste en `solicitud_orden_compra` con `tipo_solicitud = 2` y estado `PENDIENTE`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Durante la ejecución física de obras móviles de Planta Interna y PIN, frecuentemente se suscitan imprevistos técnicos o replanteos que demandan partidas extraordinarias. Al liquidarse la obra, si el costo final difiere de la OC original, la normativa de Telefónica exige la emisión de una Adenda de Edición de OC para regularizar el compromiso de gasto ante SAP antes de autorizar el pago.
* **Paso previo en la operación:** Despacho desde el Hub de Gestión Masiva de Solicitudes OC CAPEX (`HU-MAS-054`) o liquidación aprobada en `Bandeja Validación`.
* **Paso posterior en la operación:** Atención de las solicitudes de adenda por GETEC en `/upMasiCreOcEdi` y actualización de la OC en SAP, habilitando el paso a certificación (`RN-MAS-008`).
* **Premisas de Estado:** Obras con Orden de Compra inicial atendida, liquidación registrada y validada, y costo liquidado distinto del monto de creación de la OC (`flg_solicitud_edic = 1`).
* 🚫 **Fuera de Alcance:**
  * Emisión de solicitudes de creación inicial (cubierto en `HU-MAS-055`).
  * Solicitudes de anulación (cubierto en `HU-MAS-057`).
  * Aprobación de actas de certificación (gobernado por la bandeja de firmas digitales).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `btn`, `fup`, `tbl`, `bdg`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlCargaMasivaEdicionOc` | Panel Contenedor Principal | **Sí** | Agrupa las áreas de descarga de formato, carga de archivo de adendas y grilla previa. | Tarjeta amplia (`mat-card`) estructurada por pasos de ejecución. | ✅ Entregado |
| `btnDescargarPlantillaEdicion` | Botón de Acción Secundaria | **Sí** | Descarga la plantilla oficial en formato Excel (`plantilla_edicion_oc_capex.xlsx`). Dispara `onClick`. | Descarga archivo `.xlsx` estructurado con 2 columnas: `Itemplan` y `Costo Solicitud`. | ✅ Entregado |
| `fupPlantillaEdicionOc` | Cargador de Archivos (Drag & Drop) | **Sí** | Permite arrastrar o seleccionar el archivo de adendas de edición. Dispara `change`, `drop`. | Valida formato `.xlsx` y peso máximo de 10 MB. | ✅ Entregado |
| `btnProcesarArchivoEdicion` | Botón de Acción Principal | **Sí** | Envía el archivo para la validación de montos, diferencias y saldo PEP. Dispara `onClick`. | Habilitado al adjuntar un archivo válido; activa spinner durante el análisis. | ✅ Entregado |
| `tblPrevisualizacionEdicionOc` | Grilla de Datos (MatTable) | **Sí** | Despliega los resultados de la validación fila por fila. Dispara `pageChange`, `sortChange`. | Presenta 9 columnas: Itemplan, Costo Original OC, Nuevo Costo Solicitado, Diferencia ($\Delta$), PEP 1, PEP 2, Estado Plan, Diagnóstico, Badge Estado. | ✅ Entregado |
| `lblDiferenciaCostoAdenda` | Etiqueta en Fila | **Sí** | Muestra el monto neto incremental a adendar ($\text{Costo Solicitud} - \text{Costo Original}$). | Formato numérico de moneda (`S/ #,##0.00`); resaltado en azul si positivo, rojo si negativo. | ✅ Entregado |
| `bdgEstadoValidacionAdenda` | Badge de Estado en Fila | **Sí** | Indica si la fila cumple las reglas para registrar la adenda de edición. | Verde para `APTO`; Rojo para `NO APTO` (con tooltip explicativo del error). | ✅ Entregado |
| `lblResumenLoteEdicion` | Etiqueta Informativa de Resumen | **Sí** | Muestra el resumen del lote: Total Adendas, Total Aptas, Total Rechazadas, Incremento Neto Total S/. | Se computa reactivamente al culminar el procesamiento. | ✅ Entregado |
| `btnConfirmarGeneracionEdicion` | Botón de Acción Transaccional | **Sí** | Abre el diálogo de confirmación para persistir las adendas de edición. Dispara `onClick`. | Habilitado solo si existe al menos una adenda en estado `APTO`. | ✅ Entregado |
| `btnDescartarLoteEdicion` | Botón de Descarte | **No** | Cancela el procesamiento y restablece la interfaz. Dispara `onClick`. | Limpia archivo y grilla sin impacto en la base de datos. | ✅ Entregado |
| `mdlConfirmacionEdicion` | Diálogo Modal de Confirmación | **Sí** | Solicita confirmación explícita antes de persistir las adendas en base de datos. | Muestra el recuento de adendas aptas y el incremento presupuestal consolidado. | ✅ Entregado |
| `spnProcesandoLoteEdicion` | Indicador de Progreso | **No** | Se despliega durante la validación del archivo y la persistencia de adendas. | Overlay modal con spinner y mensaje de espera. | ✅ Entregado |
| `tstResultadoCargaEdicion` | Notificación Toast | **No** | Emite notificaciones de éxito o error al finalizar la transacción batch. | Toast de alerta en pantalla superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-006` | Disparo Condicional de Solicitud de Edición de OC | Solo se admiten obras en estados avanzados (`PRE-LIQUIDADO` o `TERMINADO`) donde el nuevo costo solicitado difiera del costo inicial de la orden de compra (`Monto Liquidado != Monto Creación OC`). | Regla Financiera / Bloqueante |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda adenda generada debe imputarse a proyectos de inversión CAPEX vinculados a sus respectivos grafos `PEP 1` y `PEP 2`. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal PEP 1 / PEP 2 | La diferencia positiva de costo ($\Delta > 0$) no debe sobrepasar el saldo disponible del elemento PEP en SAP ERP (`sap_detalle`). Si falta saldo, la adenda es rechazada o marcada para quiebre. | Control Financiero Bloqueante |
| `RN-MAS-024` | Unicidad de Orden de Compra y Estado de Solicitud | Cada adenda procesada se persiste en `solicitud_orden_compra` con `tipo_solicitud = 2` en estado inicial `PENDIENTE` (`estado = 1`). | Integridad Transaccional |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Prohíbe generar solicitudes de edición para obras en etapas tempranas que aún no cuenten con OC previa atendida. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión del scope `mas_despliegue:solicitud_oc_capex:edicion_masiva:write`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-056`  
  *Texto oficial:* `"Se generaron exitosamente {total} solicitudes de adenda de edición de OC en estado PENDIENTE."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-GMC-005`: `"El archivo cargado no cumple con el formato estructurado requerido."`
  * `MSG-MAS-ERR-056`: `"El archivo contiene inconsistencias en los costos ingresados o Itemplans no aptos para edición de OC."`
  * `MSG-MAS-PEP-004`: `"El incremento solicitado supera el saldo disponible del elemento PEP en SAP."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-056`: `"¿Está seguro de generar las solicitudes de edición de OC (adendas) para las {total_aptas} obras válidas procesadas?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarPlantillaEdicion` (Botón de Acción):**
  * *Función Operativa:* Descarga el archivo de plantilla `.xlsx` con las cabeceras requeridas: `Itemplan` y `Costo Solicitud`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Descarga directa e inmediata en el navegador.
* **`fupPlantillaEdicionOc` (Cargador de Archivos):**
  * *Función Operativa:* Recibe el archivo de adendas para su análisis.
  * *Evento / Acción Disparadora:* `change`, `drop`.
  * *Validación y Reglas Asociadas:* Valida estructura de 2 columnas y tipos de datos numéricos con 2 decimales para la columna de costo.
  * *Feedback Visual:* Muestra tarjeta con icono de archivo, tamaño y estado listo para procesar.
* **`tblPrevisualizacionEdicionOc` (Grilla de Previsualización):**
  * *Función Operativa:* Permite auditar el impacto presupuestal de cada adenda antes de su envío a SAP.
  * *Columnas:*
    1. *Itemplan:* Identificador de la obra.
    2. *Costo Original OC:* Monto con el que se emitió la creación de OC inicial.
    3. *Nuevo Costo Solicitado:* Valor extraído de la columna `Costo Solicitud`.
    4. *Diferencia ($\Delta$):* Variación neta calculada en pantalla.
    5. *PEP 1 / PEP 2:* Elementos contables asignados a la obra.
    6. *Estado Plan:* Estado actual del Itemplan.
    7. *Diagnóstico:* Motivo de no aptitud (ej. "Obra sin OC previa", "Costo idéntico al original", "PEP sin saldo").
    8. *Estado:* Badge verde `APTO` o badge rojo `NO APTO`.
  * *Feedback Visual:* Resaltado diferencial de costos y paginación reactiva.
* **`btnConfirmarGeneracionEdicion` (Botón de Acción):**
  * *Función Operativa:* Abre el modal `mdlConfirmacionEdicion` para formalizar las adendas.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Excluye automáticamente las filas observadas y persiste únicamente los registros válidos.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Interfaz organizada en 3 bloques secuenciales: Descarga/Carga de Plantilla, Cuadro Resumen e Inspección de Adendas, y Confirmación Transaccional.
* **Manejo de Estado Reactivo:** Señales de Angular (`Signals`) para gestionar el estado del lote (`adendasList = signal<AdendaItem[]>([])`), cómputo reactivo de la variación total acumulada y control de deshabilitación del botón de envío.
* **Flujo de Interacción:**
  1. El gestor accede a `/solicitudes-oc-capex/edicion-masiva`.
  2. Descarga la plantilla estructurada, ingresa los Itemplans y los nuevos costos solicitados.
  3. Carga el archivo en `fupPlantillaEdicionOc` y presiona `btnProcesarArchivoEdicion`.
  4. El backend valida contra la base de datos la existencia de OC previa, el estado liquidado y la suficiencia de saldo en el PEP.
  5. La grilla muestra la comparación de costos ($C_{\text{original}}$ vs $C_{\text{nuevo}}$) y la diferencia neta.
  6. El gestor verifica el resumen consolidado y pulsa `btnConfirmarGeneracionEdicion`.
  7. El modal `mdlConfirmacionEdicion` solicita confirmación con el importe total del incremento. Al aceptar, se crean las solicitudes de tipo 2 en estado `PENDIENTE` y se muestra el toast de éxito `MSG-MAS-SUC-056`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-056 @smoke @happy_path
Escenario: Carga y generación masiva exitosa de adendas de Edición de OC CAPEX
  Dado que el gestor con rol "ROLE_GESTOR_MOVIL" y scope "mas_despliegue:solicitud_oc_capex:edicion_masiva:write" está autenticado
  Y dispone de un archivo Excel con 5 Itemplans liquidados cuyo nuevo costo supera al costo inicial de la OC y cuenta con saldo PEP
  Cuando carga el archivo en "fupPlantillaEdicionOc" y hace clic en "btnProcesarArchivoEdicion"
  Entonces el sistema valida el archivo y muestra las 5 filas en "tblPrevisualizacionEdicionOc" con badge "APTO"
  Y calcula en pantalla la variación diferencial de cada obra
  Y al confirmar en el modal "mdlConfirmacionEdicion"
  Entonces se persisten 5 registros en "solicitud_orden_compra" con tipo de solicitud 2 (Edición) en estado "PENDIENTE"
  Y despliega la confirmación oficial "MSG-MAS-SUC-056"

@HU-MAS-056 @negative @business_rule
Escenario: Rechazo de obras cuyo nuevo costo es idéntico al costo original de la OC
  Dado que una fila del archivo Excel presenta un "Costo Solicitud" exactamente igual al monto de creación inicial de la OC
  Cuando el sistema evalúa la regla "RN-MAS-006"
  Entonces clasifica dicha fila con badge "NO APTO" y diagnóstico "Sin variación de costo: no requiere adenda de edición"
  Y no incluye la fila en el total de solicitudes a persistir

@HU-MAS-056 @negative @budget
Escenario: Detección de incremento de costo sin cobertura en saldo PEP
  Dado que una fila del archivo solicita un incremento de S/ 15,000.00 pero el saldo disponible en PEP 1 es de solo S/ 8,000.00
  Cuando el sistema ejecuta la validación financiera de disponibilidad presupuestal según "RN-MAS-022"
  Entonces marca la fila con badge "NO APTO" y diagnóstico "Saldo insuficiente en PEP 1 para cubrir incremento"
  Y emite la advertencia "MSG-MAS-PEP-004"

@HU-MAS-056 @alternative @cancel
Escenario: Descarte del lote de adendas procesado sin impacto en base de datos
  Dado que el usuario visualiza los resultados del análisis en "tblPrevisualizacionEdicionOc"
  Cuando hace clic en el botón "btnDescartarLoteEdicion"
  Entonces el sistema limpia el cargador y la grilla de previsualización
  Y no se registra ninguna adenda en la base de datos
```
