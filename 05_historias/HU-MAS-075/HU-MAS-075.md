---
id: "HU-MAS-075"
code: "HU-MAS-075"
title: "Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP"
status: Validado_Funcional
priority: "Low"
estimate_story_points: 6.00
dev_hours: 8.00
qa_hours: 4.00
infra_hours: 2.00
total_hours: 20.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-073"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-075"
  - "MSG-MAS-CNF-075"
  - "MSG-MAS-MAR-001"
  - "MSG-MAS-MAR-002"
  - "MSG-MAS-MAR-004"
  - "MSG-MAS-ERR-075"
flow_reference: "FLUJO-MAS-ADM-PRE-MARGEN-PEP"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-075: Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-075` |
| **Título** | Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas CAPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-MARGEN-PEP` (`02_contexto/flujos/mas_despliegue/administrativo/margen_pep.md`) |
| **Complejidad / Estimación** | Baja / 6.00 Story Points (8h Dev, 4h QA, 2h Infra = 20h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero CAPEX |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero de Más Despliegue,  
**Quiero** abrir un diálogo modal interactivo para categorizar o actualizar la tipología operativa de margen de un elemento PEP 1 (especialmente para aquellos identificados en estado 'SIN TIPO'), seleccionando una categoría estandarizada del catálogo corporativo,  
**Para** clasificar de manera formal el ámbito y política de tolerancia de los elementos PEP según los lineamientos de auditoría financiera de Telefónica e Integratel, facilitando reportes segmentados y reglas de excepción diferenciadas (`RN-MAS-010`, `RN-MAS-013`, `RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Denominación Oficial | Enunciado Lógico y Comportamiento Esperado | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La tipificación de margen aplica de forma exclusiva a elementos PEP 1 de inversión de capital. Queda prohibido aplicar tipologías sobre partidas de gasto corriente OPEX. | Negocio / Bloqueante |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Categorización de Margen | La categoría asignada (`tipo`) define el perfil operativo y la tolerancia aceptable para autorizaciones de órdenes de compra en HubLean. | Consistencia Operativa |
| `RN-MAS-022` | Validación de Categoría de Margen Homologada | La tipología seleccionada debe corresponder obligatoriamente a una de las categorías válidas homologadas (`ESTÁNDAR`, `EXCEPCIÓN`, `URGENCIA`, `RESTRINGIDO`). Cualquier otra opción es rechazada. | Integridad / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Toda actualización en `pep1_margen` registra el timestamp del servidor y el usuario ejecutor obtenido del token JWT (`id_usuario_modificacion`, `fecha_modificacion`). | Auditoría / No Bloqueante |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles con scope `mas_despliegue:presupuesto:margen_pep:write` (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`). | Seguridad / Bloqueante |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-075`: *"Categoría del margen PEP actualizada exitosamente a {tipo}."* (Toast verde de éxito).
* `MSG-MAS-CNF-075`: *"¿Está seguro de asignar la categoría de margen {tipo} al elemento PEP {pep1}?"* (Diálogo modal de confirmación).
* `MSG-MAS-MAR-001`: *"Su sesión ha caducado, actualizar la página."* (HTTP 401 Unauthorized).
* `MSG-MAS-MAR-002`: *"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."* (HTTP 403 Forbidden).
* `MSG-MAS-MAR-004`: *"Error al actualizar la categoría del margen PEP."* (HTTP 500 Internal Error).
* `MSG-MAS-ERR-075`: *"Debe seleccionar una categoría de margen válida."* (Validación reactiva UI).

---

## 3. Criterios de Aceptación (Gherkin BDD Exhaustivos)

```gherkin
@HU-MAS-075 @smoke @happy_path
Escenario: Asignación exitosa de categoría de margen a elemento PEP 1
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:margen_pep:write" está autenticado
  Y abrió el modal "mdlTipoMargenPep" para el PEP "P-2026-001" en estado "SIN TIPO"
  Cuando selecciona la categoría "ESTÁNDAR" en "cboModalTipoMargen"
  Y presiona el botón "btnGuardarTipoMargen"
  Y confirma la acción en el diálogo "dlgConfirmarTipoMargen"
  Entonces el sistema valida la tipología seleccionada
  Y persiste la categoría en "pep1_margen"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-075"
  Y la grilla principal actualiza la columna TIPO mostrando el badge "ESTÁNDAR"

@HU-MAS-075 @happy_path @update
Escenario: Reclasificación de tipología de margen existente
  Dado que un elemento PEP cuenta con la categoría "ESTÁNDAR"
  Cuando el analista abre el modal, selecciona la tipología "EXCEPCIÓN" y confirma el formulario
  Entonces el sistema actualiza el registro en base de datos
  Y despliega la confirmación oficial "MSG-MAS-SUC-075"
  Y la grilla refleja el nuevo badge en color ámbar

@HU-MAS-075 @negative @validation
Escenario: Bloqueo de confirmación sin selección de categoría
  Dado que el analista tiene abierto el modal "mdlTipoMargenPep"
  Cuando no selecciona ninguna tipología del desplegable o deja la selección vacía
  Entonces el formulario permanece en estado inválido
  Y muestra el mensaje reactivo "lblErrorTipoRequerido" con el texto oficial "MSG-MAS-ERR-075"
  Y el botón "btnGuardarTipoMargen" permanece deshabilitado

@HU-MAS-075 @alternative @cancel
Escenario: Cancelación voluntaria de la tipificación de margen
  Dado que el analista seleccionó una nueva tipología en el modal
  Cuando hace clic en el botón "btnCancelarTipoMargen" o presiona la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y la categoría previa se mantiene sin cambios en la base de datos
```

---

## 4. Arquitectura Target y Diseño Técnico de Alto Nivel

### 4.1 Componentes del Ecosistema
* **Frontend:** Modal Angular Material (`MatDialogModule`), formulario reactivo con `FormControl` y selector `MatSelectModule` con validación síncrona.
* **Backend:** Microservicio `ms-obras-mas-despliegue` (Spring Boot 3.3.x, Java 21 LTS), controlador REST con método `@PutMapping("/margen-pep/{pep1}/tipo")`, servicio de dominio con `@Transactional` y persistencia JPA sobre `presupuesto.pep1_margen`.
* **Base de Datos:** PostgreSQL Aurora Serverless v2 con constraint `CHECK (tipo IN ('ESTÁNDAR', 'EXCEPCIÓN', 'URGENCIA', 'RESTRINGIDO', 'SIN TIPO'))`.

### 4.2 Contrato RESTful OpenAPI 3.0
* `PUT /api/v1/mas-despliegue/presupuesto/margen-pep/{pep1}/tipo`:
  * **Path Variable:** `pep1` (String, obligatorio).
  * **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
  * **Request Body:**
    ```json
    {
      "tipo": "ESTÁNDAR"
    }
    ```
  * **Respuesta 200 OK:** `SaldoMargenPepResponseDTO` con la categoría actualizada y auditoría.
  * **Respuestas de Error:** 400 Bad Request (`MSG-MAS-ERR-075`), 401 Unauthorized (`MSG-MAS-MAR-001`), 403 Forbidden (`MSG-MAS-MAR-002`), 404 Not Found.

---

## 5. Diagramas de Proceso y Secuencia (Mermaid Nativo)

### 5.1 Flujo Operativo de Clasificación y Tipificación de Margen

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo y Carga del Modal"]
        start_node(["🟢 Inicio: Clic en icnAccionTipoMargen"]) --> check_auth{"❓ ¿Scope de Escritura?"}
        check_auth -- "No" --> err_auth["🔴 Error MSG-MAS-MAR-002"]
        check_auth -- "Sí" --> open_modal["📋 Cargar mdlTipoMargenPep"]
        open_modal --> display_info["Exhibir PEP1 y Categoría Actual"]
    end

    subgraph S2 ["2. Selección y Validación"]
        display_info --> select_type["📝 Seleccionar Tipo en cboModalTipoMargen"]
        select_type --> validate_type{"❓ ¿Selección Válida?"}
        validate_type -- "No" --> show_err["⚠️ Mostrar MSG-MAS-ERR-075 y Bloquear Botón"]
        show_err --> select_type
        validate_type -- "Sí" --> click_save["👆 Clic en Guardar Tipo"]
    end

    subgraph S3 ["3. Confirmación y Persistencia"]
        click_save --> confirm_dlg{"❓ ¿Confirma en dlgConfirmarTipoMargen?"}
        confirm_dlg -- "Cancelar" --> close_modal["Cerrar Modal sin Guardar"]
        confirm_dlg -- "Aceptar" --> send_put["🚀 PUT /margen-pep/{pep1}/tipo"]
        send_put --> persist_db["⚙️ Actualizar columna tipo en presupuesto.pep1_margen"]
        persist_db --> toast_success["✅ Toast MSG-MAS-SUC-075"]
        toast_success --> refresh_parent["🔄 Refrescar Grilla Principal HU-MAS-073"]
    end

    refresh_parent --> end_node(["🔴 Fin: Categoría Actualizada"])
    close_modal --> end_node
```

### 5.2 Secuencia E2E: Tipificación Operativa de Margen en Base de Datos

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Modal Angular (mdlTipoMargenPep)
    participant Gateway as AWS API Gateway / Envoy
    participant MS as ms-obras-mas-despliegue
    participant DB as PostgreSQL Aurora (presupuesto)

    Operador->>UI: 1. Abre modal, selecciona tipo="ESTÁNDAR"
    Operador->>UI: 2. Presiona "Guardar" y confirma en diálogo modal
    UI->>Gateway: 3. PUT /api/v1/mas-despliegue/presupuesto/margen-pep/P-2026-001/tipo + JWT
    Gateway->>Gateway: 4. Valida token y scope "mas_despliegue:presupuesto:margen_pep:write"
    Gateway->>MS: 5. Enruta solicitud a controlador REST
    MS->>DB: 6. UPDATE presupuesto.pep1_margen SET tipo = 'ESTÁNDAR', fecha_modificacion = NOW(), id_usuario_modificacion = :user WHERE pep1 = 'P-2026-001'
    DB-->>MS: 7. Filas actualizadas = 1 (Commit)
    MS->>DB: 8. Consulta saldos consolidados actualizados
    DB-->>MS: 9. Dataset consolidado con nuevo badge de tipo
    MS-->>Gateway: 10. HTTP 200 OK + SaldoMargenPepResponseDTO
    Gateway-->>UI: 11. HTTP 200 OK
    UI->>UI: 12. Cierra modal y emite toast MSG-MAS-SUC-075
    UI->>Operador: 13. Grilla principal actualizada con nuevo badge azul ESTÁNDAR
```

