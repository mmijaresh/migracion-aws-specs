---
id: "HU-FIJ-218"
title: "Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-PREAPROB"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-217"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-025"
  - "RN-FIJ-057"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / Signals / SweetAlert2 / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / @Transactional ACID / Virtual Threads)"
  database: "Amazon Aurora PostgreSQL 16 (Writer Instance)"
last_updated: "2026-12-02"
---

# HU-FIJ-218 — Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-218` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-PREAPROB` |
| **Ruta del Flujo** | [gestion_vr-bandeja_pre_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md) |
| **Historias Precedentes** | `HU-FIJ-217` (Consulta y Filtrado en Bandeja de Pre-Aprobación) |
| **Historias Consecuentes** | `HU-FIJ-211` / `HU-FIJ-213` (Bandeja de Aprobación CAPEX en `/liqui` y Asignación de Vale de Reserva) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Gestor de Integratel (TDP) de Territorio e Ingeniería de Planta Fija,  
**QUIERO** hacer clic en el botón circular con check de una orden de trabajo de materiales en la grilla de `/preAprob`, visualizar el diálogo modal de advertencia ("Esta seguro de actualizar el estado a Preaprobado?"), confirmar la acción presionando "Si, actualizar estado!", y ejecutar la transacción atómica que eleva el estado a "PRE-APROBADO", dispara automáticamente la reasignación de Elemento PEP 2 y Grafo SAP, reserva el presupuesto de materiales y registra el cambio en la bitácora inmutable de la orden, visualizando el modal de éxito ("Operacion Exitosa.") con botón "OK",  
**PARA** certificar técnica y presupuestalmente la orden de materiales, garantizando que satisfaga de inmediato la triple condición obligatoria de visibilidad para transicionar aguas abajo hacia la Bandeja de Aprobación CAPEX (`/liqui`), donde el gestor procederá con la asignación formal del Vale de Reserva de 7 dígitos.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Despliegue del diálogo modal emergente de advertencia (`mdlConfirmacionPreAprob`) al hacer clic en el botón circular con check de la columna 1 (`ACCIÓN`) en la grilla de `HU-FIJ-217`.
  - Textos literales verificados: Título `"Esta seguro de actualizar el estado a Preaprobado?"` y subtítulo `"Asegurese de validar la informacion seleccionada!"`.
  - Botón de cancelación `"Cancel"` que cierra el diálogo sin ejecutar mutaciones en base de datos.
  - Botón de confirmación `"Si, actualizar estado!"` que inicia la transacción atómica ACID en backend activando el indicador de espera.
  - Mutación del estado de la orden de compra a `"PRE-APROBADO"` (`estado_po = 2` / `'Pre'`).
  - Reasignación automatizada de Elemento PEP 2 y Grafo SAP mediante cliente RFC/REST resiliente (`RN-FIJ-057`).
  - Imputación y reserva presupuestal del gasto de materiales (`RN-FIJ-005`).
  - Inserción inmutable de auditoría en la bitácora (`log_planobra_po`) registrando `codigo_po`, `itemplan`, estado `"PRE-APROBADO"`, fecha y usuario operador (`RN-FIJ-025`).
  - Despliegue del diálogo modal de éxito (`mdlExitoPreAprob`) con icono de check verde, mensaje literal `"Operacion Exitosa."` (`MSG-FIJ-636`) y botón `"OK"`.
  - Cierre del diálogo al pulsar `"OK"` con remoción reactiva de la fila en la grilla `/preAprob`.
  - Habilitación downstream inmediata en la Bandeja de Aprobación CAPEX (`/liqui`) al satisfacer simultáneamente la triple condición: `pep2 IS NOT NULL`, `grafo IS NOT NULL` y `estado_po = 'Pre'`.
  - Segregación SoD estricta (`SOD-FIJ-001` / `RN-GLO-002`): Bloqueo perimetral HTTP 403 Forbidden a contratistas EECC con mensaje `MSG-FIJ-632`.
