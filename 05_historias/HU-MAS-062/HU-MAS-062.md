---
id: "HU-MAS-062"
code: "HU-MAS-062"
title: "Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable"
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 10.00
qa_hours: 2.00
arch_hours: 4.00
total_hours: 24.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
  - "HU-MAS-061"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-062"
  - "MSG-MAS-CFS-002"
  - "MSG-MAS-VAL-001"
  - "MSG-MAS-ERR-062"
flow_reference: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-062: Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-062` |
| **Título** | Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Configuración de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 2h QA, 4h Arq = 24h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC (Operador/Formulador), Supervisor de Finanzas (Aprobador/Auditor) |

### Declaración de la Historia
**Como** Analista GETEC o Supervisor de Finanzas de la Unidad de Gestión Operativa,  
**Quiero** disponer de un formulario modal interactivo (`mdlAsignarSubproyectoLinea`) para seleccionar un Subproyecto OPEX, asociarlo a una Línea OPEX Fase y vincularle una Combinatoria Contable oficial,  
**Para** asegurar la correcta imputación financiera y presupuestaria en las compras de obras y servicios operativos, garantizando la prevención estricta de duplicidades (`RN-MAS-022`).

---

## 2. Especificación Funcional

### 2.1 Alcance y Componentes del Negocio
- **Invocación:** Botón *"Asignar Subproyecto"* ubicado en la barra de acciones de la consola de consulta (`HU-MAS-061`).
- **Formulario Modal Asistido:**
  - `cboSubproyecto`: Selector con autocompletado que lista únicamente subproyectos clasificados como OPEX (`RN-MAS-010`).
  - `cboLineaOpexFase`: Selector de líneas presupuestarias activas para la fase operativa vigente.
  - `cboCombinatoriaContable`: Selector de combinatorias contables oficiales activas (`HU-MAS-058`).
- **Validación de Unicidad (`RN-MAS-022`):** La combinación `(Subproyecto, Línea OPEX Fase, Combinatoria)` es única en estado activo. Ante duplicados, el sistema emite el mensaje `MSG-MAS-CFS-002` y rechaza la inserción.
- **Auditoría Transaccional (`RN-GLO-001`):** El registro se inicializa con `estado = 1`, persistiendo el usuario de sesión y la fecha/hora del servidor.

### 2.2 Diagrama de Flujo Funcional

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Consola y Modal)"]
        UI_BTN["1. Clic en 'Asignar Subproyecto' en Consola HU-MAS-061"]
        UI_MODAL["2. Apertura del Modal 'mdlAsignarSubproyectoLinea'"]
        UI_SELECT["3. Selección de Subproyecto, Línea OPEX y Combinatoria"]
        UI_SAVE["4. Clic en 'Guardar Asignación'"]
        UI_ERR["5a. Despliegue de Alerta de Validación / Duplicidad"]
        UI_OK["5b. Despliegue de Notificación de Éxito y Cierre de Modal"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_REQ{"¿Campos mandatorios completos?"}
        VAL_OPEX{"¿Subproyecto es de tipo OPEX? (RN-MAS-010)"}
        VAL_DUP{"¿Combinación ya existe? (RN-MAS-022)"}
        REG_SAVE["Persistir asignación con estado ACTIVO y Auditoría (RN-GLO-001)"]
        NOTIF_LISTA["Actualizar y refrescar grilla principal en HU-MAS-061"]
    end

    A --> UI_BTN
    UI_BTN --> UI_MODAL
    UI_MODAL --> UI_SELECT
    UI_SELECT --> UI_SAVE
    UI_SAVE --> VAL_REQ

    VAL_REQ -- "No" --> UI_ERR
    VAL_REQ -- "Sí" --> VAL_OPEX

    VAL_OPEX -- "No" --> UI_ERR
    VAL_OPEX -- "Sí" --> VAL_DUP

    VAL_DUP -- "Existe duplicado" --> UI_ERR
    VAL_DUP -- "No existe (Válido)" --> REG_SAVE

    REG_SAVE --> NOTIF_LISTA
    NOTIF_LISTA --> UI_OK
    UI_OK --> A
```

