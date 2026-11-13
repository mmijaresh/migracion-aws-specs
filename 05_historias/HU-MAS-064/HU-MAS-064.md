---
id: "HU-MAS-064"
code: "HU-MAS-064"
title: "Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable"
status: "Generated"
priority: "Low"
estimate_story_points: 6.00
dev_hours: 8.00
qa_hours: 2.00
arch_hours: 4.00
total_hours: 20.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-061"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-064"
  - "MSG-MAS-CNF-064"
  - "MSG-MAS-CFS-003"
  - "MSG-MAS-SEC-002"
flow_reference: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-064: Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-064` |
| **Título** | Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Configuración de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`) |
| **Complejidad / Estimación** | Baja / 6.00 Story Points (8h Dev, 2h QA, 4h Arq = 20h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX |

### Declaración de la Historia
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** seleccionar una asignación activa en la grilla de enlaces y solicitar su desvinculación a través de un diálogo de confirmación seguro,  
**Para** retirar la vigencia de líneas presupuestarias vencidas o reasignadas, impidiendo que futuras obras del subproyecto imputen costos sobre combinatorias caducas y preservando la trazabilidad histórica de obras preexistentes (`RN-MAS-022`, `RN-GLO-001`).

---

## 2. Especificación Funcional

### 2.1 Alcance y Componentes del Negocio
- **Disparador:** Icono de papelera `icnAccionDesvincularFila` en la grilla principal de consulta (`HU-MAS-061`), protegido por scope de seguridad `mas_despliegue:presupuesto:subproyecto_linea:delete`.
- **Diálogo Modal de Confirmación (`mdlConfirmacionDesvinculacion`):**
  - Despliega el texto de advertencia `MSG-MAS-CNF-064` indicando el subproyecto y línea a desvincular.
  - Alerta de impacto: aclara que futuras obras no podrán imputar sobre la relación que se da de baja.
  - Botón `btnCancelarDesvinculacion`: Cierra el modal sin enviar solicitudes ni alterar la base de datos.
  - Botón `btnConfirmarDesvinculacion`: Ejecuta la baja lógica enviando una petición `DELETE` con spinner de procesamiento.
- **Baja Lógica / Soft Delete con Auditoría Inmutable (`RN-GLO-001`):**
  - La relación no se elimina físicamente; se actualiza `estado = 0`, persistiendo el usuario cancelador y la fecha/hora de la baja.
  - El índice condicional único `uq_subproyecto_linea_comb_activo` se libera automáticamente para que en el futuro pueda reasignarse si fuera requerido.
- **Comportamiento Reactivo Frontend:** Remoción inmediata de la fila en la grilla sin recarga completa de la página y emisión del mensaje oficial `MSG-MAS-SUC-064`.

### 2.2 Diagrama de Flujo Funcional

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Consola HU-MAS-061 y Modal)"]
        UI_ROW["1. Clic en icono 'icnAccionDesvincularFila' en grilla"]
        UI_MODAL["2. Apertura del Modal 'mdlConfirmacionDesvinculacion'"]
        UI_TEXT["3. Muestra mensaje de advertencia MSG-MAS-CNF-064"]
        UI_DEC{"¿Usuario confirma desvinculación?"}
        UI_CANCEL["4a. Clic en Cancelar: Cierre de modal sin cambios"]
        UI_CONFIRM["4b. Clic en 'Confirmar Desvinculación'"]
        UI_OK["5. Notificación Toast MSG-MAS-SUC-064 y remoción de fila"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_AUTH{"¿Usuario cuenta con permiso RBAC? (RN-GLO-002)"}
        VAL_EXIST{"¿Relación activa existe en DB?"}
        SOFT_DELETE["Actualizar estado = 0, fecha y usuario de baja (RN-GLO-001)"]
        BLOCK_FUTURAS["Bloquear futuras imputaciones para el subproyecto (RN-MAS-022)"]
    end

    A --> UI_ROW
    UI_ROW --> UI_MODAL
    UI_MODAL --> UI_TEXT
    UI_TEXT --> UI_DEC

    UI_DEC -- "No" --> UI_CANCEL
    UI_DEC -- "Sí" --> UI_CONFIRM

    UI_CONFIRM --> VAL_AUTH
    VAL_AUTH -- "Sin permisos" --> UI_OK
    VAL_AUTH -- "Autorizado" --> VAL_EXIST

    VAL_EXIST -- "Existe" --> SOFT_DELETE
    SOFT_DELETE --> BLOCK_FUTURAS
    BLOCK_FUTURAS --> UI_OK
    UI_OK --> A
```

### 2.3 Reglas de Negocio Vinculadas
- **`RN-MAS-010` (Exclusividad Subproyectos OPEX):** La desvinculación aplica exclusivamente a estructuras de gasto corriente operativo.
- **`RN-MAS-022` (Control Presupuestal y Bloqueo de Nuevas Imputaciones):** Al darse de baja la relación, el motor presupuestal impide de forma inmediata la creación o cotización de nuevas obras para dicho subproyecto bajo la combinación desvinculada.
- **`RN-GLO-001` (Auditoría Inmutable de Baja Lógica):** Se prohíbe el Hard Delete. Se actualizan inmutablemente `estado = 0`, `fecha_modificacion = CURRENT_TIMESTAMP` y `id_usuario_modificacion = :usuarioSesion`.
- **`RN-GLO-002` (Control de Acceso RBAC):** Requiere sesión activa y pertenencia al scope `mas_despliegue:presupuesto:subproyecto_linea:delete`.

---

## 3. Especificación Técnica y Arquitectura de Integración

### 3.1 Contrato REST OpenAPI 3.0
- **Método y Ruta:** `DELETE /presupuesto/subproyectos-lineas/{idAsignacion}`
- **Parámetro Path:** `idAsignacion` (int64, requerido)
- **Seguridad:** Bearer JWT con scope `mas_despliegue:presupuesto:subproyecto_linea:delete`
- **Respuesta Exitosa (HTTP 200 OK):**
  ```json
  {
    "idAsignacion": 4501,
    "estado": 0,
    "mensaje": "Enlace de subproyecto desvinculado exitosamente.",
    "fechaDesvinculacion": "2026-11-11T17:50:00Z",
    "idUsuarioCancela": "calvarado"
  }
  ```
- **Respuesta No Encontrado (HTTP 404 Not Found):**
  ```json
  {
    "type": "https://api.telefonica.com/errors/not-found",
    "title": "Not Found",
    "status": 404,
    "detail": "La asignación especificada no existe o ya se encuentra inactiva."
  }
  ```

### 3.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Clic en icono icnAccionDesvincularFila (id: 4501)
    FE->>FE: Despliega modal de confirmación con MSG-MAS-CNF-064
    User->>FE: Clic en btnConfirmarDesvinculacion
    FE->>AGW: DELETE /api/v1/presupuesto/subproyectos-lineas/4501 (Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:subproyecto_linea:delete'
    AGW->>MS: Enruta petición con usuario propagado

    MS->>DB: SELECT * FROM subproyecto_lineaopex_combinatoria WHERE id_asignacion = 4501 AND estado = 1
    DB-->>MS: Retorna registro activo

    MS->>DB: UPDATE subproyecto_lineaopex_combinatoria SET estado = 0, fecha_modificacion = NOW(), id_usuario_modificacion = :user WHERE id_asignacion = 4501
    DB-->>MS: Confirmación de actualización (1 fila afectada)

    MS-->>AGW: HTTP 200 OK (DesvinculacionSubproyectoResponse)
    AGW-->>FE: HTTP 200 OK
    FE->>FE: Cierra modal, emite MSG-MAS-SUC-064 y remueve fila de la grilla
    FE-->>User: Despliega Toast de confirmación
```

### 3.3 Sentencia SQL de Baja Lógica (Aurora PostgreSQL)
```sql
UPDATE subproyecto_lineaopex_combinatoria
SET estado = 0,
    fecha_modificacion = CURRENT_TIMESTAMP,
    id_usuario_modificacion = :idUsuarioSesion
WHERE id_asignacion = :idAsignacion
  AND estado = 1;
```

---

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Desvinculación exitosa de un subproyecto respecto a su línea OPEX (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:delete" está autenticado en la consola,
- **Y** visualiza en la grilla la asignación del subproyecto "SUB-MANT-FO-2024" con la línea "Mantenimiento Fibra",
- **Cuando** hace clic en el icono `icnAccionDesvincularFila` de dicha fila,
- **Y** confirma la acción en el modal `mdlConfirmacionDesvinculacion`,
- **Entonces** el sistema procesa la baja lógica en `subproyecto_lineaopex_combinatoria` (`estado = 0`),
- **Y** cierra el diálogo modal,
- **Y** muestra la notificación de éxito oficial `MSG-MAS-SUC-064`: *"Enlace de subproyecto desvinculado exitosamente."*,
- **Y** remueve reactivamente la fila de la grilla de asignaciones.

### Escenario 2: Ocultamiento del control de desvinculación para usuarios sin privilegios
- **Dado que** un usuario con rol de solo lectura ingresa a la consola de enlaces de subproyecto,
- **Cuando** inspecciona las filas de la grilla `tblEnlacesSubproyectoLinea`,
- **Entonces** el icono `icnAccionDesvincularFila` no se visualiza en la columna de acciones.

### Escenario 3: Cancelación de la desvinculación y preservación de la asignación
- **Dado que** el analista abrió el modal de confirmación de desvinculación,
- **Cuando** hace clic en el botón `btnCancelarDesvinculacion`,
- **Entonces** el modal se cierra sin enviar ninguna petición al servidor,
- **Y** la asignación permanece activa en la base de datos y visible en la grilla.

---

## 5. Trazabilidad, Dependencias y Enlaces

### 5.1 Enlaces de Documentación Local
- **Especificación Funcional Detallada:** [HU-MAS-064-funcional.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-064/HU-MAS-064-funcional.md)
- **Visor Funcional Interactivo:** [HU-MAS-064-funcional.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-064/HU-MAS-064-funcional.html)
- **Especificación Técnica Detallada (SDD):** [HU-MAS-064-tecnica.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-064/HU-MAS-064-tecnica.md)
- **Visor Técnico Interactivo (SDD):** [HU-MAS-064-tecnica.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-064/HU-MAS-064-tecnica.html)

### 5.2 Dependencias del Framework HubLean
- **Historia Prerrequisito:** `HU-MAS-061` (Consola de Consulta y Visualización de Enlaces).
- **Historias Hermanas:** `HU-MAS-062` (Asignación Unitaria), `HU-MAS-063` (Importación Masiva).
- **Historia Siguiente:** `HU-MAS-065` (Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual).

