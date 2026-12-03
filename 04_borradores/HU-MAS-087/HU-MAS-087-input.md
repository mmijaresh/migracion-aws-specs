---
id: "HU-MAS-087"
title: "Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (RN-MAS-021)"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-086"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/atencionMasiva"
  permission_db_id: 452
  endpoint: "C_atencion_solicitud_oc_bolsa::procesarHijosBolsa"
target_architecture:
  frontend: "Angular 18+ (Progress Stepper / Fast-Track Audit Badge in Child Work Orders)"
  backend: "Genesis / Spring Boot 3 (Domain Service / Batch Pipeline / Kafka Events)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-087`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-087` (✅ Entregado)
* **Título de la Historia:** Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (`RN-MAS-021`) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras - Despacho Automático de Obras (✅ Entregado)
* **Rol de Usuario (Como):** Sistema Orquestador HubLean (Automático) / Analista GETEC / Gestor Integratel (✅ Entregado)
* **Acción / Necesidad (Quiero):** Despachar y promover de forma automática y masiva hacia el estado `EN OBRA` (`idEstadoPlan = 3`) a todas las obras hijas vinculadas a una bolsa de compras cuya solicitud de Creación OC haya sido liquidada (`tipoSol = 1`), heredando la Cesta y Orden de Compra de la bolsa, generando sus correlativos de solicitud hijo e imputando la estructura financiera CAPEX (PEP 2) u OPEX (CECO, Cuenta, Área Funcional, Línea OPEX y derivación de ID Producto) (✅ Entregado)
* **Valor / Beneficio (Para):** Eliminar por completo el cuello de botella burocrático de gestionar solicitudes de compra unitarias para cientos de obras secundarias cotizadas, acelerando drásticamente el inicio físico de construcción en campo mediante el bypass normativo del estado `PDT. OC` (`RN-MAS-021`) (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Ejecución y Auditoría Fast-Track:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`, `ROLE_SISTEMA_ORQUESTADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:fast_track`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Panel de resultados post-atención (`pnlResultadoFastTrack`) con resumen analítico y grilla de auditoría que visualiza las obras hijas despachadas, su estado final `EN OBRA` y los atributos contractuales heredados.
* **Comportamiento en Backend (Spring Boot 3):** Servicio de dominio transaccional `FastTrackOrchestrationService` invocado tras la liquidación de la bolsa (`HU-MAS-086`). Recupera las obras hijas en `EN APROBACIÓN` vinculadas al `itemplan_bolsa`, genera el código secuencial hijo (`getNextCodSolicitud()`), actualiza `planobra` promoviendo a `idEstadoPlan = 3`, inserta en `solicitud_orden_compra` en estado `ATENDIDO` (2), crea el enlace en `itemplan_x_solicitud_oc`, imputa la estructura financiera según `tipo_presupuesto` (CAPEX: PEP 2 / OPEX: CECO, Cuenta, Área Funcional, Línea OPEX y deriva ID Producto vía `cuenta_x_producto` si contrato marco es TDP), y emite eventos Kafka `obra.fasttrack.despachada` para observabilidad.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La razón de ser de la modalidad de Bolsa de Compras (Itemplan Grupal) es agrupar decenas o cientos de obras de telecomunicaciones bajo un solo techo de compra en SAP. Sin el mecanismo Fast-Track, los gestores tendrían que esperar la tramitación individual de cada orden de compra. Esta regla medular (`RN-MAS-021`) resuelve de forma automática y simultánea la habilitación de todas las obras hijas en un solo instante.
* **Paso previo en la operación:** Liquidación atómica y confirmación de atención de la bolsa en modalidad Creación OC (`HU-MAS-086`).
* **Paso posterior en la operación:** Ejecución física de obra en campo por parte de las contratistas y reporte de avance en módulos de certificación.
* **Premisas de Estado:** Las obras hijas deben pertenecer a la bolsa y encontrarse en estado 2 (`EN APROBACIÓN`).
* 🚫 **Fuera de Alcance:**
  * Tramitación de bolsas en modalidad Edición o Anulación (Fast-Track aplica exclusivamente a Creación `tipoSol = 1`).
  * Obras hijas que no cuenten con cotización aprobada.
  * Obras gestionadas bajo modalidad de compra individual unitaria.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlResultadoFastTrack` | Panel Contenedor | **Sí** | Agrupa el informe analítico de la ejecución de la herencia Fast-Track. | Tarjeta con elevación y cabecera destacada en color verde esmeralda. | ✅ Entregado |
| `lblTotalHijosPromovidos` | Etiqueta Numérica / Chip | **Sí** | Cantidad total de obras hijas promovidas directamente a `EN OBRA`. | Chip visual destacado: "{X} obras hijas promovidas a EN OBRA exitosamente". | ✅ Entregado |
| `tblDetalleHijosPromovidos` | Grilla de Datos (MatTable) | **Sí** | Despliega el detalle individual de cada obra hija beneficiada por el bypass. | Grilla paginada con columnas de trazabilidad contractual y financiera. | ✅ Entregado |
| `lblFilaHijoNumero` | Etiqueta en Fila | **Sí** | Conteo ordinal correlativo en la grilla. | Número secuencial ascendente. | ✅ Entregado |
| `lblItemplanHijo` | Etiqueta en Fila | **Sí** | Código unívoco del Itemplan hijo promovido. | Tipografía destacada monospace (ej. `2026-01-000123`). | ✅ Entregado |
| `lblEstadoHijoAnterior` | Badge en Fila | **Sí** | Estado previo de la obra hija antes de la ejecución. | Badge amarillo `EN APROBACIÓN` (2). | ✅ Entregado |
| `lblEstadoHijoNuevo` | Badge en Fila | **Sí** | Nuevo estado operativo alcanzado por Fast-Track. | Badge verde esmeralda `EN OBRA` (3). | ✅ Entregado |
| `lblOcHeredada` | Etiqueta en Fila | **Sí** | Número de Orden de Compra heredada de la bolsa. | Formato numérico formal de SAP (ej. `4500123456`). | ✅ Entregado |
| `lblCestaHeredada` | Etiqueta en Fila | **Sí** | Número de Cesta heredada de la bolsa. | Código de cesta formal de SAP. | ✅ Entregado |
| `lblTipoFinanciamientoImputado`| Etiqueta en Fila | **Sí** | Naturaleza presupuestaria de la obra hija. | `CAPEX (PEP 2: {pep})` o `OPEX (CECO: {ceco})`. | ✅ Entregado |
| `lblIdProductoDerivado` | Etiqueta en Fila | **No** | Identificador de Producto contable derivado de la cuenta. | Solo en OPEX con contrato marco TDP (`RN-MAS-010`). | ✅ Entregado |
| `btnExportarReporteFastTrack` | Botón de Acción | **No** | Descarga en Excel la bitácora de obras despachadas. Dispara `onClick`. | Invoca exportación de la auditoría de ejecución en formato `.xlsx`. | ✅ Entregado |
| `tstNotificacionFastTrack` | Notificación Toast | **No** | Feedback visual de éxito de la orquestación. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Si la bolsa es CAPEX (`tipo_presupuesto = 1`), el motor imputa a cada hijo su elemento `pep2`. Si es OPEX (`tipo_presupuesto = 2`), imputa `ceco`, `cuenta`, `area_funcional` e `idlineaopex`, derivando obligatoriamente el `id_producto` desde `cuenta_x_producto` cuando el contrato marco corresponde a TDP (`id_contrato_padre = 1`). | Imputación Financiera Bloqueante |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las obras promovidas deben encontrarse subordinadas en la relación maestro-detalle al `itemplan_bolsa` de la solicitud atendida. | Integridad Estructural |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | Las obras hijas absorben la OC y Cesta de la bolsa, fijando su posición presupuestal individual (`posicion = 1`). | Gobernanza de Compra |
| `RN-MAS-021` | Fast-Track y Asignación Directa de OC Bolsa / Itemplan Hijo en Aprobación | Al confirmarse la atención de Creación de la bolsa, todas las obras hijas en estado `EN APROBACIÓN` heredan directamente la OC y transicionan a `EN OBRA`, omitiendo completamente la fase `PDT. OC`. | Orquestación de Negocio y Bypass |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | Las obras hijas heredan la cobertura presupuestal ya garantizada en la bolsa contenedora. | Respaldo Presupuestario |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan / Auditoría Inmutable | Cada mutación de obra hija persiste `fecha_registro`, usuario y genera registros en `solicitud_orden_compra` y relaciones. | Trazabilidad y Telemetría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Ejecución transaccional protegida bajo privilegios de gestión de compras de Más Despliegue. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-087`  
  *Texto oficial:* `"Mecanismo Fast-Track ejecutado: {count} obras hijas fueron promovidas exitosamente al estado EN OBRA con su OC heredada."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-OCG-026`: `"No se encontró el id producto asociado a la cuenta."`
  * `MSG-MAS-ERR-087`: `"Error al ejecutar la orquestación Fast-Track para las obras hijas de la bolsa."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlResultadoFastTrack` (Dashboard Informativo):**
  * *Función Operativa:* Presenta el informe consolidado del número de obras hijas que fueron beneficiadas automáticamente tras la liquidación de la bolsa.
  * *Comportamiento:* Se despliega inmediatamente después de que `HU-MAS-086` confirma la atención masiva de Creación OC.
* **`tblDetalleHijosPromovidos` (Grilla de Auditoría de Obras Hijas):**
  * *Función Operativa:* Despliega en 6 columnas el detalle de cada obra hija promovida:
    1. *NRO:* Contador correlativo.
    2. *ITEMPLAN HIJO:* Código de obra.
    3. *ESTADO FINAL:* Badge verde `EN OBRA`.
    4. *OC / CESTA:* Valores heredados de la bolsa.
    5. *FINANCIAMIENTO:* CAPEX (PEP 2) u OPEX (CECO/Cuenta).
    6. *ID PRODUCTO:* Código de producto contable derivado.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Paso final del asistente de liquidación masiva o tarjeta de resumen desplegada tras el SweetAlert de éxito. Contiene botón de exportación a Excel y enlace directo para navegar al detalle de obra de cualquiera de los hijos.
* **Manejo de Estado Reactivo:** Store reactivo que retiene la lista de obras hijas despachadas (`hijosDespachados = signal<DetalleHijoPromovidoDTO[]>([])`).
* **Flujo de Interacción:**
  1. La liquidación de creación (`HU-MAS-086`) concluye exitosamente en base de datos.
  2. El backend invoca `FastTrackOrchestrationService` para cada bolsa de creación procesada.
  3. El servicio localiza las obras hijas en `EN APROBACIÓN`, genera sus solicitudes y las actualiza a `EN OBRA`.
  4. La interfaz recibe el payload de auditoría y renderiza `pnlResultadoFastTrack`.
  5. El analista visualiza la grilla de confirmación y puede exportar el reporte consolidado.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-087 @smoke @happy_path @fast_track
Escenario: Ejecución automática exitosa del mecanismo Fast-Track para obras hijas en Creación de OC
  Dado que una solicitud de bolsa de Creación de OC fue atendida exitosamente con OC "4500998877" y Cesta "1002345"
  Y la bolsa contiene 12 obras hijas en estado "EN APROBACIÓN"
  Cuando el motor de orquestación Fast-Track procesa la bolsa mediante "RN-MAS-021"
  Entonces el sistema recupera las 12 obras hijas
  Y genera para cada una un nuevo código correlativo de solicitud hijo
  Y actualiza el maestro "planobra" de cada hijo transicionándolo directamente al estado "EN OBRA"
  Y asigna a cada hijo la OC "4500998877" y la Cesta "1002345"
  Y crea el registro en "solicitud_orden_compra" en estado "ATENDIDO"
  Y despliega en pantalla el panel "pnlResultadoFastTrack" informando "12 obras hijas promovidas exitosamente"

@HU-MAS-087 @happy_path @fast_track_capex
Escenario: Imputación estructural en obras hijas bajo financiamiento CAPEX
  Dado que la bolsa atendida corresponde a presupuesto de inversión "CAPEX"
  Cuando el motor Fast-Track promueve a las obras hijas
  Entonces el sistema imputa a cada obra hija el elemento "pep2" asociado a la bolsa según "RN-MAS-010"
  Y no exige imputación de cuentas contables OPEX

@HU-MAS-087 @happy_path @fast_track_opex_tdp
Escenario: Imputación y derivación obligatoria de ID Producto en obras hijas OPEX con contrato TDP
  Dado que la bolsa atendida opera bajo financiamiento "OPEX"
  Y el contrato marco corresponde a Telefónica del Perú ("id_contrato_padre = 1")
  Cuando el motor Fast-Track procesa a las obras hijas
  Entonces el sistema imputa "ceco", "cuenta", "area_funcional" e "idlineaopex"
  Y consulta la entidad "cuenta_x_producto" para derivar automáticamente el "id_producto"
  Y persiste el id_producto derivado en el registro de cada obra hija

@HU-MAS-087 @negative @missing_id_producto
Escenario: Detección de cuenta contable sin ID Producto asociado en contrato TDP
  Dado que una obra hija opera bajo OPEX con contrato marco TDP
  Pero la cuenta contable asignada no posee registro correspondiente en "cuenta_x_producto"
  Cuando el sistema intenta derivar el producto contable
  Entonces el motor interrumpe el procesamiento de esa obra
  Y emite la excepción con el mensaje "MSG-MAS-OCG-026" ("No se encontró el id producto asociado a la cuenta.")
  Y revierte la transición de dicha obra para evitar inconsistencias contables

@HU-MAS-087 @alternative @bypass_pdt_oc
Escenario: Verificación de omisión estricta de la fase intermedia PDT. OC
  Dado que las obras hijas se encontraban en estado "EN APROBACIÓN" (idEstadoPlan = 2)
  Cuando se ejecuta el Fast-Track tras la liquidación de la bolsa
  Entonces ninguna obra hija transiciona al estado intermedio "PDT. OC" (idEstadoPlan = 24)
  Sino que avanzan directamente hacia "EN OBRA" (idEstadoPlan = 3)
  Cumpliendo con la optimización de flujo establecida en "RN-MAS-021"
```
