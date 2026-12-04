---
id: "HU-FIJ-215"
title: "Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-028"
  - "RN-FIJ-035"
  - "RN-FIJ-073"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / Material Design)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Spring Data JPA)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
last_updated: "2026-12-02"
---

# HU-FIJ-215 — Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-215` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja Atención Solicitud VR (`/getBandejaAtencionSolicitud`) |
| **Flujo Origen** | `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD` ([gestion_vr-bandeja_atencion_solicitud.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md)) |
| **Actores Principales** | Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS`) y Gestores de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `CAP`, `ADMINISTRADOR`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_ATENCION_SOLICITUD` (ID `129`, Padre `0`) |
| **Scope OAuth2** | `fija:vr:status:read`, `fija:materiales:read` |
| **Documentos Hermanos** | [HU-FIJ-215-funcional.md](HU-FIJ-215-funcional.md) \| [HU-FIJ-215-tecnica.md](HU-FIJ-215-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) acreditado,
* **Quiero:** Acceder a la bandeja de atención de solicitudes VR, seleccionar obligatoriamente al menos un criterio de búsqueda (Jefatura, EECC, Fase, Tipo de Solicitud, Estado de Atención o ItemPlan), accionar el botón "CONSULTAR" (teniendo en cuenta que si no se aplica ningún filtro no se traen datos debido a la alta volumetría histórica y la complejidad de las consultas) y visualizar la grilla interactiva de 12 columnas con información de Vale de Reserva de 7 dígitos, Vale de Reserva del robot RPA (`VR ROBOT`), tipos concatenados y trazabilidad del usuario validador,
* **Para:** Auditar de manera simétrica y transparente el avance de atención de las solicitudes de cambio de materiales generadas para las obras, permitiendo a la contrata conocer la resolución de sus pedidos y a Integratel supervisar la gestión operativa y la sincronización con el robot RPA, protegiendo a su vez el rendimiento del motor de base de datos al evitar consultas masivas no indexadas.

### Diagrama Funcional del Flujo de Consulta
```mermaid
flowchart TD
    Inicio(["🟢 Usuario accede a /getBandejaAtencionSolicitud"]) --> ValidaPermiso{"¿Posee Permiso DB 129 y Scope fija:vr:status:read?"}
    ValidaPermiso -- No --> ErrorAuth["HTTP 403 Forbidden: Redirige con MSG-FIJ-622"]
    ValidaPermiso -- Sí --> EvaluaPerfil{"¿Es usuario Contratista EECC?"}
    EvaluaPerfil -- Sí --> BloqueaEecc["Fija selector cboEecc en solo lectura con su contrata"]
    EvaluaPerfil -- No --> HabilitaEecc["Habilita selector cboEecc para todas las contratas"]
    BloqueaEecc --> PanelFiltros["Panel de 6 filtros: Jefatura, EECC, Fase 2026, Tipo, Estado, ItemPlan"]
    HabilitaEecc --> PanelFiltros
    PanelFiltros --> ClicConsultar["Usuario presiona botón CONSULTAR (btnConsultar)"]
    ClicConsultar --> ValidaFiltro{"¿Se aplicó al menos un criterio de búsqueda?"}
    ValidaFiltro -- No --> GrillaVacia["Regla RN-FIJ-073: Grilla permanece vacía (Filtros.png)"]
    ValidaFiltro -- Sí --> ConsultaBackend["Backend ejecuta consulta JPA indexada sobre solicitud_vale_reserva"]
    ConsultaBackend --> RenderGrilla["Renderiza grilla de 12 columnas: VR 7d, VR ROBOT, tipos concatenados (Grilla principal.png)"]
    RenderGrilla --> ClicAccion["Usuario hace clic en botón de ACCIÓN (btnConsultarDetalle - Llave Inglesa)"]
    ClicAccion --> FinExito(["🟢 Emite evento hacia modal de auditoría granular HU-FIJ-216"])
```

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** Los códigos de ItemPlan, Solicitud y Vale de Reserva son inmutables durante la consulta. | N/A |
| `RN-GLO-002` | Seguridad / SoD | **Autorización y Segregación SoD:** Módulo 100% read-only. Contratistas EECC restringidos a sus propias solicitudes. | `MSG-FIJ-622` |
| `RN-FIJ-023` | Formato | **Formato Vale de Reserva:** El código VR mostrado respeta la máscara estricta de 7 dígitos numéricos (`^[0-9]{7}$`). | N/A |
| `RN-FIJ-026` | Lógica de Negocio | **Determinación Dinámica de Estado:** Estado consolidado evaluado por sumatoria de partidas validadas, pendientes y rechazadas (`ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA`, `ATENCIÓN TOTAL`). | N/A |
| `RN-FIJ-028` | Trazabilidad | **Trazabilidad Robot RPA:** Exhibición de `VR ROBOT` para auditar la asignación automatizada en SAP. | `MSG-FIJ-624` / `MSG-FIJ-625` |
| `RN-FIJ-035` | Presentación | **Concatenación de Tipos Múltiples:** Solicitudes multimovimiento presentan sus tipos concatenados por coma (ej. `ADICIONAR,MODIFICAR`). | N/A |
| `RN-FIJ-073` | Rendimiento / Bloqueante | **Obligatoriedad de Criterio de Filtrado en Consulta:** Para ejecutar la consulta sobre la bandeja es mandatorio aplicar al menos un (1) filtro de búsqueda. Si se presiona CONSULTAR sin filtros, el sistema no trae datos (`No data available in table`). Esta medida previene sobrecargas de base de datos dada la alta volumetría de la tabla `solicitud_vale_reserva`. | N/A |

