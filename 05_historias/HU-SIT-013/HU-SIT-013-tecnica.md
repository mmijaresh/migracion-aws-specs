---
id: HU-SIT-013
title: "Especificación Técnica: Vista de Listado General de Celdas, Consulta Multicriterio, Paginación y Exportación Dual CSV"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-20
---

# HU-SIT-013 -- Especificación Técnica: Vista de Listado General de Celdas, Consulta Multicriterio, Paginación y Exportación Dual CSV

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), DevOps, Cloud Engineers y Arquitectos de Software.  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-20  

---

## Índice Técnico

- [1. Alcance General y Responsabilidades del Microservicio](#1-alcance-general-y-responsabilidades-del-microservicio)
- [2. Datos de Conexión e Infraestructura Cloud Target](#2-datos-de-conexión-e-infraestructura-cloud-target)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructuras de Request y Responses](#7-payloads-json-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka-msk)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid Nativo)](#10-diagrama-de-secuencia-e2e-mermaid-nativo)
- [11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE](#11-quality-gates-técnicos-dor--dod-y-lineamientos-coe)

---

## 1. Alcance General y Responsabilidades del Microservicio

La presente especificación técnica define la arquitectura de backend y frontend para la consulta masiva, filtrado dinámico multicriterio, paginación server-side, exportación dual en streaming CSV y control de visibilidad RBAC en el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API de Consulta Paginada Server-Side:** Exponer el endpoint `GET /api/v1/celdas` implementando `Pageable` de Spring Data JPA con ordenamiento determinístico homologado sobre 6 criterios y proyección DTO camelCase de 42 columnas.
2. **Filtrado Dinámico con JPA Specification:** Construir predicados dinámicos en base a los parámetros provistos (`celda`, `codigoUnico`, `nombreEstacion`, `nombreNodo`, `vendorEquipo`, `tecnologia`, `bandaFrecuencia`, `propietarioServicio`, `subtipoEbc`) optimizando la ejecución mediante índices B-Tree compuestos.
3. **Segregación Institucional Obligatoria (`RN-SIT-005`):** Inyectar automáticamente en las consultas la cláusula de restricción por empresa del usuario autenticado (extraída de los claims del token JWT).
4. **Streaming Asíncrono de Exportación Dual (`RN-SIT-088`):** Exponer `GET /api/v1/celdas/exportar/tecnico` y `GET /api/v1/celdas/exportar/geo` mediante `StreamingResponseBody` y cursores JDBC (`fetchSize = 500`) con `Chunked Transfer Encoding` para evitar desbordes de memoria heap ante grandes volúmenes.
5. **Control Poka-Yoke de UI y Autorización RBAC (`RN-SIT-089`):** Proveer en el token JWT y en la sesión frontend la directiva para no renderizar la opción "Editar celda" en la grilla a usuarios que carezcan del scope `sites:cells:write`. En backend, todo intento de mutación directa sin scope se bloquea con `HTTP 403 Forbidden` (`MSG-SIT-ERR-069`).
6. **Telemetría y Auditoría:** Emitir eventos de auditoría y métricas hacia Apache Kafka MSK ante descargas masivas y consultas pesadas.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación JWT OAuth2, timeout de streaming 180s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, contenedor sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 30`, `minimum-idle: 10`, `connection-timeout: 20000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster-ro.telecom.internal:5432/cell_db`. Read-Replica para queries analíticas y exportaciones. |
| **Broker de Eventos** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.eventos.v1`. |
| **Almacenamiento Temporal** | Volumen Ephemeral ECS (20 GB) | Buffer temporal `/tmp/export-stream/` para compresión o spool de streaming. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-RBAC-403`** | Token carece de scope `sites:cells:read` o `sites:cells:write` | Rechazo inmediato HTTP 403 Forbidden | Interceptor Spring Security con mensaje `MSG-SIT-ERR-069`. |
| **`CELL-NOT-FOUND-404`** | Celda solicitada no existe en BD | Retorno HTTP 404 Not Found | Controlador global `@RestControllerAdvice` con `MSG-SIT-ERR-070`. |
| **`CELL-STREAM-ABORT`** | Cliente cierra la conexión durante la descarga CSV | Interrupción controlada de streaming | Captura de `ClientAbortException`; cierre ordenado de stream y liberación de cursor JDBC. |
| **`CELL-EMPTY-SET`** | Filtros aplicados no arrojan celdas | Retorno HTTP 200 con payload vacío | Retorno de objeto paginado con `totalElements: 0` y mensaje informativo `MSG-SIT-INF-009`. |
| **`CELL-TIMEOUT-504`** | Consulta pesada excede 30s en DB | Retorno HTTP 504 Gateway Timeout | Índices B-Tree compuestos sobre `codigo_unico`, `azimuth`, `sector_fisico`; uso de cursor `fetchSize=500`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Ante fallos en la orquestación, el microservicio implementa el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-069: No cuenta con permisos suficientes para acceder al inventario de celdas.`
* `ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-070: La celda con codigo C000199999 no existe o no se encuentra disponible.`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-071: Ocurrio un error al generar la exportacion del reporte de celdas. Por favor intente nuevamente.`

### 4.2 Pipeline de Consulta Paginada (`GET /api/v1/celdas`)
1. **Validación JWT y Extracción de Claims:** El filtro `JwtAuthenticationFilter` valida la firma del token OAuth2 emitido por Cognito/Keycloak, extrayendo:
   - Scopes autorizados (`sites:cells:read`).
   - `empresa_id` / `empresa_titular` para inyectar la segregación territorial de `RN-SIT-005`.
2. **Construcción de Specification:**
   - Si el rol es externo (EECC), se agrega `cb.equal(root.get("sitio").get("empresaTitularId"), claimEmpresaId)`.
   - Se adicionan los filtros dinámicos no nulos: `codigoCelda`, `codigoUnico`, `tecnologia`, etc.
3. **Mapeo de Ordenamiento Homologado:**
   - `S. F. Ascendente` $\rightarrow$ `ORDER BY c.sector_fisico ASC`
   - `S. F. Descendente` $\rightarrow$ `ORDER BY c.sector_fisico DESC`
   - `S. L. Ascendente` $\rightarrow$ `ORDER BY c.sector_logico ASC`
   - `S. L. Descendente` $\rightarrow$ `ORDER BY c.sector_logico DESC`
   - `Azimuth Ascendente` $\rightarrow$ `ORDER BY c.azimuth ASC`
   - `Azimuth Descendente` $\rightarrow$ `ORDER BY c.azimuth DESC`
   - Por defecto (si no se especifica): `ORDER BY c.codigo_celda ASC`.
4. **Ejecución y Proyección DTO:** Se ejecuta la consulta a través de `CeldaRepository.findAll(spec, pageable)` retornando el DTO inmutable `Page<CeldaListadoResponseDto>` con 42 atributos.

### 4.3 Pipeline de Streaming CSV (`GET /api/v1/celdas/exportar/tecnico` y `/geo`)
1. **Verificación Previa:** Se ejecuta un conteo optimizado (`count(spec)`). Si devuelve 0, retorna HTTP 200 con cabecera `X-Empty-Report: true` y no genera archivo.
2. **Transmisión Streaming:**
   - Se abre un `StreamingResponseBody`.
   - Se utiliza `java.util.stream.Stream<CeldaReporteProjection>` obtenido mediante `@QueryHints(value = @QueryHint(name = HINT_FETCH_SIZE, value = "500"))`.
   - Se imprimen los encabezados CSV en UTF-8 con BOM (`\uFEFF`) para compatibilidad nativa con Microsoft Excel.
   - Cada fila se escribe directamente en el `OutputStream` del response HTTP, reduciendo el consumo de RAM a menos de 50 MB constantes independientemente del volumen total.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/celdas` (Consulta Paginada Multicriterio)

| Parámetro | Tipo | Ubicación | Obligatorio | Descripción / Formato |
| :--- | :---: | :---: | :---: | :--- |
| `page` | Integer | Query | No | Número de página (0-indexed, default: `0`). |
| `size` | Integer | Query | No | Tamaño de página (fijo a `20` por `RN-SIT-087`). |
| `sort` | String | Query | No | Criterio de ordenamiento homologado (ej: `azimuth,asc`). |
| `celda` | String | Query | No | Código unívoco de celda (ej: `C000192827`). Búsqueda prefijo/exacta. |
| `codigoUnico` | String | Query | No | Código del sitio portante (ej: `LI07185`). |
| `nombreEstacion`| String | Query | No | Nombre de la estación base (búsqueda insensible a mayúsculas). |
| `nombreNodo` | String | Query | No | Identificador del nodo de red. |
| `vendorEquipo` | String | Query | No | Fabricante del equipo celular (`HUAWEI`, `ERICSSON`, etc.). |
| `tecnologia` | String | Query | No | Estándar celular (`GSM`, `UMTS`, `LTE`, `NR`, `1X`, `CAMBIUM`). |
| `bandaFrecuencia`| String | Query | No | Banda en MHz (`700`, `850`, `1900`, `2100`, etc.). |
| `propietario` | String | Query | No | Titular del servicio (`INTEGRATEL`, `TDP`). |
| `subtipoEbc` | String | Query | No | Subtipo de estación base (`MACRO-CELDA`, `SMALL-CELL`, etc.). |

### 5.2 `GET /api/v1/celdas/exportar/tecnico` (Exportación CSV Técnico)
Acepta los mismos parámetros de filtrado que `GET /api/v1/celdas`, omitiendo `page` y `size`. Retorna archivo en streaming con las 42 columnas técnicas.

### 5.3 `GET /api/v1/celdas/exportar/geo` (Exportación CSV Geográfico)
Acepta los mismos parámetros de filtrado. Retorna archivo en streaming con: `codigo_celda`, `codigo_unico`, `nombre_estacion`, `latitud`, `longitud`, `departamento`, `provincia`, `distrito`, `azimuth`, `altura_antena`, `tecnologia`, `banda_frecuencia`.

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Atributos del DTO `CeldaItemResponseDto` (42 Columnas)

| Campo DTO camelCase | Tipo | Mapeo Columna UI | Mapeo Entidad BD |
| :--- | :--- | :--- | :--- |
| `codigoCelda` | String | Cód. Celda | `c.codigo_celda` |
| `propietarioServicio`| String | Propietario [servicio] | `c.propietario_servicio` |
| `codigoUnico` | String | Cód. Único | `s.codigo_unico` |
| `nombreEstacion` | String | Nombre Estación | `s.nombre_estacion` |
| `latitud` | Double | Lat. | `c.latitud` |
| `longitud` | Double | Long. | `c.longitud` |
| `codigoCruce` | String | Cód. Cruce | `s.codigo_cruce` |
| `nombreNodo` | String | Nombre Nodo | `c.nombre_nodo` |
| `sectorFisico` | Integer | S. F. | `c.sector_fisico` |
| `sectorLogico` | Integer | S. L. | `c.sector_logico` |
| `numeroPortadora` | String | N Port. | `c.numero_portadora` |
| `tecnologia` | String | Tecn. | `c.tecnologia` |
| `bandaFrecuencia` | String | B. F. | `c.banda_frecuencia` |
| `controlador` | String | Controlador | `ctrl.nombre_controlador` |
| `lacTac` | Integer | Lac Tac | `c.lac_tac` |
| `enodeB` | String | Enode B | `c.enode_b` |
| `eutranCellId` | String | Eutran | `c.eutran_cell_id` |
| `cellId` | Integer | Cell ID | `c.cell_id` |
| `azimuth` | Double | Azimuth | `c.azimuth` |
| `tiltMecanico` | Double | Tilt M. | `c.tilt_mecanico` |
| `tiltElectrico` | Double | Tilt E. | `c.tilt_electrico` |
| `amplitudBeam` | Double | A. Beam | `c.amplitud_beam` |
| `gananciaAntena` | Double | G. Ant. | `c.ganancia_antena` |
| `pire` | Double | Pire | `c.pire` |
| `potencia` | Double | Potencia | `c.potencia` |
| `alturaAntena` | Double | H. Ant. | `c.altura_antena` |
| `arfcn` | Integer | ARFCN | `c.arfcn` |
| `fechaCreacion` | LocalDate | Fecha Crea. | `c.fecha_creacion` |
| `tipoConector` | String | T. Con. | `c.tipo_conector` |
| `perdidaConector` | Double | P. Con. | `c.perdida_conector` |
| `modeloJumper` | String | Modelo Jumper | `c.modelo_jumper` |
| `longitudJumper` | Double | L. J. | `c.longitud_jumper` |
| `estado` | String | Estado | `c.estado` |
| `departamento` | String | Departamento | `s.departamento` |
| `provincia` | String | Provincia | `s.provincia` |
| `distrito` | String | Distrito | `s.distrito` |
| `modeloAntena` | String | Modelo Antena | `ant.nombre_modelo` |
| `vendorAntena` | String | V. Antena | `ant.vendor` |
| `modeloEquipo` | String | Modelo Equipo | `eq.nombre_modelo` |
| `vendorEquipo` | String | V. Equipo | `eq.vendor` |
| `subtipoEbc` | String | Subtipo (EBC) | `c.subtipo_ebc` |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Respuesta Exitosa 200 OK (`GET /api/v1/celdas`)
```json
{
  "content": [
    {
      "codigoCelda": "C000192827",
      "propietarioServicio": "INTEGRATEL",
      "codigoUnico": "LI07185",
      "nombreEstacion": "ASGARD",
      "latitud": -12.11542,
      "longitud": -77.03418,
      "codigoCruce": "CR-7185",
      "nombreNodo": "LI07185_ASGARD",
      "sectorFisico": 1,
      "sectorLogico": 1,
      "numeroPortadora": "L1",
      "tecnologia": "LTE",
      "bandaFrecuencia": "700",
      "controlador": "BSC05HLV",
      "lacTac": 2300,
      "enodeB": "107185",
      "eutranCellId": "27439369",
      "cellId": 45251,
      "azimuth": 90.0,
      "tiltMecanico": 0.0,
      "tiltElectrico": 6.6,
      "amplitudBeam": 65.0,
      "gananciaAntena": 17.5,
      "pire": 63.7,
      "potencia": 40.0,
      "alturaAntena": 30.0,
      "arfcn": 9410,
      "fechaCreacion": "2024-03-15",
      "tipoConector": "Superflex 1/2\"",
      "perdidaConector": 0.1,
      "modeloJumper": "FSJ4-50B",
      "longitudJumper": 3.0,
      "estado": "En servicio",
      "departamento": "LIMA",
      "provincia": "LIMA",
      "distrito": "SAN MIGUEL",
      "modeloAntena": "ESBANT2R4Y65M",
      "vendorAntena": "ESB",
      "modeloEquipo": "BBU5900",
      "vendorEquipo": "HUAWEI",
      "subtipoEbc": "MACRO-CELDA"
    }
  ],
  "pageable": {
    "pageNumber": 0,
    "pageSize": 20,
    "sort": {
      "sorted": true,
      "unsorted": false,
      "empty": false
    }
  },
  "totalElements": 1842,
  "totalPages": 93,
  "last": false,
  "first": true,
  "size": 20,
  "number": 0,
  "numberOfElements": 20,
  "empty": false
}
```

### 7.2 Respuesta 400 Bad Request
```json
{
  "timestamp": "2026-10-20T12:00:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "CELL-PARAM-INVALID",
  "message": "El criterio de ordenamiento 'azimuth_invalido' no pertenece a la lista de campos homologados.",
  "path": "/api/v1/celdas"
}
```

### 7.3 Respuesta 403 Forbidden (`MSG-SIT-ERR-069`)
```json
{
  "timestamp": "2026-10-20T12:00:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "CELL-RBAC-DENIED",
  "message": "No cuenta con permisos suficientes para acceder al inventario de celdas.",
  "path": "/api/v1/celdas"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Evento de Telemetría: Reporte Exportado
* **Tópico:** `telecom.sites.cellinventory.eventos.v1`
* **Schema Registry:** `com.telecom.sites.ReporteCeldasExportadoEvent`
* **Payload de Ejemplo:**
```json
{
  "eventId": "a6b8c9d0-1234-5678-9abc-def012345678",
  "eventType": "REPORTE_CELDAS_EXPORTADO",
  "tipoReporte": "TECNICO_CSV",
  "totalRegistros": 1842,
  "filtrosAplicados": {
    "tecnologia": "LTE",
    "bandaFrecuencia": "700"
  },
  "usuarioEjecutor": "operaciones_rf",
  "empresaTitular": "TELEFONICA_DEL_PERU",
  "timestamp": "2026-10-20T12:15:30Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

```mermaid
erDiagram
    SITIOS ||--o{ CELDAS : aloja
    MODELO_ANTENAS ||--o{ CELDAS : equipa
    CONTROLADORES ||--o{ CELDAS : gestiona
    EQUIPOS_CELDA ||--o{ CELDAS : provee

    SITIOS {
        string codigo_unico PK
        string nombre_estacion
        string codigo_cruce
        string departamento
        string provincia
        string distrito
        string empresa_titular_id
    }

    CELDAS {
        string codigo_celda PK
        string codigo_unico FK
        string propietario_servicio
        numeric latitud
        numeric longitud
        string nombre_nodo
        int sector_fisico
        int sector_logico
        string numero_portadora
        string tecnologia
        string banda_frecuencia
        string controlador_id FK
        int lac_tac
        string enode_b
        string eutran_cell_id
        int cell_id
        numeric azimuth
        numeric tilt_mecanico
        numeric tilt_electrico
        numeric amplitud_beam
        numeric ganancia_antena
        numeric pire
        numeric potencia
        numeric altura_antena
        int arfcn
        date fecha_creacion
        string tipo_conector
        numeric perdida_conector
        string modelo_jumper
        numeric longitud_jumper
        string estado
        string modelo_antena_id FK
        string modelo_equipo_id FK
        string subtipo_ebc
    }

    MODELO_ANTENAS {
        string id PK
        string nombre_modelo
        string vendor
    }

    CONTROLADORES {
        string id PK
        string nombre_controlador
    }

    EQUIPOS_CELDA {
        string id PK
        string nombre_modelo
        string vendor
    }
```

### 9.1 Script DDL (PostgreSQL 16)
```sql
-- Índices optimizados para consulta y ordenamiento de celdas
CREATE INDEX IF NOT EXISTS idx_celdas_codigo_unico ON celdas (codigo_unico);
CREATE INDEX IF NOT EXISTS idx_celdas_tecnologia_banda ON celdas (tecnologia, banda_frecuencia);
CREATE INDEX IF NOT EXISTS idx_celdas_orden_sf ON celdas (sector_fisico ASC);
CREATE INDEX IF NOT EXISTS idx_celdas_orden_sl ON celdas (sector_logico ASC);
CREATE INDEX IF NOT EXISTS idx_celdas_orden_azimuth ON celdas (azimuth ASC);

-- Vista optimizada para la grilla de 42 columnas
CREATE OR REPLACE VIEW v_inventario_celdas_completo AS
SELECT 
    c.codigo_celda,
    c.propietario_servicio,
    s.codigo_unico,
    s.nombre_estacion,
    c.latitud,
    c.longitud,
    s.codigo_cruce,
    c.nombre_nodo,
    c.sector_fisico,
    c.sector_logico,
    c.numero_portadora,
    c.tecnologia,
    c.banda_frecuencia,
    ctrl.nombre_controlador AS controlador,
    c.lac_tac,
    c.enode_b,
    c.eutran_cell_id,
    c.cell_id,
    c.azimuth,
    c.tilt_mecanico,
    c.tilt_electrico,
    c.amplitud_beam,
    c.ganancia_antena,
    c.pire,
    c.potencia,
    c.altura_antena,
    c.arfcn,
    c.fecha_creacion,
    c.tipo_conector,
    c.perdida_conector,
    c.modelo_jumper,
    c.longitud_jumper,
    c.estado,
    s.departamento,
    s.provincia,
    s.distrito,
    ant.nombre_modelo AS modelo_antena,
    ant.vendor AS vendor_antena,
    eq.nombre_modelo AS modelo_equipo,
    eq.vendor AS vendor_equipo,
    c.subtipo_ebc,
    s.empresa_titular_id
FROM celdas c
INNER JOIN sitios s ON c.codigo_unico = s.codigo_unico
LEFT JOIN modelo_antenas ant ON c.modelo_antena_id = ant.id
LEFT JOIN controladores ctrl ON c.controlador_id = ctrl.id
LEFT JOIN equipos_celda eq ON c.modelo_equipo_id = eq.id;
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario (Angular 17+)
    participant AGW as AWS API Gateway
    participant MS as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant K as Kafka MSK

    %% Flujo 1: Consulta Paginada
    U->>AGW: GET /api/v1/celdas?page=0&size=20&sort=azimuth,asc (Bearer JWT)
    AGW->>MS: Enrutar petición validando JWT
    MS->>MS: Extraer roles, scopes y empresaTitularId (RN-SIT-005, RN-SIT-084)
    MS->>DB: SELECT * FROM v_inventario_celdas_completo WHERE empresa_titular_id = ? ORDER BY azimuth ASC LIMIT 20 OFFSET 0
    DB-->>MS: 20 registros + Total: 1,842
    MS-->>AGW: HTTP 200 OK (Page<CeldaItemResponseDto>)
    AGW-->>U: Renderizar grilla, contador y paginador

    %% Flujo 2: Exportación Masiva Streaming
    U->>AGW: GET /api/v1/celdas/exportar/tecnico (Filtros activos)
    AGW->>MS: Delegar stream con timeout extendido
    MS->>U: HTTP 200 OK (Content-Type: text/csv, Transfer-Encoding: chunked)
    MS->>DB: Cursor streaming (fetchSize = 500)
    loop Bloques de 500 registros
        DB-->>MS: Chunks de proyección CSV
        MS-->>U: Escribir bytes directamente en Response OutputStream
    end
    MS->>K: Emitir ReporteCeldasExportadoEvent
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Lineamientos CoE Aplicables
* **CoE Gobierno API:** Cumplimiento de contratos REST OpenAPI 3.0, DTOs camelCase inmutables, códigos HTTP estándar (200, 400, 403, 404, 500).
* **CoE Seguridad:** Validación mandatoria de scopes JWT (`sites:cells:read`, `sites:cells:write`) y sanitización de parámetros para prevenir SQL Injection.
* **CoE Observabilidad:** Métricas Micrometer de tiempos de respuesta en consultas de celdas, endpoints `/actuator/health` y `/actuator/metrics`.

### 11.2 Criterios de Listo y Terminado (DoR / DoD)
* **DoR (Definition of Ready):**
  - [x] Contratos de DTOs y query parameters aprobados.
  - [x] Estrategia de streaming CSV validada para prevenir consumo desmedido de heap.
  - [x] Vista optimizada e índices PostgreSQL definidos.
* **DoD (Definition of Done):**
  - [x] 100% de endpoints implementados con tests unitarios (> 85% cobertura).
  - [x] Test de rendimiento validando streaming sin fugas de memoria.
  - [x] Diagrama de secuencia E2E verificado en sintaxis Mermaid nativa.
