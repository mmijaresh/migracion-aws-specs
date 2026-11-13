---
id: HU-MAS-029
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-016"
  - "HU-MAS-012"
successor_stories:
  - "HU-MAS-030"
  - "HU-MAS-031"
  - "HU-MAS-032"
  - "HU-MAS-033"
  - "HU-MAS-034"
  - "HU-MAS-035"
applicable_business_rules:
  - "RN-MAS-024"
  - "RN-MAS-003"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/filtrarTablaCOCItemPlan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-029 -- Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 1)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`)

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la consola unificada de supervisión, auditoría contable y resolución operativa de solicitudes de Orden de Compra financiadas bajo gasto operativo (**OPEX**) en el dominio de Más Despliegue. Provee a los Gestores de Despliegue, Administradores de OC y analistas de finanzas (GETEC) de herramientas analíticas de búsqueda multicriterio con gobernanza de seguridad estricta para cuentas corporativas B2B (`RN-GLO-003`), visualizando en tiempo real la grilla de solicitudes vinculadas a su combinatoria contable cuatridimensional (`Línea OPEX`, `CECO - Centro de Costos`, `Cuenta Contable` y `Área Funcional`) requerida por la normativa corporativa de Telefónica (`RN-MAS-024`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Administrador de OC o Analista de Gestión Económica (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Acceder a una consola centralizada de consulta con filtros relacionales (Estado, Promotores segmentados por política B2B, Gerencia, Código de Solicitud y Código Itemplan), ejecutar búsquedas reactivas y visualizar la grilla paginada de solicitudes OPEX con su detalle de imputación financiera e indicadores de estado.
* **Para:** Monitorear y auditar integralmente el parque de órdenes de compra de gasto corriente en Más Despliegue, garantizando la consistencia financiera de las combinatorias contables (`RN-MAS-024`), salvaguardando la confidencialidad de clientes B2B (`RN-GLO-003`) y facilitando la rápida identificación de solicitudes pendientes de atención individual, edición, certificación, anulación o desvío a quiebres presupuestales.

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Supervisión general de obras de despliegue móvil.
  * `ROLE_ADMIN_OC`: Administración, certificación y gestión de quiebres presupuestales OPEX.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:read`
* **Gobernanza de Acceso B2B (Claim `custom:b2b_access` - `RN-GLO-003`):**
  * `ONLY_B2B`: El usuario únicamente tiene visibilidad sobre obras del promotor B2B; el selector `cboPromotores` queda bloqueado y fijado en B2B.
  * `ALL_EXCEPT_B2B`: El promotor B2B es excluido de las opciones del selector y las consultas omiten dichos registros.
  * `UNRESTRICTED`: Acceso total al catálogo de promotores.

### 2.2 Diagrama de Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Contexto de Seguridad"]
        start_node(["🟢 Inicio: Acceso a /mCreacionOCItemplan"]) --> check_auth{"¿Sesión Activa y Permiso 283?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden / Redirigir a Login"]
        check_auth -- "Sí" --> eval_b2b{"Evaluar Claim custom:b2b_access"}
        eval_b2b -- "ONLY_B2B" --> lock_b2b["🔒 Bloquear cboPromotores en Promotor B2B"]
        eval_b2b -- "ALL_EXCEPT_B2B" --> exclude_b2b["🚫 Excluir Promotor B2B de cboPromotores"]
        eval_b2b -- "UNRESTRICTED" --> open_b2b["🔓 Cargar Catálogo Completo"]
        lock_b2b --> render_view["📋 Renderizar Consola de Consulta OPEX"]
        exclude_b2b --> render_view
        open_b2b --> render_view
    end

    subgraph S2 ["2. Configuración de Parámetros de Búsqueda"]
        render_view --> set_filters["📝 Operador configura filtros: cboEstado, cboGerencia, txtCodigoSolicitud, txtItemplan"]
        set_filters --> click_search["👆 Clic en btnConsultar"]
        click_search --> show_spn["⏳ Activar spnCargandoBandeja"]
    end

    subgraph S3 ["3. Consulta e Imputación Contable en Grilla"]
        show_spn --> fetch_data["⚙️ Invocar POST a Backend con Filtros y Scopes"]
        fetch_data --> render_table["📊 Renderizar tblSolicitudesOcOpex con combinatoria contable"]
        render_table --> apply_badges["🏷️ Asignar Badges: bdgEstadoSolicitud y bdgTipoTransaccion"]
        apply_badges --> enable_actions["🔘 Habilitar botones de acción contextuales"]
        enable_actions --> end_node(["🔴 Fin: Bandeja OPEX Lista para Interacción"])
    end