### Mensajería Oficial Vinculada
* `MSG-FIJ-621` [Sesión Caducada]: *"Su sesión ha caducado, actualizar la página"*
* `MSG-FIJ-622` [Acceso Denegado]: *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Atención de Solicitudes VR."*
* `MSG-FIJ-623` [Sin Coincidencias]: *"No se encontraron registros para los criterios de búsqueda seleccionados."*
* `MSG-FIJ-624` [Traza RPA]: *"CHECK RPA PENDIENTE"*
* `MSG-FIJ-625` [Traza RPA]: *"RPA 100%"*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2
* **Scope Requerido:** `fija:vr:status:read`, `fija:materiales:read`
* **Políticas SoD y ABAC:**
  * Si el usuario es de contrata (`custom:empresa_colab != null`), la consulta inyecta forzosamente la condición de su propia empresa y bloquea `cboEecc`.
  * Los perfiles TDP cuentan con acceso nacional multi-contrata.

### 3.2 Contrato REST OpenAPI (Spring Boot 3)

```http
POST /api/v1/fija/gestion-vr/atencion-solicitudes/consultar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
```

#### Request Body (`FiltroAtencionSolicitudRequest`)
```json
{
  "idJefatura": "LIMA",
  "idEmpresaColab": 2,
  "fase": 2026,
  "tipoSolicitud": "Adicionar",
  "estadoAtencion": "Atencion Parcial",
  "itemplan": "26-9425212545",
  "page": 0,
  "size": 15
}
```

#### Regla de Negocio `RN-FIJ-073`:
Si no se envían filtros, el servicio retorna lista vacía (`content: []`, `totalElements: 0`) sin ejecutar queries a base de datos.

#### Response Body (200 OK - `PageResponse<SolicitudAtencionItemDto>`)
```json
{
  "content": [
    {
      "codigoSolicitud": "201935988",
      "itemplan": "26-9425212545",
      "codigoVr": "6023036",
      "codigoVrRobot": "6023036-R",
      "jefatura": "LIMA",
      "empresaColab": "DOMINION",
      "fase": 2026,
      "tipoSolicitud": "ADICIONAR,MODIFICAR",
      "fechaAtencion": "2026-11-15T14:32:10Z",
      "usuarioValidacion": "JPEREZ",
      "estadoAtencion": "ATENCIÓN TOTAL"
    }
  ],
  "totalElements": 1,
  "pageSize": 15
}
```

---

## Sección 4: Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-215 @validation @sin_filtros
Escenario: Intento de consulta sin filtros aplicados no retorna datos por regla de volumetría
  Dado que un usuario autorizado accede a la bandeja "/getBandejaAtencionSolicitud"
  Y mantiene todos los selectores de filtro en su estado inicial sin seleccionar
  Y el campo "txtItemPlan" se encuentra vacío
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema valida que no existen criterios de búsqueda aplicados
  Y no ejecuta la consulta masiva sobre la tabla "solicitud_vale_reserva"
  Y la grilla "tblAtencionSolicitudVr" no trae datos y muestra "No data available in table"
  Y preserva el rendimiento y la estabilidad del motor de base de datos.

