---
id: HU-SIT-003
title: "Especificación Técnica: Creación manual de Código Único de Sitio desde Formulario"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: sites_inventory
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-003 -- Especificación Técnica: Creación manual de Código Único de Sitio desde Formulario

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Homologación de roles de usuario en correlación con claims de token JWT y reglas de autorización RBAC (`ROLE_OPERACIONES`, `ROLE_ADMIN`, `ROLE_IMPLEMENTADOR`) según `RN-SIT-012`. Resto de contratos técnicos, DDL y diagramas de secuencia preservados íntegramente.  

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

Esta especificación diseña el contrato técnico, las validaciones transaccionales simétricas, la generación automática de nomenclatura departamental correlativa, la persistencia relacional en Amazon Aurora PostgreSQL y la publicación de eventos en Amazon MSK para el alta manual de un nuevo sitio en el inventario desde el formulario modal de tres pestañas (`Resumen`, `Torre` y `Propietario`).

El microservicio responsable es:
`ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto / Gradle 8.x)

---

## 2. Datos de Legado / Conexión / Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 (Amazon Aurora Serverless v2 Multi-AZ) |
| **Host / Endpoint Writer** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Aislamiento Transaccional** | `READ_COMMITTED` (con bloqueo pesimista en secuencia correlativa) |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 25`, `minimum-idle: 10`, `connection-timeout: 30000`) |

### 2.2 Conexión a Broker Kafka (Amazon MSK)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Broker de Mensajería** | Apache Kafka 3.6 (Amazon MSK con encriptación TLS en tránsito) |
| **Tópico de Dominio** | `telecom.sites.eventos.v1` |
| **Tópico de Auditoría** | `telecom.auditoria.operaciones.v1` |
| **Estrategia de Particionamiento** | Hash por clave `codigoUnico` (garantiza ordenamiento estricto por sitio) |
| **Acks & Idempotencia** | `acks=all`, `enable.idempotence=true`, `retries=5` |

---

## 3. Tabla de Errores de Conectividad y Salud

| Código Error | Origen / Causa | Impacto en Operación | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`DB-CONN-TIMEOUT`** | Saturación en pool HikariCP Aurora | Falla en persistencia de nuevo sitio | Circuit Breaker Resilience4j (umbral 50% fallas, wait 10s). Reintentos 3 veces antes de 503. |
| **`MSK-PRODUCE-TIMEOUT`** | Indisponibilidad temporal broker MSK | Fallo en publicación de evento `SitioCreadoEvent` | Transacción Outbox local en Aurora. Scheduler de reenvío asíncrono garantiza entrega eventual. |
| **`SEC-SEQ-LOCK-ERROR`** | Contención en secuencia correlativa por departamento | Demora al calcular correlativo `LI00045` | Secuencia nativa PostgreSQL (`CREATE SEQUENCE seq_sitio_li START 1`) para evitar contención de tabla. |
| **`CAT-SYNC-ERROR`** | Falla de conexión a catálogo INEI de Ubigeo | No resuelve distrito o centro poblado | Caché distribuido Redis (TTL 24 horas) para catálogos geográficos maestros. |

---

## 4. Narrativa Técnica del Proceso

El flujo de creación manual sigue las siguientes fases transaccionales:

1. **Autenticación e Intercepción de Claims:**  
   El API Gateway (`Spring Cloud Gateway` en AWS ECS Fargate) valida el token JWT emitido por Cognito/Keycloak, extrayendo `sub`, `roles` y la atribución `sites_inventory:sites:create`.
