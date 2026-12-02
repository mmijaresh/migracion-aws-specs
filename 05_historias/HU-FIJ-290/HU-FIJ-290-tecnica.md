---
id: "HU-FIJ-290"
title: "Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
  - "HU-FIJ-221"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
  - "RN-FIJ-035"
  - "RN-FIJ-078"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-290 — Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA

> **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL 16 (Reader) · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica para la consola de supervisión **Bandeja Solicitud VR** adopta un patrón CQRS liviano de solo lectura (`readOnly = true`) enrutado al Reader Endpoint de Amazon Aurora PostgreSQL 16, minimizando la contención sobre tablas transaccionales y aplicando doble barrera (Frontend + Backend) para el control preventivo de filtros obligatorios (`RN-FIJ-078`):

```
[ Frontend: Angular 18+ (Signals / Reactive Forms / PermissionGuard) ]
                                    │
                         HTTPS / TLS 1.3 (REST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                     OAuth2 / JWT + SoD Filter (No EECC)
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: BandejaSolicitudVrController
              ├── Security: GestorTdpOnlyFilter (RN-FIJ-026) & VrRobotCapabilityEvaluator (RN-FIJ-079)
              ├── Validator: FiltroObligatorioValidator (RN-FIJ-078)
              ├── Service: BandejaSolicitudVrQueryService (@Transactional readOnly)
              │     ├── 1. Cargar Catálogos de Filtros (Caché TTL 10m)
              │     ├── 2. Construir Consulta Dinámica Indexada (JPA Specification)
              │     └── 3. Calcular Diagnóstico RPA, Tipos Concatenados y Tiempo HH:MM:SS
              └── Repository: BandejaSolicitudVrRepository
                                    │
                         Spring Data JPA / HikariCP
                                    ▼
       [ Amazon Aurora PostgreSQL 16 (Serverless v2 Reader Endpoint) ]
          ├── fija_gestion_vr.solicitud_vale_reserva
          ├── fija_gestion_vr.solicitud_vale_reserva_detalle
          └── fija_gestion_vr.vw_bandeja_solicitud_vr (Proyección optimizada)
```

### Consideraciones Arquitecturales y Alineación CoE
- **CoE Seguridad (Eliminación de Hardcoding Nominal — `RN-FIJ-079`):** En el legacy PHP la visibilidad de `btnEditarVrRobot` dependía de comparar nombres de usuario nominales (`JROMERO`, `AROMANI`). Conforme a los lineamientos de `CoE Seguridad.md`, el arquetipo target gobierna esta capacidad a través del scope OAuth2 `fija:vr:robot:update` emitido por el Identity Provider (Cognito). Como estrategia de transición controlada (en caso negocio opte temporalmente por la Opción A), el evaluador `VrRobotCapabilityEvaluator` admite una estrategia pluggable vía feature flag (`app.security.vr-robot-mode=RBAC_SCOPE | NOMINAL_ALLOWLIST`).
- **CoE Gobierno API:** Versionado semántico en URI (`/api/v1/...`), paginación estándar (`page`, `size`, `sort`), respuestas RFC 7807 (`ProblemDetail`) y correlación obligatoria mediante `X-Correlation-Id`.
- **CoE Observabilidad:** Trazabilidad distribuida OpenTelemetry, métricas Micrometer por filtro utilizado y logging estructurado en formato JSON hacia CloudWatch Logs.
- **Integración M2M RPA (`RPASAPUSER`):** El agente RPA no utiliza sesión web ni permisos de usuario humano; las actualizaciones que ejecuta sobre `solicitud_vale_reserva` llegan vía canal Machine-to-Machine (OAuth2 Client Credentials / Amazon MSK) estampando `RPASAPUSER` en `usuario_validacion` para preservar trazabilidad histórica.

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

### 2.1 Matriz de Control de Acceso (Permiso BD ID `128`)