### 2.3 Reglas de Negocio Vinculadas
- **`RN-MAS-022` (Unicidad de la Asignación):** No se permite la duplicidad de la relación funcional entre un Subproyecto, una Línea OPEX Fase y una Combinatoria Contable.
- **`RN-MAS-010` (Exclusividad Subproyectos OPEX):** Solo se admiten y listan subproyectos con tipo de gasto operativo (OPEX).
- **`RN-GLO-001` (Auditoría Transaccional):** Todo registro persiste inmutablemente el usuario, timestamp y estado inicial 1 (Activo).
- **`RN-GLO-002` (Control RBAC):** Restringido a roles autorizados con scope `mas_despliegue:presupuesto:subproyecto_linea:create`.

---

## 3. Especificación Técnica y Arquitectura de Integración

### 3.1 Contrato REST OpenAPI 3.0
- **Método y Ruta:** `POST /presupuesto/subproyectos-lineas`
- **Seguridad:** Bearer Token JWT (Scope: `mas_despliegue:presupuesto:subproyecto_linea:create`)
- **Payload Request:**
  ```json
  {
    "idSubProyecto": 101,
    "idLineaOpexFase": 201,
    "idCombinatoria": 301
  }
  ```
- **Respuesta Exitosa (HTTP 201 Created):**
  ```json
  {
    "idAsignacion": 4501,
    "idSubProyecto": 101,
    "idLineaOpexFase": 201,
    "idCombinatoria": 301,
    "estado": 1,
    "fechaRegistro": "2026-11-11T17:30:00Z",
    "idUsuarioRegistro": "calvarado",
    "mensaje": "La asignación del Subproyecto a la Línea OPEX y Combinatoria Contable se registró exitosamente."
  }
  ```
- **Respuesta Conflicto (HTTP 409 Conflict - RFC 7807):**
  ```json
  {
    "type": "https://api.telefonica.com/errors/conflict",
    "title": "Conflict",
    "status": 409,
    "detail": "El subproyecto ya se encuentra asociado a esta línea y combinatoria contable (RN-MAS-022).",
    "instance": "/api/v1/presupuesto/subproyectos-lineas"
  }
  ```

### 3.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 17+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Selecciona Subproyecto, Línea OPEX y Combinatoria en modal
    User->>FE: Clic en "Guardar Asignación"
    FE->>FE: Valida completitud de campos en cliente

    FE->>AGW: POST /api/v1/presupuesto/subproyectos-lineas (Bearer JWT, JSON)
    AGW->>AGW: Inspecciona token y valida scope 'mas_despliegue:presupuesto:subproyecto_linea:create'
    AGW->>MS: Enruta petición con headers de usuario propagados

    MS->>MS: Valida @Valid DTO AsignacionSubproyectoLineaRequest

    MS->>DB: SELECT count(1) FROM subproyecto WHERE id_subproyecto = :id AND tipo_gasto = 'OPEX' AND estado = 1
    DB-->>MS: Retorna 1 (Subproyecto OPEX válido)

    MS->>DB: SELECT count(1) FROM subproyecto_lineaopex_combinatoria WHERE id_subproyecto = :sub AND id_linea_opex_fase = :lin AND id_combinatoria = :comb AND estado = 1
    DB-->>MS: Retorna 0 (No existe duplicado)

    alt Si ya existe relación activa (RN-MAS-022)
        MS-->>FE: HTTP 409 Conflict (RFC 7807: MSG-MAS-CFS-002)
        FE-->>User: Despliega alerta de conflicto en el modal
    else Si no existe relación (Camino Válido)
        MS->>DB: INSERT INTO subproyecto_lineaopex_combinatoria (id_subproyecto, id_linea_opex_fase, id_combinatoria, estado, fecha_registro, id_usuario_registro) VALUES (...)
        DB-->>MS: Retorna registro generado con id_asignacion
        MS-->>AGW: HTTP 201 Created (AsignacionSubproyectoLineaResponse)
        AGW-->>FE: HTTP 201 Created
        FE->>FE: Cierra modal y refresca grilla HU-MAS-061
        FE-->>User: Muestra notificación de éxito MSG-MAS-SUC-062
    end