@HU-FIJ-215 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes aplicando al menos un filtro de búsqueda
  Dado que un usuario autorizado (EECC o Integratel TDP) accede a "/getBandejaAtencionSolicitud"
  Cuando selecciona el filtro "cboEstadoAtencion" con el valor "Atencion Parcial"
  Y presiona el botón "btnConsultar"
  Entonces el sistema valida que existe al menos un criterio activo y ejecuta la consulta
  Y despliega la grilla "tblAtencionSolicitudVr" con 12 columnas pobladas de datos
  Y presenta en la columna ACCIÓN el botón con ícono de llave inglesa para consultar el detalle
  Y presenta en "bdgEstado" el estado consolidado de atención "ATENCIÓN PARCIAL"
  Y muestra el código de 7 dígitos en "lblVr" y el código asignado en "lblVrRobot"
  Y si la solicitud incluye movimientos múltiples, la columna "lblTipo" los muestra concatenados por coma.

@HU-FIJ-215 @filtering @busqueda_itemplan
Escenario: Búsqueda puntual inmediata por código de ItemPlan
  Dado que el operador ingresa el código "26-9425212545" en "txtItemPlan"
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema filtra el dataset y despliega exclusivamente las solicitudes asociadas a dicha obra
  Y detalla en "lblFechaAtencion" la marca temporal y en "lblUsuarioValidacion" el gestor que ejecutó la validación.

@HU-FIJ-215 @security @sod_eecc
Escenario: Control de tenencia y restricción estricta de visibilidad para Contratas EECC
  Dado que un usuario con rol "TERRITORIO_INGENIERIA_CONTRATAS" perteneciente a "DOMINION" inicia sesión
  Cuando accede a la bandeja "/getBandejaAtencionSolicitud"
  Entonces el selector "cboEecc" se fija automáticamente en "DOMINION" y se deshabilita para edición
  Y la grilla únicamente lista solicitudes asociadas a su empresa colaboradora
  Impidiendo el acceso o visualización de solicitudes pertenecientes a otras contratas.

@HU-FIJ-215 @negative @no_records
Escenario: Notificación ante consulta con filtro que no arroja registros coincidentes
  Dado que el operador aplica un filtro válido que no arroja resultados coincidentes en base de datos
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema limpia la grilla y presenta el mensaje informativo "MSG-FIJ-623": "No se encontraron registros para los criterios de búsqueda seleccionados."
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### Requisitos No Funcionales (NFR)
* **Tiempo de Respuesta:** Consulta paginada con índices $< 300\text{ ms}$ (p95) para volúmenes de hasta 500,000 registros en `solicitud_vale_reserva`.
* **Protección de Base de Datos:** Contención al 100% de consultas sin filtros para evitar table scans y degradación de memoria en Aurora PostgreSQL.
* **Seguridad:** Petición HTTP asegurada bajo TLS 1.3 con validación de scope en API Gateway y segregación multi-tenant para empresas colaboradoras.

### Criterios de Aceptación de Preparación (DoR - Definition of Ready)
* [x] Insumo funcional revisado y catalogado en `04_borradores/HU-FIJ-215/HU-FIJ-215-input.md`.
* [x] Flujo de procesos y especificación de 12 columnas validado en `02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md`.
* [x] Evidencias visuales de filtros y grilla confirmadas en `assets/Filtros.png` y `assets/Grilla principal.png`.

### Criterios de Aceptación de Entrega (DoD - Definition of Done)
* [x] Suite completa generada: `HU-FIJ-215.md`, `HU-FIJ-215-funcional.md`, `HU-FIJ-215-funcional.html`, `HU-FIJ-215-tecnica.md` y `HU-FIJ-215-tecnica.html`.
* [x] Evidencias visuales copiadas localmente en `assets/`.
* [x] 100% de enlaces e imágenes verificados en rutas relativas portables.
* [x] Cero código HTML en documentos Markdown.