| Perfil / Grupo | Scope JWT Requerido | Permiso BD | Regla ABAC / SoD | Visibilidad Botones Acción |
| :--- | :--- | :---: | :--- | :--- |
| Gestores TDP (`104`, `105`, `108`, `110`, `131`, `129`, `145`, `126`, `132`, `124`, `150`, `151`, `115`) | `fija:vr:read`, `fija:materiales:audit` | `128` | `custom:segmento == "FIJA"`; filtro por `custom:jefatura` si el perfil es zonal | Solo `btnGestionarMateriales` (o ambos si posee `fija:vr:robot:update`) |
| Soporte y Admin (`106` `DESPLIEGUE_SOPORTE`, `149` `TI_SOPORTE`, `4` `ADMINISTRADOR`) | `fija:vr:read`, `fija:materiales:audit`, `fija:vr:robot:update`* | `128` | Acceso transversal nacional | `btnGestionarMateriales` + `btnEditarVrRobot`* |
| Empresas Colaboradoras (`EECC`, ej. `127`) | Sin scope `fija:vr:read` | Bloqueado | **Bloqueo SoD estricto (`RN-FIJ-026`)**: HTTP `403 Forbidden` + `MSG-FIJ-VR-001` | Sin acceso al módulo |

*\*Nota (`RN-FIJ-079`): La asignación del scope `fija:vr:robot:update` queda sujeta a confirmación formal de negocio (Opción A nominal `JROMERO`/`AROMANI` vs. Opción B RBAC por perfil).*

### 2.2 Política de Protección en Dos Capas
1. **Frontend (Angular 18+):** Ruta `/getBandejaSolicitudVr` protegida con `canActivate: [PermissionGuard]` validando `fija:vr:read`. El control `btnEditarVrRobot` se condiciona con directiva estructural `*hasPermission="'fija:vr:robot:update'"` y bandera `capabilities.canEditVrRobot`.
2. **Backend (Spring Boot 3.3.x):** Controlador anotado con `@PreAuthorize("hasAuthority('SCOPE_fija:vr:read') and !hasRole('EECC')")`.

---

## 3. Especificación de Endpoints REST (Contratos OpenAPI 3.0)

