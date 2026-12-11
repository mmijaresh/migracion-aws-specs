---
id: "HU-FIJ-292"
title: "Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT"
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
  - "RN-FIJ-023"
  - "RN-FIJ-VR-004"
  - "RN-FIJ-VR-005"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "Medium"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / MatDialog / Reactive Forms / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / Bean Validation / Transactional Outbox)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2)"
  messaging: "Amazon MSK (Kafka) — Sincronización RPASAPUSER"
last_updated: "2026-12-02"
---

# HU-FIJ-292 — Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-292` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-GETBANDEJASOLICITUDVR` |
| **Ruta del Flujo** | [gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md) |
| **Historia Precedente** | `HU-FIJ-290` (Consulta y Filtrado Multicriterio en Bandeja Solicitud VR) |
| **Historia Hermana** | `HU-FIJ-291` (Modal de Atención de Materiales y Dictamen) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Media |

### Narrativa de la Historia de Usuario
**COMO** Gestor Especializado de Integratel (TDP) con atribución autorizada para administrar códigos de Vale de Reserva del robot RPA,  
**QUIERO** accionar el botón secundario `btnEditarVrRobot` sobre una fila de la bandeja para desplegar el modal `mdlEditarVrRobot` con encabezado tricompuesto (`Itemplan, PTR, CODIGO`), digitar el nuevo código `VR ROBOT` bajo validación estricta de exactamente 7 dígitos numéricos, confirmar la advertencia mediante el diálogo con opciones `"SI"` y `"NO"`, y persistir el cambio actualizando la columna `VR ROBOT` en caliente sin recargar la página,  
**PARA** rectificar o alinear oportunamente el Vale de Reserva que el robot RPA (`RPASAPUSER`) consume al ejecutar transacciones en SAP, resolviendo quiebres de sincronización bajo control estricto de seguridad y auditoría.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Acceso exclusivo gobernado por `RN-FIJ-079` (usuarios `JROMERO` y `AROMANI` en línea base AS-IS; scope `fija:vr:robot:update` en TO-BE, pendiente de definición formal de negocio). Bloqueo total SoD a contratas EECC.
  - Modal `mdlEditarVrRobot` con encabezado tricompuesto `Itemplan: [ITEMPLAN], PTR: [PTR], CODIGO: [CODIGO]`, campo `txtVrRobot` con foco automático y botones `"Aceptar"` y `"Cerrar"`.
  - Validación de máscara estricta de 7 dígitos numéricos (`^[0-9]{7}$`, `RN-FIJ-023` y `RN-FIJ-VR-004`) con alerta `MSG-FIJ-VR-011`.
  - Diálogo confirmatorio `mdlConfirmacionVrRobot` (`MSG-FIJ-VR-012`) con opciones `"SI"` y `"NO"`.
  - Persistencia transaccional idempotente (`PUT`), bitácora inmutable de valores anterior y nuevo (`RN-GLO-001`), publicación Outbox a Amazon MSK para sincronización de `RPASAPUSER`, notificación `mdlExitoVrRobot` (`MSG-FIJ-VR-013`) y refresco en caliente de la grilla sin recarga.