```

### 2.3 Componentes de Interfaz de Usuario
* **Cabecera y Filtros (`pnlFiltrosOpex`):**
  * `lblTituloBandejaOpex`: Título general con badge de modalidad presupuestal `OPEX`.
  * `cboEstado`: Selector desplegable con estados: `Todos`, `1: PENDIENTE`, `2: ATENDIDO`, `3: CANCELADO`, `4: EN ESPERA DE EDICION`, `5: EN ESPERA DE ACTA`.
  * `cboPromotores`: Selector reactivo gobernado por el claim `custom:b2b_access` (`RN-GLO-003`).
  * `cboGerencia`: Filtro por gerencia responsable.
  * `txtCodigoSolicitud`: Entrada de texto para correlativo `YYYY-MM-XXXXX`.
  * `txtItemplan`: Entrada de texto para código de obra (ej. `26-4220000002`).
  * `btnConsultar` y `btnLimpiarFiltros`: Acciones de búsqueda y reajuste.
* **Grilla Principal (`tblSolicitudesOcOpex`):**
  * Acciones contextuales por fila: `icnVerDetalleSolicitud` (HU-MAS-030), `icnDescargarActaPdf` (HU-MAS-031), `icnValidarEdicion` (HU-MAS-032), `icnCertificarSolicitud` (HU-MAS-033), `icnAnularPosicionOc` (HU-MAS-034), `icnSuspenderQuiebre` (HU-MAS-035), `icnVerEvidenciasAws` (HU-MAS-036).
  * Columnas maestras: `Solicitud`, `Fecha Registro`, `Itemplan`, `Transacción`, `Estado`, `Gerencia`, `Promotor`, `Proyecto`, `Subproyecto`, `EECC`, `Cesta`, `Orden Compra`, `Importe (S/)`.
  * Columnas de Imputación Contable OPEX (`RN-MAS-024`): `Línea OPEX`, `CECO`, `Cuenta Contable`, `Área Funcional`.
  * Columnas de Seguimiento: `Cód. Certificación`, `Gestor`, `Usuario Validador`, `Fecha Resolución`.

### 2.4 Reglas de Negocio y Mensajería (SSOT)
* **`RN-MAS-024` (Consistencia Contable de la Combinatoria OPEX):** Toda solicitud OPEX exige una correlación válida y activa entre sus cuatro dimensiones financieras: Línea OPEX, CECO, Cuenta Contable y Área Funcional.
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Correlativo anual `YYYY-MM-XXXXX` asociado unívocamente a un Itemplan base.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Auditoría estricta de consultas y visualización de datos presupuestales.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** Consulta sobre réplica sincronizada en tiempo real.
* **`RN-GLO-003` (Gobernanza de Acceso RBAC para Promotores B2B):** Segregación estricta de cuentas corporativas B2B según claims del token JWT.
* **Mensajes Oficiales:**
  * `MSG-MAS-OPE-001`: *"Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."*
  * `MSG-MAS-ADM-011`: *"No se encontraron solicitudes de Orden de Compra para los criterios ingresados."*

---

## 3. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
Característica: Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable

  Escenario: Consulta General Conforme con Combinatoria Contable OPEX (Happy Path)
    Dado que el Gestor de Despliegue con scope "mas_despliegue:orden_compra_opex:read" accede a la bandeja "/mCreacionOCItemplan"
    Cuando selecciona el estado "PENDIENTE" y pulsa "btnConsultar"
    Entonces el sistema despliega en "tblSolicitudesOcOpex" las solicitudes coincidentes con sus atributos completos
    Y exhibe en cada fila las columnas de Línea OPEX, CECO, Cuenta Contable y Área Funcional segun la regla "RN-MAS-024"
    Y habilita en cada fila los botones de acción contextuales correspondientes a su estado y tipología

  Escenario: Restricción de Visibilidad por Rol B2B Exclusivo
    Dado que el usuario autenticado cuenta con el claim "custom:b2b_access == 'ONLY_B2B'"
    Cuando se carga la consola "/mCreacionOCItemplan"
    Entonces el selector "cboPromotores" se fija automáticamente de forma inhabilitada en el promotor B2B
    Y la grilla muestra exclusivamente solicitudes pertenecientes a dicho promotor, inhibiendo obras no B2B segun "RN-GLO-003"

  Escenario: Exclusión de Promotor B2B para Usuarios Corporativos Estándar
    Dado que el usuario autenticado cuenta con el claim "custom:b2b_access == 'ALL_EXCEPT_B2B'"
    Cuando despliega el selector "cboPromotores"
    Entonces la opción del promotor B2B no está presente en la lista desplegable
    Y ninguna solicitud vinculada a dicho promotor es devuelta en las consultas a base de datos

  Escenario: Búsqueda Específica por Código de Solicitud o Itemplan
    Dado que el operador ingresa el código de Itemplan "26-4220000002" en "txtItemplan"
    Cuando pulsa "btnConsultar"
    Entonces la grilla filtra de inmediato desplegando la solicitud asociada a dicha obra
    Y presenta su número de OC, Cesta y combinatoria contable cuatridimensional asignada
```

