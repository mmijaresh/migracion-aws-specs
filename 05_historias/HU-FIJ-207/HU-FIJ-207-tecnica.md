---
id: "HU-FIJ-207"
title: "Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (liquiOpex)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-207 — Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (`liquiOpex`)

> **Microservicio:** `ms-fija-gestion-vr`  
> **Bounded Context:** `gestion_vr`  
> **Dominio:** `fija`  
> **Subdominio:** `despliegue_fija`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Controlador Legacy Asociado:** `controllers/cf_gestion_vr/C_gestion_vr.php::liquiOpex` (Vista: `views/vf_gestion_vr/v_bandeja_aprobacion_opex.php`)  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica se apega a los lineamientos oficiales de ingeniería de software corporativa de Telefónica del Perú y al arquetipo Target Spring Boot AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ / TypeScript / Angular Material | Interfaz reactiva con Signals, Angular Material `mat-table`, filtrado con RxJS `debounceTime(300)` y directivas de autorización `*hasPermission`. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Terminación TLS 1.3, validación de JWT Bearer, CORS y enrutamiento hacia VPC privada. |
| **Backend Core** | Genesis / Spring Boot 3.3+ / Java 21 (LTS) | Microservicio modular hexagonal con Spring Security, Spring Data JPA, Hibernate 6 y Bean Validation. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Persistencia relacional ACID, motor PostgreSQL 15+, particionamiento e índices B-Tree especializados. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Registro asíncrono de eventos de auditoría y trazabilidad transaccional en el clúster de telemetría. |
| **Observabilidad** | OpenTelemetry / AWS CloudWatch / Micrometer | Trazabilidad distribuida con estándares W3C (`traceparent`), métricas con Micrometer y logging estructurado JSON. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

El acceso al microservicio se valida mediante cabecera HTTP estándar `Authorization: Bearer <JWT>`.

### 2.1 Especificación de Scopes y Permisos
* **Scope OAuth2 Requerido:** `fija:opex:approve`
* **Permiso DB Legacy Mapeado:** `ID_PERMISO_BANDEJA_APROBACION_OPEX = 296` (Agrupador Padre: `229`)
* **Perfiles Autorizados (SSOT):** `TERRITORIO_INGENIERIA_GESTOR` (145), `TERRITORIO_PEX_GESTOR` (124), `TERRITORIO_PEX_CERTIFICADOR` (150), `TERRITORIO_PEX_HFC_OPERACIONES` (151), `TERRITORIO_INGENIERIA_SOPORTE` (126), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149).

### 2.2 Política de Segregación de Funciones (SoD) y Control ABAC
* **Política `SOD-FIJ-001` (Bloqueo Estricto a Contratistas):** Cualquier usuario con rol perteneciente a Empresas Colaboradoras (ej. `TERRITORIO_INGENIERIA_CONTRATAS` ID 127) es bloqueado perimetralmente con HTTP 403 Forbidden.
* **Control ABAC en Controller:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_fija:opex:approve')")
  @GetMapping("/api/v1/fija/gestion-vr/opex/aprobaciones/pendientes")
  public ResponseEntity<PageResponseDTO<OpexAprobacionResumenDTO>> listarPendientesAprobacionOpex(
          @AuthenticationPrincipal Jwt jwt,
          @Valid OpexFiltroRequest filtro,
          @PageableDefault(size = 15, sort = "itemplan", direction = Sort.Direction.DESC) Pageable pageable) {

      String segmento = jwt.getClaimAsString("custom:segmento");
      if (!"FIJA".equalsIgnoreCase(segmento)) {
          throw new AccessDeniedException("Segmento inválido en token JWT");
      }

      String userRole = jwt.getClaimAsString("custom:role");
      if (userRole != null && userRole.contains("CONTRATAS")) {
          throw new AccessDeniedException("Acceso denegado: Usuarios de contratas no pueden operar esta bandeja (SOD-FIJ-001)");
      }

      String jefatura = jwt.getClaimAsString("custom:jefatura");
      return ResponseEntity.ok(opexAprobacionService.obtenerOrdenesPendientes(filtro, jefatura, pageable));
  }
  ```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Definición del Endpoint de Consulta

```http
GET /api/v1/fija/gestion-vr/opex/aprobaciones/pendientes
```

#### Query Parameters:
* `search` *(String, opcional)*: Texto libre para filtrado multicriterio (ItemPlan, PTR, EECC, CECO, Subproyecto).
* `page` *(Integer, opcional, default: 0)*: Número de página base 0.
* `size` *(Integer, opcional, default: 15)*: Cantidad de registros por página (15, 30, 45, o hasta 1000 para "Todo").
* `sort` *(String, opcional, default: "itemplan,desc")*: Propiedad y dirección de ordenamiento.

#### Cabeceras HTTP:
* `Authorization: Bearer <token_jwt>` *(obligatorio)*
* `X-Correlation-ID: <uuid>` *(opcional, generado automáticamente si no se envía)*

### 3.2 Respuestas HTTP Oficiales

#### Respuesta Exitosa: `200 OK`
```json
{
  "content": [
    {
      "proyecto": "SISGOS",
      "subProyecto": "FTTH BARRANCA",
      "itemplan": "26-1351322590",
      "ptr": "2026-030300015",
      "costoTotal": 1232.00,
      "estadoPo": "Pre-aprobado",
      "estadoPoId": 2,
      "estacion": "FO",
      "eecc": "TECHTRONIC",
      "eeccId": 14,
      "fase": 2026,
      "situacion": "CON PRESUPUESTO",
      "ceco": "PE10203040",
      "cuenta": "63110100",
      "areaFuncional": "AF-OPT-2026",
      "accionesPermitidas": {
        "aprobarVr": true,
        "descargarDetalleMateriales": true
      }
    }
  ],
  "pageNumber": 0,
  "pageSize": 15,
  "totalElements": 1,
  "totalPages": 1,
  "isFirst": true,
  "isLast": true
}
```

#### Respuesta de Error de Autenticación: `401 Unauthorized`
```json
{
  "timestamp": "2026-11-30T12:00:00Z",
  "status": 401,
  "error": "Unauthorized",
  "errorCode": "MSG-FIJ-601",
  "message": "Su sesión ha expirado, ingrese nuevamente.",
  "path": "/api/v1/fija/gestion-vr/opex/aprobaciones/pendientes"
}
```

#### Respuesta de Error de Autorización (SoD): `403 Forbidden`
```json
{
  "timestamp": "2026-11-30T12:00:00Z",
  "status": 403,
  "error": "Forbidden",
  "errorCode": "MSG-FIJ-607",
  "message": "Acceso denegado: El usuario no cuenta con atribuciones para operar la Bandeja de Aprobación OPEX.",
  "path": "/api/v1/fija/gestion-vr/opex/aprobaciones/pendientes"
}
```

---

## 4. DTOs y Modelos de Datos en Java 21

```java
package com.telefonica.fija.gestionvr.dto;