### 3.1 Obtener Catálogos de Filtros de Cabecera
- **Método y Ruta:** `GET /api/v1/fija/gestion-vr/bandeja-solicitudes/filtros`
- **Descripción:** Devuelve los catálogos activos para poblar los 5 selectores de `pnlFiltrosSolicitudVr`, aplicando caché distribuido (TTL 10 minutos) y las capacidades de UI del usuario autenticado.
- **Cabeceras Requeridas:** `Authorization: Bearer <JWT_TOKEN>`, `X-Correlation-Id: <UUID>`

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T19:30:00Z",
  "status": 200,
  "data": {
    "capabilities": {
      "can_manage_materials": true,
      "can_edit_vr_robot": false
    },
    "jefaturas": [
      { "id": 1, "codigo": "AQP", "descripcion": "Arequipa" },
      { "id": 15, "codigo": "LIM", "descripcion": "Lima" }
    ],
    "contratas": [
      { "id": 5, "nombre": "COBRA" },
      { "id": 8, "nombre": "DOMINION" }
    ],
    "fases": [2021, 2022, 2023, 2024, 2025, 2026],
    "tipos_solicitud": ["ADICIONAR", "DEVOLUCION", "MODIFICAR"],
    "estados_atencion": [
      "ATENCION_PENDIENTE",
      "ATENCION_PARCIAL",
      "ATENCION_RECHAZADA",
      "ATENCION_TOTAL"
    ]
  }
}
```

---

### 3.2 Consultar Bandeja de Solicitudes VR (Multicriterio con Filtro Obligatorio)
- **Método y Ruta:** `GET /api/v1/fija/gestion-vr/bandeja-solicitudes`
- **Descripción:** Ejecuta la consulta multicriterio paginada sobre la proyección de 21 columnas. Exige al menos uno de los 6 parámetros de negocio (`RN-FIJ-078`).

#### Parámetros Query
| Parámetro | Tipo | Requerido | Descripción |
| :--- | :--- | :---: | :--- |
| `jefaturaId` | `integer` | Condicional* | Identificador de jefatura territorial (`cboJefatura`). |
| `eeccId` | `integer` | Condicional* | Identificador de Empresa Colaboradora (`cboEecc`). |
| `fase` | `integer` | Condicional* | Año operativo (`cboFase`, ej. `2025`, `2026`). |
| `tipoSolicitud` | `string` | Condicional* | `ADICIONAR`, `DEVOLUCION` o `MODIFICAR`. |
| `estadoAtencion` | `string` | Condicional* | `ATENCION_PENDIENTE`, `ATENCION_PARCIAL`, `ATENCION_RECHAZADA`, `ATENCION_TOTAL`. |
| `itemplan` | `string` | Condicional* | Código alfanumérico de 13 caracteres (ej. `26-7987999620`). |
| `page` | `integer` | No (defecto `0`) | Número de página base cero. |
| `size` | `integer` | No (defecto `15`) | Registros por página (`10`, `15`, `25`, `50`, `100`). |
| `sort` | `string` | No | Criterio de ordenamiento (defecto `fechaRegistro,desc`). |

*\*Al menos uno de los seis parámetros condicionales debe ser provisto (`RN-FIJ-078`); en caso contrario el backend retorna `400 Bad Request` (`ERR_FILTRO_OBLIGATORIO`).*

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T19:30:05Z",
  "status": 200,
  "data": {
    "can_edit_vr_robot": true,
    "content": [
      {
        "id_solicitud_vr": 98451,
        "codigo_solicitud": "201935988",
        "codigo_po": "202602140012",
        "itemplan": "26-7987999620",
        "vr": "6023036",
        "vr_robot": "6023099",
        "jefatura": "Arequipa",
        "eecc": "COBRA",
        "fase": 2026,
        "tipo_solicitud": "ADICIONAR,MODIFICAR",
        "estado_rpa": "CHECK RPA PENDIENTE",
        "tiempo_atencion_segundos": 5420,
        "tiempo_atencion_formato": "01:30:20",
        "usuario_validacion": null,
        "fecha_registro": "2026-11-30T18:00:00Z",
        "fecha_atencion": null,
        "estado_atencion": "ATENCIÓN PENDIENTE",
        "items_gestionados": 1,
        "total_items": 3,
        "pep1": "P-0001-26-01",
        "pep2": "P-0001-26-01-002",
        "grafo": "4000891234",
        "proyecto": "DESPLIEGUE FTTH SUR",
        "subproyecto": "FTTH AREQUIPA EXPANSION"
      }
    ],
    "page": {
      "number": 0,
      "size": 15,
      "total_elements": 1,
      "total_pages": 1
    }
  }
}
```

---

## 4. Esquema Relacional de Base de Datos (DDL PostgreSQL 16)

