---
id: "HU-FIJ-291"
title: "Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-290"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-VR-001"
  - "RN-FIJ-VR-002"
  - "RN-FIJ-VR-003"
  - "RN-FIJ-VR-005"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / MatDialog / Signals / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / JPA Pessimistic Lock / Transactional Outbox)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2)"
  messaging: "Amazon MSK (Kafka) — Integración RPASAPUSER"
last_updated: "2026-12-02"
---

# HU-FIJ-291 — Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo con Sustento

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-291` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-GETBANDEJASOLICITUDVR` |
| **Ruta del Flujo** | [gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md) |
| **Historia Precedente** | `HU-FIJ-290` (Consulta y Filtrado Multicriterio en Bandeja Solicitud VR) |
| **Historias Consecuentes** | `HU-FIJ-215` y `HU-FIJ-216` (Bandeja de Atención Solicitud VR) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Gestor de Integratel (TDP) o Analista Senior de Soporte de Despliegue (`DESPLIEGUE_SOPORTE`),  
**QUIERO** abrir el modal de atención de materiales (`mdlGestionMateriales`) desde una solicitud de la bandeja, operar el despacho al robot RPA en la columna `CHECK RPA` cuando corresponda a `ADICIONAR` o `DEVOLUCION` (permaneciendo sin control interactivo en `MODIFICAR`), registrar rechazos manuales motivados en la columna `RECHAZAR`, ejecutar la validación manual directa mediante la casilla `VALIDAR` exclusivamente cuando posea autorización de soporte senior, y confirmar cada acción mediante sus diálogos estandarizados de advertencia y éxito,  
**PARA** asegurar la segregación estricta de funciones en la aprobación manual de materiales de Planta Fija, resguardar la trazabilidad de rechazos, habilitar el despacho selectivo hacia el robot RPA y consolidar el estado final de la solicitud al resolverse el 100% de sus partidas.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Diálogo modal `mdlGestionMateriales` con encabezado dinámico `"Itemplan: [CÓDIGO_ITEMPLAN]"`, buscador interno, selector de paginación y tabla `tblDetalleMateriales` de 10 columnas.
  - Activación diferenciada de `CHECK RPA` (`RN-FIJ-VR-002`): ícono interactivo en `ADICIONAR` y `DEVOLUCION`; celda vacía sin control en `MODIFICAR` (automatizada al 100% de origen).
  - Segregación Poka-Yoke en `VALIDAR` (`RN-FIJ-VR-001`): casilla interactiva `[ ]` renderizada exclusivamente para `DESPLIEGUE_SOPORTE` (ID `106`, usuarios `JROMERO` / `AROMANI` en línea base AS-IS); celda completamente vacía para gestores estándar.
  - Rechazo motivado (`txtRechazar`) habilitado para todo gestor con Permiso `128`, con bloqueo obligatorio si está vacío (`MSG-FIJ-VR-010`) y exclusión mutua con la validación.
  - Protocolos secuenciales de advertencia y retroalimentación saneada TO-BE (`RN-FIJ-VR-005`): `MSG-FIJ-VR-003` / `MSG-FIJ-VR-005` para RPA y `MSG-FIJ-VR-006` / `MSG-FIJ-VR-008` para dictamen manual.
  - Consolidación atómica al 100% (`RN-FIJ-VR-003`): la solicitud permanece en `ATENCIÓN PENDIENTE` hasta dictaminar el 100% de sus partidas, calculando recién entonces `ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA` (`MSG-FIJ-VR-015`).
