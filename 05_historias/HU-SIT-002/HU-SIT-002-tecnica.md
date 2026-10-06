---
id: HU-SIT-002
title: "Especificación Técnica: Consulta Detallada de Sitio (Información Básica, Torre, Infraestructura y Actividades)"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: sites_inventory
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-002 -- Especificación Técnica: Consulta Detallada de Sitio (Información Básica, Torre, Infraestructura y Actividades)

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.x / Java 21 LTS)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Homologación de roles de usuario en correlación con claims de token JWT y reglas de autorización RBAC (`ROLE_OPERACIONES`, `ROLE_ADMIN`, `ROLE_PLANNING`, `ROLE_LEGAL`, `ROLE_IMPLEMENTADOR`, `ROLE_CONTRATISTA`) según `RN-SIT-005`. Resto de contratos técnicos, DDL y diagramas de secuencia preservados íntegramente.  

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Legado / Conexión / Infraestructura](#2-datos-de-legado--conexión--infraestructura)
- [3. Tabla de Errores de Conectividad y Salud](#3-tabla-de-errores-de-conectividad-y-salud)
- [4. Narrativa Técnica del Proceso](#4-narrativa-técnica-del-proceso)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructura de Request y Responses](#7-payloads-json-estructura-de-request-y-responses)
- [8. Matriz de Mapeo y Sincronización entre Servicios y Kafka](#8-matriz-de-mapeo-y-sincronización-entre-servicios-y-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL)](#9-modelo-de-datos-y-persistencia-aurora-postgresql)
- [10. Diagrama de Secuencia E2E](#10-diagrama-de-secuencia-e2e)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Esta especificación diseña el contrato técnico, los endpoints REST, el modelo relacional y la lógica de negocio para la consulta profunda y estructurada de la ficha técnica de un sitio en inventario a partir de su Código Único nacional.

El microservicio responsable es:

`ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)

---

## 2. Datos de Legado / Conexión / Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 (Amazon Aurora Serverless v2 Multi-AZ) |
| **Host / Endpoint Reader** | `aurora-pg-sitios-prod.cluster-ro-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 30000`) |

### 2.2 Conexión a Broker Kafka (Amazon MSK)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Broker de Mensajería** | Apache Kafka 3.6 (Amazon MSK) |
| **Bootstrap Servers** | `b-1.msk-cluster-telecom.prod.aws.internal:9092,b-2.msk-cluster-telecom.prod.aws.internal:9092` |
| **Tópico Auditoría** | `telecom.auditoria.operaciones.v1` |

### 2.3 Conexión a Storage Documental (Amazon S3)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Servicio de Almacenamiento** | Amazon S3 (integrado mediante `ms-document-manager`) |
| **Bucket de Documentos** | `telecom-sitios-documentos-prod` |
| **Prefijo de Expedientes** | `/sitios/{codigoUnico}/expedientes/` |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente / Dependencia | Escenario de Error | Endpoint Actuator | Indicador | Código Interno |
| :--- | :--- | :--- | :---: | :--- |
| **Amazon Aurora PostgreSQL** | Falla de conexión o timeout en pool HikariCP | `/actuator/health/db` | `DOWN` | `DATABASE_CONNECTION_FAILURE` |
| **Amazon MSK (Kafka)** | Inaccesibilidad de brokers en cluster MSK | `/actuator/health/kafka` | `DOWN` | `KAFKA_BROKER_UNREACHABLE` |
| **ms-document-manager** | Timeout o indisponibilidad en servicio de documentos | `/actuator/health/documents` | `DOWN` | `DOC_SERVICE_UNAVAILABLE` |

---

## 4. Narrativa Técnica del Proceso

### Premisa de Formato de Excepciones
Toda excepción transaccional controlada o de validación responde a la convención empresarial:
`{Nombre_Servicio}: code--> {code}:message->{message}`

*Ejemplo:*
`ms-sites-inventory: code--> MSG-SIT-ERR-004:message->El sitio con Código Único TU00112 no existe o no se encuentra disponible en el inventario.`

---

### Flujo Técnico Paso a Paso

#### Fase 1: Validación Sintáctica y Control de Acceso (`RN-GLO-002`, `RN-SIT-005`)
1. El frontend **Angular 17+** envía la solicitud `GET /api/v1/sitios/{codigoUnico}` incluyendo las cabeceras estándar `Authorization: Bearer <JWT>` y `X-Correlation-Id: <UUIDv4>`.
2. El filtro `JwtAuthenticationFilter` en `ms-sites-inventory` valida el token y extrae los claims:
   * `roles`: Lista de roles asignados.
   * `companyId`: Identificador corporativo del usuario.
   * `scopes`: Conjunto de permisos autorizados (ej: `sites_inventory:sites:read`, `sites_inventory:documents:read`).
3. El controlador valida el parámetro de ruta `codigoUnico` contra la expresión regular `^[A-Z]{2}[0-9]{5}$`. Si no coincide, arroja `InvalidParamException` con `HTTP 400 Bad Request` y código `MSG-ERR-012`.

#### Fase 2: Recuperación Relacional de la Ficha Técnica (`RN-SIT-009`)
1. El repositorio `SitioRepository` ejecuta una consulta relacional optimizada con `JOIN FETCH` sobre las entidades asociadas para minimizar el problema de consultas $N+1$:
   ```sql
   SELECT s FROM SitioEntity s
   LEFT JOIN FETCH s.torre
   LEFT JOIN FETCH s.propietarios
   LEFT JOIN FETCH s.empresaPropietaria
   WHERE s.codigoUnico = :codigoUnico;
   ```
2. Si la consulta retorna vacío (`Optional.empty()`), el servicio lanza `ResourceNotFoundException` con `HTTP 404 Not Found` y código `MSG-SIT-ERR-004`.
3. Si el registro existe, se evalúa la regla de segregación (`RN-SIT-005`):
   * Si el usuario posee rol de contratista (`ROLE_CONTRATISTA`) y el `propietarioEmpresaId` del sitio no coincide con su `companyId`, se rechaza el acceso con `HTTP 403 Forbidden` (`MSG-SIT-ERR-009`).
   * Si el usuario es gestor corporativo de Integratel (`ROLE_SITE_INVENTORY_VIEWER`), se autoriza la lectura sin restricciones.

#### Fase 3: Evaluación de la Sección Documental y Actividades
1. En la pestaña Actividades, el servicio evalúa si el token contiene el scope `sites_inventory:documents:read`:
   * **Con permiso:** El DTO mapea la lista de documentos registrados en base de datos (`documentosPermitidos: true`).
   * **Sin permiso:** El nodo de documentos se retorna vacío y la bandera se marca como `documentosPermitidos: false`, lo que instruye al frontend a desplegar la advertencia oficial `MSG-SIT-WRN-001`.
2. Se recupera el historial de actividades asociadas al sitio en `actividades_sitio`. Si no existen registros, se retorna una lista vacía para que el frontend despliegue `MSG-SIT-INF-003` ("Sin datos registrados.").

#### Fase 4: Auditoría Asíncrona (`RN-SIT-011`)
1. Tras construir el payload `SitioDetalleDTO`, el servicio emite un evento asíncrono hacia Kafka en el tópico `telecom.auditoria.operaciones.v1` conteniendo `codigoUnico`, `userId`, `companyId`, `timestamp` y `ipAddress`.
2. Se retorna la respuesta `HTTP 200 OK` al frontend.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### Endpoint Principal: Ficha de Detalle de Sitio
`GET /api/v1/sitios/{codigoUnico}`

| Parámetro | Ubicación | Tipo | Obligatorio | Descripción / Validación |
| :--- | :--- | :--- | :---: | :--- |
| `codigoUnico` | Path | `String` | **Sí** | Código identificador del sitio (ej: `TU00112`). Expresión regular: `^[A-Z]{2}[0-9]{5}$`. |

### Endpoint Secundario: Bitácora de Actividades (Opcional / Carga Diferida)
`GET /api/v1/sitios/{codigoUnico}/actividades`

| Parámetro | Ubicación | Tipo | Obligatorio | Descripción / Validación |
| :--- | :--- | :--- | :---: | :--- |
| `codigoUnico` | Path | `String` | **Sí** | Código del sitio. |

---

## 6. Matriz de Parámetros de Salida (Response)

### Objeto `SitioDetalleDTO`

| Atributo JSON | Tipo de Dato | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `codigoUnico` | `String` | No | Código único nacional de la estación. |
| `nombreEstacion` | `String` | No | Denominación oficial de la estación. |
| `estadoGlobal` | `String` | No | Condición administrativa (`ACTIVO`, `INACTIVO`). |
| `operatividadGlobal` | `String` | No | Condición técnica (`OPERATIVO`, `INOPERATIVO`). |
| `informacionBasica` | `InformacionBasicaDTO` | No | Bloque de atributos generales, de red y ubicación geográfica. |
| `torre` | `TorreDetalleDTO` | Sí | Atributos estructurales del soporte de antenas. |
| `propietario` | `PropietarioDetalleDTO` | Sí | Bloque contractual dividido en 6 subsecciones. |
| `actividades` | `ActividadesDetalleDTO` | No | Contenedor de historial de actividades y sección documental. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Respuesta Exitosa HTTP 200 OK (`GET /api/v1/sitios/TU00112`)

```json
{
  "codigoUnico": "TU00112",
  "nombreEstacion": "OCONA_REEM",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "informacionBasica": {
    "traficoMovil": true,
    "reubicacion": false,
    "codigoUnicoAnterior": null,
    "tipoEstacion": "EBC",
    "fechaBajaSitio": null,
    "tipoServicio": "Móvil",
    "propietarioServicio": "TDP",
    "codigoMtc": "MTC-00112",
    "medioTx": "Microondas",
    "vendorEquipo": "HUAWEI",
    "estadoReqAlta": "Finalizado Implementacion",
    "ultimaFechaTrafico": "2021-04-20",
    "fechaPes": "2021-04-15",
    "subtipo": "Estación Base Celular",
    "fechaTrunco": null,
    "direccion": "CALLE PRINCIPAL S/N - PREDIO EL CARMEN",
    "latitud": -16.425120,
    "longitud": -73.104580,
    "departamento": "AREQUIPA",
    "provincia": "CAMANA",
    "distrito": "OCONA",
    "centroPoblado": "OCONA",
    "codigoUbigeo": "040201",
    "tipoZona": "URBANA",
    "msnm": 15,
    "alrededorPenitenciario": false,
    "googleMapsUrl": "https://maps.google.com/?q=-16.425120,-73.104580"
  },
  "torre": {
    "ubicacionTorre": "OUTDOOR",
    "clasificacionTorre": "ROOFTOP",
    "tipoTorre": "Autosoportada",
    "alturaTorreMetros": 30.00,
    "alturaEdificioMetros": 0.00,
    "tipoMimetizado": "No Aplica",
    "mimetizado": false
  },
  "propietario": {
    "terminosContractuales": {
      "instalacionViaPublica": false,
      "instalacionEquiposTorrero": true,
      "tipoGerencia": "B2B"
    },
    "infraestructura": {
      "indicativoRenta": "Con renta",
      "razonSocial": "TELEFONICA DEL PERU S.A.A.",
      "tipoAdquisicion": "Torrero",
      "tipoPlazo": "Plazo forzoso",
      "plazoContrato": "10 años",
      "limiteDias": 30,
      "fechaInicio": "2020-01-01",
      "fechaFin": "2029-12-31"
    },
    "piso": {
      "indicativoRenta": "Con renta",
      "razonSocial": "TORRES UNIDAS DEL PERU S.R.L.",
      "tipoAdquisicion": "Tercero",
      "tipoPlazo": "Plazo forzoso",
      "plazoContrato": "5 años",
      "limiteDias": 30,
      "fechaInicio": "2020-02-15",
      "fechaFin": "2025-02-14"
    },
    "servidumbrePaso": {
      "tipoAdquisicion": "Tercero",
      "tipoPlazo": "Plazo no forzoso",
      "limiteDias": null,
      "fechaInicio": "2020-03-01",
      "fechaFin": null
    },
    "suministroElectrico": {
      "tipoAdquisicion": "Propio",
      "razonSocial": "TELEFONICA DEL PERU S.A.A.",
      "empresaSuministro": "SOCIEDAD ELÉCTRICA DEL SUR OESTE S.A.",
      "numeroSuministro": "SUM-8834912",
      "tarifaSe": "BT5B",
      "localSe": "SUB-ESTACIÓN OCOÑA",
      "potenciaContratadaKw": 15.00
    },
    "espacioAdicional": {
      "indicativoRenta": "Con renta",
      "tipoMoneda": "PEN",
      "monto": 1500.00,
      "tipoPlazo": "Plazo forzoso",
      "fechaInicio": "2020-06-01",
      "fechaFin": "2025-05-31"
    }
  },
  "actividades": {
    "listaActividades": [],
    "documentosPermitidos": false,
    "mensajeDocumentos": "Usted no tiene permisos para ver esta sección"
  }
}
```

### 7.2 Respuesta Sitio No Encontrado HTTP 404 Not Found (`MSG-SIT-ERR-004`)

```json
{
  "timestamp": "2026-10-02T16:45:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-SIT-ERR-004",
  "message": "El sitio con Código Único TU99999 no existe o no se encuentra disponible en el inventario.",
  "path": "/api/v1/sitios/TU99999"
}
```

### 7.3 Respuesta Acceso Denegado HTTP 403 Forbidden (`MSG-SIT-ERR-009`)

```json
{
  "timestamp": "2026-10-02T16:45:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-SIT-ERR-009",
  "message": "No cuenta con los permisos requeridos para consultar este sitio.",
  "path": "/api/v1/sitios/TU00112"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

| Entidad / Evento | Origen | Destino | Tipo de Operación | Observabilidad / Métrica |
| :--- | :--- | :--- | :--- | :--- |
| **Consulta Detalle** | Frontend Angular | `ms-sites-inventory` | Síncrono (HTTP REST) | Métrica Micrometer: `sites.detail.latency` (p95, p99). |
| **Auditoría de Consulta** | `ms-sites-inventory` | Tópico Kafka `telecom.auditoria.operaciones.v1` | Asíncrono (Fire & Forget) | Registro con `codigoUnico`, `userId`, `timestamp`, `ipAddress`. |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Script DDL (PostgreSQL 16)

```sql
-- Esquema: bd_sitios_inventory
SET search_path TO bd_sitios_inventory, public;

-- Tabla de Soporte Estructural (Torres)
CREATE TABLE IF NOT EXISTS torres_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL UNIQUE,
    ubicacion_torre VARCHAR(20) NOT NULL DEFAULT 'OUTDOOR',
    clasificacion_torre VARCHAR(20) NOT NULL DEFAULT 'ROOFTOP',
    tipo_torre VARCHAR(50) NOT NULL,
    altura_torre NUMERIC(6,2) NOT NULL DEFAULT 0.00,
    altura_edificio NUMERIC(6,2) NOT NULL DEFAULT 0.00,
    tipo_mimetizado VARCHAR(50) DEFAULT 'No Aplica',
    mimetizado BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_torres_sitio FOREIGN KEY (sitio_id)
        REFERENCES sitios (id) ON DELETE CASCADE
);

-- Tabla de Acuerdos y Contratos de Propietario
CREATE TABLE IF NOT EXISTS propietarios_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    seccion_tipo VARCHAR(30) NOT NULL, -- INFRAESTRUCTURA, PISO, SERVIDUMBRE, SUMINISTRO, ESPACIO
    indicativo_renta VARCHAR(20),
    empresa_id BIGINT,
    tipo_adquisicion VARCHAR(30),
    tipo_plazo VARCHAR(50),
    plazo_contrato VARCHAR(20),
    limite_dias INTEGER,
    fecha_inicio DATE,
    fecha_fin DATE,
    monto NUMERIC(12,2),
    tipo_moneda VARCHAR(3),
    empresa_suministro VARCHAR(150),
    numero_suministro VARCHAR(50),
    tarifa_se VARCHAR(10),
    local_se VARCHAR(100),
    potencia_kw NUMERIC(8,2),
    CONSTRAINT fk_propietarios_sitio FOREIGN KEY (sitio_id)
        REFERENCES sitios (id) ON DELETE CASCADE,
    CONSTRAINT fk_propietarios_empresa FOREIGN KEY (empresa_id)
        REFERENCES empresas (id) ON DELETE RESTRICT
);

-- Tabla de Actividades Históricas
CREATE TABLE IF NOT EXISTS actividades_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    tipo_actividad VARCHAR(50) NOT NULL,
    descripcion TEXT,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_actividad TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_actividades_sitio FOREIGN KEY (sitio_id)
        REFERENCES sitios (id) ON DELETE CASCADE
);

-- Índices de Rendimiento
CREATE INDEX IF NOT EXISTS idx_torres_sitio_id ON torres_sitio (sitio_id);
CREATE INDEX IF NOT EXISTS idx_propietarios_sitio_id ON propietarios_sitio (sitio_id);
CREATE INDEX IF NOT EXISTS idx_actividades_sitio_id ON actividades_sitio (sitio_id);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    SITIOS ||--o| TORRES_SITIO : "cuenta_con"
    SITIOS ||--o{ PROPIETARIOS_SITIO : "registra_acuerdos"
    SITIOS ||--o{ ACTIVIDADES_SITIO : "posee_historial"
    EMPRESAS ||--o{ PROPIETARIOS_SITIO : "es_titular"
    
    SITIOS {
        bigint id PK
        varchar codigo_unico UK
        varchar nombre_estacion
        varchar estado_global
        varchar operatividad_global
        bigint propietario_empresa_id FK
    }
    
    TORRES_SITIO {
        bigint id PK
        bigint sitio_id FK
        varchar ubicacion_torre
        varchar clasificacion_torre
        varchar tipo_torre
        numeric altura_torre
        numeric altura_edificio
        boolean mimetizado
    }
    
    PROPIETARIOS_SITIO {
        bigint id PK
        bigint sitio_id FK
        varchar seccion_tipo
        varchar indicativo_renta
        bigint empresa_id FK
        varchar tipo_adquisicion
        date fecha_inicio
        date fecha_fin
    }
    
    ACTIVIDADES_SITIO {
        bigint id PK
        bigint sitio_id FK
        varchar tipo_actividad
        text descripcion
        timestamp fecha_actividad
    }
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Gestor
    participant UI as Angular 17 Frontend
    participant Gateway as AWS API Gateway
    participant Backend as ms-sites-inventory
    participant DB as Aurora PostgreSQL (Reader)
    participant Kafka as Amazon MSK (Auditoría)

    Usuario->>UI: Clic en "Ver Detalle" sobre sitio TU00112
    UI->>UI: Cambia ruta a /uniquecodes/TU00112 y despliega Spinner
    UI->>Gateway: GET /api/v1/sitios/TU00112 (Auth Bearer JWT, X-Correlation-Id)
    Gateway->>Backend: Enruta petición con token validado
    
    activate Backend
    Backend->>Backend: JwtAuthenticationFilter extrae roles, scopes y companyId
    
    Backend->>DB: SELECT s FROM sitios s JOIN FETCH s.torre WHERE s.codigo_unico = 'TU00112'
    activate DB
    alt Sitio no existe
        DB-->>Backend: Empty result
        Backend-->>Gateway: HTTP 404 Not Found (MSG-SIT-ERR-004)
        Gateway-->>UI: 404 Not Found
        UI-->>Usuario: Despliega alerta "Sitio no encontrado" con botón de retorno
    else Sitio existe
        DB-->>Backend: Retorna SitioEntity con entidades relacionadas
        deactivate DB
        
        alt Usuario es Contratista ajeno a la empresa titular
            Backend-->>Gateway: HTTP 403 Forbidden (MSG-SIT-ERR-009)
            Gateway-->>UI: 403 Forbidden
            UI-->>Usuario: Despliega alerta de acceso restringido
        else Usuario autorizado
            Backend->>Backend: Evalúa scope 'sites_inventory:documents:read'
            Backend->>Kafka: Publica evento telecom.auditoria.operaciones.v1 (RN-SIT-011)
            Backend-->>Gateway: HTTP 200 OK con SitioDetalleDTO
            deactivate Backend
            Gateway-->>UI: HTTP 200 OK con payload completo
            UI->>UI: Renderiza vista de detalle con pestaña 1 (Información Básica) activa
            UI-->>Usuario: Muestra datos maestros en modo solo lectura
        end
    end
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR) Técnico
- [x] Contrato OpenAPI 3.0 formalizado con endpoints `GET /api/v1/sitios/{codigoUnico}` y DTOs en camelCase.
- [x] Modelo relacional e índices en PostgreSQL definidos para `torres_sitio`, `propietarios_sitio` y `actividades_sitio`.
- [x] Reglas de seguridad y segregación RBAC (`RN-SIT-005`) modeladas en la capa de servicio.
- [x] Diagramas Mermaid en sintaxis nativa sin dependencias externas.

### Definition of Done (DoD) Técnico
- [ ] Cobertura de pruebas unitarias $\ge 85\%$ en mappers, controladores y servicios.
- [ ] Pruebas de integración con Testcontainers verificando consultas relacionales y bloqueos 404/403.
- [ ] Tiempo de respuesta de consulta $< 250\text{ ms}$ en $p95$.
- [ ] SonarQube Quality Gate superado sin vulnerabilidades ni code smells.
- [ ] Despliegue validado en ambiente Staging sobre Amazon EKS.