```sql
-- Esquema: fija_gestion_vr
CREATE SCHEMA IF NOT EXISTS fija_gestion_vr;

-- Índices compuestos optimizados para los 6 criterios de filtro (RN-FIJ-078)
CREATE INDEX IF NOT EXISTS idx_svr_estado_fase_jef
    ON fija_gestion_vr.solicitud_vale_reserva (estado_solicitud, fase, id_jefatura);

CREATE INDEX IF NOT EXISTS idx_svr_eecc_estado
    ON fija_gestion_vr.solicitud_vale_reserva (id_empresa_colab, estado_solicitud);

CREATE INDEX IF NOT EXISTS idx_svr_itemplan_po
    ON fija_gestion_vr.solicitud_vale_reserva (itemplan, codigo_po);

CREATE INDEX IF NOT EXISTS idx_svr_fecha_registro_desc
    ON fija_gestion_vr.solicitud_vale_reserva (created_at DESC);

-- Tabla opcional de transición (solo si negocio elige Opción A para RN-FIJ-079)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.cfg_autorizacion_vr_robot (
    id_config               BIGSERIAL PRIMARY KEY,
    username_autorizado     VARCHAR(60) NOT NULL UNIQUE,
    activo                  BOOLEAN NOT NULL DEFAULT TRUE,
    motivo_autorizacion     VARCHAR(200),
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

-- Vista de lectura consolidada de 21 columnas para Reader Endpoint Aurora
CREATE OR REPLACE VIEW fija_gestion_vr.vw_bandeja_solicitud_vr AS
SELECT
    svr.id_solicitud_vr,
    svr.codigo_po                                   AS ptr,
    svr.itemplan,
    svr.codigo_solicitud                            AS codigo,
    svr.vale_reserva                                AS vr,
    svr.vale_reserva_robot                          AS vr_robot,
    svr.id_jefatura,
    j.descripcion                                   AS jefatura,
    svr.id_empresa_colab                            AS id_eecc,
    ec.nombre                                       AS eecc,
    svr.fase,
    STRING_AGG(DISTINCT det.tipo_movimiento::TEXT, ',' ORDER BY det.tipo_movimiento::TEXT) AS tipo_solicitud,
    CASE
        WHEN COUNT(*) FILTER (WHERE det.tipo_movimiento IN ('ADICIONAR', 'DEVOLUCION') AND det.flg_check_rpa = FALSE AND det.estado_item = 'PENDIENTE') = 0
            THEN 'RPA 100%'
        ELSE 'CHECK RPA PENDIENTE'
    END                                             AS estado_rpa,
    EXTRACT(EPOCH FROM (COALESCE(svr.fecha_atencion, NOW()) - svr.created_at))::BIGINT AS tiempo_atencion_segundos,
    svr.usuario_validacion,
    svr.created_at                                  AS fecha_registro,
    svr.fecha_atencion,
    svr.estado_solicitud                            AS estado_atencion,
    COUNT(*) FILTER (WHERE det.estado_item <> 'PENDIENTE') AS items_gestionados,
    COUNT(*)                                        AS total_items,
    po.elemento_pep1                                AS pep1,
    po.elemento_pep2                                AS pep2,
    po.grafo,
    pr.nombre                                       AS proyecto,
    sp.nombre                                       AS subproyecto
FROM fija_gestion_vr.solicitud_vale_reserva svr
JOIN fija_gestion_vr.solicitud_vale_reserva_detalle det
    ON det.id_solicitud_vr = svr.id_solicitud_vr
LEFT JOIN fija_maestros.planobra_po po ON po.codigo_po = svr.codigo_po
LEFT JOIN fija_maestros.jefatura j ON j.id_jefatura = svr.id_jefatura
LEFT JOIN fija_maestros.empresa_colab ec ON ec.id_empresa_colab = svr.id_empresa_colab
LEFT JOIN fija_maestros.proyecto pr ON pr.id_proyecto = po.id_proyecto
LEFT JOIN fija_maestros.subproyecto sp ON sp.id_subproyecto = po.id_subproyecto
GROUP BY
    svr.id_solicitud_vr, svr.codigo_po, svr.itemplan, svr.codigo_solicitud,
    svr.vale_reserva, svr.vale_reserva_robot, svr.id_jefatura, j.descripcion,
    svr.id_empresa_colab, ec.nombre, svr.fase, svr.usuario_validacion,
    svr.created_at, svr.fecha_atencion, svr.estado_solicitud,
    po.elemento_pep1, po.elemento_pep2, po.grafo, pr.nombre, sp.nombre;
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Navegador)
    participant Angular as SPA Angular 18+ (Signals)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Aurora PostgreSQL 16 (Reader)

    Note over Gestor, Aurora: 1. Ingreso y Verificación de Seguridad (Permiso 128 / SoD)
    Gestor->>Angular: Navega a /getBandejaSolicitudVr
    Angular->>Angular: PermissionGuard valida scope 'fija:vr:read' y bloquea EECC
    Angular->>APIGW: GET /api/v1/fija/gestion-vr/bandeja-solicitudes/filtros
    APIGW->>Backend: Validar JWT + Claims
    Backend->>Backend: Evaluar can_edit_vr_robot (RN-FIJ-079)
    Backend-->>Angular: 200 OK (Catálogos de filtros + capabilities)
    Angular-->>Gestor: Despliega 6 filtros vacíos y grilla "No data available in table"

    Note over Gestor, Aurora: 2. Intento de Consulta sin Filtros (RN-FIJ-078)
    Gestor->>Angular: Clic en botón "CONSULTAR" con filtros vacíos
    Angular->>Angular: Valida que exista al menos 1 filtro con valor
    Angular-->>Gestor: Bloquea petición HTTP y conserva grilla vacía

    Note over Gestor, Aurora: 3. Consulta Multicriterio Válida
    Gestor->>Angular: Selecciona estadoAtencion = "Atencion Pendiente" y pulsa "CONSULTAR"
    Angular->>APIGW: GET /api/v1/fija/gestion-vr/bandeja-solicitudes?estadoAtencion=ATENCION_PENDIENTE&page=0&size=15
    APIGW->>Backend: Validar JWT + SoD (No EECC)
    Backend->>Backend: FiltroObligatorioValidator verifica >= 1 criterio
    Backend->>Aurora: SELECT * FROM vw_bandeja_solicitud_vr WHERE ... LIMIT 15 OFFSET 0
    Aurora-->>Backend: Proyección de 21 columnas + conteo total
    Backend-->>Angular: 200 OK (PageResponse + can_edit_vr_robot)

    alt can_edit_vr_robot == false (Usuario Estándar)
        Angular-->>Gestor: Renderiza grilla con 1 botón (btnGestionarMateriales) + Timer HH:MM:SS
    else can_edit_vr_robot == true (Usuario Especial RN-FIJ-079)
        Angular-->>Gestor: Renderiza grilla con 2 botones (btnGestionarMateriales + btnEditarVrRobot)
    end

    Note over Gestor, Aurora: 4. Navegación hacia Modales Operativos
    alt Clic en btnGestionarMateriales
        Gestor->>Angular: Selecciona solicitud
        Angular-->>Gestor: Abre modal HU-FIJ-291 (Atención de Materiales)
    else Clic en btnEditarVrRobot
        Gestor->>Angular: Selecciona solicitud
        Angular-->>Gestor: Abre modal HU-FIJ-292 (Actualización VR ROBOT)
    end
```