import java.math.BigDecimal;

public record OpexAprobacionResumenDTO(
    String proyecto,
    String subProyecto,
    String itemplan,
    String ptr,
    BigDecimal costoTotal,
    String estadoPo,
    Integer estadoPoId,
    String estacion,
    String eecc,
    Long eeccId,
    Integer fase,
    String situacion,
    String ceco,
    String cuenta,
    String areaFuncional,
    AccionesPermitidasDTO accionesPermitidas
) {}

public record AccionesPermitidasDTO(
    boolean aprobarVr,
    boolean descargarDetalleMateriales
) {}
```

```java
package com.telefonica.fija.gestionvr.dto;

import java.util.List;

public record PageResponseDTO<T>(
    List<T> content,
    int pageNumber,
    int pageSize,
    long totalElements,
    int totalPages,
    boolean isFirst,
    boolean isLast
) {}
```

---

## 5. Modelo Relacional y DDL PostgreSQL Aurora

El esquema relacional implementa llaves foráneas e índices B-Tree especializados para optimizar la consulta de órdenes OPEX pendientes:

```sql
-- Índices B-Tree optimizados para la consulta de la Bandeja liquiOpex
CREATE INDEX IF NOT EXISTS idx_planobra_po_opex_filtro 
    ON planobra_po (estado_po, flg_tipo_area)
    WHERE estado_po = 2 AND flg_tipo_area = 1;

CREATE INDEX IF NOT EXISTS idx_planobra_estado_plan 
    ON planobra (idEstadoPlan, itemplan);

CREATE INDEX IF NOT EXISTS idx_cuenta_opex_pex_ceco 
    ON cuenta_opex_pex (ceco, idSubProyecto);
```

### Consulta SQL Oficial del Servicio
```sql
SELECT 
    pr.proyectoDesc AS proyecto,
    sp.subProyectoDesc AS subProyecto,
    p.itemplan,
    po.codigo_po AS ptr,
    po.costo_total AS costoTotal,
    'Pre-aprobado' AS estadoPo,
    po.estado_po AS estadoPoId,
    es.estacionDesc AS estacion,
    ec.empresaColabDesc AS eecc,
    ec.idEmpresaColab AS eeccId,
    f.faseDesc AS fase,
    CASE 
        WHEN co.monto_real >= po.costo_total THEN 'CON PRESUPUESTO'
        ELSE 'SIN PRESUPUESTO'
    END AS situacion,
    co.ceco,
    co.cuenta_contable AS cuenta,
    co.area_funcional AS areaFuncional
