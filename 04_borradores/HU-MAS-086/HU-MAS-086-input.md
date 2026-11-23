---
id: "HU-MAS-086"
title: "Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-085"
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
  endpoint: "/SolicitudOcBolsa/atenderMasivo"
target_architecture:
  frontend: "Angular 18+ (Material Confirmation Dialog / Transactional Batch Trigger)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-086`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-086` (✅ Entregado)
* **Título de la Historia:** Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas / Gestión Económica) / Supervisor de Finanzas (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ejecutar la liquidación masiva definitiva de las solicitudes de bolsa validadas, persistiendo de forma atómica y bajo una única transacción de base de datos la imputación de Cesta, Orden de Compra y Costo SAP en `solicitud_oc_bolsa` (fijando estado `ATENDIDO`), y mutando el estado operativo del contenedor `planobra_bolsa` según la modalidad procesada (Creación, Edición o Anulación) con auditoría delta (✅ Entregado)
* **Valor / Beneficio (Para):** Conciliar formalmente en el sistema orquestador los compromisos contractuales liquidados por SAP ERP, garantizando consistencia financiera total y trazabilidad inmutable entre las partidas presupuestales de la bolsa y el ERP corporativo (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Atención y Liquidación Masiva:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:write`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Botón `btnAtenderMasivoPrincipal` habilitado estrictamente cuando el conteo de registros válidos sea mayor a cero (`lblRegistrosValidos > 0`). Dispara diálogo de confirmación `dlgConfirmarAtencionMasiva` que detalla el volumen de registros y el importe consolidado a liquidar.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/confirmar` (POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:write')")`. Ejecuta bajo `@Transactional(rollbackFor = Exception.class)` la actualización en bloque de `solicitud_oc_bolsa` (`estado = 2`, `fecha_atencion = NOW()`, `usuario_atencion_id = authUser`), la mutación del contenedor `planobra_bolsa` y la inserción de registros de auditoría en `log_solicitud_oc_bolsa` y `log_planobra_bolsa_auditoria`. Si alguna fila colisiona, se revierte la totalidad del lote (ACID).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que la pre-validación (`HU-MAS-085`) confirma que las órdenes de compra emitidas por SAP cumplen los márgenes y unicidad, GETEC autoriza la liquidación. Esta operación regulariza la bolsa de compras a nivel financiero.
* **Paso previo en la operación:** Pre-validación exitosa de la plantilla Excel y disponibilidad de registros aptos en la grilla (`HU-MAS-085`).
* **Paso posterior en la operación:** Disparo automático del mecanismo Fast-Track para las obras hijas en Creación de OC (`HU-MAS-087`) y cierre del ciclo de compra.
* **Premisas de Estado:** Solicitudes en `solicitud_oc_bolsa` en estado 1 (`PENDIENTE`).
* 🚫 **Fuera de Alcance:**
  * Pre-validación y diagnóstico del archivo Excel (atendido en `HU-MAS-085`).
  * Despacho y actualización individual de obras hijas a `EN OBRA` (atendido en `HU-MAS-087`).
  * Emisión de órdenes de compra fuera de la modalidad de bolsa.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAtenderMasivoPrincipal` | Botón de Acción Principal | **Sí** | Dispara la apertura del diálogo de confirmación de liquidación. Dispara `onClick`. | Deshabilitado si `lblRegistrosValidos == 0` o durante el guardado. | ✅ Entregado |
| `dlgConfirmarAtencionMasiva` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita previa a la transacción masiva. | Modal con backdrop estático. Muestra resumen del lote a procesar. | ✅ Entregado |
| `lblResumenConfirmacionLote` | Etiqueta en Diálogo | **Sí** | Informa el volumen total de solicitudes y la modalidad activa. | Texto: "¿Está seguro de liquidar y atender {X} solicitudes de bolsa en modalidad {Tipo}?" | ✅ Entregado |
| `btnConfirmarAtencionBatch` | Botón de Acción en Diálogo | **Sí** | Transmite la confirmación de atención al backend. Dispara `onClick`. | Cierra diálogo, activa spinner global y bloquea navegación. | ✅ Entregado |
| `btnCancelarAtencionBatch` | Botón de Descarte en Diálogo | **No** | Cierra el diálogo sin ejecutar la persistencia. Dispara `onClick`. | Cancela el modal y retorna el foco a la grilla de previsualización. | ✅ Entregado |
| `spnGuardandoLiquidacionBatch`| Indicador de Progreso | **No** | Feedback visual mientras se ejecuta la transacción en el servidor. | Spinner modal superpuesto con barra de avance indeterminado. | ✅ Entregado |
| `tstNotificacionLiquidacion` | Notificación Toast | **No** | Alerta visual tras confirmación exitosa o error transaccional. | Toast verde de éxito (`MSG-MAS-OCG-027`) o rojo ante rollback. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La liquidación respeta la naturaleza del financiamiento de la bolsa, canalizando las imputaciones hacia SAP PS o CECO según corresponda. | Clasificación Presupuestaria |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | La actualización transaccional se efectúa sobre la solicitud de bolsa (`solicitud_oc_bolsa`) y el contenedor macro (`planobra_bolsa`). | Integridad Jerárquica |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La Orden de Compra y Cesta registradas amparan formalmente el techo consolidado de compras del grupo. | Gobernanza Presupuestal |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | La persistencia valida en servidor que los contratos marco se encuentren vigentes y activos al momento del commit. | Integridad Contractual |
| `RN-MAS-024` | Unicidad de Orden de Compra en Carga Masiva | La transacción verifica a nivel de base de datos que ninguna de las órdenes de compra del lote haya sido registrada concurrentemente. | Unicidad Transaccional |
| `RN-GLO-001` | Auditoría Inmutable | Cada actualización de solicitud y contenedor genera registros obligatorios en `log_solicitud_oc_bolsa` (`tipo_movimiento = 2`) y `log_planobra_bolsa_auditoria`. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:atencion_masiva:write`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-OCG-027`  
  *Texto oficial:* `"Todos los registros fueron procesados correctamente"`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-086`  
  *Texto oficial:* `"¿Está seguro de liquidar masivamente las {totalValidos} solicitudes de orden de compra grupal validadas?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-ERR-086`: `"Error transaccional al procesar la liquidación masiva de bolsas. Se ejecutó reversión total."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnAtenderMasivoPrincipal` (Disparador de Liquidación):**
  * *Función Operativa:* Presenta el diálogo de confirmación `dlgConfirmarAtencionMasiva` con el total de registros conformes.
  * *Comportamiento:* Solo es accionable si existen registros válidos (`lblRegistrosValidos > 0`).
* **`dlgConfirmarAtencionMasiva` (Diálogo de Confirmación Atómica):**
  * *Función Operativa:* Resalta el impacto financiero del lote a atender (Creación de OC, Edición o Anulación) y solicita la confirmación irreversible del operador.
* **Manejo de Transaccionalidad y Feedback:**
  * *Comportamiento:* Al confirmar, envía el payload de identificadores y datos al endpoint `/confirmar`. Al finalizar satisfactoriamente, dispara el toast `MSG-MAS-OCG-027`, limpia la grilla y redirige a la bandeja principal de compras grupales o dispara el componente de orquestación Fast-Track (`HU-MAS-087`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Barra inferior fija (Sticky Bottom Action Bar) que muestra el contador de registros válidos y el botón principal `btnAtenderMasivoPrincipal` en color de énfasis (Primary Material Button).
* **Manejo de Estado Reactivo:** Signal de procesamiento (`isCommitting = signal<boolean>(false)`).
* **Flujo de Interacción:**
  1. El usuario revisa los resultados válidos en la grilla (`HU-MAS-085`).
  2. Pulsa "Guardar / Atender Masivo".
  3. Se abre el diálogo modal con el resumen del lote.
  4. El analista confirma la operación.
  5. El backend inicia la transacción atómica, actualiza las solicitudes a `ATENDIDO` y conmuta los contenedores macro.
  6. Si la modalidad es Creación (`tipoSol = 1`), se invoca de manera encadenada el motor Fast-Track (`HU-MAS-087`).
  7. El sistema emite la alerta SweetAlert de confirmación exitosa.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-086 @smoke @happy_path @commit
Escenario: Liquidación transaccional exitosa de lote de Creación de OC Grupal
  Dado que la grilla muestra 15 solicitudes de bolsa válidas en modalidad "Creación OC"
  Cuando el analista pulsa el botón "btnAtenderMasivoPrincipal"
  Entonces se abre el diálogo de confirmación "dlgConfirmarAtencionMasiva" indicando 15 registros a liquidar
  Cuando el analista pulsa "btnConfirmarAtencionBatch"
  Entonces el sistema ejecuta una transacción atómica en base de datos
  Y actualiza cada registro en "solicitud_oc_bolsa" fijando "estado = 2" (ATENDIDO), OC, Cesta y Costo SAP
  Y actualiza el contenedor "planobra_bolsa" transicionando su estado a "EN OBRA"
  Y persiste los logs de auditoría inmutable en "log_solicitud_oc_bolsa" según "RN-GLO-001"
  Y muestra la notificación de éxito "MSG-MAS-OCG-027"

@HU-MAS-086 @happy_path @edition_mode
Escenario: Liquidación transaccional de lote en modalidad Edición de OC
  Dado que la grilla contiene solicitudes válidas en modalidad "Edición OC" (tipoSol = 2)
  Cuando el analista confirma la atención masiva en el diálogo
  Entonces el sistema actualiza "costo_sap" en "solicitud_oc_bolsa" y fija estado "ATENDIDO"
  Y actualiza la entidad "planobra_bolsa" transicionando su estado operativo a "TERMINADO"
  Y registra el movimiento de edición en la tabla de auditoría

@HU-MAS-086 @happy_path @anulacion_mode
Escenario: Liquidación transaccional de lote en modalidad Anulación de OC
  Dado que la grilla contiene solicitudes válidas en modalidad "Anulación OC" (tipoSol = 4)
  Cuando el analista confirma la atención masiva
  Entonces el sistema actualiza "solicitud_oc_bolsa" a estado "ATENDIDO"
  Y actualiza "planobra_bolsa" desvinculando la orden de compra ("orden_compra = null")
  Y genera la auditoría delta en "log_planobra_bolsa_auditoria"

@HU-MAS-086 @negative @rollback
Escenario: Reversión total transaccional ante fallo de concurrencia en base de datos
  Dado que se transmite un lote de 20 solicitudes para su liquidación
  Y una de las solicitudes colisiona por bloqueo concurrente o pérdida de conexión
  Cuando el backend procesa la transacción
  Entonces detecta la excepción y ejecuta un rollback atómico total
  Y ninguna solicitud ni bolsa sufre modificaciones en base de datos
  Y despliega la alerta de error "MSG-MAS-ERR-086"
```