- **Fuera del Alcance:**
  - Consulta y filtrado de la bandeja principal (cubierto en `HU-FIJ-290`).
  - Actualización manual del código `VR ROBOT` (cubierto en `HU-FIJ-292`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor pulsa btnGestionarMateriales (HU-FIJ-290)"]) --> OpenModal["Abrir mdlGestionMateriales (Tabla 10 columnas)"]
    OpenModal --> ChooseChannel{"Canal de Resolución"}
    
    ChooseChannel -- CHECK RPA (ADICIONAR / DEVOLUCION) --> ConfirmRpa{"mdlAdvertenciaCheckRpa (MSG-FIJ-VR-003)"}
    ConfirmRpa -- Aceptar --> ExecRpa["Encolar partida en RPA / Outbox Kafka<br/>mdlExitoCheckRpa (MSG-FIJ-VR-005)"]
    
    ChooseChannel -- VALIDAR (Exclusivo DESPLIEGUE_SOPORTE) --> ConfirmVal{"mdlAdvertenciaValidarManual (MSG-FIJ-VR-006)"}
    ConfirmVal -- Aceptar --> ExecVal["Registrar validación manual auditable<br/>mdlExitoValidarManual (MSG-FIJ-VR-008)"]
    
    ChooseChannel -- RECHAZAR (Todo Gestor) --> CheckMotivo{"¿Sustento no vacío?"}
    CheckMotivo -- No --> ErrMotivo["🔴 Bloquear: MSG-FIJ-VR-010"]
    CheckMotivo -- Sí --> ConfirmRech{"mdlAdvertenciaValidarManual (MSG-FIJ-VR-006)"}
    ConfirmRech -- Aceptar --> ExecRech["Registrar rechazo con sustento"]
    
    ExecRpa --> Check100{"¿100% dictaminado? (RN-FIJ-VR-003)"}
    ExecVal --> Check100
    ExecRech --> Check100
    
    Check100 -- No --> KeepPending["Mantener ATENCIÓN PENDIENTE"]
    Check100 -- Sí --> Consolidate["Actualizar estado consolidado (MSG-FIJ-VR-015)"]
    KeepPending --> EndFlow(["🟢 Retorno a Bandeja"])
    Consolidate --> EndFlow
```

---

## Sección 2: Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Apertura del modal de atención con encabezado dinámico de obra
- **Dado que** un Gestor TDP pulsa `btnGestionarMateriales` en la bandeja (`HU-FIJ-290`),
- **Cuando** se despliega `mdlGestionMateriales`,
- **Entonces** muestra `"Itemplan: [CÓDIGO_ITEMPLAN]"`, la tabla `tblDetalleMateriales` de 10 columnas y los botones `"Aceptar"` y `"Cerrar"`.

### Escenario 2: Despacho `CHECK RPA` en `ADICIONAR` / `DEVOLUCION` con doble confirmación
- **Dado que** el gestor abre una solicitud con partidas `ADICIONAR` o `DEVOLUCION`,
- **Cuando** activa el ícono de `CHECK RPA`, pulsa `"Aceptar"` y confirma el diálogo `mdlAdvertenciaCheckRpa` (`MSG-FIJ-VR-003`),
- **Entonces** el sistema asigna la partida al robot RPA y muestra la confirmación `mdlExitoCheckRpa` (`MSG-FIJ-VR-005`).

### Escenario 3: Celda `CHECK RPA` vacía en solicitudes de tipo `MODIFICAR` (`RN-FIJ-VR-002`)
- **Dado que** el gestor abre una solicitud tipo `MODIFICAR`,
- **Entonces** la celda `CHECK RPA` se muestra vacía y sin control interactivo por estar pre-automatizada al 100%.

### Escenario 4: Columna `VALIDAR` vacía para gestores estándar vs. habilitada para `DESPLIEGUE_SOPORTE` (`RN-FIJ-VR-001`)
- **Dado que** un gestor estándar sin rol `DESPLIEGUE_SOPORTE` abre el modal,
- **Entonces** la columna `VALIDAR` permanece completamente vacía sin casillas de selección;
- **Mientras que** para un usuario autorizado `DESPLIEGUE_SOPORTE` (`JROMERO` / `AROMANI` en AS-IS), la casilla `[ ]` se habilita y al confirmar despliega `mdlAdvertenciaValidarManual` (`MSG-FIJ-VR-006`) seguido de `mdlExitoValidarManual` (`MSG-FIJ-VR-008`).

### Escenario 5: Rechazo motivado obligatorio (`MSG-FIJ-VR-010`)
- **Dado que** cualquier gestor autorizado ingresa sustento en `txtRechazar` y confirma,
- **Entonces** el sistema registra el rechazo formal; si intenta rechazar con `txtRechazar` vacío, el sistema bloquea la acción con `MSG-FIJ-VR-010`.

### Escenario 6: Consolidación atómica del estado general únicamente al 100% (`RN-FIJ-VR-003`)
- **Dado que** una solicitud contiene 6 partidas en estado `ATENCIÓN PENDIENTE`,
- **Cuando** se dictaminan 5 partidas, la cabecera conserva `ATENCIÓN PENDIENTE`,
- **Y cuando** se dictamina la sexta partida, el sistema actualiza la cabecera a `ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA` y notifica `MSG-FIJ-VR-015`.

---

## Sección 3: Reglas de Negocio Oficiales y Catálogo de Mensajes

### 3.1 Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría Transaccional | Bitácora inmutable de usuario, timestamp, estado anterior y nuevo para cada dictamen. |
| `RN-GLO-002` | Autenticación y Perfil Activo | Sesión activa con Permiso `128` y bloqueo SoD a contratas EECC. |
| `RN-FIJ-VR-001` | Segregación Estricta en Validación Manual | Casilla `VALIDAR` exclusiva para `DESPLIEGUE_SOPORTE`; celda vacía para gestores estándar; `RECHAZAR` abierto a todo gestor. |
| `RN-FIJ-VR-002` | Activación Diferenciada de `CHECK RPA` | Control interactivo en `ADICIONAR` y `DEVOLUCION`; celda vacía en `MODIFICAR`. |
| `RN-FIJ-VR-003` | Inmutabilidad de Estado Consolidado (100%) | Cabecera permanece en `ATENCIÓN PENDIENTE` hasta dictaminar el 100% de las partidas. |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO-BE | Mensajes normalizados ortográficamente sin erratas legacy. |
| `RN-FIJ-079` | Restricción de Autorización Especial | Coherencia estricta entre scopes/permisos autorizados y renderizado de controles críticos. |

### 3.2 Catálogo Oficial de Mensajes (AS-IS vs. TO-BE)

| Código | Evento | Texto AS-IS | Texto Oficial Saneado TO-BE |
| :---: | :--- | :--- | :--- |
| **`MSG-FIJ-VR-003`** | Advertencia CHECK RPA | `"Al aceptar, se confirmará que este material podrá enviar el robot."` | `"Al aceptar, se confirmará que este material podrá ser procesado por el robot RPA."` |
| **`MSG-FIJ-VR-005`** | Éxito CHECK RPA | `"se asigno el material: [CODIGO]para el robot"` / `"correcto"` | `"Se asignó el material de la solicitud [CODIGO_SOLICITUD] para el robot RPA exitosamente."` |
| **`MSG-FIJ-VR-006`** | Advertencia Validación | `"Al validar, ya no podrá modificar"` | `"Al validar, ya no podrá modificar la solicitud. ¿Está seguro de continuar?"` |
| **`MSG-FIJ-VR-008`** | Éxito Validación | `"ingreso correcto"` / `"correcto"` | `"La atención y validación manual de la Solicitud [CODIGO_SOLICITUD] ha sido procesada exitosamente."` |
| **`MSG-FIJ-VR-010`** | Rechazo sin sustento | Bloqueo en cliente | `"Debe ingresar obligatoriamente el sustento de rechazo en la columna RECHAZAR para continuar."` |
| **`MSG-FIJ-VR-015`** | Cierre consolidado 100% | Actualización directa | `"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."` |

---

## Sección 4: Especificación Técnica y Contratos OpenAPI

### 4.1 Contratos de API REST (OpenAPI 3.0)
- `GET /api/v1/fija/gestion-vr/solicitudes/{codigo}/materiales`: Recupera las 10 columnas del modal, `permite_check_rpa` por fila y bandera `can_manual_validate`.
- `POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/asignar-rpa` (`SCOPE_fija:vr:rpa:assign`): Activa `CHECK RPA` y publica evento en Amazon MSK vía Outbox.
- `POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/validar-manual` (`SCOPE_fija:vr:manual:validate`): Validación manual exclusiva `DESPLIEGUE_SOPORTE` con bloqueo pesimista `FOR UPDATE` y consolidación 100%.
- `POST /api/v1/fija/gestion-vr/solicitudes/{codigo}/rechazar-manual` (`SCOPE_fija:vr:reject`): Rechazo motivado obligatorio (`@NotBlank`) y consolidación 100%.

### 4.2 Modelo de Datos y Mensajería (Aurora PostgreSQL 16 + Amazon MSK)
- Columnas de dictamen en `fija_gestion_vr.solicitud_vale_reserva_detalle` (`flg_check_rpa`, `estado_item`, `motivo_rechazo`, `usuario_dictamen`, `fecha_dictamen`).
- Tabla inmutable `fija_gestion_vr.auditoria_atencion_vr` (`RN-GLO-001`) y tabla `fija_gestion_vr.outbox_event` hacia tópicos `fija.gestion-vr.rpa.asignado` y `fija.gestion-vr.solicitud.consolidada`.

### 4.3 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / DESPLIEGUE_SOPORTE
    participant Angular as SPA Angular 18+
    participant Backend as Spring Boot 3.3
    participant Aurora as Aurora PostgreSQL 16
    participant Kafka as Amazon MSK / RPA

    Operador->>Angular: Abre modal btnGestionarMateriales
    Angular->>Backend: GET /solicitudes/{codigo}/materiales
    Backend-->>Angular: 200 OK (partidas + can_manual_validate)

    alt Despacho RPA
        Operador->>Angular: CHECK RPA + Confirma MSG-FIJ-VR-003
        Angular->>Backend: POST /asignar-rpa
        Backend->>Aurora: TX UPDATE + Outbox
        Backend->>Kafka: Publica fija.gestion-vr.rpa.asignado
        Backend-->>Angular: 200 OK (MSG-FIJ-VR-005)
    else Validación Manual (Exclusivo DESPLIEGUE_SOPORTE)
        Operador->>Angular: Marca VALIDAR + Confirma MSG-FIJ-VR-006
        Angular->>Backend: POST /validar-manual (SCOPE_fija:vr:manual:validate)
        Backend->>Aurora: TX FOR UPDATE + Consolidación 100%
        Backend-->>Angular: 200 OK (MSG-FIJ-VR-008)
    else Rechazo Motivado
        Operador->>Angular: Motivo en txtRechazar + Confirma
        Angular->>Backend: POST /rechazar-manual
        Backend->>Aurora: TX FOR UPDATE + Consolidación 100%
        Backend-->>Angular: 200 OK
    end
```

---

## Sección 5: Trazabilidad, Dependencias y Evidencias Visuales

### 5.1 Matriz de Trazabilidad
- **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`).
- **Flujo Madre:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR` ([gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md)).
- **Permiso:** ID `128` + Rol Exclusivo `DESPLIEGUE_SOPORTE` (ID `106`).
- **Predecesora:** `HU-FIJ-290` | **Sucesoras:** `HU-FIJ-215`, `HU-FIJ-216`.

### 5.2 Galería de Evidencias Visuales Locales (10 Assets)

![Detalle Adicionar Estándar](assets/Detalle%20Adicionar.png)
*Figura 1: `ADICIONAR` — Usuario estándar (columna `VALIDAR` vacía).*

![Detalle Adicionar Especial](assets/Detalle%20Adicionar%20-%20usuario%20especial.png)
*Figura 2: `ADICIONAR` — Usuario autorizado `DESPLIEGUE_SOPORTE` (casilla `VALIDAR` habilitada).*

![Detalle Devolver Estándar](assets/Detalle%20Devolver.png)
*Figura 3: `DEVOLUCION` — Usuario estándar (6 partidas, columna `VALIDAR` vacía).*

![Detalle Devolver Especial](assets/Detalle%20Devolver%20-%20usuario%20especial.png)
*Figura 4: `DEVOLUCION` — Usuario autorizado `DESPLIEGUE_SOPORTE` (6 casillas `VALIDAR`).*

![Detalle Modificar Estándar](assets/Detalle%20Modificar.png)
*Figura 5: `MODIFICAR` — Usuario estándar (`CHECK RPA` vacía y `VALIDAR` vacía).*

![Detalle Modificar Especial](assets/Detalle%20Modificar%20-%20usuario%20especial.png)
*Figura 6: `MODIFICAR` — Usuario autorizado (`CHECK RPA` vacía y `VALIDAR` habilitada).*

![Advertencia CHECK RPA](assets/Mensaje%20de%20validación%20check%20rpa.png)
*Figura 7: Diálogo de advertencia previo al envío al robot RPA.*

![Confirmación CHECK RPA](assets/Mensaje%20confirmación%20check%20rpa.png)
*Figura 8: Confirmación de éxito de asignación al robot RPA.*

![Advertencia Validación Manual](assets/Mensaje%20validación.png)
*Figura 9: Diálogo de advertencia previo a la validación manual irreversible.*

![Confirmación Validación Manual](assets/Mensaje%20confirmación.png)
*Figura 10: Confirmación de éxito tras validación manual.*

### 5.3 Enlaces a Entregables Hermanos en el Repositorio
- [HU-FIJ-291-funcional.md](HU-FIJ-291-funcional.md) — Especificación Funcional Detallada (10 Secciones).
- [HU-FIJ-291-funcional.html](HU-FIJ-291-funcional.html) — Visor Interactivo Funcional (Tailwind + Mermaid Pan & Zoom).
- [HU-FIJ-291-tecnica.md](HU-FIJ-291-tecnica.md) — Especificación Técnica SDD (Spring Boot 3 + Outbox MSK + Aurora).
- [HU-FIJ-291-tecnica.html](HU-FIJ-291-tecnica.html) — Visor Interactivo Técnico en Dark Mode.