- **Fuera del Alcance:**
  - Consulta y filtrado de la bandeja principal (`HU-FIJ-290`).
  - Gestión de partidas de materiales, despacho `CHECK RPA` y validación manual (`HU-FIJ-291`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario Especial pulsa btnEditarVrRobot (HU-FIJ-290)"]) --> OpenModal["Abrir mdlEditarVrRobot<br/>Encabezado: Itemplan, PTR, CODIGO + txtVrRobot"]
    OpenModal --> Action{"Acción"}
    Action -- Cerrar --> EndFlow(["🟢 Retorno a Bandeja"])
    Action -- Aceptar --> CheckMask{"¿Exactamente 7 dígitos?<br/>(RN-FIJ-VR-004)"}
    CheckMask -- No --> ErrMask["🔴 Mostrar MSG-FIJ-VR-011"]
    ErrMask --> OpenModal
    CheckMask -- Sí --> Confirm{"mdlConfirmacionVrRobot (MSG-FIJ-VR-012)<br/>SI / NO"}
    Confirm -- NO --> OpenModal
    Confirm -- SI --> Persist["PUT /vr-robot + Auditoría + Outbox MSK<br/>Actualizar grilla en caliente"]
    Persist --> Success["mdlExitoVrRobot (MSG-FIJ-VR-013)"]
    Success --> EndFlow
```

---

## Sección 2: Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Actualización exitosa de `VR ROBOT` con confirmación y refresco en caliente (Happy Path)
- **Dado que** un usuario autorizado acciona `btnEditarVrRobot` sobre la solicitud `"201935466"`,
- **Cuando** ingresa `"6124350"` en `txtVrRobot`, pulsa `"Aceptar"` y confirma `"SI"` en `mdlConfirmacionVrRobot` (`MSG-FIJ-VR-012`),
- **Entonces** el sistema persiste el valor con auditoría inmutable, cierra `mdlEditarVrRobot`, muestra `mdlExitoVrRobot` (`MSG-FIJ-VR-013`) y actualiza `"6124350"` en la columna `VR ROBOT` de la grilla sin recargar la página.

### Escenario 2: Bloqueo por formato inválido o longitud distinta a 7 dígitos (`RN-FIJ-VR-004`)
- **Dado que** el gestor ingresa un valor vacío, con longitud distinta a 7 dígitos (ej. `"12345"`) o caracteres no numéricos y pulsa `"Aceptar"`,
- **Entonces** el sistema impide abrir la confirmación y despliega `MSG-FIJ-VR-011`: `"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."`.

### Escenario 3: Cancelación mediante `"NO"` en diálogo confirmatorio
- **Dado que** se despliega `mdlConfirmacionVrRobot`,
- **Cuando** el gestor pulsa `"NO"`,
- **Entonces** se cierra el diálogo de advertencia y `mdlEditarVrRobot` permanece abierto conservando el valor digitado.

### Escenario 4: Bloqueo de visualización y ejecución para usuarios sin atribución especial (`RN-FIJ-079`)
- **Dado que** un gestor estándar sin atribución especial accede a `/getBandejaSolicitudVr`,
- **Entonces** `btnEditarVrRobot` no se renderiza y cualquier llamada directa a `PUT /vr-robot` recibe HTTP `403 Forbidden`.

---

## Sección 3: Reglas de Negocio Oficiales y Catálogo de Mensajes

### 3.1 Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría Transaccional | Bitácora inmutable de usuario, timestamp, valor previo y valor actualizado. |
| `RN-GLO-002` | Segregación SoD | Bloqueo total a contratas colaboradoras (EECC). |
| `RN-FIJ-023` | Formato de Vale de Reserva | Exactamente 7 dígitos numéricos (`^[0-9]{7}$`). |
| `RN-FIJ-VR-004` | Validación Estricta de `VR ROBOT` | Rechaza valores vacíos, alfanuméricos o de longitud distinta a 7 dígitos (`MSG-FIJ-VR-011`). |
| `RN-FIJ-VR-005` | Estandarización de Feedback TO-BE | Textos saneados ortográficamente respecto a los mensajes heredados AS-IS. |
| `RN-FIJ-079` | Restricción Exclusiva de Visibilidad y Ejecución | Restringido nominalmente a `JROMERO` / `AROMANI` en AS-IS; scope `fija:vr:robot:update` en TO-BE sujeto a decisión de negocio. |

### 3.2 Catálogo Oficial de Mensajes (AS-IS vs. TO-BE)

| Código | Texto AS-IS | Texto Oficial Saneado TO-BE |
| :---: | :--- | :--- |
| **`MSG-FIJ-VR-011`** | Bloqueo de validación en cliente | `"El código de VR ROBOT debe contener exactamente 7 dígitos numéricos."` |
| **`MSG-FIJ-VR-012`** | `"Esta seguro de actualizar el vr de robot?? Asegurese de validar la informacion."` | `"¿Está seguro de actualizar el VR de robot? Asegúrese de validar la información."` |
| **`MSG-FIJ-VR-013`** | `"Se actualizo codigo de robot correctamente"` / `"correcto"` | `"Se actualizó el código de robot correctamente. El Vale de Reserva del Robot para la Solicitud [CODIGO_SOLICITUD] ha sido actualizado a [VR_ROBOT]."` |

---

## Sección 4: Especificación Técnica y Contratos OpenAPI

### 4.1 Contrato de API REST (OpenAPI 3.0)
- `PUT /api/v1/fija/gestion-vr/solicitudes/{codigo}/vr-robot` (`@PreAuthorize("hasAuthority('SCOPE_fija:vr:robot:update') and !hasRole('EECC')")`): Valida `@Pattern(regexp = "^[0-9]{7}$")`, actualiza `vale_reserva_robot`, registra auditoría inmutable y publica evento `fija.gestion-vr.vr-robot.actualizado` vía Outbox en Amazon MSK.

### 4.2 Integridad en Base de Datos (PostgreSQL 16 Aurora)
- Columna `vale_reserva_robot VARCHAR(7)` con constraint `CHECK (vale_reserva_robot IS NULL OR vale_reserva_robot ~ '^[0-9]{7}$')` en `fija_gestion_vr.solicitud_vale_reserva`, con registro inmutable en `fija_gestion_vr.auditoria_atencion_vr`.

### 4.3 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Usuario Especial (RN-FIJ-079)
    participant Angular as SPA Angular 18+
    participant Backend as Spring Boot 3.3
    participant Aurora as Aurora PostgreSQL 16
    participant Kafka as Amazon MSK / RPA

    Gestor->>Angular: Abre mdlEditarVrRobot y digita 7 dígitos
    Angular->>Gestor: Confirma mdlConfirmacionVrRobot (SI / NO)
    Gestor->>Angular: Clic en SI
    Angular->>Backend: PUT /solicitudes/{codigo}/vr-robot (SCOPE_fija:vr:robot:update)
    Backend->>Aurora: TX UPDATE + INSERT auditoria + INSERT outbox
    Backend->>Kafka: Publica fija.gestion-vr.vr-robot.actualizado
    Backend-->>Angular: 200 OK (vr_robot_actual + MSG-FIJ-VR-013)
    Angular-->>Gestor: Cierra modal, actualiza celda en caliente y muestra mdlExitoVrRobot
```

---

## Sección 5: Trazabilidad, Dependencias y Evidencias Visuales

### 5.1 Matriz de Trazabilidad
- **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`).
- **Flujo Madre:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR` ([gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md)).
- **Autorización:** Permiso `128` + `RN-FIJ-079` (`SCOPE_fija:vr:robot:update`).
- **Predecesora:** `HU-FIJ-290` | **Hermana:** `HU-FIJ-291`.

### 5.2 Galería de Evidencias Visuales Locales

![Modal Editar VR Robot](assets/Edit%20VR%20Robot.png)
*Figura 1: Modal `mdlEditarVrRobot` con encabezado tricompuesto y campo `VR ROBOT`.*

![Confirmación VR Robot](assets/Mensaje%20de%20validación.png)
*Figura 2: Diálogo de advertencia confirmatoria con botones `"SI"` y `"NO"`.*

![Éxito VR Robot](assets/Mensaje%20de%20confirmación.png)
*Figura 3: Diálogo de confirmación exitosa con la grilla principal actualizada al fondo.*

### 5.3 Enlaces a Entregables Hermanos en el Repositorio
- [HU-FIJ-292-funcional.md](HU-FIJ-292-funcional.md) — Especificación Funcional Detallada (10 Secciones).
- [HU-FIJ-292-funcional.html](HU-FIJ-292-funcional.html) — Visor Interactivo Funcional (Tailwind + Mermaid Pan & Zoom).
- [HU-FIJ-292-tecnica.md](HU-FIJ-292-tecnica.md) — Especificación Técnica SDD (Spring Boot 3 + PUT Idempotente + Outbox MSK).
- [HU-FIJ-292-tecnica.html](HU-FIJ-292-tecnica.html) — Visor Interactivo Técnico en Dark Mode.