2. **Validación Sintáctica y Simétrica (Backend Validator):**  
   Al recibir `POST /api/v1/sitios`, Spring Framework ejecuta `@Valid` sobre `CrearSitioRequestDTO`.  
   - Si `tipoEstacion` es `EBC` o `HBTS`, valida obligatoriedad de `estadoRequerimientoAlta` (`RN-SIT-024`).  
   - Si `estadoRequerimientoAlta == 'FINALIZADO_IMPLEMENTACION'`, valida que `fechaPes` sea no nula (`RN-SIT-020`, `MSG-SIT-ERR-008`).  
   - Si `ubicacionTorre == 'OUTDOOR'`, exige `clasificacionTorre` y `tipoTorre` (`RN-SIT-025`).  
   - Si `clasificacionTorre` es `ROOFTOP` o `MOVIL`, exige `alturaEdificio` (`RN-SIT-026`).  
   - Si `adquisicion == 'TERCERO'` en cualquiera de los componentes propietarios, exige `clasificacionTercero` (`RN-SIT-017`).  
   - Si existen violaciones, retorna `400 Bad Request` con lista estructurada de violaciones y mensaje `MSG-SIT-ERR-005`.
3. **Validación de Unicidad de Nombre (`RN-SIT-006`):**  
   Invoca `sitioRepository.existsByNombreEstacionIgnoreCase(dto.getNombreEstacion())`. Si existe, lanza `NombreEstacionDuplicadoException` que el `@ControllerAdvice` mapea a `409 Conflict` con `MSG-SIT-ERR-007`.
4. **Generación Atómica de Código Único Correlativo (`RN-SIT-001`):**  
   Resuelve el prefijo de 2 letras del departamento (ej: Lima -> `LI`, Arequipa -> `AR`, Loreto -> `LO`).  
   Ejecuta `SELECT nextval('seq_sitios_' || lower(prefijo))` para obtener el siguiente entero de 5 dígitos formateado con ceros a la izquierda (ej: `LI00045`).
5. **Derivación de Estados Administrativos (`RN-SIT-002`, `RN-SIT-020`):**  
   - Si `estadoRequerimientoAlta == 'FINALIZADO_IMPLEMENTACION'` y `fechaPes != null`:  
     `estadoGlobal = EstadoSitio.ACTIVO`, `operatividadGlobal = OperatividadSitio.OPERATIVO`.  
   - En cualquier otro estado o si no aplica estación celular:  
     `estadoGlobal = EstadoSitio.INACTIVO`, `operatividadGlobal = OperatividadSitio.INOPERATIVO`.
6. **Persistencia Transaccional (`@Transactional`):**  
   Persiste la entidad raíz `SitioEntity` junto a sus entidades asociadas en cascada (`UbicacionSitioEntity`, `TorreSitioEntity`, `EstacionMovilEntity`, `PropietarioSitioEntity`, `SuministroElectricoEntity`).
7. **Publicación de Evento Kafka y Auditoría:**  
   Publica el evento `SitioCreadoEvent` en el tópico `telecom.sites.eventos.v1` con clave `codigoUnico`. Inserta traza en bitácora de auditoría.
8. **Respuesta HTTP:** Retorna `201 Created` con el recurso creado y cabecera `Location: /api/v1/sitios/{codigoUnico}`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint de Creación Transaccional
* **Método:** `POST`
* **Ruta:** `/api/v1/sitios`
* **Content-Type:** `application/json`
* **Seguridad:** Bearer Token JWT (`scope: sites_inventory:sites:create`)