```

### 3.3 Modelo de Persistencia (PostgreSQL / Flyway `V1.32`)
```sql
CREATE TABLE IF NOT EXISTS subproyecto_lineaopex_combinatoria (
    id_asignacion BIGSERIAL PRIMARY KEY,
    id_subproyecto BIGINT NOT NULL,
    id_linea_opex_fase BIGINT NOT NULL,
    id_combinatoria BIGINT NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1 CHECK (estado IN (0, 1)),
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_modificacion TIMESTAMPTZ,
    id_usuario_modificacion VARCHAR(50),

    CONSTRAINT fk_subproj_linea_subproyecto FOREIGN KEY (id_subproyecto)
        REFERENCES subproyecto (id_subproyecto),
    CONSTRAINT fk_subproj_linea_fase FOREIGN KEY (id_linea_opex_fase)
        REFERENCES linea_opex_fase (id_linea_opex_fase),
    CONSTRAINT fk_subproj_linea_combinatoria FOREIGN KEY (id_combinatoria)
        REFERENCES combinatoria_contable_opex (id_combinatoria)
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_subproyecto_linea_comb_activo
    ON subproyecto_lineaopex_combinatoria (id_subproyecto, id_linea_opex_fase, id_combinatoria)
    WHERE estado = 1;
```

---

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Asignación unitaria exitosa (Camino Feliz)
- **Dado que** el Analista GETEC completa el formulario modal con Subproyecto, Línea OPEX y Combinatoria válidos,
- **Cuando** presiona el botón *"Guardar Asignación"*,
- **Entonces** el sistema valida que no exista duplicidad (`RN-MAS-022`),
- **Y** persiste la asignación con estado ACTIVO y datos de auditoría (`RN-GLO-001`),
- **Y** muestra el mensaje de éxito `MSG-MAS-SUC-062`: *"La asignación del Subproyecto a la Línea OPEX y Combinatoria Contable se registró exitosamente."*,
- **Y** cierra el modal actualizando automáticamente la grilla de consulta.

### Escenario 2: Rechazo por combinación duplicada existente (`RN-MAS-022`)
- **Dado que** ya existe en el sistema una asignación activa idéntica para los 3 parámetros seleccionados,
- **Cuando** el usuario intenta guardar dicha combinación en el modal,
- **Entonces** el sistema detecta la duplicidad, detiene el guardado sin alterar la base de datos,
- **Y** mantiene el modal abierto emitiendo la alerta de conflicto `MSG-MAS-CFS-002`: *"El subproyecto ya se encuentra asociado a esta línea y combinatoria contable."*.

---

## 5. Trazabilidad, Dependencias y Enlaces

### 5.1 Enlaces de Documentación Local
- **Especificación Funcional Detallada:** [HU-MAS-062-funcional.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-062/HU-MAS-062-funcional.md)
- **Visor Funcional Interactivo:** [HU-MAS-062-funcional.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-062/HU-MAS-062-funcional.html)
- **Especificación Técnica Detallada (SDD):** [HU-MAS-062-tecnica.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-062/HU-MAS-062-tecnica.md)
- **Visor Técnico Interactivo (SDD):** [HU-MAS-062-tecnica.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-062/HU-MAS-062-tecnica.html)

### 5.2 Dependencias del Framework HubLean
- **Historias Prerrequisito:** `HU-MAS-058` (Catálogo de Combinatorias OPEX), `HU-MAS-061` (Consola de Consulta de Enlaces).
- **Historias Posteriores:** `HU-MAS-063` (Importación Masiva de Enlaces), `HU-MAS-064` (Desvinculación Controlada).

