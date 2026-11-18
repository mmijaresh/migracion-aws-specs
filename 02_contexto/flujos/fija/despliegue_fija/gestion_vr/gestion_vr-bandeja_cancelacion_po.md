---
flow_id: "FL-FIJ-RT-CANCELPO"
name: "Flujo Oficial de Proceso: Bandeja de Cancelación PO (cancelPO)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-028"
    - "HU-FIJ-029"
legacy_trace:
  route: "cancelPO"
  permission_db_id: 149
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_bandeja_cancelacion_po.php"
  view: "views/vf_liquidacion/v_bandeja_cancelacion_po.php"
  comment: "Bandeja de gestión y aprobación de solicitudes de cancelación de PO de materiales y MO"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-053"
  - "RN-FIJ-054"
  - "RN-FIJ-055"
---

# Flujo Oficial de Proceso: Bandeja de Cancelación PO (`cancelPO`)

> **Identificador del Flujo:** `FL-FIJ-RT-CANCELPO`  
> **Propósito Operativo:** Administrar la evaluación, dictamen y cancelación de órdenes de pedido (PO) de materiales y mano de obra registradas en estado de pre-cancelación o solicitud de anulación, garantizando la desvinculación presupuestal, auditoría de motivos y orquestación con sistemas de aprovisionamiento.  
> **Ruta Canónica de Entrada:** `cancelPO` (Permiso DB: `149` - Bandeja Cancelación PO, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Permitir a los analistas de control de liquidación examinar de manera centralizada las órdenes de pedido que presentan solicitud de anulación o que requieren ser canceladas debido a quiebres operativos, cambios de diseño, reprogramaciones técnicas o duplicidad de requerimientos, asegurando la liberación del compromiso presupuestal y el registro en bitácora de auditoría.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor de Obra / Liquidación | Supervisor Contrata (EECC) | HubLean Core Engine | Auditoría / Base de Datos |
|---|:---:|:---:|:---:|:---:|
| **1. Búsqueda y filtrado de POs en cancelación** | **R** | I | **A** | C |
| **2. Evaluación técnica de motivos de anulación** | **A** | C | **R** | I |
| **3. Dictamen de aprobación o rechazo de cancelación** | **A** | I | **R** | C |
| **4. Desvinculación de presupuesto y registro en bitácora** | I | I | **A** | **R** |

*Leyenda: R: Responsable ejecutor | A: Aprobador final | C: Consultado | I: Informado*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con sesión activa y autenticada (`RN-GLO-001`).
2. **Autorización RBAC:** Requiere perfil asignado con el identificador de permiso de cancelación de PO (`Permiso DB 149`, `RN-GLO-002`).
3. **Segregación SoD:** Las contratas y empresas colaboradoras no pueden dictaminar cancelaciones de forma unilateral (`SOD-FIJ-001`).

### 2.2 Catálogos de Dominio y Mapeo de Parámetros
| Campo / Parámetro | Catálogo Origen | Tipo de Dato | Propósito Operacional |
|---|---|---|---|
| `selectSubProy` | Catálogo Subproyectos (`subproyecto`) | Alfanumérico | Delimita las órdenes por subproyecto de infraestructura fija. |
| `selectEECC` | Catálogo Contratas (`empresacolab`) | Numérico | Filtra las órdenes asociadas a la empresa colaboradora ejecutora. |
| `selectZonal` | Catálogo Zonales (`zonal`) | Numérico | Filtro de demarcación geográfica/territorial. |
| `selectFase` | Catálogo Fases Anuales (`fase`) | Numérico | Ciclo anual de inversión y ejecución física. |
| `selectEstado` | Catálogo Estados de PO (`po_estado`) | Numérico | Estado operativo de la orden de pedido. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Consulta y Filtrado
1. **Paso 1 (Acceso a la Consola):** El usuario navega hacia la ruta `cancelPO`. El sistema valida la sesión y las facultades del perfil para este módulo.
2. **Paso 2 (Carga de Parámetros):** Se inicializan los catálogos de filtro: Empresa Colaboradora, Zonal, Fase, Subproyecto y Estado de PO.
3. **Paso 3 (Ejecución del Filtro):** El analista define los criterios y presiona el botón de consulta. El sistema recupera las órdenes de pedido en estado de cancelación pendiente y las presenta en la grilla dinámica.

### 3.2 Operativa de Dictamen y Cancelación Transaccional
1. **Paso 1 (Inspección de Registro):** El analista selecciona una orden para revisar el detalle de partidas, costos, motivos argumentados y antecedentes de obra.
2. **Paso 2 (Confirmación de Acción):** Si el dictamen es procedente, acciona el control de aprobación de cancelación. Se despliega una ventana modal solicitando la confirmación y justificación formal.
3. **Paso 3 (Procesamiento Atómico):** Tras la confirmación, el servicio ejecuta la actualización del estado de la PO a Cancelado, libera las reservas presupuestales asociadas y asienta el registro en la bitácora de auditoría con la estampa de tiempo y responsable.
4. **Paso 4 (Notificación y Actualización):** El sistema confirma la operación mediante notificación visual y actualiza de forma automática la grilla operativa.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_filtro ["1. Acceso y Filtrado de Órdenes"]
        A(["🟢 Inicio: Acceso a cancelPO"]) --> check_auth{"¿Cuenta con Permiso Autorizado?"}
        check_auth -- "No" --> denied["🔴 Bloqueo: Acceso Denegado"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola y Criterios de Filtro"]
        load_view --> select_filters["🔍 Configurar Filtros (EECC, Zonal, Subproyecto, Estado)"]
        select_filters --> trigger_search["⚡ Ejecutar Búsqueda"]
        trigger_search --> fetch_data["📡 Consultar Órdenes Pendientes de Cancelación"]
        fetch_data --> render_table["📊 Renderizar Grilla de Órdenes (#data-table)"]
    end

    subgraph sub_dictamen ["2. Dictamen y Cancelación Transaccional"]
        render_table --> select_row["👉 Seleccionar Orden de Pedido para Anulación"]
        select_row --> view_detail["👀 Inspeccionar Detalle y Motivo de Cancelación"]
        view_detail --> confirm_dialog{"❓ Diálogo de Confirmación: ¿Aprobar Cancelación?"}
        confirm_dialog -- "Cancelar" --> render_table
        confirm_dialog -- "Confirmar" --> start_tx["💾 Iniciar Transacción Atómica de Cancelación"]
        start_tx --> mark_canceled["⚙️ Actualizar Estado de PO a Cancelado"]
        mark_canceled --> release_budget["💰 Liberar Compromiso Presupuestal y Reservas"]
        release_budget --> save_log["📝 Registrar Asiento en Bitácora de Auditoría"]
        save_log --> commit_tx["✅ Confirmar Transacción de Persistencia"]
    end

    commit_tx --> notify_user["🔔 Notificación de Cancelación Exitosa"]
    notify_user --> refresh_grid["🔄 Refrescar Grilla Operativa"]
    refresh_grid --> end_flow(["🔴 Fin: Operación de Cancelación Concluida"])
    denied --> end_flow
```

### 4.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Liquidación
    participant UI as Consola Web (cancelPO)
    participant Ctrl as Controlador Backend
    participant Svc as Servicio de Liquidaciones
    participant DB as Repositorio BD (Aurora / MySQL)

    Operador->>UI: 1. Ingresa a la ruta cancelPO
    UI->>Ctrl: 2. Solicitar inicialización de bandeja
    Ctrl->>Ctrl: 3. Validar sesión activa y permisos RBAC
    Ctrl->>Svc: 4. Consultar catálogos maestros de filtro
    Svc->>DB: 5. Recuperar listas maestras
    DB-->>Svc: 6. Retornar datos
    Svc-->>Ctrl: 7. Consolidar catálogos
    Ctrl-->>UI: 8. Renderizar interfaz y filtros operativos

    Operador->>UI: 9. Selecciona criterios y presiona Buscar
    UI->>Ctrl: 10. Enviar solicitud de filtrado (subproyecto, eecc, zonal, estado)
    Ctrl->>Svc: 11. Consultar órdenes en proceso de cancelación
    Svc->>DB: 12. Consultar registros coincidentes
    DB-->>Svc: 13. Retornar dataset de órdenes
    Svc-->>Ctrl: 14. Consolidar dataset formateado
    Ctrl-->>UI: 15. Retornar grilla de órdenes operativas

    Operador->>UI: 16. Selecciona orden y acciona Cancelar PO
    UI->>UI: 17. Desplegar diálogo modal de confirmación y captura de motivo
    Operador->>UI: 18. Confirma la cancelación
    UI->>Ctrl: 19. Enviar orden de cancelación confirmada (codigo_po, motivo)
    Ctrl->>Svc: 20. Ejecutar cancelación atómica
    Svc->>DB: 21. Iniciar transacción de persistencia
    Svc->>DB: 22. Actualizar estado de PO a Cancelado
    Svc->>DB: 23. Asentar registro en bitácora de auditoría
    Svc->>DB: 24. Confirmar transacción de persistencia
    DB-->>Svc: 25. Confirmación de actualización exitosa
    Svc-->>Ctrl: 26. Retornar resultado favorable
    Ctrl-->>UI: 27. Responder confirmación de operación
    UI->>Operador: 28. Notificación visual y refresco automático de grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#contTabla` | Contenedor HTML | Renderizado asíncrono | Aloja la tabla dinámica de órdenes de pedido. |
| `#data-table` | Grilla DataTable | Servicio de cancelaciones | Despliega columnas: Itemplan, PO, Tipo Área, EECC, Zonal, Costo, Estado y Acciones. |
| `#selectSubProy` | Dropdown Select2 | Catálogo Subproyectos | Filtro multidimensional por subproyecto de despliegue. |
| `#selectEECC` | Dropdown Select2 | Catálogo Contratas | Filtro por Empresa Colaboradora adjudicada. |
| `#selectZonal` | Dropdown Select2 | Catálogo Zonales | Filtro territorial por zona de despliegue. |
| `#btnBuscar` | Botón de Acción | Disparador de consulta | Ejecuta la consulta asíncrona de datos con validación de filtros. |
| `#modalConfirm` | Ventana Modal | SweetAlert interactivo | Captura la confirmación explícita y motivo justificado para proceder con la cancelación. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o credenciales expiradas al acceder | `MSG-FIJ-601` | `index` / session == null | SEGURIDAD / RBAC | Redirección obligatoria al portal de login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario carece de permisos de cancelación en su perfil | `MSG-FIJ-602` | `index` / hasPermiso == false | SEGURIDAD / RBAC | Denegación perimetral con bloqueo de acceso | "Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Cancelación PO." |
| Consulta sin órdenes coincidentes bajo los filtros seleccionados | `MSG-FIJ-603` | `getTabla` / count == 0 | CONTROL OPERATIVO | Grilla vacía con leyenda estándar de sin registros | "No se encontraron registros coincidentes con los filtros aplicados." |
| Intento de cancelar una PO en estado no permitido (ej. ya liquidada) | `MSG-FIJ-604` | `cancelarPO` / flg_estado != 1 | LIQUIDACIÓN / CONTROL | Bloqueo preventivo de la operación | "La orden no se encuentra en estado habilitado para cancelación." |
| Falla o interrupción en la transacción de persistencia | `MSG-FIJ-605` | `cancelarPO` / db_error == 1 | SISTEMAS / SOPORTE | Cancelación de cambios en base de datos | "Error al procesar la cancelación de la orden en base de datos." |
| Cancelación procesada y confirmada exitosamente | `MSG-FIJ-606` | `cancelarPO` / success == 1 | LIQUIDACIÓN / CONTRATA | Notificación Toast de confirmación y recarga de grilla | "La orden de pedido ha sido cancelada exitosamente." |
---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de cancelación debe registrar asiento inmutable en la bitácora con estampa de tiempo, usuario y justificación.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** El acceso exige sesión activa debidamente autenticada y autorizada con Permiso DB 149.
* **RN-FIJ-001 (Inmutabilidad de Estados Liquidados):** Queda estrictamente prohibida la cancelación de órdenes que ya cuenten con liquidación o certificación firme.
* **RN-FIJ-053 (Justificación Obligatoria de Cancelación):** Todo dictamen de anulación de PO debe registrar obligatoriamente el motivo formal y analista autorizador.
* **RN-FIJ-054 (Liberación de Compromiso Financiero):** La anulación de una PO debe desvincular inmediatamente los montos comprometidos de la cuenta de proyecto.
* **RN-FIJ-055 (Registro de Trazabilidad y Auditoría):** Toda mutación sobre órdenes de compra debe persistirse en la bitácora con estampa de tiempo y contexto.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Exploración de Órdenes en Cancelación (`HU-FIJ-028`)
* **Propósito Operativo:** Brindar al analista una interfaz para explorar, filtrar y seleccionar órdenes de pedido propuestas para cancelación.
* **Criterios de Entrada:** Selección de filtros en consola (EECC, Zonal, Subproyecto, Fase).
* **Lógica de Decisión y Reglas de Negocio:** Validar sesión RBAC autorizada. Recuperar órdenes en estados preliminares o de solicitud de anulación y formatear grilla de visualización.
* **Resultado y Efecto de Negocio:** Visualización estructurada de las órdenes candidatas a baja técnica o presupuestal.
* 📌 *Traza Legacy de Verificación:* Ruta `/cancelPO` en `C_bandeja_cancelacion_po.php`.

#### Capacidad 2: Dictamen y Transacción Atómica de Cancelación (`HU-FIJ-029`)
* **Propósito Operativo:** Ejecutar de forma segura la baja de la orden de pedido, desvinculando montos y registrando la auditoría.
* **Criterios de Entrada:** Identificador único de orden y motivo de cancelación capturado en modal.
* **Lógica de Decisión y Reglas de Negocio:** Abrir transacción protegida. Verificar que la orden no esté liquidada (`RN-FIJ-001`). Actualizar estado a Cancelado, liberar reservas y registrar evento en log (`RN-FIJ-053`, `RN-FIJ-054`, `RN-FIJ-055`).
* **Resultado y Efecto de Negocio:** Orden cancelada, presupuesto liberado y confirmación visual al usuario.
* 📌 *Traza Legacy de Verificación:* Métodos transaccionales en `C_bandeja_cancelacion_po.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Gestión de Órdenes de Compra (PROI-806):** Evita la generación de solicitudes de compra sobre órdenes canceladas.
* **Control Presupuestal:** Restituye el saldo disponible en las bolsas de inversión de la jefatura o proyecto.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Cancelación de Orden Conforme):**
  * *Dado que* un Analista de Liquidación selecciona una orden habilitada para cancelación,
  * *Cuando* confirma el modal de anulación ingresando el motivo formal,
  * *Entonces* el sistema actualiza el estado de la PO a Cancelado, asienta la bitácora y refresca la consola.
* **Escenario de Excepción (Orden no Elegible):**
  * *Dado que* una orden cambió de estado a liquidada de forma concurrente,
  * *Cuando* el analista intenta procesar la cancelación,
  * *Entonces* el sistema intercepta la petición, aborta la operación y notifica el mensaje `MSG-FIJ-604`.