---

## 4. Especificación Técnica y Arquitectura Cloud

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Endpoint Principal:** `POST /api/v1/mas-despliegue/orden-compra/opex/consultar`
* **Seguridad:** Bearer Token JWT con scope `mas_despliegue:orden_compra_opex:read`
* **Payload de Solicitud (`ConsultaOcOpexRequestDto`):**
  ```json
  {
    "estado": 1,
    "idPromotores": [2, 5],
    "idGerencia": 3,
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "26-4220000002",
    "pagina": 0,
    "tamanioPagina": 20
  }
  ```
* **Respuesta Exitosa HTTP 200 (`Page<SolicitudOcOpexResponseDto>`):**
  ```json
  {
    "content": [
      {
        "idSolicitud": 1045,
        "codigoSolicitud": "2026-03-00045",
        "fechaCreacion": "2026-11-10T09:15:00Z",
        "itemplan": "26-4220000002",
        "tipoTransaccion": "CREACION_OC",
        "idEstado": 1,
        "estadoDescripcion": "PENDIENTE",
        "nombreGerencia": "GERENCIA DESPLIEGUE MOVIL",
        "nombrePromotor": "PROMOTOR LIMA CENTRO",
        "proyecto": "TRANSPORTE MOVIL",
        "subproyecto": "AMPLIACION 5G",
        "contratista": "COBRA PERU S.A.",
        "cestaSap": "CES-889123",
        "ordenCompra": "4500982341",
        "montoManoObra": 14500.00,
        "lineaOpex": "LINEA MOVIL CORE 2026",
        "ceco": "PE10203040",
        "cuentaContable": "63210001",
        "areaFuncional": "AF_TRANSPORTE",
        "codigoCertificacion": null,
        "gestor": "JUAN PEREZ",
        "usuarioValidador": null,
        "fechaValidacion": null
      }
    ],
    "totalElements": 1,
    "totalPages": 1,
    "pageNumber": 0,
    "pageSize": 20
  }
  ```

### 4.2 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor / Admin OC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant Auth as Validador OAuth2 / ABAC
    participant DB as Aurora PostgreSQL (Replica)

    Note over Usuario,DB: Fase 1: Carga de Consola y Evaluación de Gobernanza B2B (RN-GLO-003)
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/opex/catalogos (JWT)
    APIGW->>MS: Forward request con claims de seguridad
    MS->>Auth: Validar Scope y claim custom:b2b_access
    Auth-->>MS: Perfil evaluado (p. ej. ALL_EXCEPT_B2B)
    MS->>DB: Consultar catálogo de promotores filtrando según regla B2B
    DB-->>MS: Lista de promotores autorizados
    MS-->>APIGW: 200 OK con estados, gerencias y promotores
    APIGW-->>Usuario: Renderizar interfaz con cboPromotores configurado

    Note over Usuario,DB: Fase 2: Consulta Paginada con Combinatoria Contable (RN-MAS-024)
    Usuario->>APIGW: POST /api/v1/mas-despliegue/orden-compra/opex/consultar (Filtros JSON)
    APIGW->>MS: Validar scope mas_despliegue:orden_compra_opex:read
    MS->>DB: SELECT solicitudes con JOIN a planobra, subproyecto y combinatoria contable OPEX
    DB-->>MS: Dataset paginado de solicitudes
    MS->>DB: INSERT INTO log_auditoria_consultas (RN-GLO-001)
    MS-->>APIGW: 200 OK Page<SolicitudOcOpexResponseDto>
    APIGW-->>Usuario: Renderizar tblSolicitudesOcOpex con badges y acciones
```

---

## 5. Matriz de Trazabilidad y Calidad Docs-as-Code

| Elemento Funcional / Criterio | Artefacto Técnico / Implementación | Regla Vinculada | Estado |
|---|---|---|:---:|
| **Consulta y Filtrado Multicriterio** | `POST /api/v1/mas-despliegue/orden-compra/opex/consultar` | `RN-MAS-003` | Conforme |
| **Gobernanza RBAC de Promotores B2B** | Inyección de predicado JPA según claim `custom:b2b_access` | `RN-GLO-003` | Conforme |
| **Imputación Contable Cuatridimensional** | DTO con campos `lineaOpex`, `ceco`, `cuentaContable`, `areaFuncional` | `RN-MAS-024` | Conforme |
| **Auditoría Transaccional de Consultas** | Tabla `log_auditoria_consultas` en Aurora PostgreSQL | `RN-GLO-001` | Conforme |
| **Aislamiento Funcional vs Técnico** | Documentos separados en Markdown y visores HTML oficiales | `IEEE 29148` | Conforme |