FROM planobra_po po
INNER JOIN planobra p ON p.itemplan = po.itemplan
INNER JOIN estadoplan ep ON ep.idEstadoPlan = p.idEstadoPlan
INNER JOIN subproyecto sp ON sp.idSubProyecto = p.idSubProyecto
INNER JOIN proyecto pr ON pr.idProyecto = sp.idProyecto
INNER JOIN empresacolab ec ON ec.idEmpresaColab = p.idEmpresaColab
INNER JOIN estacion es ON es.idEstacion = po.idEstacion
INNER JOIN fase f ON f.idFase = p.idFase
LEFT JOIN cuenta_opex_pex co ON co.ceco = p.ceco AND co.idSubProyecto = p.idSubProyecto
WHERE po.estado_po = 2
  AND ep.orden_flujo <= (SELECT orden_flujo FROM estadoplan WHERE estadoPlanDesc = 'En Obra') -- ItemPlan en cualquier estado no posterior a En Obra (excluye Pre-Liquidado y posteriores)
  AND po.flg_tipo_area = 1
  AND (:jefatura IS NULL OR p.idZonal IN (SELECT idZonal FROM jefatura_zonal WHERE jefatura = :jefatura))
  AND (:search IS NULL OR (
      p.itemplan ILIKE CONCAT('%', :search, '%') OR
      po.codigo_po ILIKE CONCAT('%', :search, '%') OR
      ec.empresaColabDesc ILIKE CONCAT('%', :search, '%') OR
      sp.subProyectoDesc ILIKE CONCAT('%', :search, '%')
  ))
ORDER BY p.itemplan DESC;
```

---

## 6. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular SPA (/liquiOpex)
    participant GW as AWS API Gateway
    participant Svc as Core ms-fija-gestion-vr
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>UI: Accede a la URL /liquiOpex
    UI->>GW: GET /api/v1/fija/gestion-vr/opex/aprobaciones/pendientes?page=0&size=15
    Note over UI,GW: Cabecera Authorization: Bearer <JWT>
    GW->>GW: Valida firma JWT y evalúa claims
    GW->>Svc: Enruta petición autorizada
    
    Svc->>Svc: Evalúa scope 'fija:opex:approve' y aplica regla SoD (SOD-FIJ-001)
    Svc->>DB: Ejecuta consulta SQL con filtros po.estado_po = 2 AND estado ItemPlan <= En Obra
    DB-->>Svc: Retorna dataset con 14 atributos por orden
    
    Svc->>MSK: Publica evento de auditoría telecom.fija.gestion_vr.trazabilidad.v1
    Svc-->>GW: 200 OK con PageResponseDTO
    GW-->>UI: Payload JSON con órdenes OPEX
    
    UI->>UI: Renderiza grilla con 14 columnas oficiales y cabecera "ACCIÓN"
    Note over UI: En Columna 1 pinta botones duales (btnAprobarVr y btnDescargarEvidencia)
    UI-->>Gestor: Muestra grilla interactiva paginada a 15 registros

    opt Búsqueda reactiva en memoria cliente
        Gestor->>UI: Digita texto en txtBuscarRegistros
        UI->>UI: Aplica debounceTime(300) y filtra registros sin llamar al servidor
        UI-->>Gestor: Actualiza filas visibles y contador en tiempo real
    end
```

---

## 7. Eventos Asíncronos y Trazabilidad (Apache Kafka)

* **Tópico Kafka:** `telecom.fija.gestion_vr.trazabilidad.v1`
* **Key:** `CÓDIGO_GESTOR_TDP`
* **Payload JSON:**
  ```json
  {
    "eventId": "a1b2c3d4-e5f6-7890-abcd-1234567890ef",
    "eventType": "com.telefonica.fija.gestionvr.consulta_opex_pendientes",
    "timestamp": "2026-11-30T12:00:00Z",
    "userId": "JROMERO",
    "userRole": "TERRITORIO_INGENIERIA_GESTOR",
    "permissionDbId": 296,
    "scope": "fija:opex:approve",
    "filterApplied": {
      "search": null,
      "page": 0,
      "size": 15
    },
    "recordsReturned": 1
  }
  ```

---

## 8. Observabilidad, Métricas CoE y Health Checks

### 8.1 Endpoint de Salud (`/actuator/health`)
* `db`: Estado de la conexión al clúster Amazon Aurora PostgreSQL.
* `diskSpace`: Espacio libre en disco para almacenamiento temporal de reportes.
* `ping`: Estado de disponibilidad del microservicio en el contenedor ECS/Fargate.

### 8.2 Métricas Micrometer / Prometheus
* `http.server.requests`: Duración y volumen de peticiones al endpoint `/api/v1/fija/gestion-vr/opex/aprobaciones/pendientes`.
* `gestion_vr.opex.pendientes.count`: Indicador del volumen de órdenes de materiales en estado `Pre-aprobado` pendientes de atención.
* `gestion_vr.opex.sod_block.count`: Conteo de intentos de acceso bloqueados a usuarios de contratas.

---

## 9. Quality Gates Técnicos

1. **Cobertura de Pruebas Unitarias:** $\ge 85\%$ en capas Controller, Service y Repository medida con JaCoCo.
2. **Pruebas de Integración:** Testcontainers con PostgreSQL real validando la consulta SQL con joins sobre `planobra`, `planobra_po` y `cuenta_opex_pex`.
3. **Escaneo de Seguridad SonarQube:** 0 vulnerabilidades bloqueantes OWASP, 0 fallos de seguridad (Security Hotspots revisados), duplicidad de código $< 3\%$.
4. **Verificación de Invariante UI:** Pruebas unitarias de componentes Angular garantizando que la columna 1 tenga cabecera `"ACCIÓN"` y contenga los botones operativos requeridos.
