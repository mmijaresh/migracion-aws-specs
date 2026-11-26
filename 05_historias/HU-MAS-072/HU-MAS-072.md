---
id: "HU-MAS-072"
code: "HU-MAS-072"
title: "Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente)"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 10.00
qa_hours: 4.00
infra_hours: 2.00
total_hours: 24.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-072"
  - "MSG-MAS-CNF-072"
  - "MSG-MAS-PRD-001"
  - "MSG-MAS-PRD-002"
  - "MSG-MAS-PRD-003"
  - "MSG-MAS-PRD-005"
  - "MSG-MAS-ERR-072"
flow_reference: "FLUJO-MAS-ADM-PRE-ID-PRODUCTO"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-072: Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente)

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-072` |
| **Título** | Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente) |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-ID-PRODUCTO` (`02_contexto/flujos/mas_despliegue/administrativo/mant_id_producto.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 4h QA, 2h Infra = 24h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero de Más Despliegue,  
**Quiero** consultar en una grilla interactiva el catálogo de Cuentas Contables asociadas a Identificadores de Producto OPEX, registrar nuevas correspondencias mediante un diálogo modal y editar la descripción operativa o ID Producto asignado a cuentas existentes,  
**Para** mantener sincronizada la derivación automática de imputaciones contables en obras financiadas con gasto operativo (contratos marco SBE), garantizando que las liquidaciones y cotizaciones de compra OPEX hereden correctamente el ID de Producto homólogo a partir de la cuenta asignada (`RN-MAS-010`, `RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Denominación Oficial | Enunciado Lógico y Comportamiento Esperado | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | En obras OPEX, la entidad `cuenta_x_producto` es la fuente única de verdad para derivar el `id_producto` a partir de la Cuenta Contable asignada. Queda prohibido asociar cuentas corrientes operativas a identificadores de capitalización CAPEX. | Negocio / Bloqueante |
| `RN-MAS-022` | Validación de Unicidad de Cuenta Contable por Producto OPEX | La Cuenta Contable actúa como clave unívoca en la entidad `cuenta_x_producto`. El sistema bloquea el registro de una cuenta previamente existente retornando código HTTP 409 Conflict y el mensaje oficial `MSG-MAS-PRD-005`. | Integridad / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo registro y mutación almacena automáticamente fecha y hora UTC/local (`fecha_registro`, `fecha_modificacion`) y el identificador de usuario responsable obtenido del JWT (`id_usuario_registro`, `id_usuario_modificacion`). | Auditoría / No Bloqueante |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | La consola exige token Bearer JWT con roles autorizados (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`) y scopes `mas_despliegue:presupuesto:cuenta_producto_opex:read` o `:write`. | Seguridad / Bloqueante |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-072`: *"Cuenta por Producto OPEX registrada/actualizada exitosamente."* (Notificación toast verde de éxito).
* `MSG-MAS-CNF-072`: *"¿Está seguro de registrar/actualizar la cuenta contable {cuenta} para el ID Producto {id_producto}?"* (Diálogo de confirmación modal).
* `MSG-MAS-PRD-001`: *"Su sesión ha expirado, ingrese nuevamente."* (HTTP 401 Unauthorized).
* `MSG-MAS-PRD-002`: *"Acceso denegado: no cuenta con privilegios para administrar IDs de Producto."* (HTTP 403 Forbidden).
* `MSG-MAS-PRD-003`: *"Tipo de transacción no válida."* (HTTP 400 Bad Request).
* `MSG-MAS-PRD-005`: *"La Cuenta Contable ingresada ya se encuentra asociada a un ID de Producto."* (HTTP 409 Conflict).
* `MSG-MAS-ERR-072`: *"La Cuenta Contable debe contener entre 6 y 12 dígitos numéricos y la descripción entre 3 y 150 caracteres."* (Validación reactiva UI).

---

## 3. Criterios de Aceptación (Gherkin BDD Exhaustivos)

```gherkin
@HU-MAS-072 @smoke @happy_path
Escenario: Consulta general interactiva del catálogo de Cuentas Contables por Producto OPEX
  Dado que el Analista GETEC está autenticado con el scope "mas_despliegue:presupuesto:cuenta_producto_opex:read"
  Cuando accede a la pestaña "Cuentas OPEX" en la consola de mantenimiento de productos
  Entonces el sistema valida satisfactoriamente sus credenciales y permisos
  Y despliega la grilla "tblCuentasProductoOpex" con el listado de relaciones cuenta-producto
  Y muestra las columnas NRO, CUENTA CONTABLE, ID PRODUCTO, DESCRIPCIÓN y ACCIÓN

@HU-MAS-072 @happy_path @create
Escenario: Alta interactiva de nueva vinculación Cuenta Contable - ID Producto OPEX
  Dado que el analista abrió el modal "mdlProductoOpex" en modo creación
  Cuando ingresa la cuenta contable "63110199" en "txtModalCuentaContable"
  Y especifica el ID Producto "OPEX_BANDA_ANCHA_SBE" en "txtModalIdProductoOpex"
  Y escribe "SERVICIO DE ENLACES DEDICADOS OPEX" en "txtModalDescProductoOpex"
  Y confirma la acción pulsando "btnGuardarProductoOpex"
  Entonces el sistema valida que la cuenta contable no se encuentre registrada en "cuenta_x_producto"
  Y persiste la entidad con estado ACTIVO y datos de auditoría
  Y cierra el diálogo modal
  Y presenta la notificación de éxito "MSG-MAS-SUC-072"
  Y recarga automáticamente la grilla reflejando la nueva relación

@HU-MAS-072 @happy_path @update
Escenario: Edición de descripción o ID Producto para una cuenta contable existente
  Dado que existe en la grilla una fila con cuenta contable "63110101"
  Cuando el analista hace clic sobre el icono "icnEditarProductoOpex" de dicha fila
  Entonces se abre el modal "mdlProductoOpex" cargando los datos del registro
  Y el campo "txtModalCuentaContable" se presenta bloqueado en modo solo lectura
  Cuando el usuario modifica el ID Producto a "OPEX_SBE_CORPORATIVO_V2" y la descripción a "MANTENIMIENTO RED SBE V2"
  Y presiona el botón "btnGuardarProductoOpex"
  Entonces el sistema actualiza la fila correspondiente en "cuenta_x_producto"
  Y cierra el modal, muestra "MSG-MAS-SUC-072" y refresca la grilla con los valores modificados

@HU-MAS-072 @negative @business_rule
Escenario: Bloqueo de alta por Cuenta Contable OPEX duplicada
  Dado que ya existe un registro previo con cuenta contable "63110101"
  Cuando el analista intenta registrar un nuevo producto utilizando la misma cuenta "63110101"
  Y confirma el guardado en el diálogo modal
  Entonces el sistema detecta la duplicidad de clave contable bajo la regla "RN-MAS-022"
  Y rechaza la transacción respondiendo con código HTTP 409 Conflict
  Y presenta el mensaje oficial de error "MSG-MAS-PRD-005"
  Y mantiene el diálogo modal abierto con la información ingresada para su corrección

@HU-MAS-072 @negative @validation
Escenario: Restricción de formato para Cuenta Contable no numérica o incompleta
  Dado que el formulario en modal "mdlProductoOpex" se encuentra desplegado
  Cuando el usuario ingresa caracteres no numéricos o menos de 6 dígitos en "txtModalCuentaContable"
  Entonces el control bloquea los caracteres inválidos y marca el campo con error reactivo
  Y muestra la advertencia en pantalla "MSG-MAS-ERR-072"
  Y deshabilita el botón "btnGuardarProductoOpex"

@HU-MAS-072 @alternative @cancel
Escenario: Cancelación voluntaria del registro en modal
  Dado que el usuario tiene abierto el modal "mdlProductoOpex" con datos digitados
  Cuando hace clic en "btnCancelarProductoOpex" o presiona la tecla Escape
  Entonces el diálogo modal se cierra de forma inmediata
  Y no se realiza ninguna modificación en la base de datos
```

---

## 4. Arquitectura Target y Diseño Técnico de Alto Nivel

### 4.1 Componentes del Ecosistema
* **Frontend:** Single Page Application (SPA) Angular 18+ con componentes Standalone, Angular Material Data Table (`MatTableModule`), Diálogo Modal reactivo (`MatDialogModule`), y Signals para reactividad y estado de filtros.
* **Backend:** Microservicio `ms-obras-mas-despliegue` (Spring Boot 3.3.x, Java 21 LTS), arquitectura hexagonal con controladores REST, capa de servicio de dominio y persistencia JPA/Hibernate sobre PostgreSQL Aurora.
* **Base de Datos:** Entidad relacional `presupuesto.cuenta_x_producto` con constraint única sobre `cuenta_contable`.

### 4.2 Contratos RESTful OpenAPI 3.0
1. `GET /api/v1/mas-despliegue/presupuesto/cuentas-productos-opex`:
   * **Query Params:** `cuentaContable` (String, opcional), `idProducto` (String, opcional), `page` (int, default 0), `size` (int, default 20), `sort` (String, default "cuentaContable,asc").
   * **Respuesta 200 OK:** PaginatedResponseDTO con array de objetos de cuenta por producto.
2. `POST /api/v1/mas-despliegue/presupuesto/cuentas-productos-opex`:
   * **Request Body:** `{ "cuentaContable": "63110199", "idProducto": "OPEX_BANDA_ANCHA_SBE", "descripcionProducto": "SERVICIO DE ENLACES DEDICADOS OPEX", "idContratoPadre": 1 }`
   * **Respuestas:** 201 Created (Éxito), 400 Bad Request (`MSG-MAS-ERR-072`), 409 Conflict (`MSG-MAS-PRD-005`).
3. `PUT /api/v1/mas-despliegue/presupuesto/cuentas-productos-opex/{cuentaContable}`:
   * **Request Body:** `{ "idProducto": "OPEX_SBE_CORPORATIVO_V2", "descripcionProducto": "MANTENIMIENTO RED SBE V2", "estado": "ACTIVO" }`
   * **Respuestas:** 200 OK (Éxito), 404 Not Found, 400 Bad Request.

---

## 5. Diagramas de Proceso y Secuencia (Mermaid Nativo)

### 5.1 Flujo Operativo de Mantenimiento de Cuentas OPEX

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Carga de Consola"]
        start_node(["🟢 Inicio: Acceso a Cuentas OPEX"]) --> check_auth{"❓ ¿Sesión Activa y Scope?"}
        check_auth -- "No" --> err_auth["🔴 Acceso Denegado: MSG-MAS-PRD-001 / 002"]
        check_auth -- "Sí" --> load_grid["📋 Cargar Grilla: tblCuentasProductoOpex"]
    end

    subgraph S2 ["2. Operaciones en Grilla y Modal"]
        load_grid --> user_decision{"❓ ¿Acción del Analista?"}
        
        user_decision -- "Filtrar" --> execute_filter["🔍 Filtrar por Cuenta o ID Producto"]
        execute_filter --> load_grid

        user_decision -- "Registrar Nuevo" --> open_create_modal["📋 Abrir Modal Alta (Cuenta Editable)"]
        open_create_modal --> submit_create{"❓ ¿Valida Formato?"}
        submit_create -- "No" --> show_val_err["⚠️ Mostrar MSG-MAS-ERR-072"]
        submit_create -- "Sí" --> verify_duplicity{"❓ ¿Cuenta Existe en cuenta_x_producto?"}
        verify_duplicity -- "Sí" --> show_conflict["⚠️ Error 409 Conflict: MSG-MAS-PRD-005"]
        verify_duplicity -- "No" --> persist_create["⚙️ Insertar Registro en cuenta_x_producto"]

        user_decision -- "Editar Existente" --> open_edit_modal["📋 Abrir Modal Edición (Cuenta de Solo Lectura)"]
        open_edit_modal --> submit_edit["👆 Modificar ID Producto / Descripción"]
        submit_edit --> persist_edit["⚙️ Actualizar Registro en cuenta_x_producto"]
    end

    persist_create --> success_feedback["✅ Toast Éxito: MSG-MAS-SUC-072"]
    persist_edit --> success_feedback
    success_feedback --> reload_grid["🔄 Refrescar tblCuentasProductoOpex"]
    reload_grid --> end_node(["🔴 Fin: Transacción Exitosa"])
```

### 5.2 Secuencia E2E: Registro de Nueva Cuenta Contable OPEX con Detección de Duplicidad

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista GETEC / Supervisor
    participant UI as Consola Angular (SPA)
    participant Gateway as AWS API Gateway / Envoy
    participant MS as ms-obras-mas-despliegue
    participant DB as PostgreSQL Aurora (presupuesto)

    Analista->>UI: 1. Pulsa "Registrar Cuenta Producto" e ingresa cuenta, ID Producto y descripción
    Analista->>UI: 2. Presiona "Guardar" (btnGuardarProductoOpex)
    UI->>UI: 3. Valida formato numérico (6 a 12 dígitos) y longitudes mínimas
    UI->>Gateway: 4. POST /api/v1/mas-despliegue/presupuesto/cuentas-productos-opex + Bearer JWT
    Gateway->>Gateway: 5. Valida token y scope "mas_despliegue:presupuesto:cuenta_producto_opex:write"
    Gateway->>MS: 6. Enruta solicitud con cabeceras de identidad
    MS->>DB: 7. SELECT COUNT(1) FROM presupuesto.cuenta_x_producto WHERE cuenta_contable = :cuenta
    
    alt Cuenta Contable ya existe (Colisión)
        DB-->>MS: 8a. Retorna count = 1
        MS-->>Gateway: 9a. HTTP 409 Conflict (RFC 7807, MSG-MAS-PRD-005)
        Gateway-->>UI: 10a. Propaga error 409 Conflict
        UI->>Analista: 11a. Despliega alerta: "La Cuenta Contable ingresada ya se encuentra asociada a un ID de Producto."
    else Cuenta Contable disponible (Happy Path)
        DB-->>MS: 8b. Retorna count = 0
        MS->>DB: 9b. INSERT INTO presupuesto.cuenta_x_producto (...) VALUES (...)
        DB-->>MS: 10b. 1 fila insertada
        MS-->>Gateway: 11b. HTTP 201 Created + JSON DTO
        Gateway-->>UI: 12b. HTTP 201 Created
        UI->>UI: 13b. Cierra modal y emite toast verde MSG-MAS-SUC-072
        UI->>MS: 14b. GET /cuentas-productos-opex (Recarga de grilla)
        MS-->>UI: 15b. Lista actualizada
        UI->>Analista: 16b. Presenta grilla con la nueva fila incorporada
    end
```

