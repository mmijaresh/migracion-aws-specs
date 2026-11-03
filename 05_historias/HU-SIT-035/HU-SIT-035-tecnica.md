---
id: HU-SIT-035
title: "Especificación Técnica: Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-035 -- Especificación Técnica: Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), DevOps, Cloud Engineers y Arquitectos de Software.  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Generated (Generado - Pendiente de Validación Técnica)  
> **Última Actualización:** 2026-11-03  

---

## Índice Técnico

- [1. Alcance General y Responsabilidades del Microservicio](#1-alcance-general-y-responsabilidades-del-microservicio)
- [2. Datos de Conexión e Infraestructura Cloud Target](#2-datos-de-conexión-e-infraestructura-cloud-target)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Estructuras de Request y Responses](#7-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka-msk)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid Nativo)](#10-diagrama-de-secuencia-e2e-mermaid-nativo)
- [11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE](#11-quality-gates-técnicos-dor--dod-y-lineamientos-coe)

---

## 1. Alcance General y Responsabilidades del Microservicio

La presente especificación técnica establece el diseño de arquitectura backend y frontend para la extracción y descarga continua por streaming HTTP (*Chunked Transfer*) de reportes técnicos ("Reporte de Celdas") y geográficos ("Reporte Geo") sobre el inventario celular en el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API de Streaming Continuo de Celdas:** Exponer `GET /api/v1/celdas/reportes/celdas` para transferir progresivamente los 41 atributos técnicos de celdas delimitados por pleca (`|`) codificados en UTF-8 sin BOM (`RN-SIT-174`, `RN-SIT-176`).
2. **API de Streaming Continuo Geográfico:** Exponer `GET /api/v1/celdas/reportes/geo` para transferir progresivamente los 58 atributos técnicos, territoriales y de infraestructura de torre delimitados por pleca (`|`) (`RN-SIT-174`, `RN-SIT-176`).
3. **Sensibilidad y Enlace Dinámico con Filtros de Grilla:** Aplicar de forma transparente los mismos predicados de búsqueda activos en la interfaz de usuario (filtros fijos y avanzados `[⋮ MÁS]`) sobre la consulta relacional (`RN-SIT-086`, `RN-SIT-175`). Si no se suministran filtros, exporta el parque celular nacional completo (>119,000 registros).
4. **Manejo de Memoria sin Heap Buffering:** Utilizar cursores de base de datos (`RowCallbackHandler` o JPA `Stream`) con fetch size configurado (1,000 filas) acoplados directamente al `OutputStream` HTTP vía `StreamingResponseBody`, previniendo errores de `OutOfMemoryError` en la JVM.
5. **Seguridad y Autorización RBAC Granular (`RN-SIT-178`, `RN-SIT-005`):** Validar en el filtro de seguridad que el token JWT contenga el scope `sites:cells:read` y denegar el acceso con `HTTP 403 Forbidden` (`MSG-SIT-ERR-123`) ante contratistas externos (`EECC`) o perfiles no autorizados.
6. **Formateo Determinístico y Nomenclatura Temporal (`RN-SIT-177`):** Generar cabeceras `Content-Disposition` con nombres determinísticos basados en la fecha del sistema (`reporte-celdas-DD-MM-YYYY.csv` y `reporte-geo-DD-MM-YYYY.csv`) y formatear fechas internas como `DD/MM/YYYY`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos (Read-Replica)** | `aurora-cell-inventory-ro.cluster.telecom.internal:5432/cell_inventory_db_dev` | Amazon Aurora PostgreSQL 16 Serverless v2. Nodo réplica de lectura para consultas pesadas de streaming. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.eventos.v1`. |
| **Gestor de Secretos** | AWS Secrets Manager | Rotación automática de credenciales de base de datos e IAM roles para ECS task execution. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-RBAC-403`** | Token sin scope `sites:cells:read` o usuario perteneciente a EECC | Bloqueo inmediato HTTP 403 Forbidden | Interceptor de seguridad Spring Security con mensaje `MSG-SIT-ERR-123`. |
| **`CELL-EMPTY-200`** | Filtros aplicados arrojan cero celdas coincidentes | Retorno HTTP 200 con payload informativo | Respuesta JSON con `MSG-SIT-INF-009` abortando la descarga de archivo vacío. |
| **`CELL-STREAM-500`** | Interrupción en la conexión de red o caída de la sesión HTTP durante el streaming | Retorno HTTP 500 / Cierre de socket | Liberación de cursores de BD y notificación al usuario con `MSG-SIT-ERR-122`. |
| **`CELL-DB-TIMEOUT-504`** | La consulta de streaming en base de datos excede 30s | Retorno HTTP 504 Gateway Timeout | Optimización de índices en Aurora y query hint `statement_timeout = 30000`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
En cumplimiento de las normas de observabilidad CoE, las excepciones se formatean según el estándar:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-123: No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory.`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-122: No fue posible generar el archivo por streaming. Intente nuevamente en unos minutos.`

### 4.2 Pipeline de Exportación Streaming HTTP
1. **Autenticación e Inspección JWT:**
   - El filtro `JwtAuthenticationFilter` valida el token Bearer y el scope `sites:cells:read`.
   - Verifica que el usuario no pertenezca a empresas colaboradoras (`EECC`). Si pertenece, deniega con HTTP 403 (`RN-SIT-005`, `RN-SIT-178`).
2. **Recepción y Enlace de Predicados de Filtro:**
   - Recibe los parámetros de consulta opcionales (`celda`, `codigoUnico`, `nombreEstacion`, `nombreNodo`, `vendorEquipo`, `tecnologia`, `bandaFrecuencia`, `propietarioServicio`, `subtipoEbc`, `ordenarPor`).
   - Construye dinámicamente la consulta relacional con Spring Data JPA Specifications o Criteria API.
3. **Verificación Previa de Volumetría:**
   - Ejecuta un `count()` rápido. Si el resultado es cero, aborta la transferencia de archivo y retorna JSON con `MSG-SIT-INF-009` (`RN-SIT-175`).
4. **Configuración de Cabeceras HTTP de Streaming:**
   - `Content-Type: text/csv; charset=UTF-8`
   - `Transfer-Encoding: chunked`
   - `Content-Disposition: attachment; filename="reporte-{tipo}-{DD-MM-YYYY}.csv"` (`RN-SIT-177`).
5. **Apertura de Cursor Relacional:**
   - Abre un cursor JDBC sobre la réplica de lectura de Aurora PostgreSQL con `fetchSize = 1000` y sesión de solo lectura (`@Transactional(readOnly = true)`).
6. **Escritura Continua en OutputStream (`StreamingResponseBody`):**
   - Escribe la fila de cabecera con los 41 o 58 nombres oficiales de columna delimitados por pleca (`|`).
   - Itera registro por registro formateando cadenas de texto (escapando comillas internas), valores nulos como comillas vacías (`""`) y fechas como `DD/MM/YYYY`.
   - Vuelca progresivamente los chunks (`flush()`) hacia el cliente HTTP sin acumulación en memoria RAM.
7. **Cierre y Liberación:**
   - Cierra el cursor de base de datos y la conexión HTTP al completar la última fila.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/celdas/reportes/celdas` (Reporte de Celdas - 41 Columnas)
### 5.2 `GET /api/v1/celdas/reportes/geo` (Reporte Geo - 58 Columnas)

| Parámetro (Query) | Tipo | Obligatorio | Validación / Formato | Descripción Funcional |
| :--- | :---: | :---: | :--- | :--- |
| `celda` | String | No | Alfanumérico máx. 20 | Código de la celda a buscar. |
| `codigoUnico` | String | No | Alfanumérico máx. 30 | Código del sitio físico portante. |
| `nombreEstacion` | String | No | Texto libre máx. 100 | Filtro avanzado por nombre de estación. |
| `nombreNodo` | String | No | Texto libre máx. 100 | Filtro avanzado por nombre de nodo. |
| `vendorEquipo` | String | No | Catálogo vendors | Huawei, Ericsson, Nokia, ZTE. |
| `tecnologia` | String | No | Catálogo tecnologías | 1X, GSM, UMTS, LTE, CAMBIUM, NR. |
| `bandaFrecuencia` | String | No | Catálogo bandas | 700, 850, 1900, AWS, 3500. |
| `propietarioServicio` | String | No | Catálogo propietarios | TDP, Integratel. |
| `subtipoEbc` | String | No | Catálogo subtipos | MACRO-CELDA, MICRO-CELDA, etc. |
| `ordenarPor` | String | No | Criterio de orden | Campo y dirección de ordenamiento. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Cabeceras de Respuesta HTTP (Streaming Chunked)

| Cabecera HTTP | Valor Configurado | Propósito Técnico |
| :--- | :--- | :--- |
| `Content-Type` | `text/csv; charset=UTF-8` | Indica contenido plano estructurado en UTF-8. |
| `Transfer-Encoding` | `chunked` | Habilita transferencia continua en bloques sin Content-Length previo. |
| `Content-Disposition` | `attachment; filename="reporte-{tipo}-{DD-MM-YYYY}.csv"` | Fuerza la descarga del archivo con nombre determinístico. |
| `X-Content-Type-Options` | `nosniff` | Medida de seguridad preventiva contra MIME sniffing. |

---

## 7. Estructuras de Request y Responses

### 7.1 Ejemplo de Respuesta Streaming (Reporte de Celdas - 41 Columnas)
```text
HTTP/1.1 200 OK
Content-Type: text/csv; charset=UTF-8
Transfer-Encoding: chunked
Content-Disposition: attachment; filename="reporte-celdas-12-10-2026.csv"

"Cód. Celda"|"Propietario [servicio]"|"Cód. Único"|"Nombre Estación"|"Lat."|"Long."|"Cód. Cruce"|"Subtipo (EBC)"|"Nombre Nodo"|"S. F."|"S. L."|"N Port."|"Tecn."|"B. F."|"Controlador"|"Lac Tac"|"Enode B"|"Eutran"|"Cell ID"|"Azimuth"|"Tilt M."|"Tilt E."|"A. Beam"|"G. Ant."|"Pire"|"Potencia"|"H. Ant."|"ARFCN"|"Fecha Crea."|"T. Con"|"P. Con"|"Modelo Jumper"|"L. J."|"Estado"|"Departamento"|"Provincia"|"Distrito"|"Modelo Antena"|"V. Antena"|"Modelo Equipo"|"V. Equipo"
"C000193381"|"INTEGRATEL"|"PI00399"|"MISKIMAYO"|-6.013761|-80.832769|"CRU-0912"|"MICRO-CELDA"|"PI00399_MISKIMAYO"|1|1|"1"|"GSM"|"850"|"BSC01HTR"|7308|""|""|14506|220|0.00|6.70|63.00|15.80|55.70|40.00|45.00|"9360"|"08/10/2026"|"Cable coaxial superflex 1/2" - 50 ohm"|0.10|"FSJ4-50B"|3|"En servicio"|"PIURA"|"SECHURA"|"SECHURA"|"ESBANT2R4Y65M"|"ESB"|"BBU5900"|"HUAWEI"
```

### 7.2 Response 200 OK: Cero Resultados Coincidentes (`MSG-SIT-INF-009`)
```json
{
  "status": "SUCCESS",
  "code": 200,
  "message": "No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados.",
  "data": {
    "totalFilas": 0,
    "descargaIniciada": false
  }
}
```

### 7.3 Response 403 Forbidden: Acceso Denegado por RBAC (`MSG-SIT-ERR-123`)
```json
{
  "status": "ERROR",
  "code": 403,
  "error": "FORBIDDEN",
  "message": "No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory.",
  "codeRef": "MSG-SIT-ERR-123",
  "timestamp": "2026-11-03T16:00:15-05:00"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

* **Tópico de Eventos:** `telecom.sites.cellinventory.eventos.v1`
* **Rol del Servicio:** Esta historia es puramente de extracción y consulta analítica (*Read-Only*). Las operaciones de streaming se conectan a la réplica de lectura de Aurora PostgreSQL y no producen eventos en Kafka, evitando generar ruido innecesario en el broker.

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

```mermaid
erDiagram
    sitios ||--o{ celdas : "aloja físicamente"
    modelo_antenas ||--o{ celdas : "equipa RF"
    controladores ||--o{ celdas : "controla lógicamente"

    sitios {
        varchar codigo_unico PK
        varchar nombre_estacion
        numeric latitud
        numeric longitud
        varchar departamento
        varchar provincia
        varchar distrito
        varchar tipo_torre
        numeric altura_torre
    }

    celdas {
        varchar codigo_celda PK
        varchar codigo_unico FK
        varchar estado_servicio
        varchar tecnologia
        varchar banda_frecuencia
        numeric azimuth
        numeric potencia
        numeric tilt_mecanico
        numeric tilt_electrico
        date fecha_creacion
    }
```

### 9.1 Índices B-Tree de Optimización para Streaming
```sql
-- Índices para optimizar la consulta streaming y filtros dinámicos
CREATE INDEX IF NOT EXISTS idx_celdas_streaming_base 
    ON celdas (codigo_unico, tecnologia, banda_frecuencia);

CREATE INDEX IF NOT EXISTS idx_celdas_estado_servicio 
    ON celdas (estado_servicio);

CREATE INDEX IF NOT EXISTS idx_sitios_georeferencia 
    ON sitios (departamento, provincia, distrito);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor U as "Ingeniero RF / Planificador"
    participant UI as "Angular SPA (Cell Inventory)"
    participant APIGW as "API Gateway (AWS)"
    participant MS as "ms-cell-inventory (Spring Boot)"
    participant DB as "Aurora PostgreSQL 16 (Read-Replica)"

    U->>UI: Clic en 'REPORTE DE CELDAS' o 'REPORTE GEO'
    UI->>UI: Despliega Toast 'Se está descargando' (MSG-SIT-INF-014)
    UI->>UI: Deshabilita botón por 3 segundos (RN-SIT-177)
    UI->>APIGW: GET /api/v1/celdas/reportes/celdas?filtros (Bearer JWT)
    APIGW->>MS: Valida JWT y enruta petición
    MS->>MS: Valida permiso 'sites:cells:read' y exclusión EECC (RN-SIT-005)
    
    MS->>DB: Abre cursor relacional con fetchSize=1000 sobre Read-Replica
    DB-->>MS: Flujo de entidades CeldaEntity
    
    MS-->>APIGW: HTTP 200 OK (Transfer-Encoding: chunked, Content-Disposition: attachment)
    APIGW-->>UI: Comienza streaming de datos en cliente
    
    loop Streaming continuo por chunks
        DB-->>MS: Siguiente bloque de 1000 registros
        MS->>MS: Formatea fila con delimitador '|' y fechas DD/MM/YYYY
        MS-->>APIGW: Escribe chunk en OutputStream
        APIGW-->>UI: Transfiere chunk al navegador
    end
    
    MS-->>APIGW: Fin de streaming y cierre de cursor
    APIGW-->>UI: Cierra flujo HTTP
    UI-->>U: Archivo 'reporte-celdas-DD-MM-YYYY.csv' completado en Descargas
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 CoE Gobierno API & Arquitectura
* **Chunked Transfer Encoding:** Estándar HTTP/1.1 y HTTP/2 para grandes volúmenes de datos sin Content-Length estático.
* **Idempotencia:** Endpoint `GET` libre de efectos colaterales sobre el estado de la base de datos.

### 11.2 CoE Rendimiento & Observabilidad
* **Streaming sin Heap Buffering:** Uso de `StreamingResponseBody` y cursor JPA/JDBC evitando OOM en contenedores Fargate.
* **Réplica de Lectura:** Consultas masivas ejecutadas estrictamente sobre el nodo réplica de Aurora para no competir con transacciones de escritura.

### 11.3 Criterios DoR / DoD Técnicos

| Criterio | Definition of Ready (DoR) | Definition of Done (DoD) |
| :--- | :--- | :--- |
| **Contratos** | OpenAPI 3.0 definido para endpoints `/reportes/celdas` y `/reportes/geo`. | Contrato REST validado y probado en Swagger UI. |
| **Seguridad** | Scope `sites:cells:read` configurado en Spring Security. | Pruebas unitarias de filtro JWT con verificación de HTTP 403 ante EECC. |
| **Rendimiento**| Plan de streaming con fetchSize=1000 y uso de Read-Replica. | Pruebas de carga con >119,000 registros con consumo de heap constante $\le 256	ext{MB}$. |
| **Pruebas** | Escenarios BDD Gherkin homologados por QA. | Cobertura de pruebas unitarias y de integración $\ge 85\%$. |