---

## 6. Contratos de Datos y DTOs (Java 21 Records / TypeScript Interfaces)

### 6.1 DTOs en Java 21 Records (Spring Boot 3.3.x)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.time.OffsetDateTime;
import java.util.List;

public final class BandejaSolicitudVrDtos {

    public record BandejaFiltroQuery(
        Integer jefaturaId,
        Integer eeccId,
        Integer fase,
        String tipoSolicitud,
        String estadoAtencion,
        String itemplan
    ) {
        public boolean tieneAlMenosUnCriterio() {
            return jefaturaId != null
                || eeccId != null
                || fase != null
                || (tipoSolicitud != null && !tipoSolicitud.isBlank())
                || (estadoAtencion != null && !estadoAtencion.isBlank())
                || (itemplan != null && !itemplan.isBlank());
        }
    }

    public record BandejaSolicitudItemResponse(
        @JsonProperty("id_solicitud_vr") Long idSolicitudVr,
        @JsonProperty("codigo_solicitud") String codigoSolicitud,
        @JsonProperty("codigo_po") String codigoPo,
        @JsonProperty("itemplan") String itemplan,
        @JsonProperty("vr") String vr,
        @JsonProperty("vr_robot") String vrRobot,
        @JsonProperty("jefatura") String jefatura,
        @JsonProperty("eecc") String eecc,
        @JsonProperty("fase") Integer fase,
        @JsonProperty("tipo_solicitud") String tipoSolicitud,
        @JsonProperty("estado_rpa") String estadoRpa,
        @JsonProperty("tiempo_atencion_segundos") Long tiempoAtencionSegundos,
        @JsonProperty("tiempo_atencion_formato") String tiempoAtencionFormato,
        @JsonProperty("usuario_validacion") String usuarioValidacion,
        @JsonProperty("fecha_registro") OffsetDateTime fechaRegistro,
        @JsonProperty("fecha_atencion") OffsetDateTime fechaAtencion,
        @JsonProperty("estado_atencion") String estadoAtencion,
        @JsonProperty("items_gestionados") Integer itemsGestionados,
        @JsonProperty("total_items") Integer totalItems,
        @JsonProperty("pep1") String pep1,
        @JsonProperty("pep2") String pep2,
        @JsonProperty("grafo") String grafo,
        @JsonProperty("proyecto") String proyecto,
        @JsonProperty("subproyecto") String subproyecto
    ) {}