- **Fuera del Alcance:**
  - Asignación manual del código de Vale de Reserva de 7 dígitos numéricos (se ejecuta en la Bandeja CAPEX en `/liqui` bajo `HU-FIJ-213` y `HU-FIJ-214`).
  - Tramitación de órdenes de mano de obra (`MO`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario en /preAprob"]) --> ClickPreAprob["Clic en botón circular con check de la PO"]
    ClickPreAprob --> CheckPermiso{"¿Cuenta con Permiso DB ID 12?<br/>(RN-GLO-002 / SoD)"}
    
    CheckPermiso -- No (EECC o No Autorizado) --> BlockSecurity["🔴 MSG-FIJ-632: Acceso Denegado<br/>Bloqueo transaccional perimetral"]
    
    CheckPermiso -- Sí --> OpenModalWarning["Desplegar Modal de Advertencia (mdlConfirmacionPreAprob)<br/>- Título: 'Esta seguro de actualizar el estado a Preaprobado?'<br/>- Subtítulo: 'Asegurese de validar la informacion seleccionada!'"]
    
    OpenModalWarning --> UserDecision{"Decisión del Gestor TDP"}
    
    UserDecision -- Clic en 'Cancel' o Tecla ESC --> CloseNoChange["Cerrar diálogo modal<br/>Sin cambios en datos ni bitácora"]
    CloseNoChange --> ReturnGrid(["🟢 Retorno a grilla /preAprob"])
    
    UserDecision -- Clic en 'Si, actualizar estado!' --> StartTx["Activar spinner y bloquear controles<br/>Invocar transacción en backend"]
    
    StartTx --> ProcessBackend{"Procesamiento Backend Atómico"}
    
    ProcessBackend -- Falla en Grafo / SAP --> RollbackTx["Ejecutar reversión total (Rollback)<br/>Preservar estado original"]
    RollbackTx --> ShowError["🔴 Notificación flotante: MSG-FIJ-634<br/>'Error al asociar Grafo'"]
    ShowError --> ReturnGrid
    
    ProcessBackend -- Éxito Total --> CommitTx["1. Mutar estado de PO a 'PRE-APROBADO'<br/>2. Reasignar Elemento PEP 2 y Grafo SAP<br/>3. Reservar presupuesto de materiales<br/>4. Estampar asiento inmutable en historial de estados"]
    
    CommitTx --> OpenModalSuccess["Desplegar Modal de Éxito (mdlExitoPreAprob)<br/>- Icono: Check verde<br/>- Mensaje: 'Operacion Exitosa.'<br/>- Botón: 'OK'"]
    
    OpenModalSuccess --> ClickOk["Gestor presiona botón 'OK'"]
    ClickOk --> CloseSuccessModal["Cerrar diálogo emergente"]
    CloseSuccessModal --> RemoveRow["Remover reactivamente la fila de /preAprob"]
    RemoveRow --> EnableDownstream["Habilitar orden en Bandeja CAPEX (/liqui)<br/>Triple condición de visibilidad cumplida"]
    EnableDownstream --> EndFlow(["🟢 Orden Lista para Asignación de Vale de Reserva"])
```

---

## Sección 2: Criterios de Aceptación y Escenarios BDD (Gherkin)

### Escenario 1: Pre-aprobación exitosa de PO, reasignación de PEP 2/Grafo y habilitación downstream (Happy Path)
- **Dado que** el Gestor TDP localiza la orden de materiales `"2020-011301193"` (ItemPlan `"19-0111100492"`) en la grilla `/preAprob`,
- **Cuando** hace clic en el botón circular con check de la primera columna (`ACCIÓN`),
- **Entonces** se despliega el modal emergente de advertencia `mdlConfirmacionPreAprob` con:
  - Icono de signo de admiración en círculo naranja,
  - Título: `"Esta seguro de actualizar el estado a Preaprobado?"`,
  - Subtítulo: `"Asegurese de validar la informacion seleccionada!"`,
  - Botón primario: `"Si, actualizar estado!"` (color azul marino `#0b4369`),
  - Botón secundario: `"Cancel"`,
- **Cuando** el gestor presiona el botón `"Si, actualizar estado!"`,
- **Entonces** el sistema ejecuta la transacción atómica en el backend,
- **Y** actualiza el estado de la PO a `"PRE-APROBADO"` (`estado_po = 2`),
- **Y** reasigna automáticamente el Elemento PEP 2 y el Grafo SAP,
- **Y** ejecuta la reserva presupuestal del gasto de materiales,
- **Y** estampa la bitácora inmutable en `log_planobra_po`,
- **Y** despliega el modal emergente con icono check verde y mensaje exacto `"Operacion Exitosa."`,
- **Cuando** pulsa el botón `"OK"`,
- **Entonces** se cierra el diálogo modal y se remueve la fila de la grilla `/preAprob`,
- **Y** la orden queda automáticamente habilitada en la Bandeja de Aprobación CAPEX (`/liqui`).

### Escenario 2: Cancelación voluntaria de la pre-aprobación sin mutación de estado
- **Dado que** el gestor tiene abierto el diálogo modal `mdlConfirmacionPreAprob`,
- **Cuando** hace clic en el botón secundario `"Cancel"` o presiona la tecla física `ESC`,
- **Entonces** el modal se cierra de inmediato,
- **Y** la orden permanece en su estado original `"Pendiente"` en la grilla,
- **Y** no se efectúa ninguna alteración en base de datos ni registros en bitácora.

### Escenario 3: Verificación de auditoría e historial de estados tras pre-aprobación
- **Dado que** una PO de materiales fue pre-aprobada exitosamente por el usuario `"HUBLEAN SOPORTE"`,
- **Cuando** el gestor consulta el componente de historial de estados de la PO (`tblHistorialEstadoPo`),
- **Entonces** se visualiza un nuevo registro con:
  - `ESTADO`: `"PRE-APROBADO"`,
  - `FECHA`: Timestamp exacto del servidor (formato `YYYY-MM-DD HH:mm:ss`),
  - `USUARIO`: `"HUBLEAN SOPORTE"`.

### Escenario 4: Manejo de falla en la asignación de Grafo SAP
- **Dado que** ocurre un quiebre de comunicación con el motor de grafos SAP al confirmar la pre-aprobación,
- **Cuando** el backend procesa la solicitud,
- **Entonces** se ejecuta el rollback atómico de la transacción preservando el estado original de la orden,
- **Y** emite el mensaje de error `MSG-FIJ-634`: `"Error al asociar Grafo"` en notificación flotante.

---

## Sección 3: Arquitectura Técnica y Contratos Cloud Target

### 3.1 Arquitectura de Implementación
- **Microservicio Target:** `fija-gestion-vr-service` desplegado en AWS ECS Fargate bajo Spring Boot 3.3.x (Java 21 LTS).
- **Endpoint Principal:** `POST /api/v1/fija/gestion-vr/pre-aprobar` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:preaprob:execute')")`.
- **Persistencia Transaccional:** Amazon Aurora PostgreSQL 16 (Writer Instance) bajo `@Transactional(rollbackFor = Exception.class)` con bloqueo pesimista `PESSIMISTIC_WRITE` sobre `fija.planobra_po` e inserción directa en `fija.log_planobra_po`.
- **Integración ERP SAP:** Cliente `SapGrafoClient` con Circuit Breaker Resilience4j y timeout de 3.5 segundos.
- **Frontend SPA:** Angular 18+ Standalone Components, Signals y SweetAlert2.

### 3.2 Componentes UI y Mensajería Específica

| Componente UI | Identificador | Texto / Valor Literal Verificado | Efecto en Pantalla |
| :--- | :--- | :--- | :--- |
| Modal Advertencia | `mdlConfirmacionPreAprob` | Título: `"Esta seguro de actualizar el estado a Preaprobado?"` · Subtítulo: `"Asegurese de validar la informacion seleccionada!"` | Bloquea la pantalla de fondo. Permite cancelar o confirmar. |
| Botón Confirmar | `btnConfirmarPreAprob` | `"Si, actualizar estado!"` (Azul `#0b4369`) | Dispara la llamada `POST /api/v1/fija/gestion-vr/pre-aprobar`. |
| Botón Cancelar | `btnCancelarPreAprob` | `"Cancel"` (Blanco con borde gris) | Descarta la acción y cierra el diálogo sin mutaciones. |
| Modal Éxito | `mdlExitoPreAprob` | Mensaje: **`"Operacion Exitosa."`** (`MSG-FIJ-636`) · Botón: **`"OK"`** (Azul `#3085d6`) | Informa el éxito y al pulsar "OK" remueve la fila de la grilla. |
| Historial PO | `tblHistorialEstadoPo` | `ESTADO = "PRE-APROBADO"` · `FECHA = [TIMESTAMP]` · `USUARIO = [USUARIO_SESION]` | Trazabilidad inmutable expuesta en la consulta de la PO. |

---

## Sección 4: Reglas de Negocio Oficiales y Mensajería

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Auditoría | Los identificadores de la orden (`PO`), `ItemPlan` y datos de cabecera son estrictamente inmutables durante toda la transacción de pre-aprobación. |
| `RN-GLO-002` | Segregación de Funciones (SoD) | La pre-aprobación es una atribución exclusiva de colaboradores autorizados de Telefónica (Permiso ID `12`). Las empresas contratistas tienen bloqueo perimetral total (`SOD-FIJ-001`). |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden PTR/PO debe encontrarse en estado susceptible de pre-aprobación (órdenes ya liquidadas, canceladas o aprobadas son excluidas) y pertenecer a un ItemPlan en **cualquier estado operativo que no sea posterior a `"En Obra"`** (el estado `"En Aprobación"` no es obligatorio; al pasar a `"Pre-Liquidado"` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación). No confundir el estado de la PTR/PO con el estado del ItemPlan. |
| `RN-FIJ-005` | Verificación Presupuestal de Materiales | La pre-aprobación ejecuta la reserva formal del importe de materiales en la bolsa presupuestal asignada al proyecto. |
| `RN-FIJ-025` | Auditoría y Trazabilidad Transaccional PO | Es mandatorio asentar un registro inmutable en la bitácora de la orden, almacenando identificador, estado `"PRE-APROBADO"`, marca temporal y usuario en sesión. |
| `RN-FIJ-057` | Control de Imputación Presupuestal por PEP 2 y Grafo | La pre-aprobación dispara obligatoriamente la reasignación de Elemento PEP 2 y Grafo SAP para completar la estructura técnica requerida por el ERP central. |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-636` | Éxito | **`"Operacion Exitosa."`** | Desplegado en el modal de confirmación `mdlExitoPreAprob` tras completar la transacción. |
| `MSG-FIJ-634` | Error | **`"Error al asociar Grafo"`** | Desplegado en notificación flotante cuando el motor de grafos SAP rechaza o no encuentra imputación técnica. |
| `MSG-FIJ-631` | Advertencia | *"Su sesión ha caducado, actualizar la página"* | Notificación emitida si la sesión del operador expira antes de confirmar el diálogo modal. |
| `MSG-FIJ-632` | Seguridad | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."* | Emitido si un usuario sin atribuciones intenta forzar la invocación transaccional. |

---

## Sección 5: Matriz de Trazabilidad y Enlaces Relativos

### 5.1 Evidencias Visuales de Referencia (Assets Locales)
- [Mensaje de validación.png](assets/Mensaje%20de%20validación.png) — Diálogo modal SweetAlert de advertencia previa con título, subtítulo y botones `"Si, actualizar estado!"` y `"Cancel"`.
- [Mensaje de confirmación.png](assets/Mensaje%20de%20confirmación.png) — Diálogo modal SweetAlert de éxito con check verde, mensaje `"Operacion Exitosa."` y botón `"OK"`.
- [Cambio de estado PO.png](assets/Cambio%20de%20estado%20PO.png) — Historial de estados de la PO mostrando el asiento formal `"PRE-APROBADO"`, fecha y usuario responsable.

### 5.2 Documentación Relativa Vinculada
- Especificación Funcional: [HU-FIJ-218-funcional.md](HU-FIJ-218-funcional.md) | Visor: [HU-FIJ-218-funcional.html](HU-FIJ-218-funcional.html)
- Especificación Técnica: [HU-FIJ-218-tecnica.md](HU-FIJ-218-tecnica.md) | Visor: [HU-FIJ-218-tecnica.html](HU-FIJ-218-tecnica.html)
- Flujo de Negocio: [gestion_vr-bandeja_pre_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md)
- Historia Precedente: [HU-FIJ-217.md](../HU-FIJ-217/HU-FIJ-217.md)
- Historia Consecuente: [HU-FIJ-213.md](../HU-FIJ-213/HU-FIJ-213.md)