| Atributo en Request | Tipo | Mandatorio | Regla / Validación Técnica |
| :--- | :---: | :---: | :--- |
| **`resumen.nombreEstacion`** | String | Sí | Mayúsculas, regex `^[A-Z0-9_]{3,60}$`, único en BD (`RN-SIT-006`). |
| **`resumen.tipoEstacion`** | String (Enum) | Sí | `EBC, HBTS, CATV, CAV, ERMO, URA, LOCAL, PASIVO, RFO`. Condiciona capa móvil (`RN-SIT-024`). |
| **`resumen.medioTx`** | String (Enum) | Sí | `FIBRA_OPTICA, SATELITAL, MICROONDAS, SIN_PLAN`. |
| **`resumen.tipoAdquisicion`** | String (Enum) | Sí | `PROPIO, OIMR`. |
| **`resumen.propietarioServicio`** | String | Sí | Catálogo corporativo oficial de empresas titulares. |
| **`resumen.codigoMtc`** | String | No | Alfanumérico opcional regulatorio (máx 30 caracteres). |
| **`resumen.switches`** | Object | No | Banderas booleanas: `codigoSimilar`, `reubicacion`, `ranSharing`. |
| **`resumen.estacionMovil`** | Object | Condicional | Obligatorio si `tipoEstacion` es `EBC` o `HBTS`. Contiene `estadoRequerimientoAlta`, `fechaTrafico`, `fechaPes`, `fechaTrunco` (`RN-SIT-020`, `RN-SIT-024`). |
| **`resumen.ubicacion.direccion`** | String | Sí | Máximo 255 caracteres. |
| **`resumen.ubicacion.latitud`** | BigDecimal | Sí | Rango `-90.000000` a `90.000000`, 6 a 8 decimales con punto (`RN-SIT-013`). |
| **`resumen.ubicacion.longitud`** | BigDecimal | Sí | Rango `-180.000000` a `180.000000`, 6 a 8 decimales con punto (`RN-SIT-013`). |
| **`resumen.ubicacion.departamentoId`** | String | Sí | Código de 2 caracteres del departamento oficial (`RN-SIT-001`, `RN-SIT-014`). |
| **`resumen.ubicacion.provinciaId`** | String | Sí | Código provincia según departamento (`RN-SIT-014`). |
| **`resumen.ubicacion.distritoId`** | String | Sí | Código distrito según provincia (`RN-SIT-014`). |
| **`resumen.ubicacion.centroPobladoId`**| String | Sí | Código centro poblado (`RN-SIT-014`). |
| **`resumen.ubicacion.msnm`** | Integer | Sí | Metros sobre el nivel del mar entre `-50` y `6000`. |
| **`torre.ubicacionTorre`** | String (Enum) | Sí | `INDOOR, OUTDOOR` (`RN-SIT-025`). |
| **`torre.clasificacionTorre`** | String (Enum) | Condicional | `GREENFIELD, ROOFTOP, MOVIL`. Obligatorio si `OUTDOOR` (`RN-SIT-025`). |
| **`torre.tipoTorre`** | String | Condicional | 10 tipologías. Obligatorio si `OUTDOOR` (`RN-SIT-025`). |
| **`torre.alturaTorre`** | BigDecimal | Sí | Altura decimal positiva en metros (ej. `35.00`). |
| **`torre.alturaEdificio`** | BigDecimal | Condicional | Obligatorio si clasificación es `ROOFTOP` o `MOVIL` (`RN-SIT-026`). |
| **`torre.mimetizadoTipo`** | String (Enum) | Sí | `NO_REQUIERE, METROS_2_5, METROS_5_10, MAS_10_METROS, INFRAESTRUCTURA_PASIVA`. |
| **`torre.mimetizado`** | String | Sí | Valor condicional de catálogo (`RN-SIT-016`). |
| **`propietario.infraestructura`** | Object | Sí | `indicativoRenta`, `tipoAdquisicion`, `clasificacionTercero`, `razonSocial`. |
| **`propietario.piso`** | Object | Sí | Atributos de piso y bandera `subarrendamiento`. |
| **`propietario.servidumbre`** | Object | No | Atributos de servidumbre de paso. |
| **`propietario.suministroElectrico`**| Object | No | Concesionaria (25 valores), número suministro, tarifa (11 valores), potencia kW. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta Exitosa (`201 Created`)
* **Cabecera `Location`:** `/api/v1/sitios/LI00045`

| Atributo en Response | Tipo | Descripción |
| :--- | :---: | :--- |
| **`codigoUnico`** | String | Código oficial generado correlativo (ej. `LI00045`). |
| **`nombreEstacion`** | String | Nombre de estación registrado (ej. `LIMA_SURCO_OVALO_1`). |
| **`estadoGlobal`** | String | `ACTIVO` o `INACTIVO` derivado por regla de negocio. |
| **`operatividadGlobal`** | String | `OPERATIVO` o `INOPERATIVO` derivado por regla de negocio. |
| **`ubigeo`** | String | Código de 10 dígitos autocalculado INEI. |
| **`tipoZona`** | String | `URBANA` o `RURAL` derivado del Ubigeo. |
| **`mensaje`** | String | Texto confirmatorio oficial: `MSG-SIT-SUC-001`. |
| **`creadoEn`** | OffsetDateTime | Timestamp ISO-8601 UTC de persistencia. |