    public record BandejaSolicitudPageResponse(
        @JsonProperty("can_edit_vr_robot") boolean canEditVrRobot,
        @JsonProperty("content") List<BandejaSolicitudItemResponse> content,
        @JsonProperty("page_number") int pageNumber,
        @JsonProperty("page_size") int pageSize,
        @JsonProperty("total_elements") long totalElements,
        @JsonProperty("total_pages") int totalPages
    ) {}
}
```

### 6.2 Interfaces TypeScript (Angular 18+)

```typescript
export type EstadoRpa = 'RPA 100%' | 'CHECK RPA PENDIENTE';

export type EstadoAtencionVr =
  | 'ATENCIÓN PENDIENTE'
  | 'ATENCIÓN PARCIAL'
  | 'ATENCIÓN RECHAZADA'
  | 'ATENCIÓN TOTAL';

export interface BandejaSolicitudFiltro {
  jefaturaId?: number | null;
  eeccId?: number | null;
  fase?: number | null;
  tipoSolicitud?: 'ADICIONAR' | 'DEVOLUCION' | 'MODIFICAR' | null;
  estadoAtencion?: string | null;
  itemplan?: string | null;
}

export interface BandejaSolicitudItem {
  idSolicitudVr: number;
  codigoSolicitud: string;
  codigoPo: string;
  itemplan: string;
  vr: string;
  vrRobot: string | null;
  jefatura: string;
  eecc: string;
  fase: number;
  tipoSolicitud: string;
  estadoRpa: EstadoRpa;
  tiempoAtencionSegundos: number;
  tiempoAtencionFormato: string;
  usuarioValidacion: string | null;
  fechaRegistro: string;
  fechaAtencion: string | null;
  estadoAtencion: EstadoAtencionVr;
  itemsGestionados: number;
  totalItems: number;
  pep1: string | null;
  pep2: string | null;
  grafo: string | null;
  proyecto: string;
  subproyecto: string;
}

