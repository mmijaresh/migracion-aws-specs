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
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads / Atomic Transactional Commit)"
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

# HU-MAS-086: Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización del flujo de **Liquidación Transaccional Batch para Solicitudes de Orden de Compra Grupal (Bolsa Móvil) y Conciliación con SAP ERP** (módulo legacy `SolicitudOcBolsa/atencionMasiva`, acción `/SolicitudOcBolsa/atenderMasivo`, permiso DB 452). A partir del lote de solicitudes convalidadas en la etapa de pre-validación (`HU-MAS-085`), el personal de Finanzas / GETEC ejecuta la liquidación definitiva, persistiendo bajo una única transacción atómica de base de datos (`@Transactional`) la imputación de Cesta, Orden de Compra y Costo SAP en `solicitud_oc_bolsa` (fijando estado `ATENDIDO`), y mutando el ciclo de vida del contenedor macro `planobra_bolsa` según la modalidad procesada (Creación, Edición o Anulación) con auditoría delta inmutable (`RN-GLO-001`), preparando el terreno para el despacho automático Fast-Track (`HU-MAS-087`).

```mermaid
flowchart LR
    subgraph S1 ["1. Disparo y Confirmación"]
        A["Registros Aptos en HU-MAS-085<br>(lblRegistrosValidos > 0)"] --> B["btnAtenderMasivoPrincipal<br>Click de Usuario"]
        B --> C["dlgConfirmarAtencionMasiva<br>MSG-MAS-CNF-086 con resumen financiero"]
    end
    subgraph S2 ["2. Transacción Atómica (@Transactional)"]
        C --> D["POST /atencion-masiva/confirmar<br>Scope :atencion_masiva:write"]
        D --> E["Actualiza solicitud_oc_bolsa<br>estado = 2 (ATENDIDO), OC, Cesta, Costo SAP"]
        E --> F["Muta planobra_bolsa<br>Creación: EN OBRA / Edición: TERMINADO / Anulación: ANULADO"]
        F --> G["Persiste Logs Auditoría<br>log_solicitud_oc_bolsa y log_planobra_bolsa"]
    end
    subgraph S3 ["3. Cierre y Orquestación"]
        G --> H["Toast MSG-MAS-OCG-027<br>'Registros procesados correctamente'"]
        H --> I["Invoca Motor Fast-Track<br>HU-MAS-087 (Promoción Obras Hijas)"]
    end
```

---

## 2. Especificación Funcional de Alto Nivel y Alcance

* **Como:** Analista GETEC (Finanzas / Gestión Económica) / Supervisor de Finanzas.
* **Quiero:** Ejecutar la liquidación masiva definitiva de las solicitudes de bolsa validadas, persistiendo de forma atómica y bajo una única transacción de base de datos la imputación de Cesta, Orden de Compra y Costo SAP en `solicitud_oc_bolsa` (fijando estado `ATENDIDO`), y mutando el estado operativo del contenedor `planobra_bolsa` según la modalidad procesada (Creación, Edición o Anulación) con auditoría delta.
* **Para:** Conciliar formalmente en el sistema orquestador los compromisos contractuales liquidados por SAP ERP, garantizando consistencia financiera total y trazabilidad inmutable entre las partidas presupuestales de la bolsa y el ERP corporativo.

### Matriz de Controles y Acciones UI (Estándar Canónico)

| Identificador Control | Tipo de Control UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento Reactivo y Validación (Angular 18+) |
|---|---|:---:|---|---|
| `btnAtenderMasivoPrincipal` | Botón Acción Principal | Sí | Dispara el diálogo de confirmación de liquidación. Dispara `onClick`. | Deshabilitado si no hay registros válidos o durante la persistencia. |
| `dlgConfirmarAtencionMasiva` | Diálogo Confirmación | Sí | Solicita confirmación explícita previa al commit batch. | Modal con backdrop bloqueante. Muestra resumen cuantitativo del lote. |
| `lblResumenConfirmacionLote` | Etiqueta Informativa | Sí | Informa la cantidad de solicitudes y la modalidad activa. | Texto: *"¿Está seguro de liquidar masivamente las {X} solicitudes en modalidad {Tipo}?"* |
| `btnConfirmarAtencionBatch` | Botón Acción en Modal | Sí | Transmite la confirmación definitiva al backend. Dispara `onClick`. | Cierra modal, activa micro-spinner y bloquea navegación. |
| `btnCancelarAtencionBatch` | Botón Descarte en Modal | No | Cierra el diálogo sin persistir cambios. Dispara `onClick`. | Retorna el foco a la grilla diagnóstica sin alterar registros. |
| `spnGuardandoLiquidacionBatch`| Indicador Progreso | No | Visualiza el tiempo de ejecución de la transacción en el servidor. | Spinner modal superpuesto con bloqueo de interfaz. |
| `tstNotificacionLiquidacion` | Notificación Toast | No | Feedback visual tras la ejecución exitosa o error transaccional. | Toast verde de éxito (`MSG-MAS-OCG-027`) o rojo ante rollback. |

---

## 3. Criterios de Aceptación (Gherkin BDD)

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

---

## 4. Arquitectura de Integración y Servicios To-Be

* **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084).
* **Contratos REST:**
  * `POST /api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/confirmar`: Recibe la lista de solicitudes convalidadas en JSON, ejecuta la transacción atómica `@Transactional(rollbackFor = Exception.class)` y retorna el resumen de registros liquidados.
* **Seguridad y Autorización:**
  * Scope: `mas_despliegue:solicitud_oc_grupal:atencion_masiva:write` (Permiso DB 452).
  * Roles RBAC: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Persistencia y Entidad BD:** Amazon Aurora PostgreSQL actualizando concurrentemente `certificacion_compras.solicitud_oc_bolsa`, `obras.planobra_bolsa`, `log_solicitud_oc_bolsa` y `log_planobra_bolsa_auditoria` con aislamiento `READ_COMMITTED`.

---

## 5. Matriz de Trazabilidad y Dependencias

| Código Requerimiento | Descripción | Tipo | Estado | Dependencia |
|---|---|:---:|:---:|---|
| `HU-MAS-085` | Consola y Pre-validación Multicriterio de Carga Batch vía Excel | Prerrequisito | Formalizada | Provee el lote convalidado listo para confirmación. |
| `HU-MAS-086` | Liquidación Transaccional Batch de Solicitudes y Conciliación SAP | Actual | **Generated** | Ejecución transaccional atómica y conciliación ERP. |
| `HU-MAS-087` | Despacho y Activación Masiva Fast-Track de Obras Hijas | Sucesora | Draft | Disparo automático posterior a la liquidación de Creación de OC. |