### 6.2 Respuestas de Error (RFC 7807)
* `400 Bad Request`: Payload inválido o campos obligatorios omitidos (`MSG-SIT-ERR-005`), formato de coordenadas erróneo (`MSG-SIT-ERR-006`) o falta de P.E.S. (`MSG-SIT-ERR-008`).
* `403 Forbidden`: Usuario sin permiso `crear codigo unico` (`MSG-SIT-ERR-009`).
* `409 Conflict`: Nombre de estación duplicado (`MSG-SIT-ERR-007`).
* `500 Internal Server Error`: Falla no controlada (`MSG-SIT-ERR-002`).

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Ejemplo Request JSON (`POST /api/v1/sitios`)
```json
{
  "resumen": {
    "nombreEstacion": "LIMA_SURCO_OVALO_1",
    "tipoEstacion": "EBC",
    "medioTx": "FIBRA_OPTICA",
    "tipoAdquisicion": "PROPIO",
    "propietarioServicio": "INTEGRATEL PERU S.A.A.",
    "codigoMtc": "MTC-SUR-0092",
    "switches": {
      "codigoSimilar": false,
      "reubicacion": false,
      "ranSharing": false
    },
    "estacionMovil": {
      "estadoRequerimientoAlta": "FINALIZADO_IMPLEMENTACION",
      "fechaPes": "2026-10-02",
      "fechaTrafico": "2026-10-02",
      "fechaTrunco": null
    },
    "ubicacion": {
      "direccion": "Av. Santiago de Surco 450",
      "latitud": -12.145678,
      "longitud": -76.987654,
      "departamentoId": "15",
      "provinciaId": "1501",
      "distritoId": "150140",
      "centroPobladoId": "1501400001",
      "msnm": 75,
      "alrededorPenal": false
    }
  },
  "torre": {
    "ubicacionTorre": "OUTDOOR",
    "clasificacionTorre": "GREENFIELD",
    "tipoTorre": "Autosoportada",
    "alturaTorre": 35.00,
    "alturaEdificio": null,
    "mimetizadoTipo": "NO_REQUIERE",
    "mimetizado": "NO APLICA"
  },
  "propietario": {
    "terminosContractuales": {
      "instalacionViaPublica": false,
      "instalacionEquiposTorrero": false,
      "tipoGerencia": "B2C"
    },
    "infraestructura": {
      "indicativoRenta": "SIN_RENTA",
      "tipoAdquisicion": "PROPIO",
      "clasificacionTercero": null,
      "razonSocial": "INTEGRATEL PERU S.A.A."
    },
    "piso": {
      "indicativoRenta": "SIN_RENTA",
      "tipoAdquisicion": "PROPIO",
      "clasificacionTercero": null,
      "razonSocial": "INTEGRATEL PERU S.A.A.",
      "subarrendamiento": false
    },
    "servidumbre": {
      "tipoAdquisicion": "PROPIO",
      "clasificacionTercero": null
    },
    "suministroElectrico": {
      "tipoAdquisicion": "PROPIO",
      "razonSocial": "Luz del Sur S.A.A.",
      "empresaSuministro": "Luz del Sur",
      "numeroSuministro": "12984920",
      "tarifa": "BT5B",
      "localSe": "SE-SURCO-04",
      "potenciaContratadaKw": 15.50
    },
    "espacioAdicional": {
      "indicativoRenta": "SIN_RENTA"
    }
  }
}
```