export interface BandejaCapabilities {
  canManageMaterials: boolean;
  canEditVrRobot: boolean;
}
```

---

## 7. Manejo de Errores y Excepciones (RFC 7807 Problem Details)

| Código Error | HTTP Status | Mensaje / Regla | Causa y Resolución |
| :--- | :---: | :--- | :--- |
| `ERR_ACCESS_DENIED_SOD` | `403 Forbidden` | `MSG-FIJ-VR-001` (`RN-FIJ-026`) | Usuario sin Permiso `128` o perteneciente a una Empresa Colaboradora (EECC). Redirigir a vista de acceso restringido. |
| `ERR_FILTRO_OBLIGATORIO` | `400 Bad Request` | `RN-FIJ-078` | Invocación directa al endpoint de consulta sin enviar al menos un criterio de filtrado. |
| `ERR_ITEMPLAN_FORMATO` | `400 Bad Request` | `RN-GLO-001` | Código ItemPlan excede los 13 caracteres o contiene caracteres inválidos. |
| `ERR_READER_TIMEOUT` | `504 Gateway Timeout` | Resiliencia Aurora | Consulta excede umbral de 5 segundos; registrar traza y sugerir acotar filtros por Fase o Jefatura. |

---

## 8. Métricas, Logging Estructurado y Trazabilidad (OpenTelemetry / CloudWatch)

### 8.1 Métricas Micrometer
- `fija.vr.bandeja.consultas.total`: Contador etiquetado por filtros aplicados (`has_itemplan`, `has_estado`, `has_jefatura`).
- `fija.vr.bandeja.consultas.bloqueadas_sin_filtro`: Contador de intentos bloqueados por incumplimiento de `RN-FIJ-078`.
- `fija.vr.bandeja.query.latency_ms`: Histograma P50/P95/P99 de respuesta del Reader Endpoint Aurora (SLO: P95 < 250 ms).

### 8.2 Formato de Log Estructurado JSON
```json
{
  "timestamp": "2026-11-30T19:30:05.114Z",
  "level": "INFO",
  "service": "ms-fija-gestion-vr",
  "trace_id": "4f2a9c1b8e7d6a50",
  "span_id": "a1b2c3d4e5f60718",
  "event": "BANDEJA_SOLICITUD_VR_CONSULTADA",
  "usuario_id": "GESTOR_TDP_042",
  "can_edit_vr_robot": false,
  "filtros_aplicados": ["estadoAtencion=ATENCION_PENDIENTE"],
  "resultados_encontrados": 18,
  "duracion_ms": 64
}
```

---

## 9. Componente Frontend Angular 18+ (Clean TypeScript)

```typescript
import { Component, OnDestroy, OnInit, computed, signal } from '@angular/core';
import { FormBuilder, FormGroup, ReactiveFormsModule } from '@angular/forms';
import { Subject, interval, takeUntil } from 'rxjs';
import { BandejaCapabilities, BandejaSolicitudFiltro, BandejaSolicitudItem } from './bandeja-solicitud-vr.models';
import { BandejaSolicitudVrService } from './bandeja-solicitud-vr.service';

@Component({
  selector: 'app-bandeja-solicitud-vr',
  standalone: true,
  imports: [ReactiveFormsModule],
  templateUrl: './bandeja-solicitud-vr.component.html',
  styleUrls: ['./bandeja-solicitud-vr.component.scss']
})
export class BandejaSolicitudVrComponent implements OnInit, OnDestroy {

  readonly filtroForm: FormGroup;
  readonly registros = signal<BandejaSolicitudItem[]>([]);
  readonly busquedaRapida = signal<string>('');
  readonly pageSize = signal<number>(15);
  readonly cargando = signal<boolean>(false);
  readonly consultaEjecutada = signal<boolean>(false);
  readonly capabilities = signal<BandejaCapabilities>({
    canManageMaterials: true,
    canEditVrRobot: false
  });
  readonly tickSegundos = signal<number>(0);

  private readonly destroy$ = new Subject<void>();

  // Filtrado dinámico en memoria sobre las 21 columnas
  readonly registrosFiltrados = computed<BandejaSolicitudItem[]>(() => {
    const termino = this.busquedaRapida().trim().toLowerCase();
    const lista = this.registros();
    if (!termino) return lista;
    return lista.filter(item =>
      Object.values(item).some(val =>
        val !== null && val !== undefined && String(val).toLowerCase().includes(termino)
      )
    );
  });

  constructor(
    private readonly fb: FormBuilder,
    private readonly bandejaService: BandejaSolicitudVrService
  ) {
    this.filtroForm = this.fb.group({
      jefaturaId: [null],
      eeccId: [null],
      fase: [null],
      tipoSolicitud: [null],
      estadoAtencion: [null],
      itemplan: ['']
    });
  }

  ngOnInit(): void {
    this.bandejaService.obtenerFiltrosYCapacidades()
      .pipe(takeUntil(this.destroy$))
      .subscribe(resp => this.capabilities.set(resp.capabilities));

    // Contador dinámico en caliente HH:MM:SS cada segundo para filas pendientes
    interval(1000)
      .pipe(takeUntil(this.destroy$))
      .subscribe(() => this.tickSegundos.update(v => v + 1));
  }

  tieneAlMenosUnFiltro(): boolean {
    const val: BandejaSolicitudFiltro = this.filtroForm.getRawValue();
    return Boolean(
      val.jefaturaId ||
      val.eeccId ||
      val.fase ||
      val.tipoSolicitud ||
      val.estadoAtencion ||
      (val.itemplan && val.itemplan.trim().length > 0)
    );
  }

  onConsultar(): void {
    // Regla RN-FIJ-078: Bloqueo preventivo si no hay al menos 1 filtro
    if (!this.tieneAlMenosUnFiltro()) {
      this.registros.set([]);
      this.consultaEjecutada.set(false);
      return;
    }

    this.cargando.set(true);
    this.bandejaService.consultarBandeja(this.filtroForm.getRawValue(), 0, this.pageSize())
      .pipe(takeUntil(this.destroy$))
      .subscribe({
        next: (resp) => {
          this.registros.set(resp.content);
          this.capabilities.update(c => ({ ...c, canEditVrRobot: resp.canEditVrRobot }));
          this.consultaEjecutada.set(true);
          this.cargando.set(false);
        },
        error: () => this.cargando.set(false)
      });
  }

  formatearTiempoAtencion(item: BandejaSolicitudItem): string {
    const total = item.fechaAtencion
      ? item.tiempoAtencionSegundos
      : item.tiempoAtencionSegundos + this.tickSegundos();
    const horas = Math.floor(total / 3600).toString().padStart(2, '0');
    const minutos = Math.floor((total % 3600) / 60).toString().padStart(2, '0');
    const segundos = (total % 60).toString().padStart(2, '0');
    return `${horas}:${minutos}:${segundos}`;
  }

  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }
}
```

---

## 10. Estrategia de Pruebas Automatizadas (TDD)

### 10.1 Pruebas Unitarias e Integración de Backend (JUnit 5 + MockMvc)
- **`debeRechazarConsultaCon400CuandoNoSeEnviaNingunFiltro`:** Verifica el cumplimiento de `RN-FIJ-078` a nivel API retornando `ERR_FILTRO_OBLIGATORIO`.
- **`debeRechazarCon403AContrataEeccPorReglaSoD`:** Valida que un token con rol EECC reciba `403 Forbidden` y `MSG-FIJ-VR-001` (`RN-FIJ-026`).
- **`debeRetornarCanEditVrRobotFalseParaGestorEstandar`:** Verifica que un gestor con scope `fija:vr:read` sin `fija:vr:robot:update` obtenga `can_edit_vr_robot = false` (`RN-FIJ-079`).
- **`debeRetornarCanEditVrRobotTrueParaUsuarioAutorizado`:** Comprueba que el usuario con privilegio especial reciba `can_edit_vr_robot = true`.
- **`debeConcatenarTiposSolicitudYCalcularEstadoRpaCorrectamente`:** Valida la agregación `ADICIONAR,MODIFICAR` y el diagnóstico `RPA 100%` vs `CHECK RPA PENDIENTE`.

### 10.2 Pruebas de Frontend (Jasmine / Karma)
- **`should not call backend when clicking CONSULTAR with empty filters`:** Confirma que `onConsultar()` no dispara HTTP GET y preserva la grilla vacía.
- **`should hide btnEditarVrRobot when canEditVrRobot is false`:** Verifica que la columna `ACCIÓN` contenga únicamente `btnGestionarMateriales` para usuarios estándar.
- **`should filter loaded records locally across all 21 columns`:** Valida el computed `registrosFiltrados()` ante búsquedas por PTR, ItemPlan, PEP2 o Subproyecto.