### 7.2 Ejemplo Response JSON (`201 Created`)
```json
{
  "codigoUnico": "LI00045",
  "nombreEstacion": "LIMA_SURCO_OVALO_1",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "ubigeo": "1501400001",
  "tipoZona": "URBANA",
  "mensaje": "El Código Único LIMA_SURCO_OVALO_1 ha sido registrado exitosamente.",
  "creadoEn": "2026-10-02T17:35:10.123Z"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

* **Tópico:** `telecom.sites.eventos.v1`
* **Tipo de Evento:** `com.telecom.sites.events.SitioCreadoEvent`
* **Clave Kafka:** `LI00045` (Código Único generado)

```json
{
  "eventId": "a7b3c4d5-8e9f-4a1b-9c2d-3e4f5a6b7c8d",
  "eventType": "SITIO_CREADO",
  "timestamp": "2026-10-02T17:35:10.123Z",
  "originService": "ms-sites-inventory",
  "payload": {
    "codigoUnico": "LI00045",
    "nombreEstacion": "LIMA_SURCO_OVALO_1",
    "departamento": "LIMA",
    "tipoEstacion": "EBC",
    "estadoGlobal": "ACTIVO",
    "operatividadGlobal": "OPERATIVO",
    "latitud": -12.145678,
    "longitud": -76.987654,
    "ubigeo": "1501400001",
    "tipoZona": "URBANA",
    "alturaTorre": 35.00,
    "creadoPor": "calvarado@telecom.pe"
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Script DDL SQL
```sql
-- Esquema: bd_sitios_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

-- 1. Tabla Principal de Sitios
CREATE TABLE sites_inventory.sitios (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(10) NOT NULL,
    nombre_estacion VARCHAR(60) NOT NULL,
    tipo_estacion VARCHAR(20) NOT NULL,
    medio_tx VARCHAR(30) NOT NULL,
    tipo_adquisicion VARCHAR(20) NOT NULL,
    propietario_servicio VARCHAR(100) NOT NULL,
    codigo_mtc VARCHAR(30),
    flg_codigo_similar BOOLEAN DEFAULT FALSE,
    flg_reubicacion BOOLEAN DEFAULT FALSE,
    flg_ran_sharing BOOLEAN DEFAULT FALSE,
    estado_global VARCHAR(20) NOT NULL,
    operatividad_global VARCHAR(20) NOT NULL,
    fecha_baja_sitio DATE,
    creado_por VARCHAR(100) NOT NULL,
    creado_en TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    actualizado_por VARCHAR(100),
    actualizado_en TIMESTAMP WITH TIME ZONE,
    CONSTRAINT uk_sitios_codigo_unico UNIQUE (codigo_unico),
    CONSTRAINT uk_sitios_nombre_estacion UNIQUE (nombre_estacion)
);

-- 2. Tabla de Capa Móvil (Condicional)
CREATE TABLE sites_inventory.estaciones_moviles (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    estado_requerimiento_alta VARCHAR(40) NOT NULL,
    fecha_pes DATE,
    fecha_trafico DATE,
    fecha_trunco DATE,
    CONSTRAINT fk_estacion_movil_sitio FOREIGN KEY (sitio_id) 
        REFERENCES sites_inventory.sitios(id) ON DELETE CASCADE
);

-- 3. Tabla de Ubicación Territorial
CREATE TABLE sites_inventory.ubicaciones_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    direccion VARCHAR(255) NOT NULL,
    latitud NUMERIC(10, 8) NOT NULL,
    longitud NUMERIC(11, 8) NOT NULL,
    departamento_id VARCHAR(2) NOT NULL,
    provincia_id VARCHAR(4) NOT NULL,
    distrito_id VARCHAR(6) NOT NULL,
    centro_poblado_id VARCHAR(10) NOT NULL,
    ubigeo VARCHAR(10) NOT NULL,
    tipo_zona VARCHAR(20) NOT NULL,
    msnm INTEGER NOT NULL,
    flg_alrededor_penal BOOLEAN DEFAULT FALSE,
    CONSTRAINT fk_ubicacion_sitio FOREIGN KEY (sitio_id) 
        REFERENCES sites_inventory.sitios(id) ON DELETE CASCADE
);

-- 4. Tabla de Soporte Estructural (Torre)
CREATE TABLE sites_inventory.torres_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    ubicacion_torre VARCHAR(20) NOT NULL,
    clasificacion_torre VARCHAR(30),
    tipo_torre VARCHAR(50),
    altura_torre NUMERIC(6, 2) NOT NULL,
    altura_edificio NUMERIC(6, 2),
    mimetizado_tipo VARCHAR(50) NOT NULL,
    mimetizado VARCHAR(100) NOT NULL,
    CONSTRAINT fk_torre_sitio FOREIGN KEY (sitio_id) 
        REFERENCES sites_inventory.sitios(id) ON DELETE CASCADE
);

-- 5. Tabla de Propietarios y Términos Contractuales
CREATE TABLE sites_inventory.propietarios_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    componente VARCHAR(30) NOT NULL, -- INFRAESTRUCTURA, PISO, SERVIDUMBRE, ESPACIO_ADICIONAL
    indicativo_renta VARCHAR(20),
    tipo_adquisicion VARCHAR(30),
    clasificacion_tercero VARCHAR(50),
    razon_social VARCHAR(150),
    flg_subarrendamiento BOOLEAN DEFAULT FALSE,
    CONSTRAINT fk_propietario_sitio FOREIGN KEY (sitio_id) 
        REFERENCES sites_inventory.sitios(id) ON DELETE CASCADE
);

-- 6. Tabla de Suministro Eléctrico
CREATE TABLE sites_inventory.suministros_electricos_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    tipo_adquisicion VARCHAR(30),
    razon_social VARCHAR(150),
    empresa_suministro VARCHAR(100),
    numero_suministro VARCHAR(50),
    tarifa VARCHAR(20),
    local_se VARCHAR(100),
    potencia_contratada_kw NUMERIC(8, 2),
    CONSTRAINT fk_suministro_sitio FOREIGN KEY (sitio_id) 
        REFERENCES sites_inventory.sitios(id) ON DELETE CASCADE
);

-- Índices de Rendimiento
CREATE INDEX idx_sitios_codigo_unico ON sites_inventory.sitios(codigo_unico);
CREATE INDEX idx_sitios_nombre_estacion ON sites_inventory.sitios(nombre_estacion);
CREATE INDEX idx_ubicaciones_ubigeo ON sites_inventory.ubicaciones_sitio(ubigeo);
CREATE INDEX idx_torres_sitio_id ON sites_inventory.torres_sitio(sitio_id);
```

### 9.2 Diagrama Entidad-Relación (ERD)
```mermaid
erDiagram
    SITIOS ||--o| ESTACIONES_MOVILES : "posee (condicional)"
    SITIOS ||--|| UBICACIONES_SITIO : "localizado en"
    SITIOS ||--|| TORRES_SITIO : "soporte estructural"
    SITIOS ||--o{ PROPIETARIOS_SITIO : "desglose tenencia"
    SITIOS ||--o| SUMINISTROS_ELECTRICOS_SITIO : "abastecimiento de energia"

    SITIOS {
        bigint id PK
        string codigo_unico UK
        string nombre_estacion UK
        string tipo_estacion
        string medio_tx
        string tipo_adquisicion
        string propietario_servicio
        string estado_global
        string operatividad_global
    }

    ESTACIONES_MOVILES {
        bigint id PK
        bigint sitio_id FK
        string estado_requerimiento_alta
        date fecha_pes
        date fecha_trafico
        date fecha_trunco
    }

    UBICACIONES_SITIO {
        bigint id PK
        bigint sitio_id FK
        string direccion
        numeric latitud
        numeric longitud
        string ubigeo
        string tipo_zona
        int msnm
    }

    TORRES_SITIO {
        bigint id PK
        bigint sitio_id FK
        string ubicacion_torre
        string clasificacion_torre
        string tipo_torre
        numeric altura_torre
        numeric altura_edificio
        string mimetizado_tipo
    }

    PROPIETARIOS_SITIO {
        bigint id PK
        bigint sitio_id FK
        string componente
        string indicativo_renta
        string tipo_adquisicion
        string clasificacion_tercero
        string razon_social
    }

    SUMINISTROS_ELECTRICOS_SITIO {
        bigint id PK
        bigint sitio_id FK
        string empresa_suministro
        string numero_suministro
        string tarifa
        numeric potencia_contratada_kw
    }
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Autorizado
    participant Web as Angular 17 SPA
    participant GW as Spring Cloud Gateway
    participant API as ms-sites-inventory
    participant Val as Domain Validator
    participant DB as Aurora PostgreSQL
    participant KFK as Amazon MSK

    Gestor->>Web: Completa 3 pestañas y pulsa "GUARDAR"
    Web->>Web: Validación Reactiva en Cliente (FormGroup)
    alt Controles vacíos o inválidos
        Web-->>Gestor: Resalta errores en rojo y emite MSG-SIT-ERR-005
    else Formulario Válido
        Web->>GW: POST /api/v1/sitios (Bearer JWT)
        GW->>GW: Valida token JWT y scope sites_inventory:sites:create
        GW->>API: Rutea petición HTTP autorizada
        
        API->>Val: Valida reglas RN-SIT-013, 018, 020, 024, 025, 026
        alt Violación de reglas de negocio
            Val-->>API: Validación rechazada
            API-->>GW: HTTP 400 Bad Request (MSG-SIT-ERR-005 / 006 / 008)
            GW-->>Web: Error 400 Problem Details
            Web-->>Gestor: Muestra banner de error
        else Validación Conforme
            API->>DB: Verifica unicidad nombre_estacion (RN-SIT-006)
            alt Nombre Duplicado
                DB-->>API: Registro colisiona
                API-->>GW: HTTP 409 Conflict (MSG-SIT-ERR-007)
                GW-->>Web: Error 409
                Web-->>Gestor: Muestra alerta de estación duplicada
            else Nombre Disponible
                API->>DB: Obtiene nextval('seq_sitios_dep') para prefijo (RN-SIT-001)
                DB-->>API: Correlativo generado (ej. LI00045)
                API->>API: Deriva Estado y Operatividad (RN-SIT-002, 020)
                API->>DB: BEGIN TRANSACTION -> INSERT sitios, ubicaciones, torres, propietarios
                DB-->>API: COMMIT exitoso
                API->>KFK: Publica SitioCreadoEvent en telecom.sites.eventos.v1
                KFK-->>API: Ack recibido (acks=all)
                API-->>GW: HTTP 201 Created (SitioCreadoResponseDTO)
                GW-->>Web: 201 Created
                Web->>Web: Cierra modal e inserta nuevo registro en Grilla
                Web-->>Gestor: Toast verde: MSG-SIT-SUC-001
            end
        end
    end
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR) Técnico
- [x] Contratos OpenAPI 3.0 definidos para `POST /api/v1/sitios` con DTOs camelCase.
- [x] Script DDL SQL estructurado para Aurora PostgreSQL con restricciones de integridad.
- [x] Lógica de generación atómica de secuencia correlativa por departamento diseñada.
- [x] Reglas de validación simétrica (Java Bean Validation + Custom Validators) especificadas.
- [x] Evento Kafka `SitioCreadoEvent` estandarizado con esquema JSON.

### Definition of Done (DoD) Técnico
- [ ] Implementación de `SitioController`, `SitioService` y `SitioValidator` en Spring Boot 3.
- [ ] Pruebas unitarias de validación y de servicio con JUnit 5 y Mockito ($\ge 85\%$ cobertura).
- [ ] Pruebas de integración con Testcontainers (PostgreSQL 16 y Kafka 3.6).
- [ ] Métricas Micrometer de creación expuestas en Prometheus/Actuator.
- [ ] Pipeline de CI/CD ejecutando escaneo de SonarQube y despliegue a Staging.
